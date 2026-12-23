// ミキサーの新しい決まり（曲の mixRules: 2。2026-12-24）を、できあがった作曲ソフトの音で確かめる（docs/sound/composer-knobs.md の 8）。
//   node tools/composer/build.mjs                         … 先に、作曲ソフトを作る
//   node tools/composer/ui-check/mix-rules-audio.mjs      … 約1分半（小さな曲を 60 回ほど音にする）
//   node tools/composer/ui-check/mix-rules-audio.mjs <URL> … 別の場所の作曲ソフト
// 小さな曲（4分音符を4つ弾いて、そのあと3秒休む）を、パート1つだけで音にして、大きさをはかる。
//   弾いている間＝0〜2秒。余韻＝2.6〜4.6秒（弾き終わったあと。シンセの中の残響が残っている所）。
//   A. 音量を -12dB・+6dB にしたとき: 新しい決まりでは、弾いている間も余韻も、つまみどおりに変わる。前の決まりでは、余韻（残響）が残る
//   B. 音量 0dB の曲は、どちらの決まりでも同じ音（差の音が、聞こえない小ささ）
//   C. アンプとエフェクターを通ったあとのパートの音（歪むアンプのギター）は、どちらの決まりでも同じ（アンプに入る音の大きさを変えていない）
//   D. 重ねの音（キーボードに薄く重なるピアノなど）が、パートのエフェクターと音量を通る（高い音を切るフィルターをかけると、高い音が減る。-12dB にすると、重ねの音も -12dB）
//   E. ドラム（版なし。音源のドラムに、はじめから残響が付いている）
import { dirname, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { loadPlaywright } from "../song-lib.mjs";
const HERE = dirname(fileURLToPath(import.meta.url));
const url = process.argv[2] ?? pathToFileURL(resolve(HERE, "../../../dist-composer/index.html")).href;
const { chromium } = await loadPlaywright();
const browser = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required", "--disable-gpu"] });
const page = await browser.newPage({ viewport: { width: 320, height: 240 } });
const errs = [];
page.on("pageerror", (e) => errs.push("pageerror: " + e.message));
await page.goto(url, { waitUntil: "domcontentloaded", timeout: 900000 });
await page.waitForFunction(() => "__composer" in window, undefined, { timeout: 900000 });
await page.waitForTimeout(2500);
const t0 = Date.now();
let fails = 0;
const ok = (cond, text, extra = "") => { console.log(`${cond ? "○" : "×"} ${text}${extra ? `  ${extra}` : ""}`); if (!cond) fails++; };
const f2 = (v) => (v >= 0 ? "+" : "") + v.toFixed(2);
const within = (v, lo, hi) => v >= lo && v <= hi;

/** WAV（16ビット・ステレオ）を、左右を足して半分にした1本の音にする。 */
function decode(b64) {
  const buf = Buffer.from(b64, "base64");
  const rate = buf.readUInt32LE(24), bits = buf.readUInt16LE(34);
  if (bits !== 16 || buf.readUInt16LE(22) !== 2) throw new Error(`WAV の形がちがいます（${bits}ビット）`);
  const frames = (buf.length - 44) / 4;
  const x = new Float32Array(frames);
  for (let i = 0; i < frames; i++) x[i] = (buf.readInt16LE(44 + i * 4) + buf.readInt16LE(46 + i * 4)) / 65536;
  return { x, rate };
}
/** 区間（秒）の平均の大きさ（dB）。 */
function rms({ x, rate }, from = 0, to = Infinity) {
  let s = 0, n = 0;
  for (let i = Math.max(0, Math.floor(from * rate)); i < Math.min(x.length, Math.floor(to * rate)); i++) { s += x[i] * x[i]; n++; }
  return n ? 10 * Math.log10(s / n + 1e-14) : -140;
}
/** 2つの音の差の大きさ（dB）。同じ音なら、とても小さい。 */
function diffDb(a, b) {
  let s = 0;
  const n = Math.max(a.x.length, b.x.length);
  for (let i = 0; i < n; i++) { const d = (a.x[i] ?? 0) - (b.x[i] ?? 0); s += d * d; }
  return 10 * Math.log10(s / n + 1e-14);
}
/** freq（Hz）より高い音だけを残す（2次のフィルターを2回）。 */
function highpass({ x, rate }, freq) {
  const w = (2 * Math.PI * freq) / rate, alpha = Math.sin(w) / (2 * Math.SQRT1_2), c = Math.cos(w);
  const b0 = (1 + c) / 2 / (1 + alpha), b1 = -(1 + c) / (1 + alpha), b2 = b0, a1 = (-2 * c) / (1 + alpha), a2 = (1 - alpha) / (1 + alpha);
  let y = x;
  for (let pass = 0; pass < 2; pass++) {
    const out = new Float32Array(y.length);
    let x1 = 0, x2 = 0, y1 = 0, y2 = 0;
    for (let i = 0; i < y.length; i++) { const v = b0 * y[i] + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2; x2 = x1; x1 = y[i]; y2 = y1; y1 = v; out[i] = v; }
    y = out;
  }
  return { x: y, rate };
}
const N = (note, durationBeats) => ({ note, durationBeats });
/** テンポ 120。4分音符を4つ弾いて（0〜2秒）、そのあと 6拍（3秒）休む。 */
const part = (instrument, note, extra = {}) => ({ waveform: "sawtooth", instrument, volume: 0.08, human: 0, noRestrike: true, notes: [N(note, 1), N(note, 1), N(note, 1), N(note, 1), N("R", 6)], ...extra });
const DRUMS = [
  { waveform: "noise", instrument: "kick", volume: 0.08, human: 0, notes: [N("C2", 1), N("C2", 1), N("C2", 1), N("C2", 1), N("R", 6)] },
  { waveform: "noise", instrument: "snare", volume: 0.08, human: 0, notes: [N("R", 1), N("C2", 1), N("R", 1), N("C2", 1), N("R", 6)] },
  { waveform: "noise", instrument: "hihat", volume: 0.08, human: 0, notes: [...Array.from({ length: 8 }, () => N("C2", 0.5)), N("R", 6)] },
];
const song = (tracks, rules, db) => ({ tempoBpm: 120, loop: false, opening: false, ...(rules === 2 ? { mixRules: 2 } : {}), tracks: tracks.map((t) => (db ? { ...t, gainDb: db } : t)) });
const render = async (score, edition) => decode(await page.evaluate(([s, ed]) => window.__composer.renderWav(s, ed, { raw: true }), [score, edition]));
const ALL = [0, 2], TAIL = [2.6, 4.6];

// ---- A. 音量を -12dB・+6dB にしたとき（実楽器版。パート1つだけを鳴らす） ----
console.log("A. 音量のつまみどおりに、弾いている間の音と余韻（残響）が変わるか（実楽器版）");
for (const [name, tracks] of [["ベース", [part("bass", "E2")]], ["キーボード", [part("keys", "C4")]], ["パッド", [part("pad", "C4")]], ["ピアノ", [part("piano", "C4")]], ["ストリングス", [part("strings", "C4")]]]) {
  const base = await render(song(tracks, 1, 0), "real");
  const same = await render(song(tracks, 2, 0), "real");
  const m = {};
  for (const [tag, rules, db] of [["前-12", 1, -12], ["新-12", 2, -12], ["前+6", 1, 6], ["新+6", 2, 6]]) {
    const w = await render(song(tracks, rules, db), "real");
    m[tag] = { all: rms(w, ...ALL) - rms(base, ...ALL), tail: rms(w, ...TAIL) - rms(base, ...TAIL) };
  }
  ok(within(m["新-12"].all, -12.2, -11.8) && within(m["新-12"].tail, -12.3, -11.7), `${name}: 新しい決まりで -12dB にすると、弾いている間も余韻も、約 -12dB`, `弾いている間 ${f2(m["新-12"].all)}dB・余韻 ${f2(m["新-12"].tail)}dB（前の決まり: ${f2(m["前-12"].all)}・${f2(m["前-12"].tail)}）`);
  ok(m["前-12"].tail > -9.5 && m["前-12"].tail - m["新-12"].tail > 2.5, `${name}: 前の決まりでは、-12dB にしても余韻（残響）が残る（新しい決まりとの差が 2.5dB より大きい）`, `余韻 前 ${f2(m["前-12"].tail)}dB・新 ${f2(m["新-12"].tail)}dB`);
  ok(within(m["新+6"].all, 5.7, 6.2) && within(m["新+6"].tail, 5.7, 6.2), `${name}: 新しい決まりで +6dB にすると、弾いている間も余韻も、約 +6dB`, `弾いている間 ${f2(m["新+6"].all)}dB・余韻 ${f2(m["新+6"].tail)}dB（前の決まり: ${f2(m["前+6"].all)}・${f2(m["前+6"].tail)}）`);
  // ---- B. 音量 0dB の曲は、どちらの決まりでも同じ音 ----
  ok(diffDb(base, same) < -90, `${name}: 音量 0dB のままなら、どちらの決まりでも同じ音（差の音が -90dB より小さい）`, `差の音 ${diffDb(base, same).toFixed(1)}dB（音 ${rms(base).toFixed(1)}dB）`);
}

// ---- C. アンプとエフェクターを通ったあとの音は、どちらの決まりでも同じ（版なし。歪むアンプのギター） ----
console.log("C. 歪むアンプのギター: アンプとエフェクターのあとの音は同じで、全体の音の余韻だけが変わる（版なし）");
{
  const stem = async (rules, db) => {
    const score = song([part("distGuitar", "E3", { stemKey: "g" })], rules, db);
    const r = await page.evaluate(async ([s]) => { const x = await window.__composer.renderStems(s, "modern", { wantBus: false, fixedGainDb: 0, keepStems: true }); return { rms: x.analyses.g.rmsDb, wav: window.__composer.stemWav("g") }; }, [score]);
    return { rms: r.rms, wav: decode(r.wav) };
  };
  const s0 = await stem(1, 0), s1 = await stem(1, -12), s2 = await stem(2, -12);
  ok(within(s1.rms - s0.rms, -12.05, -11.95) && within(s2.rms - s0.rms, -12.05, -11.95), "パートの音（アンプ・エフェクター・音量のあと）は、どちらの決まりでも -12dB ちょうど", `前 ${f2(s1.rms - s0.rms)}dB・新 ${f2(s2.rms - s0.rms)}dB`);
  ok(diffDb(s1.wav, s2.wav) < -90, "パートの音は、どちらの決まりでも同じ波形（差の音が -90dB より小さい。アンプに入る音の大きさを変えていないので、歪み方も同じ）", `差の音 ${diffDb(s1.wav, s2.wav).toFixed(1)}dB（音 ${rms(s1.wav).toFixed(1)}dB）`);
  const tracks = [part("distGuitar", "E3")];
  const base = await render(song(tracks, 1, 0), "modern"), w1 = await render(song(tracks, 1, -12), "modern"), w2 = await render(song(tracks, 2, -12), "modern");
  const t1 = rms(w1, ...TAIL) - rms(base, ...TAIL), t2 = rms(w2, ...TAIL) - rms(base, ...TAIL);
  ok(within(t2, -12.3, -11.7) && t1 >= t2, "全体の音の余韻: 新しい決まりでは約 -12dB（歪むギターは、アンプで大きくなった音が余韻の大半なので、前の決まりでも近い値）", `前 ${f2(t1)}dB・新 ${f2(t2)}dB`);
}

// ---- D. 重ねの音が、パートのエフェクターを通る（実楽器版のキーボード: エレピに、ピアノが薄く重なる） ----
console.log("D. キーボードに「300Hz より高い音を切る」フィルターをかける: 重ねの音（ピアノ）の高い音も、切れるか（実楽器版）");
{
  const fx = [{ type: "filter", freq: 300, q: 0.7 }];
  const tracks = [part("keys", "C5", { reverb: 0, chorus: 0, fx })];
  const plain = await render(song([part("keys", "C5", { reverb: 0, chorus: 0 })], 1, 0), "real");
  const a = await render(song(tracks, 1, 0), "real"), b = await render(song(tracks, 2, 0), "real");
  const hi = (w) => rms(highpass(w, 2000), ...ALL) - rms(highpass(plain, 2000), ...ALL);
  ok(hi(b) < hi(a) - 6, "新しい決まりでは、2000Hz より高い音が、前の決まりより 6dB より大きく減る（前の決まりでは、重ねの音がフィルターを通らずに残る）", `2000Hz より上（フィルターなしとの差）: 前 ${f2(hi(a))}dB・新 ${f2(hi(b))}dB`);
  // 音量: 重ねの音にも効く。パートの音（アンプ・エフェクター・音量のあと。シンセの中の残響とコーラスは入らない）ではかる
  const stemOf = async (inst, note, edition, rules, db) => {
    const score = song([part(inst, note, { stemKey: "p" })], rules, db);
    return page.evaluate(async ([sc, ed]) => (await window.__composer.renderStems(sc, ed, { wantBus: false, fixedGainDb: 0 })).analyses.p.rmsDb, [score, edition]);
  };
  for (const [name, inst, note, edition] of [["キーボード（実楽器版）", "keys", "C4", "real"], ["ベース（版なし）", "bass", "E2", "modern"], ["パッド（版なし）", "pad", "C4", "modern"]]) {
    const p0 = await stemOf(inst, note, edition, 1, 0), p1 = await stemOf(inst, note, edition, 1, -12), p2 = await stemOf(inst, note, edition, 2, -12);
    ok(within(p2 - p0, -12.05, -11.95) && p1 - p0 > -11.8, `${name}を -12dB: 新しい決まりでは、パートの音（元の音＋重ねの音）が -12dB ちょうど。前の決まりでは、重ねの音が下がらない分、下がり方が小さい`, `前 ${f2(p1 - p0)}dB・新 ${f2(p2 - p0)}dB`);
  }
}

// ---- E. ドラム（版なし。音源の標準のドラムに、はじめから残響が付いている） ----
console.log("E. ドラム（版なし）");
{
  const base = await render(song(DRUMS, 1, 0), "modern"), w1 = await render(song(DRUMS, 1, -12), "modern"), w2 = await render(song(DRUMS, 2, -12), "modern");
  const a1 = rms(w1, ...ALL) - rms(base, ...ALL), a2 = rms(w2, ...ALL) - rms(base, ...ALL), t1 = rms(w1, ...TAIL) - rms(base, ...TAIL), t2 = rms(w2, ...TAIL) - rms(base, ...TAIL);
  ok(within(a2, -12.2, -11.8) && within(t2, -12.3, -11.7), "新しい決まりで -12dB にすると、弾いている間も余韻も、約 -12dB", `弾いている間 ${f2(a2)}dB・余韻 ${f2(t2)}dB（前の決まり: ${f2(a1)}・${f2(t1)}）`);
}

console.log(`\n${fails ? `× ${fails} か所がちがう` : "○ ぜんぶ合格"}（${((Date.now() - t0) / 1000).toFixed(0)} 秒）`);
console.log("errors:", JSON.stringify(errs.slice(0, 5)));
await browser.close();
process.exit(fails || errs.length ? 1 : 0);
