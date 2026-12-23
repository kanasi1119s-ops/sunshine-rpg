// 作曲ソフトの画面のつまみ（1〜1000）を、実際に操作して確かめる（docs/sound/composer-knobs.md）。
//   node tools/composer/build.mjs                                   … 先に、作曲ソフトを作る
//   node tools/composer/ui-check/knob-act.mjs                       … パソコンの幅（1480×1000）
//   node tools/composer/ui-check/knob-act.mjs sp 390 780 mobile     … スマホの幅（指で使う画面の大きさ）
//   node tools/composer/ui-check/knob-act.mjs pc 1480 1000 "" <URL> … 別の場所の作曲ソフト（開発サーバーなど）
// 確かめること: 音量（dB）のつまみと横棒・弾く強さ・左右の位置・同じ通り道のトラック・エフェクターとアンプのつまみ・開き直し・読み上げ・はみ出し。
// 「エンジンに届く値」は、画面の window.__composer.mixInfo()（鳴らす曲のチャンネルごとのエフェクター）で見る。
// はじめに開く見本の曲（18トラック。ドラム7本・ブラス2本が同じ通り道）の並びに合わせてあるので、見本の曲を変えたら、ここも直す。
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
const [name = "pc", w = "1480", hgt = "1000", mode = "", url = BUILT] = process.argv.slice(2);
const { chromium } = await loadPlaywright();
const b = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required", "--disable-gpu"] });
const mobile = mode === "mobile";
const ctx = await b.newContext({ viewport: { width: Number(w), height: Number(hgt) }, deviceScaleFactor: mobile ? 2 : 1, isMobile: mobile, hasTouch: mobile });
const page = await ctx.newPage();
const errs = [];
page.on("pageerror", (e) => errs.push("pageerror: " + e.message));
page.on("console", (m) => { if (m.type() === "error") errs.push("console: " + m.text().slice(0, 200)); });
await page.goto(url, { waitUntil: "domcontentloaded", timeout: 900000 });
await page.waitForFunction(() => "__composer" in window && document.querySelectorAll(".kn").length > 0, undefined, { timeout: 900000 });
await page.waitForTimeout(500);

let fails = 0;
const ok = (cond, text, extra = "") => { console.log(`${cond ? "○" : "×"} ${text}${extra ? `  ${extra}` : ""}`); if (!cond) fails++; };
const score = () => page.evaluate(() => JSON.parse(localStorage.getItem("sunshine-composer")).score);
const mix = page.locator("section.panel", { hasText: "ミキサー（音を足して" }).first();
const knob = (label) => mix.locator(".kn", { has: page.locator(`.kn-name`, { hasText: label }) }).first();
const posOf = async (k) => Number(await k.locator(".kn-dial").getAttribute("aria-valuenow"));
const valOf = async (k) => (await k.locator(".kn-val").textContent()).trim();
const numOf = async (k) => await k.locator("input[type=number]").inputValue();
const center = async (loc) => { const r = await loc.boundingBox(); return [r.x + r.width / 2, r.y + r.height / 2]; };
const drag = async (k, dx, dy, opts = {}) => {
  const dial = k.locator(".kn-dial");
  await dial.scrollIntoViewIfNeeded();
  const [x, y] = await center(dial);
  if (opts.shift) await page.keyboard.down("Shift");
  await page.mouse.move(x, y); await page.mouse.down();
  await page.mouse.move(x + dx, y + dy, { steps: 8 });
  await page.mouse.up();
  if (opts.shift) await page.keyboard.up("Shift");
};

// ---- 道具: 行ごとの部品・エンジンに届く値 ----
const gainRow = mix.locator(".mix-gain");
const strRow = mix.locator(".mix-strength");
const byName = (row, re) => row.locator(".kn", { has: page.locator(".kn-name", { hasText: re }) }).first();
const rowBar = (i) => page.locator(".tracks .trk").nth(i).locator("input.trk-vol");
const rowPan = (i) => page.locator(".tracks .trk").nth(i).locator("input.trk-pan");
/** 横棒の上の小さな字（名前といまの値）。kind＝"vol" か "pan"。 */
const rowCap = async (i, kind = "vol") => (await page.locator(".tracks .trk").nth(i).locator(`.trk-${kind}-box .cap`).textContent()).trim();
const setRange = async (loc, v) => { await loc.scrollIntoViewIfNeeded(); await loc.focus(); await loc.evaluate((el, value) => { el.value = value; el.dispatchEvent(new Event("input", { bubbles: true })); }, String(v)); };
const typeNum = async (k, v) => { const n = k.locator("input[type=number]"); await n.scrollIntoViewIfNeeded(); await n.fill(String(v)); await n.press("Enter"); };
const mixInfo = () => page.evaluate(() => window.__composer.mixInfo());
/** エンジンが、トラック i のチャンネルにかける増幅（dB）と、エフェクターの並び。 */
const engineOf = async (i) => { const m = await mixInfo(); const chain = m.fx[m.trackChannels[i]] ?? []; const boost = chain.filter((f) => f.type === "boost" && !("level" in f) && !("mix" in f)); return { ch: m.trackChannels[i], gain: boost.length ? boost[boost.length - 1].gain : 0, types: chain.map((f) => f.type) }; };
const near = (a, b, eps = 1e-9) => typeof a === "number" && Math.abs(a - b) < eps;
const DRUMS = [0, 1, 2, 3, 10, 11, 12];
const OTHERS = [4, 5, 6, 7, 8, 9, 13, 14, 15, 16, 17];

// ---- 1. 音量（dB）のつまみ。1本めは、ドラム全体 ----
const v1 = gainRow.locator(".kn").first();
await v1.scrollIntoViewIfNeeded();
{
  const m = await mixInfo();
  const want = [[0, 1, 2, 3, 10, 11, 12], [4], [5], [6], [7], [8], [9], [13, 15], [14], [16], [17]];
  ok(JSON.stringify(m.groups.map((g) => g.tracks)) === JSON.stringify(want), "音量のまとまり: ドラム7本で1つ・ブラス2本（14・16）で1つ・ほかは1本ずつ", JSON.stringify(m.groups.map((g) => g.tracks.map((i) => i + 1))));
  ok(JSON.stringify(m.groups) === JSON.stringify(m.fresh), "画面のまとまりは、数え直したものと同じ");
  const names = await gainRow.locator(".kn-name").allTextContents();
  ok(names.length === want.length && names[0] === "1〜4・11〜13. ドラム" && names.some((n) => /^14・16\. /.test(n)), "音量のつまみは、まとまりごとに1つ（11個）。名前にトラック番号が出る", JSON.stringify(names));
  ok(await mix.locator("button", { hasText: "音量の上乗せ" }).count() === 0, "「音量の上乗せ」のボタンは無くなった（いつも出ている音量のつまみになった）");
}
ok(await posOf(v1) === 500 && await valOf(v1) === "0dB", "はじめ: ドラムの音量は 500＝0dB（そのまま）", `目盛り ${await posOf(v1)}・表示「${await valOf(v1)}」`);
{
  const bars = [];
  for (let i = 0; i < 18; i++) bars.push(await rowBar(i).inputValue());
  ok(bars.every((b) => b === "500"), "はじめ: トラック一覧の音量の横棒は、全部 500", bars.join(","));
}

// 数字を打つ
const num = v1.locator("input[type=number]");
await typeNum(v1, 400);
let s = await score();
ok(await posOf(v1) === 400 && DRUMS.every((i) => near(s.tracks[i].gainDb, -2.405)) && OTHERS.every((i) => !("gainDb" in s.tracks[i])), "数字で 400 と打つと、ドラム7本の gainDb が -2.405 になり（ほかのトラックは変わらない）、保存される", `ドラム ${JSON.stringify(DRUMS.map((i) => s.tracks[i].gainDb))}・表示「${await valOf(v1)}」`);
{
  const bars = [];
  for (let i = 0; i < 18; i++) bars.push(await rowBar(i).inputValue());
  ok(DRUMS.every((i) => bars[i] === "400") && OTHERS.every((i) => bars[i] === "500"), "トラック一覧の横棒: ドラム7本は 400、ほかは 500 のまま", bars.join(","));
  const e0 = await engineOf(0), e4 = await engineOf(4);
  ok(near(e0.gain, -2.405) && e4.gain === 0, "エンジンに届く値: ドラムのチャンネルに -2.405dB の増幅・ベースは増幅なし", `ドラム ${e0.gain}・ベース ${e4.gain}`);
  const caps = [await rowCap(0), await rowCap(12), await rowCap(4), await rowCap(0, "pan")];
  ok(caps[0] === "音量 -2.4dB" && caps[1] === "音量 -2.4dB" && caps[2] === "音量 0dB" && caps[3] === "左右 まん中", "横棒の上に、名前といまの値が出る（スマホでも、何の棒で、いくつかが分かる）", JSON.stringify(caps));
}

// 範囲の外・おかしな字
await typeNum(v1, 5000);
s = await score();
ok(await posOf(v1) === 1000 && await numOf(v1) === "1000" && s.tracks[0].gainDb === 18, "1000 より大きい数字は 1000（+18dB ちょうど）になる", `gainDb ${s.tracks[0].gainDb}`);
await num.fill(""); await num.press("Enter");
ok(await posOf(v1) === 1000 && await numOf(v1) === "1000", "空のまま Enter しても、値は変わらず、数字が元にもどる");
await typeNum(v1, 500);
s = await score();
ok(DRUMS.every((i) => !("gainDb" in s.tracks[i])), "500 にもどすと、gainDb は書かれなくなる（そのまま）", JSON.stringify(DRUMS.map((i) => s.tracks[i].gainDb ?? null)));

// ＋／−
await v1.locator("button.kn-step").nth(1).click();
s = await score();
ok(await posOf(v1) === 501 && near(s.tracks[0].gainDb, 0.036), "＋を1回押すと 501（+0.036dB。1000 段の細かさ）", `gainDb ${s.tracks[0].gainDb}`);
await v1.locator("button.kn-step").nth(0).click(); await v1.locator("button.kn-step").nth(0).click();
ok(await posOf(v1) === 499, "−を2回押すと 499");
// 押しつづける
{
  const [x, y] = await center(v1.locator("button.kn-step").nth(1));
  await page.mouse.move(x, y); await page.mouse.down(); await page.waitForTimeout(1300); await page.mouse.up();
  const p = await posOf(v1);
  ok(p >= 499 + 8 && p <= 499 + 22, "＋を 1.3 秒押しつづけると、続けて上がる（およそ 10〜20 目盛り）", `499 → ${p}`);
  await page.waitForTimeout(300);
  ok(await posOf(v1) === p, "放すと止まる");
}
// なぞる
await typeNum(v1, 500);
await drag(v1, 0, -50);
ok(await posOf(v1) === 600, "つまみを上へ 50 ドットなぞると、100 目盛り上がる（1ドット＝2目盛り）", `→ ${await posOf(v1)}`);
await drag(v1, 30, 0);
ok(await posOf(v1) === 660, "右へ 30 ドットなぞると、60 目盛り上がる", `→ ${await posOf(v1)}`);
await drag(v1, 0, 50, { shift: true });
ok(await posOf(v1) === 650, "Shift を押しながら下へ 50 ドットなぞると、10 目盛りだけ下がる（細かく動く）", `→ ${await posOf(v1)}`);
await drag(v1, 0, 900);
ok(await posOf(v1) === 1, "下へ大きくなぞると、1 で止まる");
s = await score();
ok(s.tracks[0].gainDb === -12, "目盛り 1 は、-12dB（ちょうど）", `gainDb ${s.tracks[0].gainDb}`);
// キーボード
await v1.locator(".kn-dial").focus();
await page.keyboard.press("End");
ok(await posOf(v1) === 1000, "End で 1000");
s = await score();
ok(s.tracks[0].gainDb === 18, "目盛り 1000 は、+18dB（ちょうど）", `gainDb ${s.tracks[0].gainDb}`);
await page.keyboard.press("Home"); await page.keyboard.press("ArrowUp"); await page.keyboard.press("ArrowRight");
ok(await posOf(v1) === 3, "Home で 1、↑ と → で 1 ずつ上がる（3）");
await page.keyboard.press("Shift+ArrowUp");
ok(await posOf(v1) === 13, "Shift＋↑ で 10 上がる（13）");
await page.keyboard.press("PageUp"); await page.keyboard.press("ArrowDown");
ok(await posOf(v1) === 62, "PageUp で 50 上がり、↓ で 1 下がる（62）");
// ホイール（選んでいるときだけ動く）
{
  const [x, y] = await center(v1.locator(".kn-dial"));
  await page.mouse.move(x, y);
  await page.mouse.wheel(0, -100);
  await page.waitForTimeout(100);
  const pWheel = await posOf(v1);
  ok(pWheel === 63, "つまみを選んでいるときは、ホイールで 1 ずつ動く", `→ ${pWheel}`);
  const second = gainRow.locator(".kn").nth(1);
  const before = await posOf(second);
  const [x2, y2] = await center(second.locator(".kn-dial"));
  await page.mouse.move(x2, y2);
  await page.mouse.wheel(0, -100);
  await page.waitForTimeout(100);
  ok(await posOf(second) === before, "選んでいないつまみは、ホイールで動かない（ページを流すのをじゃましない）");
}
// 横棒 → つまみ（スネア＝2本めの横棒を動かすと、ドラム全体が動く）
{
  await setRange(rowBar(1), 302);
  s = await score();
  ok(await posOf(v1) === 302 && DRUMS.every((i) => near(s.tracks[i].gainDb, -4.762)), "スネアの行の横棒を 302 にすると、ドラムのつまみも 302・ドラム7本が -4.762dB", `つまみ ${await posOf(v1)}・gainDb ${s.tracks[1].gainDb}`);
  const bars = [];
  for (const i of DRUMS) bars.push(await rowBar(i).inputValue());
  ok(bars.every((b) => b === "302"), "ドラムのほかの行の横棒も、一緒に 302 になる", bars.join(","));
  const title = await rowBar(1).getAttribute("title");
  ok(/^音量: -4\.76dB（目盛り 302）。ドラム（トラック 1〜4・11〜13）は、まとめて1つの音量です$/.test(title), "横棒に、値・目盛り・一緒に動くトラックの説明が出る", `「${title}」`);
  const t0 = await rowBar(0).getAttribute("title");
  ok(/^音量: -4\.76dB（目盛り 302）/.test(t0), "一緒に動いた行の横棒の説明も、新しい値になる", `「${t0}」`);
  const t4 = await rowBar(4).getAttribute("title");
  ok(t4 === "音量: 0dB（目盛り 500）", "1本だけのまとまり（ベース）の横棒には、一緒に動く説明は出ない", `「${t4}」`);
}
// ダブルクリックで、そのまま（0dB）にもどる
await v1.scrollIntoViewIfNeeded();
await v1.locator(".kn-dial").dblclick();
s = await score();
ok(await posOf(v1) === 500 && DRUMS.every((i) => !("gainDb" in s.tracks[i])) && await rowBar(3).inputValue() === "500" && (await engineOf(0)).gain === 0, "ダブルクリックで 500＝0dB にもどり、gainDb は書かれなくなる（横棒も 500・エンジンの増幅もなし）");

// ---- 1b. 弾く強さ（トラックごと。頭打ちの印） ----
{
  const k = byName(strRow, /^1\. /);
  await k.scrollIntoViewIfNeeded();
  ok(await strRow.locator(".kn").count() === 18, "弾く強さのつまみは、トラックごとに1つ（18個）");
  ok(await posOf(k) === 1000 && /^0\.3 頭打ち$/.test(await valOf(k)), "バスドラム（volume 0.3）は、目盛り 1000・「0.3 頭打ち」と出る", `目盛り ${await posOf(k)}・「${await valOf(k)}」`);
  const hat = byName(strRow, /^3\. /);
  ok(/^0\.12$/.test(await valOf(hat)), "ハイハット（volume 0.12）は、頭打ちの印が出ない", `「${await valOf(hat)}」`);
  // 頭打ちのさかい目（バスドラムは 0.2163。目盛りは 0〜0.3 なので、721 と 722 の間）
  await typeNum(k, 721);
  s = await score();
  const below = { text: await valOf(k), volume: s.tracks[0].volume };
  await typeNum(k, 722);
  s = await score();
  const above = { text: await valOf(k), volume: s.tracks[0].volume };
  ok(!/頭打ち/.test(below.text) && near(below.volume, 0.21622, 1e-5) && /頭打ち/.test(above.text) && near(above.volume, 0.21652, 1e-5), "頭打ちの印は、効かなくなる値（0.2163）から上にだけ出る（721＝0.2162 は印なし・722＝0.2165 は印あり）", JSON.stringify({ below, above }));
  await typeNum(k, 1);
  s = await score();
  ok(s.tracks[0].volume === 0 && await valOf(k) === "0", "目盛り 1 は、volume 0（ちょうど）", `volume ${s.tracks[0].volume}・「${await valOf(k)}」`);
  ok(await rowBar(0).inputValue() === "500" && !("gainDb" in s.tracks[0]), "弾く強さを変えても、音量（dB）の横棒は動かない");
  await typeNum(k, 1000);
  s = await score();
  ok(s.tracks[0].volume === 0.3, "目盛り 1000 で、元の 0.3 にもどる", `volume ${s.tracks[0].volume}`);
}

// ---- 2. 左右の位置（まん中に吸いつく・ダブルクリックで元にもどる） ----
const pan = knob("左右の位置");
await pan.scrollIntoViewIfNeeded();
ok(await posOf(pan) === 500 && await valOf(pan) === "まん中", "左右の位置は、はじめ 500＝まん中");
await drag(pan, 0, -40);
s = await score();
ok(await posOf(pan) === 580 && Math.abs(s.tracks[0].pan - 0.16) < 1e-9 && await valOf(pan) === "右 16", "上へ 40 ドットで 580＝右 16（pan 0.16）", `pan ${s.tracks[0].pan}・表示「${await valOf(pan)}」`);
{
  const panBar = page.locator(".tracks .trk").first().locator("input.trk-pan");
  ok(await panBar.inputValue() === "580" && await rowCap(0, "pan") === "左右 右 16", "トラック一覧の左右の横棒も 580（上の字は「左右 右 16」）", `「${await rowCap(0, "pan")}」`);
}
await pan.locator(".kn-dial").dblclick();
s = await score();
ok(await posOf(pan) === 500 && s.tracks[0].pan === 0, "ダブルクリックで、まん中（pan 0）にもどる", `pan ${s.tracks[0].pan}`);
await pan.scrollIntoViewIfNeeded();
await pan.locator("input[type=number]").fill("1"); await pan.locator("input[type=number]").press("Enter");
s = await score();
ok(s.tracks[0].pan === -1 && await valOf(pan) === "左 100", "目盛り 1 は、いちばん左（pan -1）", `表示「${await valOf(pan)}」`);
await pan.locator(".kn-dial").dblclick();

// ---- 3. 同じ通り道の2本（ブラス 14・16）: 一緒に動く・左右の位置で分かれる・エフェクターを足しても残る ----
{
  const both = () => byName(gainRow, /^14・16\. /);
  await typeNum(both(), 583);
  s = await score();
  ok(near(s.tracks[13].gainDb, 2.988) && near(s.tracks[15].gainDb, 2.988) && !("gainDb" in s.tracks[14]), "ブラス（14・16）のつまみを 583 にすると、2本とも +2.988dB（間の 15 は変わらない）", `14: ${s.tracks[13].gainDb}・16: ${s.tracks[15].gainDb}・「${await valOf(both())}」`);
  ok(await rowBar(13).inputValue() === "583" && await rowBar(15).inputValue() === "583" && await rowBar(14).inputValue() === "500", "トラック一覧の 14 と 16 の横棒が 583 になる（15 は 500 のまま）");
  let a = await engineOf(13), c = await engineOf(15);
  ok(a.ch === c.ch && near(a.gain, 2.988), "エンジン: 14 と 16 は同じチャンネルで、+2.988dB の増幅がかかる", `ch ${a.ch}/${c.ch}・${a.gain}dB`);
  ok(/一緒に動きます/.test(await rowBar(15).getAttribute("title")), "16 の横棒の説明に「一緒に動きます」と出る", `「${await rowBar(15).getAttribute("title")}」`);

  // 16 の左右の位置を変えると、別の通り道になる（それぞれ、いまの音量を持ったまま分かれる）
  await setRange(rowPan(15), 600);
  await page.waitForTimeout(600);
  s = await score();
  let names = await gainRow.locator(".kn-name").allTextContents();
  ok(near(s.tracks[15].pan, 0.2) && names.some((n) => /^14\. /.test(n)) && names.some((n) => /^16\. /.test(n)) && !names.some((n) => /^14・16\. /.test(n)), "16 の左右の位置を 600（右 20）にすると、音量のつまみが 14 と 16 に分かれる", JSON.stringify(names));
  ok(await posOf(byName(gainRow, /^14\. /)) === 583 && await posOf(byName(gainRow, /^16\. /)) === 583, "分かれた2つのつまみは、どちらも 583（音量は変わらない）");
  a = await engineOf(13); c = await engineOf(15);
  let m = await mixInfo();
  ok(a.ch !== c.ch && near(a.gain, 2.988) && near(c.gain, 2.988) && JSON.stringify(m.groups) === JSON.stringify(m.fresh), "エンジン: 14 と 16 は別のチャンネルになり、どちらも +2.988dB", `ch ${a.ch}/${c.ch}`);
  ok(!/一緒に動きます/.test(await rowBar(15).getAttribute("title")), "16 の横棒の説明から「一緒に動きます」が消える", `「${await rowBar(15).getAttribute("title")}」`);
  await typeNum(byName(gainRow, /^16\. /), 400);
  s = await score();
  ok(near(s.tracks[15].gainDb, -2.405) && near(s.tracks[13].gainDb, 2.988) && await rowBar(13).inputValue() === "583" && await rowBar(15).inputValue() === "400", "分かれたあとは、16 だけを 400（-2.405dB）にできる（14 は +2.988dB のまま）");

  // 左右の位置をもどすと、また1つになる。エンジンは、後ろのトラック（16）の値を使うので、つまみも横棒もその値になる
  await setRange(rowPan(15), 500);
  await page.waitForTimeout(600);
  names = await gainRow.locator(".kn-name").allTextContents();
  a = await engineOf(13);
  ok(names.some((n) => /^14・16\. /.test(n)) && await posOf(both()) === 400 && near(a.gain, -2.405) && await rowBar(13).inputValue() === "400" && await rowBar(15).inputValue() === "400", "左右の位置をもどすと、また1つのつまみになる。値は、エンジンが実際に使う値（後ろの 16 の -2.405dB）を出す", `つまみ ${await posOf(both())}・エンジン ${a.gain}dB`);
  await typeNum(both(), 583);
  s = await score();
  ok(near(s.tracks[13].gainDb, 2.988) && near(s.tracks[15].gainDb, 2.988), "1つになったつまみを 583 にすると、また2本とも +2.988dB");

  // 14 にエフェクターを足しても、音量はそのまま（書き手が 14 に変わる）
  await page.locator(".tracks .trk").nth(13).locator(".nm").click();
  await page.waitForTimeout(200);
  await mix.locator("button", { hasText: /^＋ ディレイ$/ }).click();
  s = await score();
  a = await engineOf(15);
  ok(JSON.stringify(s.tracks[13].fx) === JSON.stringify([{ type: "delay", mix: 0.25 }]) && near(s.tracks[13].gainDb, 2.988) && !("gainDb" in s.tracks[15]), "14 にディレイを足すと、音量は 14 が持つ（16 からは消える。16 に残すと、エンジンが 14 のディレイを外してしまうため）", `14: ${s.tracks[13].gainDb}・16: ${s.tracks[15].gainDb ?? "なし"}`);
  ok(JSON.stringify(a.types) === JSON.stringify(["delay", "boost"]) && near(a.gain, 2.988) && await posOf(both()) === 583, "エンジン: チャンネルに ディレイ → +2.988dB の増幅 がかかる。つまみは 583 のまま", JSON.stringify(a));
  await typeNum(both(), 700);
  s = await score();
  a = await engineOf(15);
  ok(near(s.tracks[13].gainDb, 7.2) && !("gainDb" in s.tracks[15]) && near(a.gain, 7.2) && JSON.stringify(a.types) === JSON.stringify(["delay", "boost"]), "その状態でつまみを 700（+7.2dB）にしても、ディレイは外れない", JSON.stringify(a));
  // ディレイを外すと、音量は2本にもどる
  await mix.locator("button", { hasText: /^✓ ディレイ$/ }).click();
  s = await score();
  a = await engineOf(13);
  ok(!s.tracks[13].fx && near(s.tracks[13].gainDb, 7.2) && near(s.tracks[15].gainDb, 7.2) && JSON.stringify(a.types) === JSON.stringify(["boost"]) && await posOf(both()) === 700, "ディレイを外すと、音量は2本とも持つ形にもどる（つまみは 700 のまま）", JSON.stringify(a));
  await both().locator(".kn-dial").dblclick();
  s = await score();
  ok(!("gainDb" in s.tracks[13]) && !("gainDb" in s.tracks[15]) && (await engineOf(13)).types.length === 0, "ダブルクリックで、2本とも gainDb が消える");
  // 1本めのトラックを選び直す（このあとの確認は、1本めのトラックで行う）
  await page.locator(".tracks .trk").nth(0).locator(".nm").click();
  await page.waitForTimeout(200);
}

// ---- 4. エフェクター（ディレイ: つまみが全部出る。既定はエンジンの値） ----
await mix.locator("button", { hasText: /^＋ ディレイ$/ }).click();
const group = mix.locator(".fxgroup", { has: page.locator(".fxname", { hasText: /^ディレイ$/ }) });
const names = await group.locator(".kn-name").allTextContents();
ok(JSON.stringify(names) === JSON.stringify(["量", "間隔", "くり返し", "明るさ"]), "ディレイを足すと、量・間隔・くり返し・明るさ の4つのつまみが出る", JSON.stringify(names));
s = await score();
ok(JSON.stringify(s.tracks[0].fx) === JSON.stringify([{ type: "delay", mix: 0.25 }]), "足しただけでは、曲には {type, mix} だけが書かれる（ほかはエンジンの既定のまま）", JSON.stringify(s.tracks[0].fx));
const gk = (label) => group.locator(".kn", { has: page.locator(".kn-name", { hasText: new RegExp(`^${label}$`) }) });
ok(await valOf(gk("間隔")) === "375ms" && await valOf(gk("くり返し")) === "0.35" && await valOf(gk("明るさ")) === "3500Hz" && await valOf(gk("量")) === "0.25", "つまみの表示は、エンジンの既定の値（間隔 375ms・くり返し 0.35・明るさ 3500Hz・量 0.25）", `${await valOf(gk("間隔"))}・${await valOf(gk("くり返し"))}・${await valOf(gk("明るさ"))}・${await valOf(gk("量"))}`);
const msPos = await posOf(gk("間隔"));
await gk("間隔").locator("button.kn-step").nth(1).click();
s = await score();
ok(await posOf(gk("間隔")) === msPos + 1 && typeof s.tracks[0].fx[0].ms === "number" && s.tracks[0].fx[0].ms > 375 && s.tracks[0].fx[0].ms < 378, "間隔を＋1 すると、曲に ms が書かれる（375 の少し上）", `ms ${s.tracks[0].fx[0].ms}・「${await valOf(gk("間隔"))}」`);
await gk("間隔").locator(".kn-dial").dblclick();
s = await score();
ok(!("ms" in s.tracks[0].fx[0]) && await valOf(gk("間隔")) === "375ms", "ダブルクリックで元にもどすと、ms は書かれなくなる（エンジンの既定にもどる）", JSON.stringify(s.tracks[0].fx));
await gk("量").locator("input[type=number]").fill("1000"); await gk("量").locator("input[type=number]").press("Enter");
s = await score();
ok(s.tracks[0].fx[0].mix === 1, "量を 1000 にすると mix 1");
await gk("量").locator(".kn-dial").dblclick();
s = await score();
ok(s.tracks[0].fx[0].mix === 0.25, "量をダブルクリックで 0.25 にもどす");

// ホール（0＝使わない のつまみ）
await mix.locator("button", { hasText: /^＋ ホール$/ }).click();
const hall = mix.locator(".fxgroup", { has: page.locator(".fxname", { hasText: /^ホール$/ }) });
const hk = (label) => hall.locator(".kn", { has: page.locator(".kn-name", { hasText: new RegExp(`^${label}$`) }) });
ok(JSON.stringify(await hall.locator(".kn-name").allTextContents()) === JSON.stringify(["量", "広さ", "明るさ", "始まりの遅れ", "低音は響かせない"]), "ホールは 量・広さ・明るさ・始まりの遅れ・低音は響かせない の5つ");
await hk("始まりの遅れ").locator("input[type=number]").fill("251"); await hk("始まりの遅れ").locator("input[type=number]").press("Enter");
s = await score();
const hallSpec = () => s.tracks[0].fx.find((f) => f.type === "reverb");
ok(Math.abs(hallSpec().predelay - 30.03) < 1e-9, "始まりの遅れを 251 にすると predelay 30.03ms", `predelay ${hallSpec().predelay}`);
await hk("始まりの遅れ").locator("input[type=number]").fill("1"); await hk("始まりの遅れ").locator("input[type=number]").press("Enter");
s = await score();
ok(!("predelay" in hallSpec()), "1（＝0ms）にもどすと、predelay は書かれなくなる（0＝使わない）", JSON.stringify(hallSpec()));
ok(await posOf(hk("広さ")) === 500 && await valOf(hk("広さ")) === "1倍", "広さは、はじめ 500＝1倍");

// ビットクラッシャー（整数にそろう）
await mix.locator("button", { hasText: /^＋ ビットクラッシャー$/ }).click();
const bc = mix.locator(".fxgroup", { has: page.locator(".fxname", { hasText: /^ビットクラッシャー$/ }) }).locator(".kn", { has: page.locator(".kn-name", { hasText: /^ビット数$/ }) });
ok(await valOf(bc) === "6", "ビット数は、はじめ 6（エンジンの既定。これまでの画面は 8 と出ていた）");
await bc.locator("input[type=number]").fill("777"); await bc.locator("input[type=number]").press("Enter");
s = await score();
ok(s.tracks[0].fx.find((f) => f.type === "bitcrusher").bits === 10, "ビット数は整数にそろう（目盛り 777 → 10）", `bits ${s.tracks[0].fx.find((f) => f.type === "bitcrusher").bits}`);

// ---- 5. 「音づくり（アンプ）」のつまみと、ミキサーの同じつまみ ----
const amp = page.locator("section.panel", { hasText: "音づくり（アンプ）" }).first();
const ak = (label) => amp.locator(".kn", { has: page.locator(".kn-name", { hasText: label }) }).first();
await amp.scrollIntoViewIfNeeded();
ok(await amp.locator(".kn").count() >= 3, "「音づくり」にも、歪み・明るさ・出力のつまみがある", `${await amp.locator(".kn").count()} 個`);
await ak("歪みの深さ").locator("input[type=number]").fill("750"); await ak("歪みの深さ").locator("input[type=number]").press("Enter");
s = await score();
ok(s.tracks[0].amp && s.tracks[0].amp.drive === 1.5, "歪みの深さを 750 にすると drive 1.5", JSON.stringify(s.tracks[0].amp));
ok(await mix.locator("button", { hasText: /^✓ 歪み$/ }).count() === 1 && await posOf(knob("歪み")) === 750, "「音づくり」で歪みを決めると、ミキサーにも同じつまみ（750）が出て、ボタンが「✓ 歪み」になる");
await ak("歪みの深さ").scrollIntoViewIfNeeded();
await ak("歪みの深さ").locator(".kn-dial").dblclick();
s = await score();
ok(!s.tracks[0].amp || s.tracks[0].amp.drive === undefined, "ダブルクリックで元にもどすと、drive は書かれなくなる", JSON.stringify(s.tracks[0].amp ?? null));
ok(await mix.locator("button", { hasText: /^＋ 歪み$/ }).count() === 1, "ミキサーのボタンも「＋ 歪み」にもどる");
// ミキサーで歪みを足す → 両方が同じ値
await mix.locator("button", { hasText: /^＋ 歪み$/ }).click();
const md = knob("歪み");
await md.locator("input[type=number]").fill("900"); await md.locator("input[type=number]").press("Enter");
s = await score();
ok(s.tracks[0].amp.drive === 1.8 && await posOf(ak("歪みの深さ")) === 900, "ミキサーで歪みを 900 にすると、drive 1.8 になり、「音づくり」のつまみも 900 になる", `drive ${s.tracks[0].amp.drive}・音づくり ${await posOf(ak("歪みの深さ"))}`);
await ak("歪みの深さ").scrollIntoViewIfNeeded();
await ak("歪みの深さ").locator("input[type=number]").fill("600"); await ak("歪みの深さ").locator("input[type=number]").press("Enter");
ok(await posOf(knob("歪み")) === 600, "「音づくり」で 600 にすると、ミキサーのつまみも 600 になる", `ミキサー ${await posOf(knob("歪み"))}`);

// ---- 5b. バスドラムにエフェクターがある状態で、ドラムの音量を変える ----
{
  await typeNum(v1, 583);
  s = await score();
  const e = await engineOf(1);
  ok(near(s.tracks[0].gainDb, 2.988) && [1, 2, 3, 10, 11, 12].every((i) => !("gainDb" in s.tracks[i])), "バスドラムにエフェクターがあるとき、ドラムの音量は、バスドラムのトラックが持つ", JSON.stringify(DRUMS.map((i) => s.tracks[i].gainDb ?? null)));
  ok(near(e.gain, 2.988) && e.types[e.types.length - 1] === "boost" && e.types.length === s.tracks[0].fx.length + 1, "エンジン: ドラムのチャンネルに、バスドラムのエフェクターの全部 → +2.988dB の増幅 がかかる", JSON.stringify(e.types));
  ok(await rowBar(12).inputValue() === "583", "タム（13）の横棒も 583");
}

// ---- 5c. 保存して開き直しても、同じ位置にもどる ----
{
  await typeNum(byName(gainRow, /^5\. /), 444);
  await typeNum(byName(strRow, /^5\. /), 333);
  const before = await score();
  await page.reload({ waitUntil: "domcontentloaded" });
  await page.waitForFunction(() => "__composer" in window && document.querySelectorAll(".kn").length > 0, undefined, { timeout: 900000 });
  await page.waitForTimeout(500);
  const g5 = byName(gainRow, /^5\. /), s5 = byName(strRow, /^5\. /);
  await g5.scrollIntoViewIfNeeded();
  ok(await posOf(g5) === 444 && await posOf(v1) === 583 && await rowBar(4).inputValue() === "444" && await rowBar(0).inputValue() === "583", "開き直しても、ベースの音量 444・ドラムの音量 583（つまみも横棒も）", `ベース ${await posOf(g5)}・ドラム ${await posOf(v1)}`);
  ok(near(before.tracks[4].volume, (332 / 999) * 0.3, 1e-5) && await valOf(s5) === String(before.tracks[4].volume), "開き直しても、ベースの弾く強さは同じ値（volume が 0.3 より小さくなったので、つまみの上の端は 0.25 にもどる）", `volume ${before.tracks[4].volume}・目盛り ${await posOf(s5)}・「${await valOf(s5)}」`);
  await v1.locator(".kn-dial").dblclick();
  await g5.locator(".kn-dial").dblclick();
  s = await score();
  ok(s.tracks.every((t) => !("gainDb" in t)), "ダブルクリックで、どちらも 0dB にもどす（gainDb は、どのトラックにも残らない）");
}

// ---- 5d. ミキサーの決まりのスイッチ（音量を動かしたら、残響も一緒に動かす。2026-12-24） ----
{
  const reopen = async () => {
    await page.reload({ waitUntil: "domcontentloaded" });
    await page.waitForFunction(() => "__composer" in window && document.querySelectorAll(".kn").length > 0, undefined, { timeout: 900000 });
    await page.waitForTimeout(500);
  };
  const box = mix.locator("label.mix-rules input[type=checkbox]");
  const note = async () => (await mix.locator("label.mix-rules").textContent()).replace(/\s+/g, " ").trim();
  const g5 = byName(gainRow, /^5\. /);
  await box.scrollIntoViewIfNeeded();
  s = await score();
  let m = await mixInfo();
  ok(await box.count() === 1 && await box.isChecked() && s.mixRules === 2 && m.mixRules === 2, "はじめに開く曲には、ミキサーの新しい決まりが入っている（スイッチが入っていて、曲に mixRules: 2）", `曲の値 ${s.mixRules}`);
  ok(m.change.sends === 0 && Object.keys(m.synthGainDb).length === 0, "音量をどこも動かしていないあいだは、決まりを入れても音が変わる所は無い（シンセの中の音量は、どれもそのまま）", JSON.stringify(m.change));
  ok(/^音量を動かしたら、残響も一緒に動かす/.test(await note()) && /入っています/.test(await note()) && !/外すと/.test(await note()), "スイッチの横に、名前と「入っています」の説明が出る", (await note()).slice(0, 60));
  // ベースの音量を動かす → エンジンに届く値: 増幅（アンプのあと）と、シンセの中の音量が、同じ dB
  await typeNum(g5, 301);
  m = await mixInfo();
  const ch = m.trackChannels[4];
  let e4 = await engineOf(4);
  ok(near(e4.gain, -4.786) && near(m.synthGainDb[ch], -4.786) && Object.keys(m.synthGainDb).length === 1, "決まりが入っているとき: ベースの音量 301（-4.786dB）は、増幅と、シンセの中の音量（残響にも効く）の両方に入る", `増幅 ${e4.gain}・シンセ ${JSON.stringify(m.synthGainDb)}`);
  ok(/外すと、前の決まりにもどります（音量を動かしてある 1 か所で、残響の量が変わります）/.test(await note()), "音量を動かしたあとは、説明に「外すと、前の決まりにもどります」と、残響の量が変わる所の数が出る", (await note()).slice(-60));
  // 外す
  await box.uncheck();
  s = await score();
  m = await mixInfo();
  e4 = await engineOf(4);
  ok(!(await box.isChecked()) && s.mixRules === 1 && near(e4.gain, -4.786) && Object.keys(m.synthGainDb).length === 0 && Object.keys(m.layerOf).length === 0, "外すと、曲に mixRules: 1 と書かれ、シンセの中の音量は動かさない（前の決まり。増幅は -4.786dB のまま）", `曲の値 ${s.mixRules}・シンセ ${JSON.stringify(m.synthGainDb)}`);
  ok(/入っていません（前の決まり/.test(await note()) && /入れると、音量を動かしてある 1 か所で、残響の量が変わります/.test(await note()) && /入れないままがおすすめ/.test(await note()), "外したときの説明: 「入っていません（前の決まり）」「入れると、…1 か所で、残響の量が変わります」「入れないままがおすすめ」", (await note()).slice(0, 90));
  ok(await posOf(g5) === 301 && await rowBar(4).inputValue() === "301", "スイッチを動かしても、音量のつまみと横棒は、そのまま（301）");
  // 開き直しても、外したまま（自分で外した曲には、勝手に入れない）
  await reopen();
  ok(!(await box.isChecked()) && (await mixInfo()).mixRules === 1, "開き直しても、外したまま");
  // 入れ直す
  await box.check();
  s = await score();
  m = await mixInfo();
  ok(await box.isChecked() && s.mixRules === 2 && near(m.synthGainDb[m.trackChannels[4]], -4.786), "入れ直すと、曲に mixRules: 2 と書かれ、シンセの中の音量に -4.786dB が入る");
  // 音量を元にもどすと、どちらでも音が変わらない曲になる
  await g5.locator(".kn-dial").dblclick();
  await box.uncheck();
  ok(/入っていません。入れても、いまの音は変わりません/.test(await note()), "音量をどこも動かしていない曲で外したときの説明: 「入れても、いまの音は変わりません」", (await note()).slice(0, 80));
  // 前に作った曲（決まりを書いていない曲）を開く: 音量を動かしてある曲には、入れない。動かしていない曲には、入れる
  await page.evaluate(() => { const d = JSON.parse(localStorage.getItem("sunshine-composer")); delete d.score.mixRules; d.score.tracks[4].gainDb = -6; localStorage.setItem("sunshine-composer", JSON.stringify(d)); });
  await reopen();
  m = await mixInfo();
  ok(!(await box.isChecked()) && m.mixRules === undefined && m.change.sends === 1 && Object.keys(m.synthGainDb).length === 0, "決まりを書いていない曲で、音量を動かしてあるもの（前に仕上げた曲）は、開いても、前の決まりのまま（スイッチは外れている）", `曲の値 ${m.mixRules}・変わる所 ${JSON.stringify(m.change)}`);
  ok(await posOf(g5) === 251 && await valOf(g5) === "-6dB" && /入っていません（前の決まり/.test(await note()), "その曲のベースの音量は 251（-6dB）と出て、説明は「入っていません（前の決まり）」", `目盛り ${await posOf(g5)}・表示「${await valOf(g5)}」`);
  await page.evaluate(() => { const d = JSON.parse(localStorage.getItem("sunshine-composer")); delete d.score.mixRules; for (const t of d.score.tracks) delete t.gainDb; localStorage.setItem("sunshine-composer", JSON.stringify(d)); });
  await reopen();
  m = await mixInfo();
  ok(await box.isChecked() && m.mixRules === 2, "決まりを書いていない曲で、音量をどこも動かしていないものは、開いたときに、新しい決まりが入る（音は変わらない）", `曲の値 ${m.mixRules}`);
  // 何か動かして保存させ、もどしておく（このあとの確かめのため）
  await typeNum(g5, 501); await typeNum(g5, 500);
  s = await score();
  ok(s.mixRules === 2 && s.tracks.every((t) => !("gainDb" in t)), "もどす: 決まりは入ったまま・音量は全部 0dB");
}

// ---- 6. 読み上げ用の情報・画面のはみ出し ----
{
  const dial = v1.locator(".kn-dial");
  const a = await dial.evaluate((el) => ({ role: el.getAttribute("role"), min: el.getAttribute("aria-valuemin"), max: el.getAttribute("aria-valuemax"), now: el.getAttribute("aria-valuenow"), text: el.getAttribute("aria-valuetext"), label: el.getAttribute("aria-label") }));
  ok(a.role === "slider" && a.min === "1" && a.max === "1000" && /目盛り \d+/.test(a.text) && a.label.length > 0, "つまみは、読み上げソフト向けに role=slider・1〜1000・値の文字を持つ", JSON.stringify(a));
}
const over = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
ok(over <= 0, "ページが横にはみ出さない", `はみ出し ${over}px`);
const sizes = await mix.locator(".kn").first().evaluate((el) => { const r = el.getBoundingClientRect(); const b = el.querySelector("button.kn-step").getBoundingClientRect(); const d = el.querySelector(".kn-dial").getBoundingClientRect(); return { strip: [Math.round(r.width), Math.round(r.height)], button: [Math.round(b.width), Math.round(b.height)], dial: [Math.round(d.width), Math.round(d.height)] }; });
ok(sizes.button[0] >= 24 && sizes.button[1] >= 24 && sizes.dial[0] >= 56, "＋／−は 24px 以上、つまみは 56px 以上（指で押せる大きさ）", JSON.stringify(sizes));

await mix.scrollIntoViewIfNeeded();
await page.evaluate(() => { const el = [...document.querySelectorAll("section.panel")].find((x) => x.textContent.includes("ミキサー（音を足して")); window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - 70); });
await page.waitForTimeout(300);
await page.screenshot({ path: `${OUT}/${name}-after.png`, fullPage: false });
console.log(`\n${fails ? `× ${fails} か所がちがう` : "○ ぜんぶ合格"}（画面の写真: ${OUT}/${name}-after.png）`);
console.log("errors:", JSON.stringify(errs.slice(0, 8)));
await b.close();
process.exit(fails || errs.length ? 1 : 0);
