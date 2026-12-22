// 作曲ソフトの画面のつまみを、指（本物のタッチの出来事。CDP）で確かめる（docs/sound/composer-knobs.md）。
//   node tools/composer/build.mjs                        … 先に、作曲ソフトを作る
//   node tools/composer/ui-check/knob-touch.mjs          … スマホの幅（390×780）
//   node tools/composer/ui-check/knob-touch.mjs sp <URL> … 別の場所の作曲ソフト
// 確かめること: 指でなぞって回す・なぞっている間はページが流れない・＋を1回たたく／押しつづける・2回たたいて元の値・字の大きさ・2列に並ぶ・はみ出し。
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
const [name = "sp", url = BUILT] = process.argv.slice(2);
const { chromium } = await loadPlaywright();
const b = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required", "--disable-gpu"] });
const ctx = await b.newContext({ viewport: { width: 390, height: 780 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
const page = await ctx.newPage();
const errs = [];
page.on("pageerror", (e) => errs.push("pageerror: " + e.message));
await page.goto(url, { waitUntil: "domcontentloaded", timeout: 900000 });
await page.waitForFunction(() => "__composer" in window && document.querySelectorAll(".kn").length > 0, undefined, { timeout: 900000 });
await page.waitForTimeout(500);
const cdp = await ctx.newCDPSession(page);
let fails = 0;
const ok = (cond, text, extra = "") => { console.log(`${cond ? "○" : "×"} ${text}${extra ? `  ${extra}` : ""}`); if (!cond) fails++; };
const mix = page.locator("section.panel", { hasText: "ミキサー（音を足して" }).first();
const posOf = async (k) => Number(await k.locator(".kn-dial").getAttribute("aria-valuenow"));
const touch = async (type, x, y) => cdp.send("Input.dispatchTouchEvent", { type, touchPoints: type === "touchEnd" ? [] : [{ x, y, id: 1 }] });
const swipe = async (x, y, dx, dy) => {
  await touch("touchStart", x, y);
  for (let i = 1; i <= 10; i++) { await touch("touchMove", x + (dx * i) / 10, y + (dy * i) / 10); await page.waitForTimeout(16); }
  await touch("touchEnd", 0, 0);
  await page.waitForTimeout(150);
};
const tap = async (x, y) => { await touch("touchStart", x, y); await page.waitForTimeout(40); await touch("touchEnd", 0, 0); };

// 1本めの音量のつまみを、画面のまん中あたりに出す
const v1 = mix.locator(".kn").first();
await v1.evaluate((el) => el.scrollIntoView({ block: "center" }));
await page.waitForTimeout(300);
const box = await v1.locator(".kn-dial").boundingBox();
const cx = box.x + box.width / 2, cy = box.y + box.height / 2;
const p0 = await posOf(v1);
const y0 = await page.evaluate(() => window.scrollY);
await swipe(cx, cy, 0, -60);
const p1 = await posOf(v1);
const y1 = await page.evaluate(() => window.scrollY);
ok(p1 === p0 + 120, "つまみを指で上へ 60 ドットなぞると、120 目盛り上がる", `${p0} → ${p1}`);
ok(y1 === y0, "つまみをなぞっている間、ページは流れない", `スクロール ${y0} → ${y1}`);
await swipe(cx, cy, 40, 0);
ok(await posOf(v1) === p1 + 80, "右へ 40 ドットなぞると、80 目盛り上がる", `→ ${await posOf(v1)}`);
// つまみの外（名前の所）をなぞると、ページが流れる
const nameBox = await v1.locator(".kn-name").boundingBox();
await swipe(nameBox.x + nameBox.width / 2, nameBox.y + nameBox.height / 2, 0, -120);
const y2 = await page.evaluate(() => window.scrollY);
ok(y2 > y1 + 60, "つまみの外をなぞると、ふつうにページが流れる", `スクロール ${y1} → ${y2}`);

// ＋を指でたたく
await v1.evaluate((el) => el.scrollIntoView({ block: "center" }));
await page.waitForTimeout(300);
const before = await posOf(v1);
const plus = await v1.locator("button.kn-step").nth(1).boundingBox();
await tap(plus.x + plus.width / 2, plus.y + plus.height / 2);
await page.waitForTimeout(200);
ok(await posOf(v1) === before + 1, "＋を指で1回たたくと、1 だけ上がる（2回分にならない）", `${before} → ${await posOf(v1)}`);
// ＋を指で押しつづける
await touch("touchStart", plus.x + plus.width / 2, plus.y + plus.height / 2);
await page.waitForTimeout(1200);
await touch("touchEnd", 0, 0);
await page.waitForTimeout(200);
const held = await posOf(v1);
ok(held >= before + 8 && held <= before + 22, "＋を指で 1.2 秒押しつづけると、続けて上がる", `${before + 1} → ${held}`);
await page.waitForTimeout(300);
ok(await posOf(v1) === held, "指を放すと止まる");

// 左右の位置: なぞってから、2回たたくと、まん中にもどる
const pan = mix.locator(".kn", { has: page.locator(".kn-name", { hasText: "左右の位置" }) }).first();
await pan.evaluate((el) => el.scrollIntoView({ block: "center" }));
await page.waitForTimeout(300);
const pb = await pan.locator(".kn-dial").boundingBox();
const px = pb.x + pb.width / 2, py = pb.y + pb.height / 2;
await swipe(px, py, 0, -30);
ok(await posOf(pan) === 560, "左右の位置を上へ 30 ドットなぞると 560", `→ ${await posOf(pan)}`);
await tap(px, py); await page.waitForTimeout(120); await tap(px, py);
await page.waitForTimeout(250);
ok(await posOf(pan) === 500, "つまみを指で2回たたくと、まん中（500）にもどる", `→ ${await posOf(pan)}`);
await tap(px, py);
await page.waitForTimeout(600);
ok(await posOf(pan) === 500, "1回たたいただけでは、何も変わらない");

// 数字を打つ欄の字の大きさ（16px より小さいと、iPhone で画面が拡大される）
const fs = await v1.locator("input[type=number]").evaluate((el) => parseFloat(getComputedStyle(el).fontSize));
ok(fs >= 16, "数字を打つ欄の字は 16px 以上", `${fs}px`);
const cols = await mix.locator(".strips").first().evaluate((el) => getComputedStyle(el).gridTemplateColumns.split(" ").length);
ok(cols === 2, "390px 幅のスマホでは、つまみが横に2つ並ぶ", `${cols} 列`);
const over = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
ok(over <= 0, "ページが横にはみ出さない", `はみ出し ${over}px`);

await page.evaluate(() => { const el = [...document.querySelectorAll("section.panel")].find((x) => x.textContent.includes("ミキサー（音を足して")); window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - 10); });
await page.waitForTimeout(300);
await page.screenshot({ path: `${OUT}/${name}-touch.png` });
console.log(`\n${fails ? `× ${fails} か所がちがう` : "○ ぜんぶ合格"}`);
console.log("errors:", JSON.stringify(errs.slice(0, 5)));
await b.close();
process.exit(fails || errs.length ? 1 : 0);
