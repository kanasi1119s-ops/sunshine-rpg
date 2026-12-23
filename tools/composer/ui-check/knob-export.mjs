// 作曲ソフトの画面のつまみで決めた値が、書き出した音に入るかを確かめる（docs/sound/composer-knobs.md）。音は本物の音源で鳴らす。
//   node tools/composer/build.mjs                   … 先に、作曲ソフトを作る
//   node tools/composer/ui-check/knob-export.mjs    … 約8分（音を 25 回ほど書き出す）。ffmpeg が要る
// 画面でつまみを動かす → 画面が保存した曲を読む → そのパートだけを音にして、大きさ（平均）をはかる。
//   A. 音量（dB）のつまみ: ベースを -4.8dB・+7.2dB にすると、音がその分だけ変わる
//   B. 弾く強さのつまみ: 頭打ちより上では変わらない・下げると小さくなる・0 でも消えない
//   C. ドラム全体の音量のつまみ
//   D. 同じ通り道の2本（ブラス 14・16）: 2本とも・片方だけ鳴らしても、同じだけ変わる
//   E. 全部のパートを鳴らした曲の中で、パートごとの音（仕上げの段に入る前）をはかる: つまみの dB と、0.05dB 以内で同じ
//   F. 全部のパートを鳴らした音・画面の「書き出す」ボタンの WAV でも、ベースを下げると低い音が減る
//   G. ミキサーの決まりのスイッチ（2026-12-24）: 入っていると、音量を下げたときに残響も一緒に下がる。外す（前の決まり）と、残響が残る
// A〜D・G は、そのパートだけを鳴らして、仕上げの段（まとめのコンプレッサー・リミッター）を通った音ではかる。
//   はじめに開く曲には、ミキサーの新しい決まり（曲の mixRules: 2）が入っているので、シンセの中の残響（空気感）も、音量と一緒に動く。
//   上げたときに、つまみの dB より少し小さく出るのは、大きい音を、仕上げの段のリミッターが押さえるため。つまみの dB がそのまま届いていることは、E で見る。
import { execFileSync } from "node:child_process";
import { writeFileSync } from "node:fs";
import { mkdirSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { loadPlaywright } from "../song-lib.mjs";
const HERE = dirname(fileURLToPath(import.meta.url));
/** できあがった作曲ソフト（node tools/composer/build.mjs で作る）。 */
const BUILT = pathToFileURL(resolve(HERE, "../../../dist-composer/index.html")).href;
/** 画面の写真・書き出した音の置き場（一時フォルダ）。 */
const OUT = join(tmpdir(), "composer-ui-check");
mkdirSync(OUT, { recursive: true });
const url = process.argv[2] ?? BUILT;
const { chromium } = await loadPlaywright();
const b = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required", "--disable-gpu"] });
const ctx = await b.newContext({ viewport: { width: 1480, height: 1000 }, acceptDownloads: true });
const page = await ctx.newPage();
const errs = [];
page.on("pageerror", (e) => errs.push("pageerror: " + e.message));
await page.goto(url, { waitUntil: "domcontentloaded", timeout: 900000 });
await page.waitForFunction(() => "__composer" in window && document.querySelectorAll(".kn").length > 0, undefined, { timeout: 900000 });
await page.waitForTimeout(3000);
let fails = 0;
const ok = (cond, text, extra = "") => { console.log(`${cond ? "○" : "×"} ${text}${extra ? `  ${extra}` : ""}`); if (!cond) fails++; };
const mix = page.locator("section.panel", { hasText: "ミキサー（音を足して" }).first();
const gainRow = mix.locator(".mix-gain");
const strRow = mix.locator(".mix-strength");
const byName = (row, re) => row.locator(".kn", { has: page.locator(".kn-name", { hasText: re }) }).first();
const setKnob = async (k, value) => { const n = k.locator("input[type=number]"); await n.scrollIntoViewIfNeeded(); await n.fill(String(value)); await n.press("Enter"); };
const saved = () => page.evaluate(() => JSON.parse(localStorage.getItem("sunshine-composer")).score);
/** 画面が保存した曲から、pick のトラックだけを残して音にする（ミュート・ソロと同じ形。頭の一撃は外す）。大きさはそろえない。 */
const render = async (name, pick) => {
  const b64 = await page.evaluate(async (pick) => {
    const s = JSON.parse(localStorage.getItem("sunshine-composer"));
    const tracks = pick ? pick.map((i) => s.score.tracks[i]) : s.score.tracks;
    return window.__composer.renderWav({ ...s.score, opening: pick ? false : s.score.opening, tracks }, s.edition, { raw: true });
  }, pick ?? null);
  const file = `${OUT}/x-${name}.wav`;
  writeFileSync(file, Buffer.from(b64, "base64"));
  return file;
};
const rmsOf = (file, filter = "") => {
  const r = execFileSync("bash", ["-c", `ffmpeg -hide_banner -nostats -i ${file} -af ${filter ? filter + "," : ""}astats=metadata=0:measure_perchannel=none -f null - 2>&1 | grep -E "RMS level dB" | head -1`], { encoding: "utf8" });
  const rms = /RMS level dB: (-?[\d.inf]+)/.exec(r)?.[1];
  return rms === "-inf" ? -200 : Number(rms);
};
/** 書き出した音の、終わりの2秒（曲が終わったあとの余韻）の大きさ。 */
const tailOf = (file) => {
  const r = execFileSync("bash", ["-c", `ffmpeg -hide_banner -nostats -sseof -2 -i ${file} -af astats=metadata=0:measure_perchannel=none -f null - 2>&1 | grep -E "RMS level dB" | head -1`], { encoding: "utf8" });
  const rms = /RMS level dB: (-?[\d.inf]+)/.exec(r)?.[1];
  return rms === "-inf" ? -200 : Number(rms);
};
const part = async (name, pick) => rmsOf(await render(name, pick));
const f2 = (v) => (v >= 0 ? "+" : "") + v.toFixed(2);
const within = (v, lo, hi) => v >= lo && v <= hi;
/** 画面の「書き出す」ボタンで WAV を受け取る（大きさは自動でそろえられる）。 */
const exportWav = async (name) => {
  const btn = page.locator("button", { hasText: /^書き出す$/ });
  await btn.scrollIntoViewIfNeeded();
  const [dl] = await Promise.all([page.waitForEvent("download", { timeout: 600000 }), btn.click()]);
  const file = `${OUT}/x-export-${name}.wav`;
  await dl.saveAs(file);
  return file;
};
const t0 = Date.now();

// まず1つ動かして、曲を保存させる（保存は、何かを変えたときに行われる）。すぐ元にもどす
const bassGain = byName(gainRow, /^5\. /), bassStr = byName(strRow, /^5\. /), drumGain = byName(gainRow, /ドラム$/), brassGain = byName(gainRow, /^14・16\. /);
await setKnob(bassGain, 501); await setKnob(bassGain, 500);
let s = await saved();
ok(s.tracks.every((t) => !("gainDb" in t)) && s.tracks[4].instrument === "bass" && s.tracks[4].volume === 0.3, "はじめ: どのトラックにも gainDb はなく、5 本めはベース（volume 0.3）", `volume ${s.tracks[4].volume}`);

// ---- A. 音量（dB）: ベースだけを鳴らしてはかる ----
const BASS = [4];
const a0 = await part("a0-bass", BASS);
await setKnob(bassGain, 301);
s = await saved();
const a1 = await part("a1-bass-301", BASS);
ok(Math.abs(s.tracks[4].gainDb - -4.786) < 1e-9 && within(a1 - a0, -4.9, -4.5), `ベースの音量を 301（${s.tracks[4].gainDb}dB）にすると、音が、その分だけ小さくなる（残響も一緒に下がるので、つまみの値とほぼ同じ差）`, `平均 ${a0.toFixed(2)}dB → ${a1.toFixed(2)}dB（差 ${f2(a1 - a0)}dB）`);
await setKnob(bassGain, 700);
s = await saved();
const a2 = await part("a2-bass-700", BASS);
ok(Math.abs(s.tracks[4].gainDb - 7.2) < 1e-9 && within(a2 - a0, 5.5, 7.3), `ベースの音量を 700（+${s.tracks[4].gainDb}dB）にすると、音が大きくなる（いちばん大きい所は、仕上げの段のリミッターが押さえる）`, `平均 ${a0.toFixed(2)}dB → ${a2.toFixed(2)}dB（差 ${f2(a2 - a0)}dB）`);
await setKnob(bassGain, 500);
const a3 = await part("a3-bass-500", BASS);
ok(Math.abs(a3 - a0) < 0.05, "500 にもどすと、元の大きさにもどる", `差 ${f2(a3 - a0)}dB`);

// ---- B. 弾く強さ: ベース（頭打ちは 0.202。つまみの目盛りは 0〜0.3） ----
await setKnob(bassStr, 834);
s = await saved();
const b1 = await part("b1-bass-str-834", BASS);
ok(s.tracks[4].volume > 0.202 && s.tracks[4].volume < 0.3 && Math.abs(b1 - a0) < 0.05, `弾く強さを 1000 → 834（volume 0.3 → ${s.tracks[4].volume}。どちらも頭打ちより上）にしても、音は変わらない`, `差 ${f2(b1 - a0)}dB`);
await setKnob(bassStr, 334);
s = await saved();
const b2 = await part("b2-bass-str-334", BASS);
ok(Math.abs(s.tracks[4].volume - 0.1) < 1e-4 && within(b2 - a0, -8.5, -6.3), `弾く強さを 334（volume ${s.tracks[4].volume}）にすると、音が小さくなる`, `差 ${f2(b2 - a0)}dB`);
await setKnob(bassStr, 1);
s = await saved();
const b3 = await part("b3-bass-str-1", BASS);
ok(s.tracks[4].volume === 0 && within(b3 - a0, -22.5, -18.5) && b3 > -60, "弾く強さを 1（volume 0）にしても、音は消えない（弱く弾いた音で鳴る）", `平均 ${b3.toFixed(2)}dB（差 ${f2(b3 - a0)}dB）`);
await setKnob(bassStr, 1000);
s = await saved();
ok(s.tracks[4].volume === 0.3, "弾く強さを 1000（volume 0.3）にもどす");

// ---- C. ドラム全体（7本で1つの通り道） ----
const DRUMS = [0, 1, 2, 3, 10, 11, 12];
const c0 = await part("c0-drums", DRUMS);
await setKnob(drumGain, 251);
s = await saved();
const c1 = await part("c1-drums-251", DRUMS);
ok(DRUMS.every((i) => Math.abs(s.tracks[i].gainDb - -5.988) < 1e-9) && within(c1 - c0, -6.4, -5.2), "ドラムの音量を 251（-5.988dB）にすると、ドラム全体がその分だけ小さくなる", `平均 ${c0.toFixed(2)}dB → ${c1.toFixed(2)}dB（差 ${f2(c1 - c0)}dB）`);
await setKnob(drumGain, 500);

// ---- D. 同じ通り道の2本（ブラス 14・16）: 2本とも・片方だけ ----
const d0 = { both: await part("d0-brass-both", [13, 15]), a: await part("d0-brass-14", [13]), b: await part("d0-brass-16", [15]) };
await setKnob(brassGain, 667);
s = await saved();
const d1 = { both: await part("d1-brass-both", [13, 15]), a: await part("d1-brass-14", [13]), b: await part("d1-brass-16", [15]) };
ok(Math.abs(s.tracks[13].gainDb - 6.012) < 1e-9 && Math.abs(s.tracks[15].gainDb - 6.012) < 1e-9, "ブラス（14・16）の音量を 667 にすると、2本とも +6.012dB");
const dd = [d1.both - d0.both, d1.a - d0.a, d1.b - d0.b];
ok(dd.every((v) => within(v, 5.7, 6.3)) && Math.max(...dd) - Math.min(...dd) < 0.3, "2本とも鳴らしても・14 だけ・16 だけ鳴らしても、つまみの値とほぼ同じだけ大きくなる（残響も一緒に上がる。ミュートやソロで変わらない。3つの差は 0.3dB 以内）", `2本 ${f2(d1.both - d0.both)}dB・14 だけ ${f2(d1.a - d0.a)}dB・16 だけ ${f2(d1.b - d0.b)}dB`);
await setKnob(brassGain, 500);

// ---- G. ミキサーの決まりのスイッチ: 入っていると残響も一緒に下がり、外す（前の決まり）と残響が残る ----
{
  const ruleBox = mix.locator("label.mix-rules input[type=checkbox]");
  s = await saved();
  ok(await ruleBox.isChecked() && s.mixRules === 2, "はじめに開く曲には、ミキサーの新しい決まりが入っている（スイッチが入っていて、曲に mixRules: 2）", `曲の値 ${s.mixRules}`);
  const g0 = await render("g0-bass", BASS);
  await setKnob(bassGain, 1); // -12dB
  const g1 = await render("g1-bass-new", BASS);
  await ruleBox.uncheck();
  s = await saved();
  const g2 = await render("g2-bass-old", BASS);
  const neu = { all: rmsOf(g1) - rmsOf(g0), tail: tailOf(g1) - tailOf(g0) }, old = { all: rmsOf(g2) - rmsOf(g0), tail: tailOf(g2) - tailOf(g0) };
  console.log(`   （余韻の大きさ: 0dB のとき ${tailOf(g0).toFixed(1)}dB）`);
  ok(within(neu.all, -12.2, -11.7) && within(neu.tail, -12.4, -11.6), "決まりが入っているとき: ベースを 1（-12dB）にすると、ベースの音も、曲が終わったあとの余韻（残響）も、約 -12dB", `全体 ${f2(neu.all)}dB・余韻 ${f2(neu.tail)}dB`);
  ok(s.mixRules === 1 && s.tracks[4].gainDb === -12 && old.all > neu.all + 0.3 && old.tail > neu.tail + 1, "スイッチを外すと（前の決まり。曲に mixRules: 1）、同じ -12dB でも、残響が残る（全体で 0.3dB より大きく、余韻で 1dB より大きく、下がり方が小さい）", `全体 ${f2(old.all)}dB・余韻 ${f2(old.tail)}dB`);
  await ruleBox.check();
  await setKnob(bassGain, 500);
  s = await saved();
  const g3 = await part("g3-bass-back", BASS);
  ok(s.mixRules === 2 && !("gainDb" in s.tracks[4]) && Math.abs(g3 - rmsOf(g0)) < 0.05, "スイッチを入れ直して、音量を 500 にもどすと、元の音にもどる", `差 ${f2(g3 - rmsOf(g0))}dB`);
}

// ---- E. 全部のパートを鳴らした曲の中で、パートごとの音をはかる（仕上げの段に入る前の音。自動ミックスと同じ取り出し口） ----
/** 画面が保存した曲を、全部のパートで鳴らし、ベース・ドラム・ブラス・リードの音だけを取り出して、大きさ（平均）を返す。 */
const stems = () => page.evaluate(async () => {
  const s = JSON.parse(localStorage.getItem("sunshine-composer"));
  const key = (t, i) => (i === 4 ? "bass" : [0, 1, 2, 3, 10, 11, 12].includes(i) ? "drums" : i === 13 || i === 15 ? "brass" : i === 16 ? "lead" : undefined);
  const tracks = s.score.tracks.map((t, i) => (key(t, i) ? { ...t, stemKey: key(t, i) } : t));
  const r = await window.__composer.renderStems({ ...s.score, tracks }, s.edition, { wantBus: false, fixedGainDb: 0 });
  return Object.fromEntries(Object.entries(r.analyses).map(([k, a]) => [k, a.rmsDb]));
});
const st0 = await stems();
await setKnob(bassGain, 1);       // -12dB
await setKnob(drumGain, 251);     // -5.988dB
await setKnob(brassGain, 667);    // +6.012dB
s = await saved();
const st1 = await stems();
const dBass = st1.bass - st0.bass, dDrums = st1.drums - st0.drums, dBrass = st1.brass - st0.brass, dLead = st1.lead - st0.lead;
ok(s.tracks[4].gainDb === -12 && Math.abs(dBass - -12) < 0.05 && Math.abs(dDrums - -5.988) < 0.05 && Math.abs(dBrass - 6.012) < 0.05 && Math.abs(dLead) < 0.02,
  "全部のパートを鳴らした曲の中で: ベース -12dB・ドラム -5.988dB・ブラス +6.012dB が、そのとおりに届く（さわっていないリードは変わらない）",
  `ベース ${f2(dBass)}dB・ドラム ${f2(dDrums)}dB・ブラス ${f2(dBrass)}dB・リード ${f2(dLead)}dB`);
await setKnob(drumGain, 500);
await setKnob(brassGain, 500);
await setKnob(bassGain, 500);

// ---- F. 全部のパートを鳴らした音・「書き出す」ボタン ----
const low = "lowpass=f=120", mid = "highpass=f=120,lowpass=f=400", high = "highpass=f=3000";
const e0 = await render("e0-full", null);
const fileA = await exportWav("e0");
await setKnob(bassGain, 1);
s = await saved();
const e1 = await render("e1-full-bass-down", null);
const fileB = await exportWav("e1");
const dLow = rmsOf(e1, low) - rmsOf(e0, low), dMid = rmsOf(e1, mid) - rmsOf(e0, mid), dHigh = rmsOf(e1, high) - rmsOf(e0, high);
ok(s.tracks[4].gainDb === -12 && dLow < -1 && dMid < -1 && Math.abs(dHigh) < 0.5, "全部のパートを鳴らした音（仕上げの段を通ったあと）でも、ベースの音量を 1（-12dB）にすると、低い音（400Hz から下）が減り、高い音（3000Hz から上）はほぼ変わらない", `120Hz から下 ${f2(dLow)}dB・120〜400Hz ${f2(dMid)}dB・3000Hz から上 ${f2(dHigh)}dB`);
const ratio = (f) => rmsOf(f, low) - rmsOf(f, high);
const rawChange = ratio(e1) - ratio(e0), exportChange = ratio(fileB) - ratio(fileA);
ok(exportChange < -1 && Math.abs(exportChange - rawChange) < 0.3, "画面の「書き出す」ボタンの WAV（大きさを自動でそろえる）にも、同じ変化が入る（低い音と高い音の差の変わり方が、上の音と 0.3dB 以内で同じ）", `低い音−高い音の変化: 書き出す ${f2(exportChange)}dB・上の音 ${f2(rawChange)}dB`);
await setKnob(bassGain, 500);
s = await saved();
ok(s.tracks.every((t) => !("gainDb" in t)), "おわり: つまみを全部 500 にもどした（gainDb は残っていない）");

console.log(`\n${fails ? `× ${fails} か所がちがう` : "○ ぜんぶ合格"}（${((Date.now() - t0) / 1000).toFixed(0)} 秒）`);
console.log("errors:", JSON.stringify(errs.slice(0, 5)));
await b.close();
process.exit(fails || errs.length ? 1 : 0);
