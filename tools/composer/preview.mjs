// ためし聞き: 曲の「この小節から、この小節まで」だけを、軽く書き出して早く聞く。（2026-12-22 人間「123進めよう」の 1）
//
//   node tools/composer/preview.mjs <曲.json> --bars 17-24[,41-48,…] [--out ためし.mp3] [--no-vocal] [--wav]
//        [--drums naked --bass finger --piano salamander --guitar … --orchestra … --space room --space-wet 0.1 --master -13.5 --widen 1.0]
//
//   ・小節は 1 から数える（17-24 ＝ 17小節めの頭から 24小節めの終わりまで）。--bars 17 なら 17小節めから4小節。
//     コンマでいくつも書ける（用意は1回だけなので、2つめからは早い）。
//   ・音源の引数を書かなければ、曲のとなりの「<曲.json>.flags」（書き出しのときの引数）を読む。
//   ・やらないこと（＝早い理由）: パートごとの書き出し・ミックスダウン・音色の調整・点数・ノイズの検査。
//     だから、楽器どうしの大きさの比は「仕上げた版」と少しちがう。音符・弾き方・音色・和音の確かめ用。
//   ・前の小節からのびている音や響きが自然につながるように、1小節前から鳴らして、その分は切り取る（--preroll 0 で止める）。
//   ・歌（vocals）は、同じ範囲だけ歌わせて混ぜる（--no-vocal で伴奏だけ）。
//
// しくみ: 曲 → 楽譜（score）にしてから、楽譜の音符を範囲で切る（AIソング形式の文字列は切らない。くり返しや場面の決まりが、楽譜になったあとなら全部ほどけているため）。
import fs from "fs";
import os from "os";
import path from "path";
import { execFileSync } from "child_process";
import { openSongKit, loadPlaywright, ROOT } from "./song-lib.mjs";
import { ensureComposerHtml } from "./stem-lib.mjs";
import { surgeTracksToAudio } from "./surge-live.mjs";
import { makeIr, writeWav, SPACES } from "./space-ir.mjs";

const REST = "R";

/** 1トラックの音符を、拍 b0〜b1 で切る（b0 をまたぐ音は、鳴っている残りの分だけ鳴らし直す） */
export function sliceNotes(notes, b0, b1) {
  const out = []; let pos = 0;
  for (const n of notes) {
    const s = pos, e = pos + n.durationBeats; pos = e;
    if (e <= b0 + 1e-9) continue;
    if (s >= b1 - 1e-9) break;
    const s2 = Math.max(s, b0), e2 = Math.min(e, b1), len = e2 - s2;
    if (len <= 1e-9) continue;
    if (n.note === REST) { out.push({ ...n, durationBeats: len }); continue; }
    const soundEnd = s + n.durationBeats * (n.gate ?? 1);      // 音が実際に鳴りやむ拍
    if (s < b0 - 1e-9) {
      if (soundEnd <= b0 + 0.05) { out.push({ note: REST, durationBeats: len }); continue; }   // もう鳴りやんでいる
      // またいでいる音: 入りの飾り（しゃくり・ベンド）は付けずに、残りの長さだけ鳴らす
      const { scoop, bend, bendT, scoopT, swell, swellT, ...rest } = n;
      out.push({ ...rest, durationBeats: len, gate: (soundEnd - s2) / len });
    } else if (e > b1 + 1e-9) out.push({ ...n, durationBeats: len, gate: (n.durationBeats * (n.gate ?? 1)) / len });   // 範囲の外まで鳴る音は、そのまま鳴らしきる
    else out.push(n);
  }
  return out;
}

/** 楽譜（score）を、拍 b0〜b1 で切る */
export function sliceScore(score, b0, b1) {
  const tracks = score.tracks.map((t) => {
    const notes = sliceNotes(t.notes, b0, b1);
    const tt = { ...t, notes };
    if (t.pedal?.changes) tt.pedal = { ...t.pedal, changes: [0, ...t.pedal.changes.filter((c) => c > b0 && c < b1).map((c) => c - b0)] };
    return tt;
  }).filter((t) => t.notes.some((n) => n.note !== REST));
  const out = { ...score, tracks, loop: false };
  delete out.meta;
  if (b0 > 0) out.opening = false;
  if (score.tempoMap?.length) {
    let bpm = score.tempoBpm; const pts = [];
    for (const p of [...score.tempoMap].sort((a, b) => a.beat - b.beat)) {
      if (p.beat <= b0) bpm = p.bpm;
      else if (p.beat < b1) pts.push({ ...p, beat: p.beat - b0 });
    }
    out.tempoBpm = bpm; out.tempoMap = pts.length ? pts : undefined;
  }
  if (score.audioTracks?.length) {
    // 録音のトラック: 範囲の中から始まるものだけ（途中から鳴らすことはしない）
    out.audioTracks = score.audioTracks.map((a) => ({ ...a, clips: a.clips.filter((c) => c.startBeat >= b0 && c.startBeat < b1).map((c) => ({ ...c, startBeat: c.startBeat - b0 })) })).filter((a) => a.clips.length);
  }
  return out;
}

/** 歌の音符（「音名:拍:歌詞」「R:拍」）を、拍 b0〜b1 で切る。またいでいる音は休みにする（歌は途中から歌い出せない） */
export function sliceVocalNotes(text, b0, b1) {
  const out = []; let pos = 0;
  const rest = (len) => { if (len > 1e-6) out.push(`R:${+len.toFixed(4)}`); };
  for (const tok of text.split(/\s+/).filter(Boolean)) {
    const p = tok.split(":"); const len = parseFloat(p[1]); const s = pos, e = pos + len; pos = e;
    if (e <= b0 + 1e-9) continue;
    if (s >= b1 - 1e-9) break;
    const s2 = Math.max(s, b0), e2 = Math.min(e, b1);
    if (p[0] === "R" || s < b0 - 1e-9) rest(e2 - s2);
    else if (e > b1 + 1e-9) out.push([p[0], +(e2 - s2).toFixed(4), ...p.slice(2)].join(":"));
    else out.push(tok);
  }
  return out.join(" ");
}

/** 歌の [拍, 値] の表（dynamics・vibratoMap など）を、b0 を 0 にずらす */
function shiftMap(list, b0, b1) {
  let before = null; const out = [];
  for (const [b, v] of list) {
    if (b <= b0) before = v;
    else if (b < b1) out.push([+(b - b0).toFixed(4), v]);
  }
  if (before !== null) out.unshift([0, before]);
  return out;
}
const isBeatMap = (x) => Array.isArray(x) && x.length > 0 && x.every((r) => Array.isArray(r) && r.length === 2 && typeof r[0] === "number" && typeof r[1] === "number");

export function sliceVocals(vocals, b0, b1) {
  return vocals.map((v) => {
    const o = { ...v, notes: sliceVocalNotes(v.notes ?? "", b0, b1) };
    for (const [k, x] of Object.entries(v)) if (isBeatMap(x)) o[k] = shiftMap(x, b0, b1);
    return o;
  }).filter((v) => /(^|\s)(?!R:)\S+:/.test(v.notes));
}

function parseFlags(list) {
  const val = {}; const flag = new Set();
  for (let i = 0; i < list.length; i++) {
    if (!list[i].startsWith("--")) continue;
    if (i + 1 < list.length && !/^--[a-z]/.test(list[i + 1])) { val[list[i]] = list[i + 1]; i++; } else flag.add(list[i]);
  }
  return { val, flag };
}

async function main() {
  const argv = process.argv.slice(2);
  const songPath = argv[0];
  if (!songPath || songPath.startsWith("--")) {
    console.log(fs.readFileSync(new URL(import.meta.url), "utf8").split("\n").filter((l) => l.startsWith("//")).map((l) => l.slice(3)).join("\n"));
    process.exit(1);
  }
  const t0 = Date.now();
  const cli = parseFlags(argv.slice(1));
  const flagFile = songPath + ".flags";
  const saved = fs.existsSync(flagFile) ? parseFlags(fs.readFileSync(flagFile, "utf8").trim().split(/\s+/)) : { val: {}, flag: new Set() };
  const opt = (k, d) => cli.val[k] ?? saved.val[k] ?? d;
  const song = JSON.parse(fs.readFileSync(songPath, "utf8"));
  const beats = Number(song.beats) || 4;
  // 範囲は、コンマでいくつも書ける（ブラウザを開くのは1回だけなので、2つめからは早い）
  const ranges = String(cli.val["--bars"] ?? "1-4").split(",").map((r) => {
    const m = r.trim().match(/^(\d+)(?:-(\d+))?$/);
    if (!m) throw new Error("--bars は「17-24」か「17」の形で書いてください（1 から数える。コンマでいくつも書ける）");
    const from = Number(m[1]), to = m[2] ? Number(m[2]) : from + 3;
    if (from < 1 || to < from) throw new Error("--bars の小節がおかしいです");
    return { from, to };
  });
  const name = path.basename(songPath).replace(/\.json$/i, "");
  const isWav = cli.flag.has("--wav") || /\.wav$/i.test(cli.val["--out"] ?? "");
  const outOf = (r) => {
    const ext = isWav ? ".wav" : ".mp3";
    if (!cli.val["--out"]) return path.join(os.tmpdir(), "sunshine-preview", `${name}-bars${r.from}-${r.to}${ext}`);
    const base = path.resolve(cli.val["--out"]).replace(/\.(mp3|wav)$/i, "");
    return ranges.length > 1 ? `${base}-bars${r.from}-${r.to}${ext}` : base + ext;
  };
  const overlays = [opt("--bass", "std"), opt("--drums", "std"), opt("--guitar", "std"), opt("--orchestra", "std"), opt("--piano", "std")];
  const edition = opt("--edition", "real");
  const space = opt("--space", ""), wet = Math.max(0, Math.min(1, Number(opt("--space-wet", 0.25))));
  const target = Number(opt("--master", -14));

  const kit = await openSongKit();
  let browser = null, page = null;
  const openPage = async () => {
    if (page) await page.close().catch(() => {});
    page = await browser.newPage({ viewport: { width: 320, height: 240 } });
    await page.goto("file://" + html, { timeout: 900000 });
    await page.addStyleTag({ content: "*,*::before,*::after{animation:none!important;transition:none!important}" });
    await page.waitForFunction(() => "__composer" in window, undefined, { timeout: 900000 });
    await page.evaluate(([b, d, g, o, p]) => window.__composer.setOverlays(b, d, g, o, p), overlays);
  };
  const html = ensureComposerHtml(path.join(ROOT, "dist-composer/index.html"));
  try {
    const { aiSongToScore } = await kit.load("/src/audio/ai-song.ts");
    const { makeTempoClock } = await kit.load("/src/audio/tempo-map.ts");
    const full = aiSongToScore({ ...song, instrumentCheck: false }).score;
    const total = Math.max(0, ...full.tracks.map((t) => t.notes.reduce((a, n) => a + n.durationBeats, 0)));
    const { chromium } = await loadPlaywright();
    browser = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required", "--disable-gpu"] });
    await openPage();
    const tReady = Date.now();
    for (const r of ranges) {
      const t1 = Date.now();
      const preBars = Math.min(r.from - 1, Number(cli.val["--preroll"] ?? 1));
      const b0 = (r.from - 1 - preBars) * beats, bCut = (r.from - 1) * beats, b1 = r.to * beats;
      if (bCut >= total) { console.error(`× 曲は ${Math.ceil(total / beats)} 小節までです（${r.from}-${r.to} は鳴らせません）`); continue; }
      const end = Math.min(b1, total);
      const score = sliceScore(full, b0, end);
      const clock = score.tempoMap?.length ? makeTempoClock(score.tempoBpm, score.tempoMap) : null;
      const secOf = (beat) => (clock ? clock.beatToSec(beat) : (beat * 60) / score.tempoBpm);
      surgeTracksToAudio(score, ROOT);
      const final = outOf(r); fs.mkdirSync(path.dirname(final), { recursive: true });
      const wav = final.replace(/\.(mp3|wav)$/i, "") + ".work.wav";
      // 描き出し（同じページで2回目が止まる曲＝NAM のアンプがある曲は、ページを開き直してもう1回）
      const draw = async () => {
        // タイマーは描き出しが終わったら止める（残すと、終わったあとも5分間プロセスが待つ）
        let timer;
        const limit = new Promise((_, rej) => { timer = setTimeout(() => rej(new Error("描き出しが止まりました")), 300000); });
        try {
          return await Promise.race([page.evaluate(([sc, e]) => window.__composer.renderWav(sc, e, {}), [score, edition]), limit]);
        } finally { clearTimeout(timer); }
      };
      let b64;
      try { b64 = await draw(); } catch { await openPage(); b64 = await draw(); }
      fs.writeFileSync(wav, Buffer.from(b64, "base64"));
      const tDraw = Date.now();
      // 歌: 同じ範囲だけ歌わせて混ぜる
      let sang = false;
      if (!cli.flag.has("--no-vocal") && Array.isArray(song.vocals) && song.vocals.length) {
        const vocals = sliceVocals(song.vocals, b0, end);
        if (vocals.length) {
          const tmpSong = wav + ".song.json";
          const tempo = (score.tempoMap ?? []).map((p) => ({ bar: p.beat / beats + 1, bpm: p.bpm, ramp: (p.ramp ?? 0) / beats }));
          fs.writeFileSync(tmpSong, JSON.stringify({ bpm: score.tempoBpm, ...(tempo.length ? { tempo } : {}), beats: song.beats, title: song.title, vocals, vocalLevel: song.vocalLevel }));
          execFileSync("python3", [path.join(ROOT, "tools/singer/sing.py"), "mix", tmpSong, wav], { stdio: ["ignore", "ignore", "inherit"], maxBuffer: 1 << 26 });
          fs.rmSync(tmpSong, { force: true }); sang = true;
        }
      }
      const tSing = Date.now();
      // 残響（--space）・前の小節の切り取り・入りと終わりのなめらかなつなぎ・大きさ合わせ（1回の ffmpeg で）
      const cut = secOf(bCut - b0);
      const inputs = ["-i", wav]; let chain = "[0]anull[a]";
      if (space && SPACES[space]) {
        const ir = wav + ".ir.wav"; writeWav(ir, makeIr(space)); inputs.push("-i", ir);
        chain = `[0]asplit[d][w];[w][1]afir=dry=1:wet=10,volume=${(5 * wet).toFixed(3)}[r];[d][r]amix=inputs=2:normalize=0:duration=first[a]`;
      }
      const dur = Number(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav], { encoding: "utf8" })) - cut;
      const fin = `${chain};[a]atrim=start=${cut.toFixed(4)},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st=${Math.max(0, dur - 0.25).toFixed(3)}:d=0.25,loudnorm=I=${target}:TP=-1.5:LRA=14[o]`;
      execFileSync("ffmpeg", ["-v", "error", "-y", ...inputs, "-filter_complex", fin, "-map", "[o]", "-ar", "48000", "-ac", "2", ...(isWav ? ["-c:a", "pcm_s16le"] : ["-c:a", "libmp3lame", "-b:a", "192k"]), final]);
      fs.rmSync(wav, { force: true }); fs.rmSync(wav + ".ir.wav", { force: true });
      const s = (a, b) => ((b - a) / 1000).toFixed(0);
      console.log(`○ ${r.from}〜${Math.ceil(end / beats)}小節め（${dur.toFixed(1)}秒・${score.tracks.length}トラック${sang ? "＋歌" : ""}）→ ${final}　［楽器 ${s(t1, tDraw)}秒・歌 ${s(tDraw, tSing)}秒・仕上げ ${s(tSing, Date.now())}秒］`);
    }
    console.log(`かかった時間: 全部で ${((Date.now() - t0) / 1000).toFixed(0)}秒（うち用意 ${((tReady - t0) / 1000).toFixed(0)}秒）`);
  } finally { if (browser) await browser.close().catch(() => {}); await kit.close(); }
}

if (import.meta.url === `file://${process.argv[1]}`) main().catch((e) => { console.error("× " + e.message); process.exit(1); });
