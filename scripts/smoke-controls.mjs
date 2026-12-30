// 画面上のボタンでの操作を、タイトル・会話・メニュー・お店・ジョブ・戦闘まで通しで点検する（開発用）。
// 使い方: `npm run dev` で開発サーバーを起動したまま、別のターミナルで
//   npm run smoke:play -- [URL] [出力フォルダ]
// 必要なものは smoke-maps.mjs と同じ。スマホ横向きの画面をまねて、十字ボタン・「決定」・「メニュー」などを実際に押す。
// どこかで期待どおりにならなければ、その場面を画面に保存して、終了コード1で終わる。
import { mkdirSync } from "node:fs";
import { loadChromium } from "./load-chromium.mjs";

const url = process.argv[2] ?? "http://localhost:5173/";
const out = process.argv[3] ?? "smoke-maps";
mkdirSync(out, { recursive: true });

const browser = await loadChromium().launch({ executablePath: process.env.CHROMIUM_PATH || undefined });
const page = await browser.newPage({ viewport: { width: 844, height: 390 }, hasTouch: true, isMobile: true });
const errors = [];
page.on("pageerror", (e) => errors.push(`PAGE ${e}`));
page.on("console", (m) => m.type() === "error" && !m.text().includes("404") && errors.push(`CONSOLE ${m.text()}`));

const state = () => page.evaluate(() => window.__sunshine.screenState());
const wait = (ms) => page.waitForTimeout(ms);
const button = (selector) => page.locator(selector);
const arrow = (direction) => button(`.touch-dpad__button--${direction}`);

async function tap(locator) {
  await locator.click({ timeout: 3000 });
  await wait(80);
}
const decide = () => tap(button(".touch-action-button"));

/** 十字ボタンを ms のあいだ押し続ける。 */
async function hold(direction, ms) {
  await arrow(direction).hover({ timeout: 3000 });
  await page.mouse.down();
  await wait(ms);
  await page.mouse.up();
  await wait(80);
}

function expect(ok, label) {
  if (!ok) throw new Error(label);
  console.log(`OK ${label}`);
}

/** done が真になるまで「決定」を押し続ける。 */
async function decideUntil(done, label, limit = 400) {
  for (let i = 0; i < limit; i += 1) {
    if (done(await state())) return expect(true, label);
    await decide();
  }
  expect(false, label);
}

/** 1回押すと1つ動き、押し続けると続けて動くことを確かめる。 */
async function checkCursor(label) {
  const start = (await state()).cursor;
  await tap(arrow("down"));
  expect((await state()).cursor === start + 1, `${label}: 1回押すと1つ下へ`);
  await tap(arrow("up"));
  expect((await state()).cursor === start, `${label}: 上で戻る`);
  // 項目の数で一周しても分かるように、動いた回数は位置の変化を見張って数える。
  await page.evaluate(() => {
    window.__moves = 0;
    let last = window.__sunshine.screenState().cursor;
    window.__watch = window.setInterval(() => {
      const now = window.__sunshine.screenState().cursor;
      if (now !== last) window.__moves += 1;
      last = now;
    }, 20);
  });
  await hold("down", 900);
  const moves = await page.evaluate(() => {
    window.clearInterval(window.__watch);
    return window.__moves;
  });
  expect(moves >= 3, `${label}: 押し続けると続けて動く（${moves}回）`);
}

try {
  await page.goto(url);
  await wait(800);

  expect((await state()).title, "タイトルが開いている");
  await decide();
  expect((await state()).talking, "はじめから: 会話が始まる");
  await decideUntil((s) => !s.talking, "会話を「決定」で最後まで進める");

  await tap(button(".touch-menu-button"));
  expect((await state()).pause, "「メニュー」で開く");
  await checkCursor("メニュー");
  await tap(button(".touch-menu-button"));
  expect(!(await state()).pause, "「もどる」で閉じる");

  await page.evaluate(() => window.__sunshine.openShop("tier-3"));
  await wait(100);
  expect((await state()).shop, "お店が開く");
  await checkCursor("お店");
  await decide();
  expect((await state()).shop, "お店: 「決定」のあとも開いたまま");
  await tap(button(".touch-menu-button"));
  expect(!(await state()).shop, "「出る」でお店を閉じる");

  await page.evaluate(() => window.__sunshine.learnCoverAndSurprise());
  await wait(200);
  await tap(button(".touch-job-button"));
  expect((await state()).job, "「ジョブ」で開く");
  await checkCursor("ジョブ画面の仲間");
  await decide();
  expect((await state()).screen === "job:job", "仲間を選ぶと、ジョブの一覧になる");
  await checkCursor("ジョブ画面のジョブ");
  await tap(button(".touch-job-button"));
  await tap(button(".touch-job-button"));
  expect(!(await state()).job, "「もどる」2回でジョブ画面を閉じる");

  // 敵が出る最初の地図の敵と戦う。「決定」だけで、たたかうを選び続ける。
  const mapId = await page.evaluate(() => {
    for (const id of window.__sunshine.mapIds) {
      window.__sunshine.startEncounter(id);
      if (window.__sunshine.screenState().battle) return id;
    }
    return null;
  });
  expect(mapId !== null, `戦闘が始まる（${mapId}）`);
  await decideUntil((s) => s.battlePhase === "command", "コマンドを選べる");
  await tap(arrow("down"));
  await tap(arrow("up"));
  await decideUntil((s) => !s.battle, "戦闘が終わって、地図に戻る");
} catch (error) {
  errors.push(String(error.message ?? error));
  await page.screenshot({ path: `${out}/controls-failed.png` });
} finally {
  await browser.close();
}
console.log(`操作の通し点検: エラー ${errors.length}件`);
for (const e of errors.slice(0, 20)) {
  console.log(e);
}
process.exit(errors.length > 0 ? 1 : 0);
