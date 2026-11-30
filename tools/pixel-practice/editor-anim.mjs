// ドット絵エディタ（tools/pixel-editor/index.html）で、動くドット絵（レイヤー2枚×複数フレーム）を組み立てる。
// 使い方: node tools/pixel-practice/editor-anim.mjs <anim.json> <出力フォルダ>
//   anim.json: { "palette": ["#rrggbb", ...], "bg": [[色番号...], ...], "frames": [[[色番号 or -1 ...], ...], ...], "dur": 100,
//                "names": ["動かない所", "動く所"] }
//     bg     … 全フレームで同じ下のレイヤー（動かない所）
//     frames … 上のレイヤー（動く所）。-1 は透明
// エディタでやること: パレットを作る → 下のレイヤーに bg を読み込む → レイヤーを足して 1フレーム目を読み込む →
//   「フレームを複製」→ 上のレイヤーに次のフレームを読み込む、をくり返す → 各フレームの長さを決める。
// 出力: <出力>/project.json（エディタの「作品を保存」の中身。エディタの「作品を開く」で開ける）、<出力>/anim.gif（エディタのGIF書き出し・1倍）、
//       <出力>/rows/NN.txt（エディタが書き出した、レイヤーを重ねた各フレームの配列）。最後に「食い違い」を数えて表示する。
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
import { chromium } from "playwright-core";
const [inPath, outDir] = process.argv.slice(2);
const A = JSON.parse(fs.readFileSync(inPath, "utf8"));
const H = A.bg.length, W = A.bg[0].length, N = A.frames.length;
fs.mkdirSync(path.join(outDir, "rows"), { recursive: true });
const browser = await chromium.launch({ executablePath: "/opt/pw-browsers/chromium" });
const p = await (await browser.newContext({ viewport: { width: 1600, height: 1400 } })).newPage();
await p.route(/fonts\./, (r) => r.abort());
await p.goto("file://" + fileURLToPath(new URL("../pixel-editor/index.html", import.meta.url)));
await p.evaluate(() => localStorage.clear());
await p.selectOption("#templateSelect", "blank"); await p.click("#loadTemplateBtn");
await p.fill("#gridW", String(W)); await p.fill("#gridH", String(H)); await p.click("#resizeBtn");
await p.uncheck("#symmetry"); await p.uncheck("#showShading");
await p.evaluate(() => { const e = document.getElementById("zoom"); e.value = 1; e.dispatchEvent(new Event("input", { bubbles: true })); });
// パレット
for (let i = 4; i < A.palette.length; i++) await p.click("#addSymbolBtn");
const ci = await p.$$("#symbolList input[type=color]");
for (let i = 0; i < A.palette.length; i++) await ci[i].evaluate((el, v) => { el.value = v; el.dispatchEvent(new Event("input", { bubbles: true })); }, A.palette[i]);
const sym = await p.$$eval("#symbolList .symbol-row .sym", (els) => els.map((e) => e.textContent).filter((t) => t !== "消"));
if (new Set(sym).size !== A.palette.length) { console.error(`色が多すぎます: エディタの記号は ${new Set(sym).size} 個までしか区別できません（${A.palette.length} 色）`); process.exit(1); }
const toRows = (g) => g.map((r) => r.map((v) => (v < 0 ? "." : sym[v])).join(""));
const load = async (g) => { await p.fill("#importRows", JSON.stringify(toRows(g))); await p.click("#importBtn"); await p.waitForTimeout(50); };
const setName = async (n) => { await p.fill("#layerName", n); await p.dispatchEvent("#layerName", "change"); };
const setDur = async (ms) => { await p.fill("#frameDur", String(ms)); await p.dispatchEvent("#frameDur", "change"); };
const names = A.names || ["動かない所", "動く所"];
// 1フレーム目
await load(A.bg); await setName(names[0]);
await p.click("#layerAdd"); await setName(names[1]);
await load(A.frames[0]); await setDur(A.dur || 100);
for (let f = 1; f < N; f++) {
  await p.click("#frameDup");           // 2枚のレイヤーごと複製（上のレイヤーが選ばれたまま）
  await load(A.frames[f]); await setDur(A.durs ? A.durs[f] : A.dur || 100);
  if (f % 8 === 0) console.log(`フレーム ${f + 1}/${N}`);
}
// 確かめ: 各フレームの書き出し（レイヤーを重ねた配列）を、作りたかった絵と比べる
await p.keyboard.press("Escape");
let bad = 0;
const readBack = async () => JSON.parse((await p.$eval("#exportRows", (t) => t.value)).replace(/,\s*\]/, "]"));
for (let f = 0; f < N; f++) {
  await p.click(`#timeline th.tl-frame[data-f="${f}"]`, { timeout: 300000 });   // フレームが多いと（380コマなど）エディタが重くなるので長めに待つ
  await p.waitForTimeout(30);
  const got = await readBack();
  fs.writeFileSync(path.join(outDir, "rows", String(f).padStart(2, "0") + ".txt"), got.join("\n") + "\n");
  const want = A.bg.map((r, y) => r.map((v, x) => sym[A.frames[f][y][x] >= 0 ? A.frames[f][y][x] : v]).join(""));
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (got[y][x] !== want[y][x]) bad++;
}
// 作品（JSON）とGIF（エディタの書き出し）
await p.click("#saveProjBtn");
await p.waitForSelector("#projJson");
fs.writeFileSync(path.join(outDir, "project.json"), await p.$eval("#projJson", (t) => t.value));
await p.keyboard.press("Escape");
await p.click("#exGifBtn");
await p.selectOption("#exScale", "1").catch(() => {});
await p.evaluate(() => { const b = [...document.querySelectorAll(".modal button")].find((e) => /GIFを作る/.test(e.textContent)); b.click(); });
await p.waitForSelector("#outBox img", { timeout: 900000 });
const url = await p.$eval("#outBox img", (i) => i.src);
fs.writeFileSync(path.join(outDir, "anim.gif"), Buffer.from(url.split(",")[1], "base64"));
console.log(`エディタで組み立て: ${W}x${H}・${N}フレーム・${A.palette.length}色、作りたかった絵との食い違い ${bad} マス`);
await browser.close();
