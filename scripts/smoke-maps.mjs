// 全地図の見た目・エラーの点検（開発用）。
// 使い方: `npm run dev` で開発サーバー（例: http://localhost:5173）を起動したまま、別のターミナルで
//   node scripts/smoke-maps.mjs [URL] [出力フォルダ]
// 事前に `playwright-core` か `playwright` が必要（全体に入れた `playwright` は、環境変数 NODE_PATH で見つける）。
// `playwright-core` だけのときは、Chromium の実行ファイルの場所を環境変数 CHROMIUM_PATH で指定する。
// `npm run smoke` でも実行できる。画面の保存先（省略すると `smoke-maps/`）は、Git に入れない。
// 開発ビルドだけにある入口（`window.__sunshine`、`src/main.ts`）から、すべての地図へ移動して画面を保存し、
// ブラウザのエラーを数える。エラーがあれば、終了コード1で終わる。
import { mkdirSync } from "node:fs";
import { createRequire } from "node:module";

/** `playwright-core` か `playwright` の、入っているほうを使う。 */
function loadChromium() {
  const require = createRequire(import.meta.url);
  for (const name of ["playwright-core", "playwright"]) {
    try {
      return require(name).chromium;
    } catch (error) {
      if (error?.code !== "MODULE_NOT_FOUND") {
        throw error;
      }
    }
  }
  console.error("playwright-core も playwright も見つかりません。`npm install --no-save playwright-core` で入れるか、NODE_PATH を指定してください。");
  process.exit(2);
}

const chromium = loadChromium();

const url = process.argv[2] ?? "http://localhost:5173/";
const out = process.argv[3] ?? "smoke-maps";
mkdirSync(out, { recursive: true });

const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined });
const page = await browser.newPage({ viewport: { width: 1000, height: 700 } });
const errors = [];
page.on("pageerror", (e) => errors.push(`PAGE ${e}`));
page.on("console", (m) => m.type() === "error" && !m.text().includes("404") && errors.push(`CONSOLE ${m.text()}`));
await page.goto(url);
await page.waitForTimeout(800);
await page.evaluate(() => window.__sunshine.startNew());
const ids = await page.evaluate(() => window.__sunshine.mapIds);
for (const id of ids) {
  await page.evaluate((mapId) => window.__sunshine.warp(mapId, 2, 2), id);
  await page.waitForTimeout(250);
  await page.screenshot({ path: `${out}/${id}.png`, clip: { x: 0, y: 60, width: 1000, height: 580 } });
}
await browser.close();
console.log(`${ids.length}か所の地図を確認しました。エラー: ${errors.length}件`);
for (const e of errors.slice(0, 20)) {
  console.log(e);
}
process.exit(errors.length > 0 ? 1 : 0);
