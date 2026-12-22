// DAW 用の書き出し（daw-export.mjs）を、本物のソフトで開いて確かめる（2026-12-23）
//
//   node tools/composer/daw-check.mjs <書き出したフォルダ> [--only files,reaper,ardour] [--json <結果.json>] [--keep <フォルダ>]
//
//   やること:
//     1. ファイル … export.json のとおりに MIDI と音があるか、MIDI の音符の数、音の長さ
//     2. REAPER  … .RPP を開き、トラック・消音・テンポ・拍子・音のアイテム・MIDI の音符（高さ・強さ・鳴る時刻）を読んでくらべる。
//                  さらに REAPER に音にさせて（レンダー）、音のファイルを足したものと同じ音かをくらべる。
//                  MIDI の列に音源（REAPER についてくる ReaSynth）を入れて音にし、最初の音符の時刻に音が出るかも確かめる
//     3. Ardour  … セッションを開き、同じことを読んでくらべる。ardourN-export で音にして、同じ音かをくらべる。
//                  MIDI のトラックに音源（Ardour についてくる Reasonable Synth）を入れて再生し、マスターに音が出るかも確かめる
//   REAPER や Ardour が入っていないときは、その分をとばす（とばしたと書く。失敗にはしない）。
//
//   ソフトの場所: REAPER は REAPER_BIN（なければ PATH の reaper、/opt/reaper-eval、macOS・Windows の決まった場所）、
//                 Ardour は ARDOUR_LUA・ARDOUR_EXPORT（なければ PATH の ardour9-lua / ardour8-lua / ardour7-lua など）。
//   画面のない Linux では、Xvfb（見えない画面）を自動で立ててから REAPER を動かす。
//   くわしくは docs/sound/daw-export.md。
import fs from "fs";
import os from "os";
import path from "path";
import { execFileSync, spawn, spawnSync } from "child_process";
import { fileURLToPath } from "url";
import { readSmf, channelEvents, notesOf, tickToSec, ARDOUR_PPQN } from "./daw-lib.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const PROBES = path.join(HERE, "daw-check");

// ------------------------------------------------------------------ 小道具

const which = (cmd) => {
  const r = spawnSync(process.platform === "win32" ? "where" : "which", [cmd], { encoding: "utf8" });
  return r.status === 0 ? r.stdout.split(/\r?\n/)[0].trim() : null;
};
const firstExisting = (list) => list.find((p) => p && fs.existsSync(p)) ?? null;

/** 音のファイルを、左右2チャンネルの数の並びで読む。 */
function loadAudio(file, rate) {
  const raw = execFileSync("ffmpeg", ["-v", "error", "-i", file, "-f", "f32le", "-ac", "2", "-ar", String(rate), "-"], { maxBuffer: 1 << 30 });
  return new Float32Array(raw.buffer, raw.byteOffset, Math.floor(raw.byteLength / 4));
}
const rmsDb = (arr, n) => {
  let s = 0;
  for (let i = 0; i < n; i++) s += arr[i] * arr[i];
  return 10 * Math.log10(Math.max(1e-24, s / Math.max(1, n)));
};

/** 書き出した音を全部足して、マスターの音量をかけたもの（＝ DAW で音にしたときに出るはずの音）。 */
function expectedMix(dir, manifest) {
  let sum = null;
  for (const a of manifest.audio) {
    const x = loadAudio(path.join(dir, a.file), manifest.sampleRate);
    if (!sum) sum = Float32Array.from(x);
    else {
      if (x.length > sum.length) { const y = new Float32Array(x.length); y.set(sum); sum = y; }
      for (let i = 0; i < x.length; i++) sum[i] += x[i];
    }
  }
  const g = manifest.masterGain ?? 1;
  if (sum && g !== 1) for (let i = 0; i < sum.length; i++) sum[i] *= g;
  return sum;
}

/** DAW が音にしたファイルと、足したものをくらべる。差の大きさ（元の音にくらべて何 dB 小さいか）を返す。 */
function compareRender(file, expected, rate) {
  const got = loadAudio(file, rate);
  const n = Math.min(got.length, expected.length);
  const diff = new Float32Array(n);
  for (let i = 0; i < n; i++) diff[i] = got[i] - expected[i];
  return { relDb: rmsDb(diff, n) - rmsDb(expected, n), gotSec: got.length / 2 / rate, expSec: expected.length / 2 / rate };
}

/** 音のファイルの、いちばん大きい所（dB）と、音が出はじめる時刻（-60dB をこえる最初の所。秒）。 */
function onsetOf(file, rate) {
  const x = loadAudio(file, rate);
  const th = 10 ** (-60 / 20);
  let peak = 0, first = -1;
  for (let i = 0; i < x.length; i++) {
    const v = Math.abs(x[i]);
    if (v > peak) peak = v;
    if (first < 0 && v > th) first = i;
  }
  return { peakDb: 20 * Math.log10(Math.max(1e-9, peak)), firstSec: first < 0 ? null : Math.floor(first / 2) / rate, seconds: x.length / 2 / rate };
}

/** 一覧（export.json）のテンポから、拍 → 秒、拍 → テンポ の時計を作る（作曲ソフトの時計と同じ値）。 */
function makeClock(m) {
  const t = m.tempo;
  const index = (beat) => { let i = 0; while (i + 1 < t.length && t[i + 1].beat <= beat + 1e-9) i++; return i; };
  return {
    secAt: (beat) => { const i = index(beat); return t[i].sec + ((beat - t[i].beat) * 60) / t[i].bpm; },
    bpmAt: (beat) => t[index(beat)].bpm,
  };
}

/**
 * MIDI ファイルから、くらべる元になる音符の一覧を作る。
 * 時刻は、一覧のテンポ（作曲ソフトの時計）で数えた秒。MIDI ファイルの中のテンポは「4分音符1つが何マイクロ秒か」の整数に丸めてあり、
 * テンポがたくさん変わる曲では、曲の終わりで 0.1 ミリ秒ほどずれるため。
 */
function expectedNotes(file, clock) {
  const smf = readSmf(fs.readFileSync(file));
  const notes = notesOf(channelEvents(smf));
  return notes.map((n) => ({ ...n, startSec: clock.secAt(n.start / smf.division), endSec: clock.secAt(n.end / smf.division) }));
}

/** 音符の鳴り始め（時刻・高さ・強さ・チャンネル）と、終わり（時刻・高さ・チャンネル）を、それぞれ並べてくらべる。 */
function compareNotes(exp, got, tol) {
  // exp＝[{start,end(ticks),startSec,endSec,pitch,vel,ch}]、got＝[{start,end(ticks),startT,endT,pitch,vel,ch}]（T は同じ単位の時刻）
  if (exp.length !== got.length) return { ok: false, why: `音符の数がちがう（元 ${exp.length}・開いた結果 ${got.length}）` };
  const key = (a, b) => a.t - b.t || a.pitch - b.pitch || a.ch - b.ch || (a.vel ?? 0) - (b.vel ?? 0);
  const eOn = exp.map((n) => ({ t: n.startT, tick: n.start, pitch: n.pitch, vel: n.vel, ch: n.ch })).sort(key);
  const gOn = got.map((n) => ({ t: n.startT, tick: n.start, pitch: n.pitch, vel: n.vel, ch: n.ch })).sort(key);
  const eOff = exp.map((n) => ({ t: n.endT, tick: n.end, pitch: n.pitch, ch: n.ch })).sort(key);
  const gOff = got.map((n) => ({ t: n.endT, tick: n.end, pitch: n.pitch, ch: n.ch })).sort(key);
  let worst = 0;
  for (let i = 0; i < eOn.length; i++) {
    const a = eOn[i], b = gOn[i];
    if (a.pitch !== b.pitch || a.vel !== b.vel || a.ch !== b.ch || a.tick !== b.tick) return { ok: false, why: `鳴り始めの ${i + 1} 番めがちがう（元 tick ${a.tick} 高さ ${a.pitch} 強さ ${a.vel} ch ${a.ch}・開いた結果 tick ${b.tick} 高さ ${b.pitch} 強さ ${b.vel} ch ${b.ch}）` };
    worst = Math.max(worst, Math.abs(a.t - b.t));
  }
  for (let i = 0; i < eOff.length; i++) {
    const a = eOff[i], b = gOff[i];
    if (a.pitch !== b.pitch || a.ch !== b.ch || a.tick !== b.tick) return { ok: false, why: `鳴り終わりの ${i + 1} 番めがちがう（元 tick ${a.tick} 高さ ${a.pitch}・開いた結果 tick ${b.tick} 高さ ${b.pitch}）` };
    worst = Math.max(worst, Math.abs(a.t - b.t));
  }
  if (worst > tol) return { ok: false, why: `鳴る時刻が、いちばん大きい所で ${worst} ずれている（ゆるす幅 ${tol}）`, worst };
  return { ok: true, worst };
}

// ------------------------------------------------------------------ 結果の入れもの

class Report {
  constructor() { this.rows = []; }
  ok(part, text) { this.rows.push({ part, status: "ok", text }); console.log(`  ○ ${text}`); }
  ng(part, text) { this.rows.push({ part, status: "ng", text }); console.log(`  × ${text}`); }
  skip(part, text) { this.rows.push({ part, status: "skip", text }); console.log(`  － ${text}`); }
  check(part, cond, okText, ngText) { if (cond) this.ok(part, okText); else this.ng(part, ngText ?? okText); return cond; }
  get failed() { return this.rows.filter((r) => r.status === "ng").length; }
}

// ------------------------------------------------------------------ 1. ファイル

function checkFiles(dir, m, rep) {
  console.log("■ ファイル");
  for (const a of m.audio) {
    const f = path.join(dir, a.file);
    if (!fs.existsSync(f)) { rep.ng("files", `${a.file} がない`); continue; }
    const out = JSON.parse(execFileSync("ffprobe", ["-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate,channels,duration_ts", "-of", "json", f], { encoding: "utf8" })).streams[0];
    rep.check("files", Number(out.duration_ts) === a.frames && Number(out.sample_rate) === m.sampleRate && Number(out.channels) === a.channels,
      `${a.file}: ${a.seconds.toFixed(2)} 秒・${m.sampleRate}Hz・${a.channels}ch`, `${a.file}: 一覧とちがう（${out.duration_ts} サンプル・${out.sample_rate}Hz・${out.channels}ch）`);
  }
  let total = 0, bad = 0, tempoDrift = 0;
  const clock = makeClock(m);
  for (const x of m.midi) {
    const f = path.join(dir, x.file);
    if (!fs.existsSync(f)) { rep.ng("files", `${x.file} がない`); continue; }
    const notes = expectedNotes(f, clock);
    total += notes.length;
    const lastEnd = Math.max(0, ...notes.map((n) => n.endSec));
    // MIDI ファイルの中のテンポで数えた曲の長さが、作曲ソフトの時計と合っているか（丸めの分の 1 ミリ秒までゆるす）
    const smf = readSmf(fs.readFileSync(f));
    const fileLen = tickToSec(Math.round(m.totalBeats * smf.division), smf.division, smf.tempos);
    tempoDrift = Math.max(tempoDrift, Math.abs(fileLen - m.lengthSec));
    if (notes.length !== x.notes) { rep.ng("files", `${x.file}: 音符 ${notes.length}（一覧は ${x.notes}）`); bad++; }
    else if (lastEnd > m.lengthSec + 2) { rep.ng("files", `${x.file}: 最後の音が曲の長さ（${m.lengthSec.toFixed(2)} 秒）を大きくこえて ${lastEnd.toFixed(2)} 秒まで鳴る`); bad++; }
    else if (Math.abs(fileLen - m.lengthSec) > 0.001) { rep.ng("files", `${x.file}: ファイルの中のテンポで数えた長さ（${fileLen.toFixed(4)} 秒）が、曲の長さ（${m.lengthSec.toFixed(4)} 秒）とちがう`); bad++; }
  }
  if (!bad) rep.ok("files", `MIDI ${m.midi.length} 本・音符 合計 ${total}（読み直して数えた。ファイルの中のテンポで数えた長さのずれは最大 ${(tempoDrift * 1000).toFixed(3)} ミリ秒）`);
}

// ------------------------------------------------------------------ 見えない画面（Xvfb）

async function withDisplay(fn) {
  if (process.platform !== "linux" || process.env.DISPLAY) return fn(process.env.DISPLAY ?? null);
  const xvfb = which("Xvfb");
  if (!xvfb) return fn(null);
  for (let n = 91; n < 99; n++) {
    if (fs.existsSync(`/tmp/.X${n}-lock`)) continue;
    const proc = spawn(xvfb, [`:${n}`, "-screen", "0", "1280x800x24", "-nolisten", "tcp"], { stdio: "ignore" });
    await new Promise((r) => setTimeout(r, 1200));
    if (proc.exitCode !== null) continue;
    try { return await fn(`:${n}`); } finally { proc.kill(); }
  }
  return fn(null);
}

function run(cmd, args, { env = {}, timeoutMs = 240000 } = {}) {
  return new Promise((resolve) => {
    const p = spawn(cmd, args, { env: { ...process.env, ...env }, stdio: ["ignore", "pipe", "pipe"] });
    let out = "";
    p.stdout.on("data", (d) => { out += d; }); p.stderr.on("data", (d) => { out += d; });
    const timer = setTimeout(() => { p.kill("SIGKILL"); resolve({ code: -1, out, timedOut: true }); }, timeoutMs);
    p.on("close", (code) => { clearTimeout(timer); resolve({ code, out, timedOut: false }); });
    p.on("error", (e) => { clearTimeout(timer); resolve({ code: -2, out: String(e), timedOut: false }); });
  });
}

// ------------------------------------------------------------------ 2. REAPER

async function checkReaper(dir, m, rep, work, mix) {
  console.log("■ REAPER");
  if (!m.reaper) { rep.skip("reaper", "REAPER のプロジェクトは書き出していない"); return; }
  const bin = firstExisting([process.env.REAPER_BIN, which("reaper"), "/opt/reaper-eval/reaper_linux_x86_64/REAPER/reaper", "/Applications/REAPER.app/Contents/MacOS/REAPER", "C:\\Program Files\\REAPER (x64)\\reaper.exe"]);
  if (!bin) { rep.skip("reaper", "REAPER が入っていないので、とばした（REAPER_BIN に場所を書くと動く）"); return; }
  const outJson = path.join(work, "reaper-probe.json");
  const renderDir = path.join(work, "reaper");
  const synthDir = path.join(work, "reaper-synth");
  fs.mkdirSync(renderDir, { recursive: true });
  fs.mkdirSync(synthDir, { recursive: true });
  const rate = m.sampleRate ?? 44100;
  // REAPER は、開いた音のとなりに波形の下書き（peaks）を作るので、写しを開く（音は場所を取らないリンク）
  const proj = path.join(work, "reaper-proj");
  fs.rmSync(proj, { recursive: true, force: true });
  fs.mkdirSync(proj, { recursive: true });
  fs.copyFileSync(path.join(dir, m.reaper), path.join(proj, m.reaper));
  if (m.audio.length) linkTree(path.join(dir, "audio"), path.join(proj, "audio"));
  const res = await withDisplay(async (display) => {
    if (process.platform === "linux" && !display) return null;
    return run(bin, ["-nosplash", "-ignoreerrors", "-newinst", path.join(proj, m.reaper), path.join(PROBES, "reaper-probe.lua")], {
      env: { ...(display ? { DISPLAY: display } : {}), REAPER_PROBE_OUT: outJson, REAPER_PROBE_RENDER_DIR: m.audio.length ? renderDir : "", REAPER_PROBE_RATE: String(rate), REAPER_PROBE_RESAVE: path.join(work, "reaper-resaved.rpp"), REAPER_PROBE_SYNTH_DIR: m.midi.length ? synthDir : "" },
      timeoutMs: 300000,
    });
  });
  if (res === null) { rep.skip("reaper", "画面がなく、Xvfb もないので、REAPER を動かせなかった"); return; }
  if (!fs.existsSync(outJson)) { rep.ng("reaper", `REAPER が結果を返さなかった${res.timedOut ? "（時間切れ。はじめの案内の窓や、試用の窓で止まっているかもしれない）" : `（終了コード ${res.code}）`}`); return; }
  const d = JSON.parse(fs.readFileSync(outJson, "utf8"));
  rep.ok("reaper", `REAPER ${d.app} で開けた`);

  const expTracks = [...m.audio.map((a) => ({ ...a, kind: "audio" })), ...m.midi.map((x) => ({ ...x, kind: "midi" }))];
  rep.check("reaper", d.tracks.length === expTracks.length, `トラック ${d.tracks.length} 本（音 ${m.audio.length}・MIDI ${m.midi.length}）`, `トラックの数がちがう（${d.tracks.length} 本。${expTracks.length} 本のはず）`);
  rep.check("reaper", Math.abs(d.bpm - m.bpm) < 1e-6 && d.num === m.sig.num && d.den === m.sig.den, `テンポ ${d.bpm}・拍子 ${d.num}/${d.den}`, `テンポか拍子がちがう（${d.bpm}・${d.num}/${d.den}。${m.bpm}・${m.sig.num}/${m.sig.den} のはず）`);
  if (m.tempo.length > 1) {
    const ok = d.tempoMarkers.length === m.tempo.length && m.tempo.every((t, i) => Math.abs(d.tempoMarkers[i].time - t.sec) < 1e-6 && Math.abs(d.tempoMarkers[i].bpm - t.bpm) < 1e-6 && !d.tempoMarkers[i].linear);
    rep.check("reaper", ok, `テンポの変わり目 ${m.tempo.length - 1} か所（時刻とテンポが一致）`, `テンポの変わり目がちがう（REAPER ${d.tempoMarkers.length} 点・元 ${m.tempo.length} 点）`);
  } else rep.check("reaper", d.tempoMarkers.length <= 1, "テンポは曲の頭から終わりまで同じ", `テンポの点が ${d.tempoMarkers.length} 個ある`);

  let noteTotal = 0, worst = 0, bad = 0;
  const clock = makeClock(m);
  expTracks.forEach((e, i) => {
    const t = d.tracks[i];
    if (!t) return;
    const it = t.items[0];
    const wantMute = e.kind === "midi" && m.midiMuted;
    if (t.name !== e.track) { rep.ng("reaper", `${i + 1} 本め: 名前がちがう（「${t.name}」。「${e.track}」のはず）`); bad++; return; }
    if ((t.mute === 1) !== wantMute) { rep.ng("reaper", `「${e.track}」: 消音が${wantMute ? "入っていない" : "入っている"}`); bad++; }
    if (t.items.length !== 1 || !it || Math.abs(it.position) > 1e-9) { rep.ng("reaper", `「${e.track}」: アイテムが1つ・曲の頭から、になっていない`); bad++; return; }
    if (e.kind === "audio") {
      const fileOk = path.resolve(it.file) === path.resolve(proj, e.file);
      if (it.type !== (/\.flac$/i.test(e.file) ? "FLAC" : "WAVE") || !fileOk || Math.abs(it.length - e.seconds) > 2 / m.sampleRate || Math.abs(it.sourceLength - e.seconds) > 2 / m.sampleRate || it.sampleRate !== m.sampleRate) {
        rep.ng("reaper", `「${e.track}」: 音のアイテムがちがう（${it.type}・${it.file}・長さ ${it.length}・元の長さ ${it.sourceLength}）`); bad++;
      }
    } else {
      if (it.type !== "MIDI") { rep.ng("reaper", `「${e.track}」: MIDI のアイテムになっていない（${it.type}）`); bad++; return; }
      const exp = expectedNotes(path.join(dir, e.file), clock).map((n) => ({ ...n, startT: n.startSec, endT: n.endSec }));
      const got = it.notes.map(([sp, ep, st, et, pitch, vel, ch]) => ({ start: sp, end: ep, startT: st, endT: et, pitch, vel, ch }));
      const c = compareNotes(exp, got, 2e-5);
      noteTotal += got.length;
      if (!c.ok) { rep.ng("reaper", `「${e.track}」: ${c.why}`); bad++; } else worst = Math.max(worst, c.worst);
      if (Math.abs(it.length - m.lengthSec) > 1e-4) { rep.ng("reaper", `「${e.track}」: MIDI のアイテムの長さが ${it.length} 秒（${m.lengthSec} 秒のはず）`); bad++; }
    }
  });
  if (!bad) {
    rep.ok("reaper", `名前・消音・音のアイテム（場所・長さ・ファイル）が、${expTracks.length} 本とも一致`);
    if (m.midi.length) rep.ok("reaper", `MIDI の音符 ${noteTotal} 個が、高さ・強さ・チャンネル・鳴る位置とも一致（時刻のずれは最大 ${(worst * 1e6).toFixed(1)} マイクロ秒）`);
  }
  if (m.audio.length) {
    const f = path.join(renderDir, "reaper-render.wav");
    if (!fs.existsSync(f)) rep.ng("reaper", "REAPER が音にしたファイルができなかった");
    else {
      const c = compareRender(f, mix, m.sampleRate);
      rep.check("reaper", c.relDb < -60 && Math.abs(c.gotSec - c.expSec) < 0.05, `REAPER が音にしたもの（${c.gotSec.toFixed(2)} 秒）が、音のファイルを足したものと同じ（差は ${c.relDb.toFixed(1)} dB）`, `REAPER が音にしたものがちがう（差 ${c.relDb.toFixed(1)} dB・長さ ${c.gotSec.toFixed(2)} 秒／${c.expSec.toFixed(2)} 秒）`);
    }
  }
  // MIDI の列に音源を入れると鳴るか（最初の MIDI の列に ReaSynth を入れて、その列だけを音にした）
  if (m.midi.length) {
    const sy = d.synth;
    const f = path.join(synthDir, "reaper-synth.wav");
    if (!sy || !sy.done) rep.ng("reaper", `MIDI の列に音源を入れる確かめができなかった${sy?.why ? `（${sy.why}）` : ""}`);
    else if (!fs.existsSync(f)) rep.ng("reaper", "音源を入れた MIDI の列を、REAPER が音にしたファイルができなかった");
    else {
      const e = m.midi.find((x) => x.track === sy.track);
      const firstNote = e ? Math.min(...expectedNotes(path.join(dir, e.file), clock).map((n) => n.startSec)) : null;
      const o = onsetOf(f, rate);
      // 最初の音符より前は無音で、最初の音符から 0.05 秒以内に音が出ること
      const ok = e && o.firstSec !== null && o.peakDb > -40 && o.firstSec >= firstNote - 0.005 && o.firstSec <= firstNote + 0.05;
      rep.check("reaper", ok,
        `MIDI の列「${sy.track}」に音源（${sy.fx}）を入れると鳴る（最初の音符 ${firstNote?.toFixed(3)} 秒・音の出はじめ ${o.firstSec?.toFixed(3)} 秒・いちばん大きい所 ${o.peakDb.toFixed(1)} dB）`,
        `MIDI の列「${sy.track}」に音源を入れても、音符の所で音が出ない（最初の音符 ${firstNote?.toFixed(3)} 秒・音の出はじめ ${o.firstSec === null ? "なし" : o.firstSec.toFixed(3) + " 秒"}・いちばん大きい所 ${o.peakDb.toFixed(1)} dB）`);
    }
  }
}

// ------------------------------------------------------------------ 3. Ardour

function linkTree(src, dst) {
  fs.mkdirSync(dst, { recursive: true });
  for (const e of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, e.name), t = path.join(dst, e.name);
    if (e.isDirectory()) linkTree(s, t);
    else if (/\.(wav|flac)$/i.test(e.name)) { try { fs.linkSync(s, t); } catch { fs.copyFileSync(s, t); } }
    else fs.copyFileSync(s, t); // .ardour と MIDI は写す（Ardour が書きかえても、書き出したものが変わらないように）
  }
}

async function checkArdour(dir, m, rep, work, mix) {
  console.log("■ Ardour");
  if (!m.ardour) { rep.skip("ardour", "Ardour のセッションは書き出していない"); return; }
  const names = ["9", "8", "7"];
  const lua = firstExisting([process.env.ARDOUR_LUA, ...names.map((v) => which(`ardour${v}-lua`))]);
  const exp = firstExisting([process.env.ARDOUR_EXPORT, ...names.map((v) => which(`ardour${v}-export`))]);
  if (!lua) { rep.skip("ardour", "Ardour（ardourN-lua）が入っていないので、とばした（ARDOUR_LUA に場所を書くと動く）"); return; }
  // Ardour は開いたフォルダに作業用のファイルを作るので、写しを開く（音は場所を取らないリンク）
  const sessName = path.basename(m.ardour, ".ardour");
  const copy = path.join(work, "ardour", sessName);
  fs.rmSync(path.join(work, "ardour"), { recursive: true, force: true });
  linkTree(path.join(dir, path.dirname(m.ardour)), copy);
  const outJson = path.join(work, "ardour-probe.json");
  const res = await run(lua, [path.join(PROBES, "ardour-probe.lua")], { env: { ARDOUR_PROBE_DIR: copy, ARDOUR_PROBE_NAME: sessName, ARDOUR_PROBE_OUT: outJson }, timeoutMs: 300000 });
  if (!fs.existsSync(outJson)) { rep.ng("ardour", `Ardour が結果を返さなかった${res.timedOut ? "（時間切れ）" : `（終了コード ${res.code}）`}\n${res.out.split("\n").slice(-6).join("\n")}`); return; }
  const d = JSON.parse(fs.readFileSync(outJson, "utf8"));
  if (!d.loaded) { rep.ng("ardour", `Ardour がセッションを開けなかった\n${res.out.split("\n").slice(-8).join("\n")}`); return; }
  const verOut = spawnSync(lua, ["--version"], { encoding: "utf8" });
  const ver = /version\s+(\d+\.\d+(?:\.\d+)?)/.exec(`${verOut.stdout ?? ""}${verOut.stderr ?? ""}`)?.[1] ?? "";
  rep.ok("ardour", `Ardour${ver ? " " + ver : ""} で開けた`);
  const rate = d.sampleRate;
  if (m.audio.length) rep.check("ardour", rate === m.sampleRate, `サンプルレート ${rate}Hz`, `サンプルレートがちがう（${rate}。${m.sampleRate} のはず）`);
  rep.check("ardour", d.meter.num === m.sig.num && d.meter.den === m.sig.den, `拍子 ${d.meter.num}/${d.meter.den}`, `拍子がちがう（${d.meter.num}/${d.meter.den}）`);

  // テンポ: 1拍ごとに、その拍のテンポと時刻をくらべる
  const clock = makeClock(m);
  let tWorst = 0, tBad = 0;
  for (const p of d.tempoAtBeats) {
    if (p.beat > m.totalBeats) break;
    if (Math.abs(p.bpm - clock.bpmAt(p.beat)) > 1e-5) tBad++;
    tWorst = Math.max(tWorst, Math.abs(p.sample - clock.secAt(p.beat) * rate));
  }
  rep.check("ardour", tBad === 0 && tWorst <= 2, `テンポ ${m.tempo[0].bpm}${m.tempo.length > 1 ? `（変わり目 ${m.tempo.length - 1} か所）` : ""}: 1拍ごとの時刻が一致（ずれは最大 ${tWorst.toFixed(2)} サンプル）`, `テンポがちがう（テンポのちがう拍 ${tBad}・時刻のずれ 最大 ${tWorst.toFixed(1)} サンプル）`);

  const byName = new Map(d.routes.map((r) => [r.name, r]));
  const expTracks = [...m.audio.map((a) => ({ ...a, kind: "audio" })), ...m.midi.map((x) => ({ ...x, kind: "midi" }))];
  rep.check("ardour", d.routes.filter((r) => r.isTrack).length === expTracks.length, `トラック ${expTracks.length} 本（音 ${m.audio.length}・MIDI ${m.midi.length}）＋マスター`, `トラックの数がちがう（${d.routes.filter((r) => r.isTrack).length} 本）`);
  let bad = 0, noteTotal = 0, worst = 0;
  for (const e of expTracks) {
    const r = byName.get(e.track);
    if (!r) { rep.ng("ardour", `「${e.track}」というトラックがない`); bad++; continue; }
    const wantMute = e.kind === "midi" && m.midiMuted;
    if (r.muted !== wantMute) { rep.ng("ardour", `「${e.track}」: 消音が${wantMute ? "入っていない" : "入っている"}`); bad++; }
    const g = r.regions[0];
    if (r.regions.length !== 1 || !g || g.position !== 0 || g.start !== 0) { rep.ng("ardour", `「${e.track}」: 区間が1つ・曲の頭から、になっていない`); bad++; continue; }
    if (e.kind === "audio") {
      if (g.type !== "audio" || g.length !== e.frames || g.sourceLength !== e.frames || g.source !== path.basename(e.file) || g.channels !== e.channels || r.audioOut !== 2) {
        rep.ng("ardour", `「${e.track}」: 音の区間がちがう（${g.type}・${g.source}・長さ ${g.length}／${e.frames}・${g.channels}ch）`); bad++;
      }
    } else {
      if (g.type !== "midi") { rep.ng("ardour", `「${e.track}」: MIDI の区間になっていない`); bad++; continue; }
      const scale = ARDOUR_PPQN / 480;
      const exp2 = expectedNotes(path.join(dir, e.file), clock).map((n) => ({ ...n, start: n.start * scale, end: n.end * scale, startT: n.startSec * rate, endT: n.endSec * rate }));
      const got = g.notes.map(([t0, t1, s0, s1, pitch, vel, ch]) => ({ start: t0, end: t1, startT: s0, endT: s1, pitch, vel, ch }));
      const c = compareNotes(exp2, got, 2);
      noteTotal += got.length;
      if (!c.ok) { rep.ng("ardour", `「${e.track}」: ${c.why}`); bad++; } else worst = Math.max(worst, c.worst);
    }
  }
  if (!bad) {
    rep.ok("ardour", `名前・消音・音の区間（場所・長さ・ファイル）が、${expTracks.length} 本とも一致`);
    if (m.midi.length) rep.ok("ardour", `MIDI の音符 ${noteTotal} 個が、高さ・強さ・チャンネル・鳴る位置とも一致（時刻のずれは最大 ${worst.toFixed(2)} サンプル）`);
  }
  if (m.audio.length) {
    if (!exp) rep.skip("ardour", "ardourN-export がないので、音にしてくらべるのはとばした");
    else {
      const wav = path.join(work, "ardour-render.wav");
      fs.rmSync(wav, { force: true });
      const r2 = await run(exp, ["-b", "24", "-o", wav, copy, sessName], { timeoutMs: 600000 });
      if (!fs.existsSync(wav)) rep.ng("ardour", `Ardour が音にしたファイルができなかった\n${r2.out.split("\n").slice(-5).join("\n")}`);
      else {
        const c = compareRender(wav, mix, m.sampleRate);
        rep.check("ardour", c.relDb < -60 && Math.abs(c.gotSec - c.expSec) < 0.05, `Ardour が音にしたもの（${c.gotSec.toFixed(2)} 秒）が、音のファイルを足したものと同じ（差は ${c.relDb.toFixed(1)} dB）`, `Ardour が音にしたものがちがう（差 ${c.relDb.toFixed(1)} dB・長さ ${c.gotSec.toFixed(2)} 秒／${c.expSec.toFixed(2)} 秒）`);
      }
    }
  }
  // MIDI のトラックに音源を入れると鳴るか（セッションの写しを書きかえるので、ほかの確かめが全部すんでから）
  if (m.midi.length) {
    const synthJson = path.join(work, "ardour-synth.json");
    fs.rmSync(synthJson, { force: true });
    const r3 = await run(lua, [path.join(PROBES, "ardour-synth-probe.lua")], { env: { ARDOUR_PROBE_DIR: copy, ARDOUR_PROBE_NAME: sessName, ARDOUR_PROBE_OUT: synthJson }, timeoutMs: 120000 });
    const sy = fs.existsSync(synthJson) ? JSON.parse(fs.readFileSync(synthJson, "utf8")) : null;
    if (!sy) rep.ng("ardour", `MIDI のトラックに音源を入れる確かめが、結果を返さなかった${r3.timedOut ? "（時間切れ）" : ""}`);
    else if (!sy.done) rep.skip("ardour", `MIDI のトラックに音源を入れる確かめは、とばした（${sy.why}）`);
    else {
      rep.check("ardour", sy.audioOut === 2 && sy.connected && sy.rolled && sy.masterPeakDb > -40 && sy.quietDb < -80,
        `MIDI のトラック「${sy.track}」に音源（${sy.plugin}）を入れて再生すると鳴る（出力はマスターにつながり、マスターで ${sy.masterPeakDb.toFixed(1)} dB）`,
        `MIDI のトラック「${sy.track}」に音源を入れても鳴らない（音の出力 ${sy.audioOut} 本・マスターに${sy.connected ? "つながっている" : "つながっていない"}・再生${sy.rolled ? "した" : "できなかった"}・マスター ${sy.masterPeakDb.toFixed(1)} dB・再生前 ${sy.quietDb.toFixed(1)} dB）`);
    }
  }
}

// ------------------------------------------------------------------ 本体

if (import.meta.url === `file://${process.argv[1]}`) {
  const argv = process.argv.slice(2);
  const pos = []; const val = {};
  for (let i = 0; i < argv.length; i++) { const a = argv[i]; if (!a.startsWith("--")) pos.push(a); else val[a] = argv[++i]; }
  if (!pos[0]) {
    console.log(fs.readFileSync(new URL(import.meta.url), "utf8").split("\n").filter((l) => l.startsWith("//")).map((l) => l.slice(3)).join("\n"));
    process.exit(1);
  }
  const dir = path.resolve(pos[0]);
  const m = JSON.parse(fs.readFileSync(path.join(dir, "export.json"), "utf8"));
  const only = new Set((val["--only"] ?? "files,reaper,ardour").split(","));
  const work = val["--keep"] ? path.resolve(val["--keep"]) : fs.mkdtempSync(path.join(os.tmpdir(), "daw-check-"));
  fs.mkdirSync(work, { recursive: true });
  const rep = new Report();
  console.log(`「${m.title}」の DAW 用の書き出しを確かめる: ${dir}`);
  try {
    if (only.has("files")) checkFiles(dir, m, rep);
    const mix = m.audio.length && (only.has("reaper") || only.has("ardour")) ? expectedMix(dir, m) : null;
    if (only.has("reaper")) await checkReaper(dir, m, rep, work, mix);
    if (only.has("ardour")) await checkArdour(dir, m, rep, work, mix);
  } finally {
    if (!val["--keep"]) fs.rmSync(work, { recursive: true, force: true });
  }
  const skipped = rep.rows.filter((r) => r.status === "skip").length;
  console.log(rep.failed ? `\n× ${rep.failed} か所がちがう` : `\n○ ぜんぶ一致${skipped ? `（とばした所 ${skipped}）` : ""}`);
  if (val["--json"]) fs.writeFileSync(path.resolve(val["--json"]), JSON.stringify({ title: m.title, dir, rows: rep.rows, failed: rep.failed }, null, 1));
  process.exit(rep.failed ? 1 : 0);
}
