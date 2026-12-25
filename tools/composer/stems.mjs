// ステムの書き出し（2026-12-01、人間「いらないもの抜くのに時間かかるよね」→「作りましょう」）
//
//   node tools/composer/stems.mjs <曲.json> --out <フォルダ> [書き出しと同じ引数: --drums naked --piano salamander --bass finger ...]
//   node tools/composer/stems.mjs <曲.json> --out <フォルダ> --only distGuitar,lead-kfbRainPinFx --fixed-gain -4.51 [同じ引数]
//     … 2026-12-17: 決めたステムだけを描き直す（全体の音と歌は描かない）。--fixed-gain には、前に描いた .stems.json の gainDb を書く（同じ大きさになる）。
//       ギターだけを変えた版（テクニック版など）で、ほかのステムを使い回すため。できたステムは <フォルダ>/<名前>.only.json に書く
//
// 1 回の描き出しで、楽器の種類ごと（同じ楽器・同じ音色のパートは 1 つ。ドラムは全部で 1 つ）の音を WAV に分けて取り出す。
// 歌（vocals）がある曲は、歌だけの WAV も作る（伴奏に混ぜるときと同じ大きさ）。
// 書き出したステムを remix.mjs で混ぜ直せば、「この楽器を抜く」「この楽器を 3dB 上げる」が、曲を作り直さずに 1 分ほどでできる。
// 仕上げ（残響 space・仕上げ master）はかけない（remix.mjs がかける）。
import fs from "fs";
import os from "os";
import path from "path";
import { execFileSync } from "child_process";
import { openSongKit, ROOT } from "./song-lib.mjs";
import { ensureComposerHtml, openStemSession } from "./stem-lib.mjs";

const DRUMS = new Set(["kick", "snare", "hihat", "crash", "tom", "cowbell", "rotoTom", "cajon"]);

const argv = process.argv.slice(2);
const pos = []; const val = {};
for (let i = 0; i < argv.length; i++) { const a = argv[i]; if (!a.startsWith("--")) pos.push(a); else val[a] = argv[++i]; }
if (!pos[0] || !val["--out"]) {
  console.log(fs.readFileSync(new URL(import.meta.url), "utf8").split("\n").filter((l) => l.startsWith("//")).map((l) => l.slice(3)).join("\n"));
  process.exit(1);
}
const songPath = path.resolve(pos[0]);
const song = JSON.parse(fs.readFileSync(songPath, "utf8"));
const name = path.basename(songPath).replace(/\.json$/i, "").toLowerCase().replace(/[^a-z0-9-]+/g, "-");
const out = path.resolve(val["--out"]); fs.mkdirSync(out, { recursive: true });
const overlays = { bass: val["--bass"] ?? "std", drums: val["--drums"] ?? "std", guitar: val["--guitar"] ?? "std", orchestra: val["--orchestra"] ?? "std", piano: val["--piano"] ?? "std" };
const edition = val["--edition"] ?? "real";
const kit = await openSongKit();
let session = null;
try {
  const aiSong = await kit.load("/src/audio/ai-song.ts");
  const { score } = aiSong.aiSongToScore(song);
  const counts = song.parts.map((p) => aiSong.aiSongToScore({ ...song, autoAccompaniment: false, parts: [p] }).score.tracks.length);
  const auto = score.tracks.length - counts.reduce((a, b) => a + b, 0);
  if (auto < 0) throw new Error("パートとトラックの対応が取れません");
  const partOfTrack = []; for (let t = 0; t < auto; t++) partOfTrack.push(-1);
  counts.forEach((c, i) => { for (let k = 0; k < c; k++) partOfTrack.push(i); });
  let fine = true;
  // 2026-12-24: パートに "stem": "名前" を書くと、同じ音色でも別のステムに分ける（同じシンセで弾く「跳ぶシンセ」と「左手の刻み」を、ミックスで別々に上げ下げするため）。
  //   名前に keys・bass などを入れると、ミックス（mix_engine.py の role）でその役になる。書いていない曲は、これまでと同じ分け方
  const keyOf = (p) => (DRUMS.has(p.instrument) ? "drums" : (fine ? `${p.instrument}${p.patch ? "-" + p.patch : ""}` : p.instrument) + (p.stem ? `-${String(p.stem).replace(/[^a-zA-Z0-9-]+/g, "")}` : ""));
  const extraCh = song.parts.filter((p) => p.doubleDetune).length;
  // 2026-12-17: 音色の種類が 14 をこえても、束に分けて描ける（下の batches）ので、音色ごとのステムのままにする。
  //   楽器名だけでまとめると、シンセ（lead）が1つの束に 15 チャンネルをこえて入り、描き出せずに止まった（「ぬれた導火線」: lead が 19 パート）。まとめるのは種類が 24 をこえたときだけ
  if (new Set(song.parts.map(keyOf)).size + extraCh > 24) fine = false;
  const groups = new Map();
  song.parts.forEach((p, i) => {
    const k = keyOf(p);
    if (!groups.has(k)) groups.set(k, { key: k, parts: [], names: [] });
    groups.get(k).parts.push(i); groups.get(k).names.push(String(p.role ?? p.name ?? p.instrument));
  });
  const gid = [...groups.keys()];
  // 2026-12-15: 楽器の種類が 15 をこえても、パートを束に分けて描くので止めない
  const keyed = { ...score, tracks: score.tracks.map((t, ti) => ({ ...t, stemKey: partOfTrack[ti] >= 0 ? `g${gid.indexOf(keyOf(song.parts[partOfTrack[ti]]))}` : "auto" })) };
  console.error("作曲ソフトの用意中…");
  const html = process.env.SUNSHINE_COMPOSER_HTML || ensureComposerHtml(path.join(os.tmpdir(), "sunshine-stems", "composer.html"));      // lite-html.mjs で作った軽い HTML を使うとき
  session = await openStemSession(html, overlays);
  console.error("描き出し中…（1 回で全部の楽器）");
  const midi = await kit.load("/src/audio/midi-export.ts");
  const tapsOf = (sc) => new Set(Object.values(midi.scoreToMidiInfo({ ...sc, loop: false }).stemChannels).flat()).size;
  const drumIdx = gid.indexOf("drums");
  const fileOf = (k) => path.join(out, `${name}-stem-${k.replace(/[^a-zA-Z0-9-]+/g, "_")}.wav`);
  // 2026-12-17: ディスクが少ないので、書いたステムはすぐ FLAC にして WAV を消す（SUNSHINE_STEM_FLAC=0 で WAV のまま）。FLAC は 24bit（あとで上げ下げしても細かさが残る）
  const toFlac = (f) => {
    if (process.env.SUNSHINE_STEM_FLAC === "0" || !fs.existsSync(f)) return f;
    const g = f.replace(/\.wav$/, ".flac");
    try { execFileSync("ffmpeg", ["-v", "error", "-y", "-i", f, "-c:a", "flac", "-sample_fmt", "s32", g]); fs.unlinkSync(f); return g; } catch { return f; }
  };
  const mixFile = path.join(out, `${name}-mix.wav`);
  // 2026-12-15 人間「上限確か20にしたはずじゃ…」: 曲を鳴らすのは 15 チャンネルをこえても組に分けて鳴らせる（2026-12-04）が、
  //   パート別の書き出しは 15 チャンネルまでで止まっていた。→ 全体の音は1回で描き、パートは 15 チャンネルに収まる束に分けて、同じ大きさ（fixedGainDb）で描く
  const over = !!midi.channelGroups({ ...keyed, loop: false }) || tapsOf(keyed) > 15;
  let man;
  if (val["--only"]) {
    if (val["--fixed-gain"] === undefined) throw new Error("--only には --fixed-gain（前に描いた .stems.json の gainDb）が要ります");
    const want = val["--only"].split(","); const fg = Number(val["--fixed-gain"]);
    man = { song: songPath, name, title: song.title, flags: argv.slice(1).join(" "), gainDb: fg, stems: [] };
    const subset = (keys) => ({ ...keyed, tracks: keyed.tracks.filter((t) => keys.includes(t.stemKey)) });
    const fits = (keys) => { const sc = subset(keys); return !midi.channelGroups({ ...sc, loop: false }) && tapsOf(sc) <= 15; };
    const batches = []; let cur = [];
    for (const i of gid.keys()) {
      if (!want.includes(gid[i])) continue;
      const k = `g${i}`;
      if (cur.length && !fits([...cur, k])) { batches.push(cur); cur = []; }
      cur.push(k);
    }
    if (cur.length) batches.push(cur);
    for (const [bi, keys] of batches.entries()) {
      console.error(`  ${bi + 1}/${batches.length}: ${keys.map((k) => gid[+k.slice(1)]).join("・")}`);
      if (bi > 0) { await session.close(); session = await openStemSession(html, overlays); }
      await session.render(subset(keys), edition, { keepStems: true, fixedGainDb: fg, timeoutMs: 2400000 });
      for (const k of keys) { const i = +k.slice(1), key = gid[i], f = fileOf(key); if (await session.writeStem(k, f)) man.stems.push({ key, names: groups.get(key).names, wav: toFlac(f) }); }
    }
    fs.writeFileSync(path.join(out, `${name}.only.json`), JSON.stringify(man, null, 1));
    console.log(`○ ${man.stems.length} 本を描き直しました: ${man.stems.map((x) => x.key).join("・")}`);
    process.exit(0);
  } else if (over) {
    const plain = { ...keyed, tracks: keyed.tracks.map((t) => ({ ...t, stemKey: undefined })) };
    const main = await session.render(plain, edition, { busFile: mixFile, keepStems: false, timeoutMs: 2400000 });
    man = { song: songPath, name, title: song.title, flags: argv.slice(1).join(" "), gainDb: main.gainDb, seconds: main.seconds, mix: mixFile, stems: [] };
    const subset = (keys) => ({ ...keyed, tracks: keyed.tracks.filter((t) => keys.includes(t.stemKey)) });
    const fits = (keys) => { const sc = subset(keys); return !midi.channelGroups({ ...sc, loop: false }) && tapsOf(sc) <= 15; };
    const batches = []; let cur = [];
    for (const i of gid.keys()) {
      const k = `g${i}`;
      if (cur.length && !fits([...cur, k])) { batches.push(cur); cur = []; }
      cur.push(k);
    }
    if (cur.length) batches.push(cur);
    console.error(`チャンネルが 15 をこえるので、パートを ${batches.length} 回に分けて描き出します（全体の音は1回で描いた）`);
    for (const [bi, keys] of batches.entries()) {
      console.error(`  ${bi + 1}/${batches.length}: ${keys.map((k) => gid[+k.slice(1)]).join("・")}`);
      // 同じページで2回目を描くと、NAM のアンプ（AudioWorklet）が作れずに止まる → 束ごとにページを開き直す（automix.mjs と同じ）
      await session.close(); session = await openStemSession(html, overlays);
      await session.render(subset(keys), edition, { keepStems: true, fixedGainDb: main.gainDb, timeoutMs: 2400000 });
      for (const k of keys) {
        const i = +k.slice(1), key = gid[i], f = fileOf(key);
        if (await session.writeStem(k, f)) man.stems.push({ key, names: groups.get(key).names, wav: toFlac(f) });
      }
    }
  } else {
  const split = tapsOf(keyed) > 15 && drumIdx >= 0;
  const first = split ? { ...keyed, tracks: keyed.tracks.map((t) => (t.stemKey === `g${drumIdx}` ? { ...t, stemKey: undefined } : t)) } : keyed;
  const main = await session.render(first, edition, { busFile: mixFile, keepStems: true, timeoutMs: 2400000 });
  man = { song: songPath, name, title: song.title, flags: argv.slice(1).join(" "), gainDb: main.gainDb, seconds: main.seconds, mix: mixFile, stems: [] };
  for (const [i, k] of gid.entries()) {
    if (split && i === drumIdx) continue;
    const f = fileOf(k);
    if (await session.writeStem(`g${i}`, f)) man.stems.push({ key: k, names: groups.get(k).names, wav: toFlac(f) });
  }
  if (split) {
    console.error("ドラムだけを描き出し中…");
    const only = { ...keyed, tracks: keyed.tracks.filter((t) => t.stemKey === `g${drumIdx}`) };
    await session.render(only, edition, { keepStems: true, fixedGainDb: main.gainDb, timeoutMs: 2400000 });
    const f = fileOf("drums");
    if (await session.writeStem(`g${drumIdx}`, f)) man.stems.push({ key: "drums", names: groups.get("drums").names, wav: toFlac(f) });
  }
  }
  await session.close(); session = null;
  // 歌: 歌だけを描いておく（大きさ合わせと、伴奏の中域を空ける処理は、remix.mjs が混ぜるときに sing.py mix --vocal-wav でかける）
  if (Array.isArray(song.vocals) && song.vocals.length) {
    console.error("歌を描き出し中…");
    const vf = path.join(out, `${name}-stem-vocal.wav`);
    const songFile = path.join(out, `${name}.vocals.json`);
    fs.writeFileSync(songFile, JSON.stringify({ bpm: song.bpm, tempo: song.tempo, beats: song.beats, title: song.title, vocals: song.vocals, vocalLevel: song.vocalLevel, vocalDuck: song.vocalDuck, vocalDouble: song.vocalDouble, vocalRide: song.vocalRide }));
    // 2026-12-15 人間「こういう部分調整する時、時間がかからないようにできないかな？」: 歌が前回と同じ（歌の設定と曲の長さが同じ）なら、
    //   描いておいた歌を使い回す（歌を描くのが書き出しの半分くらいの時間）。置き場は SUNSHINE_VOCAL_CACHE（既定 /tmp/vp25/vcache）に FLAC で
    const crypto = await import("node:crypto");
    const vkey = crypto.createHash("sha1").update(fs.readFileSync(songFile)).update(String(fs.statSync(mixFile).size)).update(process.env.SUNSHINE_VOICEBANKS ?? "").digest("hex").slice(0, 16);
    const vdir = process.env.SUNSHINE_VOCAL_CACHE ?? "/tmp/vp25/vcache"; fs.mkdirSync(vdir, { recursive: true });
    const vcache = path.join(vdir, `${vkey}.flac`);
    if (fs.existsSync(vcache)) {
      console.error("歌は前回と同じなので、描いておいた歌を使います");
      execFileSync("ffmpeg", ["-v", "error", "-y", "-i", vcache, "-c:a", "pcm_s24le", vf]);
    } else {
      execFileSync("python3", [path.join(ROOT, "tools/singer/sing.py"), "vocalraw", songFile, mixFile, vf], { stdio: "inherit", maxBuffer: 1 << 26 });
      try { execFileSync("ffmpeg", ["-v", "error", "-y", "-i", vf, "-c:a", "flac", vcache]); } catch { /* 置けなくても書き出しは続ける */ }
    }
    man.vocal = { wav: vf, song: songFile };
  }
  const manFile = path.join(out, `${name}.stems.json`);
  fs.writeFileSync(manFile, JSON.stringify(man, null, 1));
  console.log(`○ 「${song.title}」のステム ${man.stems.length} 本: ${manFile}`);
  for (const s of man.stems) console.log(`  ${s.key}\t${[...new Set(s.names)].slice(0, 4).join("・")}`);
} finally {
  if (session) await session.close();
  await kit.close();
}
