// 他の DAW（REAPER など）に渡す書き出し（2026-12-23「123進めよう」の 2）
//
//   node tools/composer/daw-export.mjs <曲.json> [--stems <曲.stems.json>] [--out <フォルダ>]
//
//   できるもの（既定の出力先は dist-songs/daw/<曲名>/）:
//     midi/NN-<パート名>.mid    パートごとの MIDI（テンポ・拍子・ループの印つき。1パート＝1ファイル）
//     audio/NN-<楽器>.wav       --stems を付けたときだけ。書き出し済みのステム（24bit WAV。大きさ・パンはもう決まっている）
//     audio/vocal.wav           歌があるとき（--stems を付けたときだけ）
//     <曲名>.RPP                REAPER のプロジェクト。音（ステム）の列と、MIDI の列（既定で消音）が並ぶ。テンポ・長さは曲どおり
//     README.txt                中身と、取り込み方の注意
//
//   ・パートとトラックの対応は stems.mjs と同じ決まり（自動の伴奏トラックが先、そのあとパートの順）。
//   ・テンポマップ（途中でテンポが変わる曲）は、MIDI には入るが、RPP は先頭のテンポ1つだけにする（README に書く）。
//   ・まだ REAPER では開いて確かめていない（RPP の形は REAPER の書式に合わせたが、開いたら一度見てほしい）。
//     Ardour（セッション形式）はまだ書かない。
import fs from "fs";
import path from "path";
import { execFileSync } from "child_process";
import crypto from "crypto";
import { openSongKit, ROOT } from "./song-lib.mjs";

const argv = process.argv.slice(2);
const pos = []; const val = {};
for (let i = 0; i < argv.length; i++) { const a = argv[i]; if (!a.startsWith("--")) pos.push(a); else val[a] = argv[++i]; }
if (!pos[0]) {
  console.log(fs.readFileSync(new URL(import.meta.url), "utf8").split("\n").filter((l) => l.startsWith("//")).map((l) => l.slice(3)).join("\n"));
  process.exit(1);
}

// ---- 小さな SMF 読み（書き出した MIDI を読み直す） ----
/** SMF を読み、トラックごとのチャンネルメッセージ（絶対ticks）を返す。メタ・SysEx は捨てる。 */
export function readSmf(buf) {
  if (buf.toString("ascii", 0, 4) !== "MThd") throw new Error("MIDI ではありません");
  const hlen = buf.readUInt32BE(4);
  const division = buf.readUInt16BE(12);
  let p = 8 + hlen;
  const tracks = [];
  while (p + 8 <= buf.length) {
    const id = buf.toString("ascii", p, p + 4), len = buf.readUInt32BE(p + 4);
    p += 8;
    const end = p + len;
    if (id === "MTrk") tracks.push(readTrack(buf, p, end));
    p = end;
  }
  return { division, tracks };
}
function readTrack(buf, p, end) {
  const ev = []; let tick = 0, running = 0;
  const readVar = () => { let v = 0, b; do { b = buf[p++]; v = (v << 7) | (b & 0x7f); } while (b & 0x80); return v; };
  while (p < end) {
    tick += readVar();
    let st = buf[p];
    if (st & 0x80) p++; else st = running;
    if (st === 0xff) { p++; const len = readVar(); p += len; continue; }           // メタ（種類のバイトは p で読み飛ばす）
    if (st === 0xf0 || st === 0xf7) { const len = readVar(); p += len; continue; } // SysEx
    running = st;
    const hi = st & 0xf0;
    const two = !(hi === 0xc0 || hi === 0xd0);
    const d1 = buf[p++];
    const d2 = two ? buf[p++] : undefined;
    ev.push({ tick, status: st, d1, d2 });
  }
  return ev;
}

// ---- RPP（REAPER プロジェクト）の文字 ----
const hex2 = (n) => n.toString(16).padStart(2, "0");
const guid = () => {
  const h = crypto.randomUUID().toUpperCase();
  return `{${h}}`;
};
const rppName = (s) => `"${String(s).replace(/"/g, "'")}"`;

/** 1パート分の MIDI を RPP の埋め込み形（E 遅れ ステータス データ…）に直す。遅れは ticks（division どおり） */
export function midiEventsToRpp(smf) {
  const all = [];
  for (const t of smf.tracks) for (const e of t) all.push(e);
  all.sort((a, b) => a.tick - b.tick);
  const lines = []; let prev = 0;
  for (const e of all) {
    const bytes = [e.status, e.d1, ...(e.d2 === undefined ? [] : [e.d2])];
    lines.push(`      E ${e.tick - prev} ${bytes.map(hex2).join(" ")}`);
    prev = e.tick;
  }
  return { division: smf.division, lines };
}

/** RPP のトラック1本（音のファイル、または MIDI）。 */
export function rppTrack({ name, length, source, muted = false }) {
  const item = source.kind === "wave"
    ? [
      "    <ITEM",
      "      POSITION 0",
      "      SNAPOFFS 0",
      `      LENGTH ${length.toFixed(6)}`,
      "      LOOP 0",
      "      ALLTAKES 0",
      `      NAME ${rppName(name)}`,
      "      VOLPAN 1 0 1 -1",
      "      SOFFS 0",
      "      PLAYRATE 1 1 0 -1 0 0.0025",
      "      <SOURCE WAVE",
      `        FILE ${rppName(source.file)}`,
      "      >",
      "    >",
    ]
    : [
      "    <ITEM",
      "      POSITION 0",
      "      SNAPOFFS 0",
      `      LENGTH ${length.toFixed(6)}`,
      "      LOOP 0",
      "      ALLTAKES 0",
      `      NAME ${rppName(name)}`,
      "      <SOURCE MIDI",
      `        HASDATA 1 ${source.division} QN`,
      ...source.lines,
      "      >",
      "    >",
    ];
  return [
    `  <TRACK ${guid()}`,
    `    NAME ${rppName(name)}`,
    "    VOLPAN 1 0 -1 -1 1",
    `    MUTESOLO ${muted ? 1 : 0} 0 0`,
    ...item,
    "  >",
  ].join("\n");
}

export function buildRpp({ bpm, beatsNum, beatsDen, tracks }) {
  return [
    '<REAPER_PROJECT 0.1 "7.0/linux" 1767000000',
    "  RIPPLE 0",
    "  GROUPOVERRIDE 0 0 0",
    "  AUTOXFADE 129",
    `  TEMPO ${bpm} ${beatsNum} ${beatsDen}`,
    ...tracks,
    ">",
    "",
  ].join("\n");
}

// ---- 本体 ----
if (import.meta.url === `file://${process.argv[1]}`) await main();

async function main() {
  const songPath = path.resolve(pos[0]);
  const song = JSON.parse(fs.readFileSync(songPath, "utf8"));
  const name = path.basename(songPath).replace(/\.json$/i, "").toLowerCase().replace(/[^a-z0-9-]+/g, "-");
  const outDir = path.resolve(val["--out"] ?? path.join(ROOT, "dist-songs/daw", name));
  fs.mkdirSync(path.join(outDir, "midi"), { recursive: true });
  const kit = await openSongKit();
  try {
    const aiSong = await kit.load("/src/audio/ai-song.ts");
    const midiExport = await kit.load("/src/audio/midi-export.ts");
    const clockMod = await kit.load("/src/audio/tempo-map.ts");
    const { score } = aiSong.aiSongToScore(song);
    const counts = song.parts.map((p) => aiSong.aiSongToScore({ ...song, autoAccompaniment: false, parts: [p] }).score.tracks.length);
    const auto = score.tracks.length - counts.reduce((a, b) => a + b, 0);
    if (auto < 0) throw new Error("パートとトラックの対応が取れません");
    const groups = new Map(); // パート番号（-1＝自動の伴奏）→ トラックの番号
    const add = (k, ti) => { if (!groups.has(k)) groups.set(k, []); groups.get(k).push(ti); };
    for (let t = 0; t < auto; t++) add(-1, t);
    let ti = auto;
    counts.forEach((c, pi) => { for (let k = 0; k < c; k++) add(pi, ti++); });

    const clock = score.tempoMap?.length ? clockMod.makeTempoClock(score.tempoBpm, score.tempoMap) : null;
    const totalBeats = Math.max(...score.tracks.map((t) => t.notes.reduce((s, n) => s + n.durationBeats, 0)));
    const lengthSec = clock ? clock.beatToSec(totalBeats) : (totalBeats * 60) / score.tempoBpm;
    const beatsNum = Number(song.beats) || 4;
    const beatsDen = 4;

    // ---- MIDI（パートごと） ----
    const rppTracks = [];
    const midiRows = [];
    const keyOf = (pi) => (pi < 0 ? "auto" : (song.parts[pi].role ?? song.parts[pi].name ?? song.parts[pi].instrument ?? `part${pi + 1}`));
    const asciiOf = (pi) => (pi < 0 ? "auto" : (`${pi + 1}`.padStart(2, "0") + "-" + String(song.parts[pi].instrument ?? "part").toLowerCase().replace(/[^a-z0-9]+/g, "-")));
    let midiCount = 0;
    for (const [pi, tracks] of groups) {
      const r = midiExport.scoreToMidiInfo(score, { only: new Set(tracks) });
      const file = `${asciiOf(pi)}.mid`;
      fs.writeFileSync(path.join(outDir, "midi", file), Buffer.from(r.midi));
      const smf = readSmf(Buffer.from(r.midi));
      const noteOns = smf.tracks.flat().filter((e) => (e.status & 0xf0) === 0x90 && e.d2 > 0).length;
      midiRows.push({ file, name: keyOf(pi), notes: noteOns });
      midiCount++;
      const rpp = midiEventsToRpp(smf);
      rppTracks.push({ name: `MIDI ${keyOf(pi)}`, length: lengthSec, source: { kind: "midi", division: rpp.division, lines: rpp.lines } });
    }

    // ---- 音（ステム）: stems.mjs の書き出し済みのものを WAV にして並べる ----
    const audioRows = [];
    if (val["--stems"]) {
      const manFile = path.resolve(val["--stems"]);
      const man = JSON.parse(fs.readFileSync(manFile, "utf8"));
      const base = path.dirname(manFile);
      fs.mkdirSync(path.join(outDir, "audio"), { recursive: true });
      const toWav = (src, dst) => execFileSync("ffmpeg", ["-v", "error", "-y", "-i", src, "-c:a", "pcm_s24le", dst]);
      const stemList = [...man.stems];
      for (const [i, s] of stemList.entries()) {
        const src = path.resolve(base, s.wav);
        const fileName = `${String(i + 1).padStart(2, "0")}-${String(s.key).replace(/[^A-Za-z0-9-]+/g, "-")}.wav`;
        toWav(src, path.join(outDir, "audio", fileName));
        const names = [...new Set(s.names)].join("・");
        audioRows.push({ file: fileName, name: `${names || s.key}`, secs: probeSec(path.join(outDir, "audio", fileName)) });
      }
      if (man.vocal?.wav) {
        const src = path.resolve(base, man.vocal.wav);
        toWav(src, path.join(outDir, "audio", "vocal.wav"));
        audioRows.push({ file: "vocal.wav", name: "歌", secs: probeSec(path.join(outDir, "audio", "vocal.wav")) });
      }
    }
    // 音の列を先頭に、MIDI の列をそのあとに
    const audioTracks = audioRows.map((a) => ({ name: a.name, length: a.secs, source: { kind: "wave", file: `audio/${a.file}` } }));
    // 音（ステム）があるときは、MIDI は消音（二重に鳴らないように）。音がないときは MIDI を鳴らす
    const midiMuted = audioRows.length > 0;
    const all = [...audioTracks, ...rppTracks.map((t) => ({ ...t, muted: midiMuted }))];
    const rppText = buildRpp({
      bpm: Math.round(clock ? clock.segs[0].bpm : score.tempoBpm),
      beatsNum, beatsDen,
      tracks: all.map((t) => rppTrack(t)),
    });
    const rppFile = path.join(outDir, `${name}.RPP`);
    fs.writeFileSync(rppFile, rppText);

    const readme = [
      `「${song.title ?? name}」の DAW 用の書き出し`,
      "",
      `テンポ: ${Math.round(clock ? clock.segs[0].bpm : score.tempoBpm)} / 拍子: ${beatsNum}/${beatsDen} / 長さ: ${lengthSec.toFixed(1)} 秒`,
      clock ? "注意: この曲はテンポが途中で変わります。MIDI には入っていますが、RPP は先頭のテンポ1つだけです。" : "",
      "",
      "midi/ … パートごとの MIDI（1パート＝1ファイル）",
      ...midiRows.map((m) => `  ${m.file}\t${m.name}\t音符 ${m.notes}`),
      "",
      audioRows.length ? "audio/ … 書き出し済みの音（ステム。大きさ・パンは決まっている）" : "audio/ … なし（--stems を付けると入る）",
      ...audioRows.map((a) => `  ${a.file}\t${a.name}\t${a.secs.toFixed(1)} 秒`),
      "",
      `${name}.RPP … REAPER のプロジェクト。${audioRows.length ? "音の列は鳴り、MIDI の列は消音（二重に鳴らないように）。" : "MIDI の列が並ぶ。"}`,
      audioRows.length ? "MIDI の列を鳴らすときは、消音を外して、好きな音源を入れてください。" : "音のファイルがないので、MIDI の列は鳴ります（好きな音源を入れてください）。",
      "",
      "REAPER で開いて確かめたものではありません（書式は REAPER の形に合わせてあります）。",
    ].filter((l) => l !== undefined).join("\n");
    fs.writeFileSync(path.join(outDir, "README.txt"), readme);

    console.log(`○ 「${song.title ?? name}」の DAW 用の書き出し: ${outDir}`);
    console.log(`  MIDI ${midiCount} 本 / 音 ${audioRows.length} 本 / ${path.basename(rppFile)}`);
    for (const m of midiRows) console.log(`  midi/${m.file}\t${m.name}\t音符 ${m.notes}`);
  } finally {
    await kit.close();
  }
}

function probeSec(file) {
  return Number(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", file], { encoding: "utf8" }));
}
