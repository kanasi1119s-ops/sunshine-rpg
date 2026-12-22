// 地図の絵が、ほかの地図の絵とまざらないか・木の壁の絵が、通れない所と合っているかの点検（開発用）。
//
// 使い方: `npm run dev` で開発サーバー（例: http://localhost:5173）を起動したまま、別のターミナルで
//   node scripts/check-map-cache.mjs [URL]
// 事前に `playwright-core` と、Chromium の実行ファイルの場所（環境変数 CHROMIUM_PATH）が必要（scripts/smoke-maps.mjs と同じ）。
//
// なぜ必要か（2026-12-23）: となりのマスを見て描く絵（木の壁と芝のさかいなど）を「広さ＋座標」の名前でおぼえていたため、
// 広さが同じ地図（灯里の森1・森2・麦香野の用水路、町どうし）で、先に見た地図の絵が、あとの地図に出ていた。
// 森1を歩いてから森2に入ると、森2に森1の壁が描かれ、見えている壁と通れる所が合わなかった（人間の報告「最初の森の2マップ目直ってなかった」）。
// 地図をはじめから開いて見るだけでは見つからないので、「ほかの地図を見たあと」の絵をくらべる。
//
// やること:
//   1. 組ごとに、地図 B を「はじめに開いたとき」と「地図 A を見たあとに開いたとき」で描きくらべる（マスごと。水のまわりなど、時間で変わるマスはのぞく）
//   2. 迷路の地図（denseTrees）を、ほかの地図を見たあとで描き、木の壁のマスと道のマスで、絵のちがい（明るさのばらつき）がはっきり出ているかを見る
// ちがいがあれば、終了コード1で終わる。
import { chromium } from "playwright-core";

const url = process.argv[2] ?? "http://localhost:5173/";
/** [先に見る地図, くらべる地図]。広さと左上のタイルが同じ（＝以前の名前がぶつかった）組と、その逆向き。 */
const PAIRS = [
  ["touri-forest-1", "touri-forest-2"], ["touri-forest-2", "touri-forest-1"], ["touri-forest-1", "mugikano-canal"],
  ["touri-town", "mugikano-village"], ["touri-town", "garasuko-town"], ["mugikano-village", "tetsukusari-town"],
  ["touri-outskirts", "mugikano-water-source"], ["village-samori", "village-arano"],
];
const MAZES = ["touri-forest-1", "touri-forest-2", "mugikano-canal", "touri-forest-1"];

const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
const errors = [];
const open = async () => {
  const ctx = await browser.newContext({ viewport: { width: 960, height: 640 } });
  const page = await ctx.newPage();
  page.on("pageerror", (e) => errors.push(`PAGE ${e}`));
  await page.goto(url);
  await page.waitForTimeout(1500);
  await page.evaluate(() => window.__sunshine.startNew());
  await page.waitForTimeout(300);
  return { ctx, page };
};

/** 地図ぜんたいを描いて、マス（16×16）ごとの「絵の指紋」と、まん中の明るさのばらつきを返す。 */
const draw = (page, id) => page.evaluate(async (m) => {
  const { WORLD_MAPS } = await import("/src/game/world/world.ts");
  const d = WORLD_MAPS[m];
  const img = new Image();
  img.src = window.__sunshine.renderMapFull(m);
  await img.decode();
  const c = document.createElement("canvas");
  c.width = img.width; c.height = img.height;
  const g = c.getContext("2d");
  g.drawImage(img, 0, 0);
  const px = g.getImageData(0, 0, c.width, c.height).data;
  const tw = c.width >> 4, th = c.height >> 4;
  const hashes = new Array(tw * th).fill(0);
  for (let y = 0; y < c.height; y++) for (let x = 0; x < c.width; x++) {
    const i = (y * c.width + x) * 4, t = (y >> 4) * tw + (x >> 4);
    hashes[t] = (Math.imul(hashes[t] ^ ((px[i] << 16) | (px[i + 1] << 8) | px[i + 2]), 16777619) + x * 31 + y * 17) >>> 0;
  }
  // 時間で変わるマス: 水・溶岩・裂け目と、そのまわり2マス
  const artAt = (x, y) => (x < 0 || y < 0 || x >= d.width || y >= d.height ? "" : d.tileArt?.[d.layers[0].data[y * d.width + x]] ?? "");
  const moving = [];
  for (let y = 0; y < d.height; y++) for (let x = 0; x < d.width; x++) {
    let wet = false;
    for (let dy = -2; dy <= 2 && !wet; dy++) for (let dx = -2; dx <= 2; dx++) if (/water|lava|sea|rift|magma/.test(artAt(x + dx, y + dy))) { wet = true; break; }
    if (wet) moving.push(y * tw + x);
  }
  // 木の壁（通れない treeCanopy）と道（通れる草）の、マスのまん中 6×6 ドットの明るさのばらつき
  const spread = (tx, ty) => {
    let sum = 0, sum2 = 0, n = 0;
    for (let y = 5; y < 11; y++) for (let x = 5; x < 11; x++) {
      const i = ((ty * 16 + y) * c.width + tx * 16 + x) * 4;
      const l = 0.3 * px[i] + 0.59 * px[i + 1] + 0.11 * px[i + 2];
      sum += l; sum2 += l * l; n++;
    }
    return Math.sqrt(Math.max(0, sum2 / n - (sum / n) ** 2));
  };
  const walls = [], floors = [];
  for (let ty = 0; ty < d.height; ty++) for (let tx = 0; tx < d.width; tx++) {
    const blocked = d.collision?.[ty * d.width + tx] === 1;
    if (artAt(tx, ty) === "treeCanopy" && blocked) walls.push(spread(tx, ty));
    else if (artAt(tx, ty) === "grass" && !blocked) floors.push(spread(tx, ty));
  }
  return { hashes, tw, th, moving, walls, floors, dense: !!d.denseTrees };
}, id);
const differing = (p, q) => p.hashes.map((h, i) => (h !== q.hashes[i] ? i : -1)).filter((i) => i >= 0);

let bad = 0;
console.log("■ ほかの地図を見たあとでも、同じ絵か");
for (const [A, B] of PAIRS) {
  const one = await open();
  const fresh = await draw(one.page, B);
  const moving = new Set(fresh.moving);
  for (const wait of [130, 370, 610]) {   // 何度か描いて、時間で変わるマスを足す
    await one.page.waitForTimeout(wait);
    for (const t of differing(fresh, await draw(one.page, B))) moving.add(t);
  }
  await one.ctx.close();
  const two = await open();
  await draw(two.page, A);
  const after = await draw(two.page, B);
  await two.ctx.close();
  const real = differing(fresh, after).filter((t) => !moving.has(t));
  if (real.length) bad++;
  console.log(`  ${real.length ? "×" : "○"} ${A} を見たあとの ${B}: ${real.length ? `${real.length} マスの絵がちがう（全 ${fresh.tw * fresh.th} マス）` : "はじめに開いたときと同じ絵"}`);
}

console.log("■ 迷路の地図で、木の壁の絵と、通れない所が合っているか（ほかの迷路を見たあとで）");
{
  const { ctx, page } = await open();
  for (const id of MAZES) {
    const r = await draw(page, id);
    const avg = (a) => a.reduce((s, x) => s + x, 0) / Math.max(1, a.length);
    const w = avg(r.walls), f = avg(r.floors), th = (w + f) / 2;
    const wrong = r.walls.filter((x) => x < th).length + r.floors.filter((x) => x >= th).length;
    const rate = wrong / Math.max(1, r.walls.length + r.floors.length);
    // 木の葉の絵は明暗がはっきり（ばらつき 約39）、芝はなめらか（約10）。合っていれば、取りちがえは 3% 未満（飾りの花・模様のくり返しの分）。
    // 絵がまざっていたときは 16〜18% だった
    const ok = r.dense && w > f * 2.5 && rate < 0.05;
    if (!ok) bad++;
    console.log(`  ${ok ? "○" : "×"} ${id}: 木の壁 ${r.walls.length} マス（ばらつき ${w.toFixed(1)}）・道 ${r.floors.length} マス（${f.toFixed(1)}）・取りちがえ ${(rate * 100).toFixed(1)}%${r.dense ? "" : "（denseTrees の印がない）"}`);
  }
  await ctx.close();
}
await browser.close();
for (const e of errors.slice(0, 10)) console.log(e);
console.log(bad || errors.length ? `\n× ${bad} か所がちがう・エラー ${errors.length} 件` : "\n○ ぜんぶ合格");
process.exit(bad || errors.length ? 1 : 0);
