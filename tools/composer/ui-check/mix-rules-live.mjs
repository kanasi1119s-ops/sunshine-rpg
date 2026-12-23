// ミキサーの新しい決まり（曲の mixRules: 2）が、作曲ソフトの「再生ボタン」で鳴らす音にも効いているかを確かめる（docs/sound/composer-knobs.md の 8）。
//   node tools/composer/build.mjs                        … 先に、作曲ソフトを作る
//   node tools/composer/ui-check/mix-rules-live.mjs      … 約4分
// 書き出し（mix-rules-audio.mjs）とちがい、その場で鳴らす音を、スピーカーへ出る手前で横から聞いて、大きさをはかる。
// パート1つだけの小さな曲（4分音符が続く。頭の一撃なし）を、画面が自動で開く場所（ブラウザの保存）に置いて開き、はじめから4秒ぶん鳴らす。
//   スイッチが入っているとき: 音量のつまみを 1（-12dB）にすると、約 -12dB 下がる
//   スイッチを外したとき（前の決まり）: 同じ -12dB でも、残響（と重ねの音）が残って、下がり方が小さい
// その場で鳴らす音は、鳴りはじめの時刻が毎回少しずれるので、同じ設定で2回はかって、差が小さいことも見る。
import { dirname, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { loadPlaywright } from "../song-lib.mjs";
const HERE = dirname(fileURLToPath(import.meta.url));
const url = process.argv[2] ?? pathToFileURL(resolve(HERE, "../../../dist-composer/index.html")).href;
const { chromium } = await loadPlaywright();
const browser = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required", "--disable-gpu"] });
const page = await browser.newPage({ viewport: { width: 1480, height: 1000 } });
const errs = [];
page.on("pageerror", (e) => errs.push("pageerror: " + e.message));
// スピーカー（出口）につながる音を、横から聞く部品を足す（音は変えない）
await page.addInitScript(() => {
  const orig = AudioNode.prototype.connect;
  window.__tap = { sum: 0, n: 0 };
  AudioNode.prototype.connect = function (dest, ...rest) {
    if (dest instanceof AudioDestinationNode && !(this.context instanceof OfflineAudioContext)) {
      const ctx = this.context;
      if (!ctx.__tapNode) {
        const sp = ctx.createScriptProcessor(4096, 2, 1);
        const mute = ctx.createGain();
        mute.gain.value = 0;
        sp.onaudioprocess = (e) => {
          const l = e.inputBuffer.getChannelData(0), r = e.inputBuffer.getChannelData(1);
          let s = 0;
          for (let i = 0; i < l.length; i++) { const m = (l[i] + r[i]) / 2; s += m * m; }
          window.__tap.sum += s;
          window.__tap.n += l.length;
        };
        orig.call(sp, mute);
        orig.call(mute, dest);
        ctx.__tapNode = sp;
      }
      orig.call(this, ctx.__tapNode);
    }
    return orig.call(this, dest, ...rest);
  };
});
const t0 = Date.now();
let fails = 0;
const ok = (cond, text, extra = "") => { console.log(`${cond ? "○" : "×"} ${text}${extra ? `  ${extra}` : ""}`); if (!cond) fails++; };
const f2 = (v) => (v >= 0 ? "+" : "") + v.toFixed(2);
const mix = page.locator("section.panel", { hasText: "ミキサー（音を足して" }).first();
const playBtn = page.locator('button[aria-label="再生（はじめから）"]'), stopBtn = page.locator('button[aria-label="停止"]');
const ruleBox = mix.locator("label.mix-rules input[type=checkbox]");
const setKnob = async (k, value) => { const n = k.locator("input[type=number]"); await n.scrollIntoViewIfNeeded(); await n.fill(String(value)); await n.press("Enter"); };
const N = (note, durationBeats) => ({ note, durationBeats });
/** パート1つだけの曲を、画面が自動で開く場所に置いて、開き直す。1回鳴らして、録音音源で鳴らせるようになるのを待つ。 */
const open = async (instrument, note) => {
  const score = { tempoBpm: 120, loop: true, opening: false, mixRules: 2, tracks: [{ waveform: "sawtooth", instrument, volume: 0.15, human: 0, noRestrike: true, notes: Array.from({ length: 16 }, () => N(note, 1)) }] };
  await page.goto(url, { waitUntil: "domcontentloaded", timeout: 900000 });
  await page.evaluate((sc) => localStorage.setItem("sunshine-composer", JSON.stringify({ name: "試し", edition: "real", score: sc })), score);
  await page.reload({ waitUntil: "domcontentloaded", timeout: 900000 });
  await page.waitForFunction(() => "__composer" in window && document.querySelectorAll(".kn").length > 0, undefined, { timeout: 900000 });
  await page.waitForTimeout(1000);
  await playBtn.click();
  await page.waitForFunction(() => window.__composer.liveReady(), undefined, { timeout: 300000 });
  // 録音音源に切りかわって、追加の音源（エレピなど）を読み終わるまで、少し鳴らしておく
  await page.waitForTimeout(6000);
  await stopBtn.click();
};
/** はじめから4秒ぶん鳴らして、出口の音の大きさ（dB）をはかる。前の音の余韻が消えるのを待ってから鳴らす。 */
const level = async () => {
  await stopBtn.click();
  await page.waitForTimeout(2500);
  await page.evaluate(() => { window.__tap.sum = 0; window.__tap.n = 0; });
  await playBtn.click();
  await page.waitForTimeout(4000);
  const t = await page.evaluate(() => ({ ...window.__tap }));
  await stopBtn.click();
  return t.n ? 10 * Math.log10(t.sum / t.n + 1e-14) : -140;
};
/** 2回はかって、平均と、2回の差を返す。 */
const level2 = async () => { const a = await level(), b = await level(); return { db: (a + b) / 2, spread: Math.abs(a - b) }; };

for (const [name, instrument, note, minGap] of [["キーボード（重ねの音がある）", "keys", "C4", 1.5], ["ストリングス", "strings", "C4", 1.5], ["ベース", "bass", "E2", 0.7]]) {
  await open(instrument, note);
  const knob = mix.locator(".mix-gain .kn").first();
  const info = await page.evaluate(() => { const m = window.__composer.mixInfo(); return { rules: m.mixRules, ready: window.__composer.liveReady() }; });
  ok(info.rules === 2 && info.ready && await ruleBox.isChecked(), `${name}: 曲を開いた（決まりが入っている・録音音源で鳴らせる）`);
  const base = await level2();
  await setKnob(knob, 1); // -12dB
  const neu = await level2();
  await ruleBox.uncheck();
  const old = await level2();
  await ruleBox.check();
  await setKnob(knob, 500);
  const back = await level2();
  const dn = neu.db - base.db, dold = old.db - base.db;
  console.log(`   ${name}: 0dB のとき ${base.db.toFixed(2)}dB（2回の差 ${base.spread.toFixed(2)}）・-12dB 新 ${neu.db.toFixed(2)}（${neu.spread.toFixed(2)}）・-12dB 前 ${old.db.toFixed(2)}（${old.spread.toFixed(2)}）・もどす ${back.db.toFixed(2)}（${back.spread.toFixed(2)}）`);
  ok(base.db > -70 && Math.max(base.spread, neu.spread, old.spread, back.spread) < 0.8, `${name}: 音が鳴っていて、同じ設定で2回はかった差が 0.8dB より小さい`, `いちばん大きい差 ${Math.max(base.spread, neu.spread, old.spread, back.spread).toFixed(2)}dB`);
  ok(dn > -12.6 && dn < -11.4, `${name}: スイッチが入っているとき、音量を 1（-12dB）にすると、再生の音が約 -12dB 下がる`, `${f2(dn)}dB`);
  ok(dold > dn + minGap, `${name}: スイッチを外すと（前の決まり）、同じ -12dB でも、残響${instrument === "keys" ? "と重ねの音" : ""}が残って、下がり方が ${minGap}dB より大きく小さい`, `前 ${f2(dold)}dB・新 ${f2(dn)}dB`);
  ok(Math.abs(back.db - base.db) < 0.5, `${name}: スイッチを入れ直して、音量を 500 にもどすと、元の大きさにもどる`, `差 ${f2(back.db - base.db)}dB`);
}

console.log(`\n${fails ? `× ${fails} か所がちがう` : "○ ぜんぶ合格"}（${((Date.now() - t0) / 1000).toFixed(0)} 秒）`);
console.log("errors:", JSON.stringify(errs.slice(0, 5)));
await browser.close();
process.exit(fails || errs.length ? 1 : 0);
