// 画面上のボタンと、キーボードでの操作を、タイトル・会話・メニュー・お店・ジョブ・戦闘・町の人・世界地図・セーブ・乗り物まで通しで点検する（開発用）。
// 使い方: `npm run dev` で開発サーバーを起動したまま、別のターミナルで
//   npm run smoke:play -- [URL] [出力フォルダ]
// 必要なものは smoke-maps.mjs と同じ。まずスマホ横向きの画面をまねて十字ボタン・「決定」・「メニュー」などを実際に押し、
// 次にPC幅（1280×720）で、キーボード（方向キー・Enter・Tab・X・C・V）だけを使って同じ場面を通す。
// どこかで期待どおりにならなければ、その場面を画面に保存して、終了コード1で終わる。
import { mkdirSync } from "node:fs";
import { loadChromium } from "./load-chromium.mjs";

const url = process.argv[2] ?? "http://localhost:5173/";
const out = process.argv[3] ?? "smoke-maps";
mkdirSync(out, { recursive: true });

const browser = await loadChromium().launch({ executablePath: process.env.CHROMIUM_PATH || undefined });
const errors = [];
let page;
/** いま点検している操作のしかた。true ならキーボードだけ、false なら画面上のボタンだけ。 */
let usesKeyboard = false;

async function openPage(options) {
  page = await browser.newPage(options);
  page.on("pageerror", (e) => errors.push(`PAGE ${e}`));
  page.on("console", (m) => m.type() === "error" && !m.text().includes("404") && errors.push(`CONSOLE ${m.text()}`));
}

const state = () => page.evaluate(() => window.__sunshine.screenState());
const wait = (ms) => page.waitForTimeout(ms);
const button = (selector) => page.locator(selector);
const ARROW_KEYS = { up: "ArrowUp", down: "ArrowDown", left: "ArrowLeft", right: "ArrowRight" };
const place = () => page.evaluate(() => window.__sunshine.placeState());
const warp = async (mapId, x, y) => {
  await page.evaluate(([m, tx, ty]) => window.__sunshine.warp(m, tx, ty), [mapId, x, y]);
  await wait(200);
};

async function press(key) {
  await page.keyboard.press(key);
  await wait(80);
}

async function tap(selector) {
  await button(selector).click({ timeout: 3000 });
  await wait(80);
}

const decide = () => (usesKeyboard ? press("Enter") : tap(".touch-action-button"));
const arrow = (direction) => (usesKeyboard ? press(ARROW_KEYS[direction]) : tap(`.touch-dpad__button--${direction}`));
/** メニューを開く（開いていれば「もどる」、お店では「出る」）。 */
const menuKey = async () => {
  if (!usesKeyboard) return tap(".touch-menu-button");
  const s = await state();
  return press(s.pause || s.shop ? "x" : "Tab");
};
/** ジョブ画面を開く（開いていれば「もどる」）。 */
const jobKey = async () => (usesKeyboard ? press((await state()).job ? "x" : "c") : tap(".touch-job-button"));
/** 世界地図の全体図を開く／閉じる。 */
const mapKey = () => (usesKeyboard ? press("v") : tap(".touch-map-button"));

/** 方向を押しはじめる。戻り値の関数を呼ぶと離す。 */
async function startHold(direction) {
  if (usesKeyboard) {
    await page.keyboard.down(ARROW_KEYS[direction]);
    return () => page.keyboard.up(ARROW_KEYS[direction]);
  }
  await button(`.touch-dpad__button--${direction}`).hover({ timeout: 3000 });
  await page.mouse.down();
  return () => page.mouse.up();
}

/** 方向を ms のあいだ押し続ける。 */
async function hold(direction, ms) {
  const release = await startHold(direction);
  await wait(ms);
  await release();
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

/** done が真になるまで（長くても limit ms）方向を押し続ける。 */
async function holdUntil(direction, done, label, limit = 3000) {
  const release = await startHold(direction);
  let ok = false;
  for (let t = 0; t < limit && !ok; t += 30) {
    await wait(30);
    ok = done(await place());
  }
  await release();
  await wait(80);
  expect(ok, label);
}

/** カーソルを index の項目まで下へ送る。 */
async function cursorTo(index) {
  for (let i = 0; i < 10 && (await state()).cursor !== index; i += 1) {
    await arrow("down");
  }
}

/** 「メニュー」を開いて、index の項目を決定する。 */
async function choosePause(index) {
  await menuKey();
  expect((await state()).pause, "メニューを開く");
  await cursorTo(index);
  await decide();
}

/** 町の人のすぐ下に立ち、上を向いて「決定」で話しかける。 */
async function checkTalk() {
  await warp("touri-town", 1, 1);
  const npcs = await page.evaluate(() => window.__sunshine.visibleNpcs());
  const npc = npcs.find((n) => !n.wander);
  expect(npc, "町に、立ち止まっている人・物がいる");
  await warp("touri-town", npc.tileX, npc.tileY + 1);
  await arrow("up");
  expect((await place()).direction === "up", "相手のほうを向く");
  await decide();
  expect((await state()).talking, `町で話しかける・調べる（${npc.id}）`);
  await decideUntil((s) => !s.talking, "話を最後まで進める");
}

/** 世界地図の「地図」ボタンと、「決定」で閉じる操作。 */
async function checkWorldOverview() {
  await warp("world-map", 26, 154);
  await mapKey();
  expect((await state()).overview, "「地図」で全体図が開く");
  await mapKey();
  expect(!(await state()).overview, "「とじる」で閉じる");
  await mapKey();
  await decide();
  expect(!(await state()).overview, "全体図は「決定」でも閉じる");
}

/** 地図のメニューからセーブして、タイトルの「つづきから」で同じ場所に戻る。 */
async function checkContinue(label) {
  const before = await place();
  await choosePause(1);
  expect((await state()).pause, `${label}: セーブしてもメニューは開いたまま`);
  await cursorTo(2);
  await decide();
  expect((await state()).title, `${label}: タイトルへ戻る`);
  await warp("touri-town", 5, 5);
  await decide();
  expect(!(await state()).title, `${label}: 「つづきから」で再開`);
  const after = await place();
  const same = ["mapId", "x", "y", "vehicle"].every((key) => before[key] === after[key]);
  expect(same, `${label}: 同じ場所・乗り物に戻る（${before.mapId} ${before.x},${before.y} ${before.vehicle} → ${after.mapId} ${after.x},${after.y} ${after.vehicle}）`);
}

/** 世界地図で target のマスの隣の陸を探して、そこから1歩で target へ入る向きを返す。 */
async function approach(target) {
  const walkable = [2, 3, 5, 6, 7, 8, 10, 11, 12];
  const steps = [["up", 0, -1], ["down", 0, 1], ["left", -1, 0], ["right", 1, 0]];
  for (const [direction, dx, dy] of steps) {
    const from = { x: target.x - dx, y: target.y - dy };
    const ground = await page.evaluate(([x, y]) => window.__sunshine.worldGround(x, y), [from.x, from.y]);
    if (walkable.includes(ground)) return { direction, from };
  }
  return null;
}

const OPPOSITE = { up: "down", down: "up", left: "right", right: "left" };

/** 帆走車・船・飛空艇の乗り降り。 */
async function checkVehicles() {
  await page.evaluate(() => {
    window.__sunshine.setNoEncounter(true);
    window.__sunshine.giveSailcart();
  });
  await warp("world-map", 26, 154);
  expect((await place()).sailing, "帆走車: 借りていると、平原・道で帆を張る");

  await page.evaluate(() => window.__sunshine.giveVehicles());
  const ship = (await place()).ship;
  const toShip = await approach(ship);
  expect(toShip, "船の隣に陸がある");
  await warp("world-map", toShip.from.x, toShip.from.y);
  await holdUntil(toShip.direction, (p) => p.vehicle === "ship", "船: 停泊中の船に歩いて乗る");
  await checkContinue("船に乗ったまま");
  await holdUntil(OPPOSITE[toShip.direction], (p) => p.vehicle === "foot", "船: 岸へ進むと降りる");

  const airship = (await place()).airship;
  const toAir = await approach(airship);
  expect(toAir, "飛空艇の隣に陸がある");
  await warp("world-map", toAir.from.x, toAir.from.y);
  await holdUntil(toAir.direction, (p) => p.vehicle === "air", "飛空艇: 歩いて乗る");
  await decide();
  expect((await place()).vehicle === "foot", "飛空艇: 「決定」で着陸する");
}

/** 1回押すと1つ動き、押し続けると続けて動くことを確かめる。 */
async function checkCursor(label) {
  const start = (await state()).cursor;
  await arrow("down");
  expect((await state()).cursor === start + 1, `${label}: 1回押すと1つ下へ`);
  await arrow("up");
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


/** キーボードだけの決まり: 決定の別のキー、WASD、Escape、メニュー中の Tab。 */
async function checkKeyboardOnly() {
  await warp("touri-town", 5, 5);
  await press("Tab");
  expect((await state()).pause, "Tab でメニューを開く");
  // ブラウザの点検では移り先が無いことがあるので、ブラウザ標準の動き（次の欄へ移る）を止めているかを見る。
  await page.evaluate(() => {
    window.addEventListener("keydown", (e) => setTimeout(() => (window.__tabStopped = e.defaultPrevented)), { once: true });
  });
  await press("Tab");
  expect(await page.evaluate(() => window.__tabStopped), "メニュー中の Tab で、画面の外へ操作が移らない");
  const start = (await state()).cursor;
  await press("s");
  expect((await state()).cursor === start + 1, "S キーでも下へ動く");
  await press("w");
  expect((await state()).cursor === start, "W キーでも上へ戻る");
  await press("Escape");
  expect(!(await state()).pause, "Escape でメニューを閉じる");
  for (const key of ["z", " "]) {
    await press("Tab");
    await press(key);
    expect((await state()).screen === "pause:status", `${key === " " ? "スペース" : "Z"} キーでも決定できる`);
    await press("x");
    if ((await state()).pause) await press("x");
    expect(!(await state()).pause, "X で地図にもどる");
  }
}

async function playThrough() {
  await page.goto(url);
  await wait(800);

  expect((await state()).title, "タイトルが開いている");
  await decide();
  expect((await state()).talking, "はじめから: 会話が始まる");
  await decideUntil((s) => !s.talking, "会話を「決定」で最後まで進める");

  await menuKey();
  expect((await state()).pause, "「メニュー」で開く");
  await checkCursor("メニュー");
  await menuKey();
  expect(!(await state()).pause, "「もどる」で閉じる");

  await page.evaluate(() => window.__sunshine.openShop("tier-3"));
  await wait(100);
  expect((await state()).shop, "お店が開く");
  await checkCursor("お店");
  await decide();
  expect((await state()).shop, "お店: 「決定」のあとも開いたまま");
  await menuKey();
  expect(!(await state()).shop, "「出る」でお店を閉じる");

  await page.evaluate(() => window.__sunshine.learnCoverAndSurprise());
  await wait(200);
  await jobKey();
  expect((await state()).job, "「ジョブ」で開く");
  await checkCursor("ジョブ画面の仲間");
  await decide();
  expect((await state()).screen === "job:job", "仲間を選ぶと、ジョブの一覧になる");
  await checkCursor("ジョブ画面のジョブ");
  await jobKey();
  await jobKey();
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
  // とくぎ（2番目）: ジョブの特技を覚えているので、一覧から選んで対象を決める。
  await arrow("down");
  await decide();
  expect((await state()).battlePhase === "skillList", "「とくぎ」で一覧が出る");
  await decide();
  expect((await state()).battleUi.commandKind === "skill", "とくぎを選ぶと、対象を選ぶ");
  await decide();
  // どうぐ（3番目）: 次の仲間の番で使う。
  await decideUntil((s) => s.battlePhase === "command", "次のコマンドを選べる");
  const stock = (await state()).battleUi.itemStock;
  await arrow("down");
  await arrow("down");
  await decide();
  expect((await state()).battleUi.commandKind === "item", "「どうぐ」を選ぶと、使う相手を選ぶ");
  await decide();
  await decideUntil((s) => !s.battle || s.battlePhase === "command", "どうぐを使ったあと、戦闘が進む");
  const after = await state();
  expect(!after.battle || after.battleUi.itemStock < stock, `どうぐの残りが減る（${stock} → ${after.battleUi?.itemStock ?? "戦闘終了"}）`);
  await decideUntil((s) => !s.battle, "戦闘が終わって、地図に戻る");

  await checkTalk();
  await checkWorldOverview();
  await checkContinue("町や世界地図を歩いて");
  await checkVehicles();
}

try {
  await openPage({ viewport: { width: 844, height: 390 }, hasTouch: true, isMobile: true });
  console.log("--- 画面上のボタン（スマホ横向き） ---");
  await playThrough();
  await page.close();
  usesKeyboard = true;
  await openPage({ viewport: { width: 1280, height: 720 } });
  console.log("--- キーボードだけ（PC幅 1280×720） ---");
  await playThrough();
  await checkKeyboardOnly();
} catch (error) {
  errors.push(String(error.message ?? error));
  await page.screenshot({ path: `${out}/controls-failed-${usesKeyboard ? "keyboard" : "touch"}.png` });
} finally {
  await browser.close();
}
console.log(`操作の通し点検: エラー ${errors.length}件`);
for (const e of errors.slice(0, 20)) {
  console.log(e);
}
process.exit(errors.length > 0 ? 1 : 0);
