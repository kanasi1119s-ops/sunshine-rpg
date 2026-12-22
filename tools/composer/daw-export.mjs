// 他の作曲ソフト（REAPER・Ardour）に渡す書き出し（2026-12-23「123進めよう」の 2 →「全部」で Ardour と本物での確認を追加）
//
//   node tools/composer/daw-export.mjs <曲.json> [--stems <曲.stems.json>] [--out <フォルダ>] [--audio wav|flac] [--no-reaper] [--no-ardour]
//
//   できるもの（既定の出力先は dist-songs/daw/<曲名>/）:
//     midi/NN-<楽器>.mid          パートごとの MIDI（テンポ・拍子・ループの印つき。1パート＝1ファイル。どのソフトにも入れられる）
//     audio/NN-<楽器>.wav         --stems を付けたときだけ。書き出し済みのステム（24bit・ステレオ。大きさ・パンはもう決まっている）
//                                 --audio flac にすると、音を落とさずに半分くらいの大きさになる（REAPER・Ardour は FLAC も読める）
//     audio/NN-vocal.wav          歌があるとき（--stems を付けたときだけ）
//     <曲名>.RPP                  REAPER のプロジェクト（音の列＋MIDI の列。テンポの変わり目も入る）
//     ardour/<曲名>/<曲名>.ardour  Ardour のセッション（開くときは、このフォルダを Ardour で開く）
//     export.json                 中身の一覧（daw-check.mjs が、本物のソフトで開いた結果とくらべるのに使う）
//     README.txt                  中身と、取り込み方
//
//   ・音（ステム）があるときは、MIDI の列は消音にしてある（音源を入れたとき二重に鳴らないように）。音がないときは MIDI を鳴らす。
//   ・パートとトラックの対応は stems.mjs と同じ決まり（自動の伴奏トラックが先、そのあとパートの順）。
//   ・確かめ方: node tools/composer/daw-check.mjs <出力フォルダ>（REAPER・Ardour が入っていれば、実際に開いて音符と長さをくらべる）。
//   ・くわしくは docs/sound/daw-export.md。
import fs from "fs";
import path from "path";
import { execFileSync } from "child_process";
import { openSongKit, ROOT } from "./song-lib.mjs";
import { readSmf, channelEvents, rescaleEvents, writeSmf0, rewriteSmf, normalizeOverlaps, notesOf, safeTrackNames, rppMidiLines, buildRpp, buildArdourSession, ARDOUR_PPQN } from "./daw-lib.mjs";

if (import.meta.url === `file://${process.argv[1]}`) await main();

/** ステムを、24bit・ステレオ・決めたサンプルレートの WAV（か FLAC）にする。 */
function toAudio(src, dst, rate) {
  const codec = /\.flac$/i.test(dst) ? ["-c:a", "flac", "-sample_fmt", "s32", "-bits_per_raw_sample", "24"] : ["-c:a", "pcm_s24le"];
  execFileSync("ffmpeg", ["-v", "error", "-y", "-i", src, "-ar", String(rate), "-ac", "2", ...codec, dst]);
}
function probe(file) {
  const out = execFileSync("ffprobe", ["-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate,channels,duration_ts,duration", "-of", "json", file], { encoding: "utf8" });
  const s = JSON.parse(out).streams[0];
  return { rate: Number(s.sample_rate), channels: Number(s.channels), frames: Number(s.duration_ts), seconds: Number(s.duration) };
}
/** 同じ中身を2か所に置く（同じディスクなら場所を取らない「ハードリンク」。だめならコピー）。 */
function linkOrCopy(src, dst) {
  fs.rmSync(dst, { force: true });
  try { fs.linkSync(src, dst); } catch { fs.copyFileSync(src, dst); }
}

async function main() {
  const argv = process.argv.slice(2);
  const pos = []; const val = {}; const flag = new Set();
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (!a.startsWith("--")) pos.push(a);
    else if (a === "--no-reaper" || a === "--no-ardour") flag.add(a);
    else val[a] = argv[++i];
  }
  if (!pos[0]) {
    console.log(fs.readFileSync(new URL(import.meta.url), "utf8").split("\n").filter((l) => l.startsWith("//")).map((l) => l.slice(3)).join("\n"));
    process.exit(1);
  }
  const songPath = path.resolve(pos[0]);
  const song = JSON.parse(fs.readFileSync(songPath, "utf8"));
  const name = path.basename(songPath).replace(/\.json$/i, "").toLowerCase().replace(/[^a-z0-9-]+/g, "-").replace(/^-+|-+$/g, "") || "song";
  const outDir = path.resolve(val["--out"] ?? path.join(ROOT, "dist-songs/daw", name));
  for (const sub of ["midi", "audio", "ardour"]) fs.rmSync(path.join(outDir, sub), { recursive: true, force: true });
  fs.mkdirSync(path.join(outDir, "midi"), { recursive: true });

  const kit = await openSongKit();
  try {
    const aiSong = await kit.load("/src/audio/ai-song.ts");
    const midiExport = await kit.load("/src/audio/midi-export.ts");
    const clockMod = await kit.load("/src/audio/tempo-map.ts");
    const sigMod = await kit.load("/src/audio/time-signature.ts");
    const full = aiSong.aiSongToScore(song).score;
    // 作曲ソフトは、リード・ベル・鍵盤の音に「エコー」（同じ音を 0.75 拍・1.5 拍あとに小さく鳴らし直す）を MIDI の音符で足している。
    // DAW に渡す MIDI には入れない（弾いた音だけにする）。同じ高さの音が重なって、ソフトによって読み方が変わるため。エコーは DAW のディレイで足す。
    const score = { ...full, tracks: full.tracks.map((t) => ({ ...t, noRestrike: true })) };

    // パート → トラックの番号（stems.mjs と同じ決まり）
    const counts = song.parts.map((p) => aiSong.aiSongToScore({ ...song, autoAccompaniment: false, parts: [p] }).score.tracks.length);
    const auto = score.tracks.length - counts.reduce((a, b) => a + b, 0);
    if (auto < 0) throw new Error("パートとトラックの対応が取れません");
    const groups = new Map(); // パート番号（-1＝自動の伴奏）→ トラックの番号
    const add = (k, ti) => { if (!groups.has(k)) groups.set(k, []); groups.get(k).push(ti); };
    for (let t = 0; t < auto; t++) add(-1, t);
    let ti = auto;
    counts.forEach((c, pi) => { for (let k = 0; k < c; k++) add(pi, ti++); });

    // 長さ・拍子・テンポ（MIDI の書き出しと同じ値）
    const sig = sigMod.timeSignatureOf(score);
    const clock = clockMod.makeTempoClock(score.tempoBpm, score.tempoMap);
    const totalBeats = Math.max(...score.tracks.map((t) => t.notes.reduce((s, n) => s + n.durationBeats, 0)));
    const lengthSec = clock.beatToSec(totalBeats);
    const PPQ = 480;
    const endTick = Math.round(totalBeats * PPQ);
    const segs = clock.segs.filter((s, i) => i === 0 || (Math.round(s.beat * PPQ) > 0 && Math.round(s.beat * PPQ) < endTick));
    const tempo = segs.map((s) => ({ beat: s.beat, bpm: s.bpm, sec: clock.beatToSec(s.beat) }));

    // ---- MIDI（パートごと） ----
    const labelOf = (pi) => (pi < 0 ? "自動の伴奏" : String(song.parts[pi].role ?? song.parts[pi].name ?? song.parts[pi].instrument ?? `part${pi + 1}`));
    const asciiOf = (pi) => (pi < 0 ? "00-auto" : `${String(pi + 1).padStart(2, "0")}-${String(song.parts[pi].instrument ?? "part").toLowerCase().replace(/[^a-z0-9]+/g, "-")}`);
    const midiParts = [];
    for (const [pi, tracks] of groups) {
      const r = midiExport.scoreToMidiInfo(score, { only: new Set(tracks) });
      const bytes = Buffer.from(r.midi);
      const smf = readSmf(bytes);
      if (smf.division !== PPQ) throw new Error(`MIDI の細かさが ${smf.division} です（${PPQ} のはず）`);
      // 同じ高さの重なりを直す（REAPER は重なった音を切ってしまう。daw-lib.mjs の normalizeOverlaps）
      const fixed = normalizeOverlaps(channelEvents(smf), PPQ);
      const events = fixed.events;
      const notes = notesOf(events).length;
      if (!notes) continue; // 音符のないパート（休みだけ）は書かない
      const file = `${asciiOf(pi)}.mid`;
      fs.writeFileSync(path.join(outDir, "midi", file), rewriteSmf(bytes, events, endTick));
      midiParts.push({ label: labelOf(pi), file, events, notes, trimmed: fixed.trimmed, merged: fixed.merged });
    }

    // ---- 音（ステム）----
    const audioParts = [];
    const audioExt = val["--audio"] === "flac" ? "flac" : "wav";
    let sampleRate = 48000;
    if (val["--stems"]) {
      const manFile = path.resolve(val["--stems"]);
      const man = JSON.parse(fs.readFileSync(manFile, "utf8"));
      const base = path.dirname(manFile);
      fs.mkdirSync(path.join(outDir, "audio"), { recursive: true });
      const list = man.stems.map((s) => ({ key: String(s.key), label: [...new Set(s.names ?? [])].join("・") || String(s.key), src: path.resolve(base, s.wav) }));
      if (man.vocal?.wav) list.push({ key: "vocal", label: "歌", src: path.resolve(base, man.vocal.wav) });
      if (list.length) sampleRate = probe(list[0].src).rate;
      list.forEach((s, i) => {
        const file = `${String(i + 1).padStart(2, "0")}-${s.key.replace(/[^A-Za-z0-9-]+/g, "-")}.${audioExt}`;
        const dst = path.join(outDir, "audio", file);
        toAudio(s.src, dst, sampleRate);
        const info = probe(dst);
        audioParts.push({ key: s.key, label: s.label, file, frames: info.frames, seconds: info.frames / info.rate, channels: info.channels });
      });
    }
    const midiMuted = audioParts.length > 0;
    // 音を全部足したときの、いちばん大きい所。0dB をこえると DAW で音が割れるので、-1dB より大きいときは、-1dB になるようにマスターを下げておく
    let mixPeak = 0, masterGain = 1;
    if (audioParts.length) {
      let sum = null;
      for (const a of audioParts) {
        const raw = execFileSync("ffmpeg", ["-v", "error", "-i", path.join(outDir, "audio", a.file), "-f", "f32le", "-ac", "2", "-ar", String(sampleRate), "-"], { maxBuffer: 1 << 30 });
        const x = new Float32Array(raw.buffer, raw.byteOffset, Math.floor(raw.byteLength / 4));
        if (!sum) sum = Float32Array.from(x);
        else {
          if (x.length > sum.length) { const y = new Float32Array(x.length); y.set(sum); sum = y; }
          for (let i = 0; i < x.length; i++) sum[i] += x[i];
        }
      }
      for (let i = 0; i < sum.length; i++) { const v = Math.abs(sum[i]); if (v > mixPeak) mixPeak = v; }
      const ceiling = 10 ** (-1 / 20);
      if (mixPeak > ceiling) masterGain = Math.floor((ceiling / mixPeak) * 10000) / 10000;
    }
    const db = (x) => 20 * Math.log10(Math.max(1e-9, x));

    // ---- トラックの名前（音 → MIDI の順。長い名前は切り、同じ名前には番号） ----
    const names = safeTrackNames([...audioParts.map((a) => a.label), ...midiParts.map((m) => `MIDI ${m.label}`)]);
    audioParts.forEach((a, i) => { a.track = names[i]; });
    midiParts.forEach((m, i) => { m.track = names[audioParts.length + i]; });

    // ---- REAPER ----
    let reaperFile = null;
    if (!flag.has("--no-reaper")) {
      const tracks = [
        ...audioParts.map((a) => ({ name: a.track, muted: false, items: [{ kind: "wave", file: `audio/${a.file}`, length: a.seconds, name: a.track }] })),
        ...midiParts.map((m) => ({ name: m.track, muted: midiMuted, items: [{ kind: "midi", division: PPQ, lines: rppMidiLines(m.events, endTick), length: lengthSec, name: m.track }] })),
      ];
      reaperFile = `${name}.RPP`;
      fs.writeFileSync(path.join(outDir, reaperFile), buildRpp({ num: sig.num, den: sig.den, tempoPoints: tempo, tracks, masterGain }));
    }

    // ---- Ardour ----
    let ardourFile = null;
    if (!flag.has("--no-ardour")) {
      const root = path.join(outDir, "ardour", name);
      const audioDir = path.join(root, "interchange", name, "audiofiles");
      const midiDir = path.join(root, "interchange", name, "midifiles");
      fs.mkdirSync(audioDir, { recursive: true }); fs.mkdirSync(midiDir, { recursive: true });
      for (const a of audioParts) linkOrCopy(path.join(outDir, "audio", a.file), path.join(audioDir, a.file));
      for (const m of midiParts) fs.writeFileSync(path.join(midiDir, m.file), writeSmf0(rescaleEvents(m.events, PPQ, ARDOUR_PPQN), ARDOUR_PPQN, Math.round(totalBeats * ARDOUR_PPQN)));
      const xml = buildArdourSession({
        name, sampleRate, num: sig.num, den: sig.den,
        tempoSegs: tempo.map((t) => ({ beat: t.beat, bpm: t.bpm })), totalBeats,
        audio: audioParts.map((a) => ({ name: a.track, file: a.file, frames: a.frames, channels: a.channels })),
        midi: midiParts.map((m) => ({ name: m.track, file: m.file, beats: totalBeats })),
        muteMidi: midiMuted, masterGain,
      });
      ardourFile = `ardour/${name}/${name}.ardour`;
      fs.writeFileSync(path.join(outDir, ardourFile), xml);
    }

    // ---- 一覧と説明 ----
    const manifest = {
      format: "sunshine-daw-export", version: 1, title: song.title ?? name, name, song: songPath,
      bpm: tempo[0].bpm, sig, totalBeats, lengthSec, tempo, sampleRate: audioParts.length ? sampleRate : null, midiMuted,
      mixPeakDb: audioParts.length ? Math.round(db(mixPeak) * 100) / 100 : null, masterGain,
      audio: audioParts.map((a) => ({ track: a.track, key: a.key, file: `audio/${a.file}`, frames: a.frames, seconds: a.seconds, channels: a.channels })),
      midi: midiParts.map((m) => ({ track: m.track, part: m.label, file: `midi/${m.file}`, notes: m.notes, trimmed: m.trimmed, merged: m.merged })),
      reaper: reaperFile, ardour: ardourFile,
    };
    fs.writeFileSync(path.join(outDir, "export.json"), JSON.stringify(manifest, null, 1));

    const fixTotal = { trimmed: midiParts.reduce((a, m) => a + m.trimmed, 0), merged: midiParts.reduce((a, m) => a + m.merged, 0) };
    const readme = [
      `「${song.title ?? name}」を、ほかの作曲ソフトで開くための書き出し`,
      "",
      `テンポ: ${tempo[0].bpm}${tempo.length > 1 ? `（途中で ${tempo.length - 1} 回変わる。MIDI・REAPER・Ardour のどれにも入っている）` : ""} / 拍子: ${sig.num}/${sig.den} / 長さ: ${lengthSec.toFixed(1)} 秒`,
      "",
      "■ REAPER で開く",
      reaperFile ? `  ${reaperFile} を開く。` : "  （書き出していない）",
      "■ Ardour で開く",
      ardourFile ? `  Ardour の「セッションを開く」で、ardour/${name} フォルダ（中の ${name}.ardour）を選ぶ。` : "  （書き出していない）",
      "■ ほかのソフト",
      "  midi/ の MIDI と、audio/ の音を、そのまま読み込む（どれも曲の頭から始まる）。",
      "",
      audioParts.length ? "音の列は鳴り、MIDI の列は消音にしてある（MIDI に音源を入れたとき、二重に鳴らないように）。" : "音のファイルは入っていない（--stems を付けて書き出すと入る）。MIDI の列は、音源を入れると鳴る。",
      masterGain < 1 ? `音を全部足すと、いちばん大きい所が ${db(mixPeak).toFixed(1)}dB になる（${mixPeak > 1 ? "0dB をこえるので、そのままだと音が割れる" : "0dB ぎりぎりで、余裕がない"}）。マスターの音量を ${db(masterGain).toFixed(1)}dB に下げて、いちばん大きい所が -1dB になるようにしてある（REAPER・Ardour とも）。` : "",
      "MIDI は、弾いた音だけ。作曲ソフトがリード・ベル・鍵盤に足している「エコー」（同じ音を 0.75 拍・1.5 拍あとに小さく鳴らし直す）は入れていない。ほしいときは、DAW のディレイで足す。",
      "",
      audioParts.length ? "audio/ … 書き出し済みの音（ステム。大きさ・パンは決まっている）" : "",
      ...audioParts.map((a) => `  ${a.file}\t${a.label}\t${a.seconds.toFixed(1)} 秒`),
      "",
      "midi/ … パートごとの MIDI（1パート＝1ファイル）",
      ...midiParts.map((m) => `  ${m.file}\t${m.label}\t音符 ${m.notes}`),
      "",
      fixTotal.trimmed + fixTotal.merged ? `同じ高さの音が重なっていた所（${fixTotal.trimmed + fixTotal.merged} か所）は、どのソフトでも同じに鳴るように直してある（前の音を次の音の頭で止めた ${fixTotal.trimmed}・ほぼ同時の音を1つにまとめた ${fixTotal.merged}）。` : "",
      "",
    ].join("\n");
    fs.writeFileSync(path.join(outDir, "README.txt"), readme);

    console.log(`○ 「${song.title ?? name}」の DAW 用の書き出し: ${outDir}`);
    console.log(`  MIDI ${midiParts.length} 本 / 音 ${audioParts.length} 本${reaperFile ? ` / ${reaperFile}` : ""}${ardourFile ? ` / ${ardourFile}` : ""}${tempo.length > 1 ? ` / テンポの変わり目 ${tempo.length - 1}` : ""}${masterGain < 1 ? ` / マスター ${db(masterGain).toFixed(1)}dB（足すと ${db(mixPeak).toFixed(1)}dB になるため）` : ""}`);
    for (const m of midiParts) console.log(`  midi/${m.file}\t${m.label}\t音符 ${m.notes}${m.trimmed + m.merged ? `（重なりを直した: 止めた ${m.trimmed}・まとめた ${m.merged}）` : ""}`);
  } finally {
    await kit.close();
  }
}
