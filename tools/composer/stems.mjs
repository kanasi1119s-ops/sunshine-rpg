// ステムの書き出し（2026-12-01、人間「いらないもの抜くのに時間かかるよね」→「作りましょう」）
//
//   node tools/composer/stems.mjs <曲.json> --out <フォルダ> [書き出しと同じ引数: --drums naked --piano salamander --bass finger ...]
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
  const keyOf = (p) => (DRUMS.has(p.instrument) ? "drums" : fine ? `${p.instrument}${p.patch ? "-" + p.patch : ""}` : p.instrument);
  const extraCh = song.parts.filter((p) => p.doubleDetune).length;
  if (new Set(song.parts.map(keyOf)).size + extraCh > 14) fine = false;
  const groups = new Map();
  song.parts.forEach((p, i) => {
    const k = keyOf(p);
    if (!groups.has(k)) groups.set(k, { key: k, parts: [], names: [] });
    groups.get(k).parts.push(i); groups.get(k).names.push(String(p.role ?? p.name ?? p.instrument));
  });
  const gid = [...groups.keys()];
  if (gid.length > 15) throw new Error(`楽器の種類が ${gid.length} あり、15 を超えています`);
  const keyed = { ...score, tracks: score.tracks.map((t, ti) => ({ ...t, stemKey: partOfTrack[ti] >= 0 ? `g${gid.indexOf(keyOf(song.parts[partOfTrack[ti]]))}` : "auto" })) };
  console.error("作曲ソフトの用意中…");
  const html = ensureComposerHtml(path.join(os.tmpdir(), "sunshine-stems", "composer.html"));
  session = await openStemSession(html, overlays);
  console.error("描き出し中…（1 回で全部の楽器）");
  const midi = await kit.load("/src/audio/midi-export.ts");
  const tapsOf = (sc) => new Set(Object.values(midi.scoreToMidiInfo({ ...sc, loop: false }).stemChannels).flat()).size;
  const drumIdx = gid.indexOf("drums");
  const split = tapsOf(keyed) > 15 && drumIdx >= 0;
  const first = split ? { ...keyed, tracks: keyed.tracks.map((t) => (t.stemKey === `g${drumIdx}` ? { ...t, stemKey: undefined } : t)) } : keyed;
  const mixFile = path.join(out, `${name}-mix.wav`);
  const main = await session.render(first, edition, { busFile: mixFile, keepStems: true, timeoutMs: 2400000 });
  const man = { song: songPath, name, title: song.title, flags: argv.slice(1).join(" "), gainDb: main.gainDb, seconds: main.seconds, mix: mixFile, stems: [] };
  const fileOf = (k) => path.join(out, `${name}-stem-${k.replace(/[^a-zA-Z0-9-]+/g, "_")}.wav`);
  for (const [i, k] of gid.entries()) {
    if (split && i === drumIdx) continue;
    const f = fileOf(k);
    if (await session.writeStem(`g${i}`, f)) man.stems.push({ key: k, names: groups.get(k).names, wav: f });
  }
  if (split) {
    console.error("ドラムだけを描き出し中…");
    const only = { ...keyed, tracks: keyed.tracks.filter((t) => t.stemKey === `g${drumIdx}`) };
    await session.render(only, edition, { keepStems: true, fixedGainDb: main.gainDb, timeoutMs: 2400000 });
    const f = fileOf("drums");
    if (await session.writeStem(`g${drumIdx}`, f)) man.stems.push({ key: "drums", names: groups.get("drums").names, wav: f });
  }
  await session.close(); session = null;
  // 歌: 歌だけを描いておく（大きさ合わせと、伴奏の中域を空ける処理は、remix.mjs が混ぜるときに sing.py mix --vocal-wav でかける）
  if (Array.isArray(song.vocals) && song.vocals.length) {
    console.error("歌を描き出し中…");
    const vf = path.join(out, `${name}-stem-vocal.wav`);
    const songFile = path.join(out, `${name}.vocals.json`);
    fs.writeFileSync(songFile, JSON.stringify({ bpm: song.bpm, tempo: song.tempo, beats: song.beats, title: song.title, vocals: song.vocals, vocalLevel: song.vocalLevel, vocalDuck: song.vocalDuck, vocalDouble: song.vocalDouble }));
    execFileSync("python3", [path.join(ROOT, "tools/singer/sing.py"), "vocalraw", songFile, mixFile, vf], { stdio: "inherit", maxBuffer: 1 << 26 });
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
