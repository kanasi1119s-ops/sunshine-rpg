import { pickHint } from "../input/hint-text";
import type { TileMap } from "../game/map/tile-map";
import { WORLD_BEACONS, WORLD_TOWNS } from "../game/map/world/world-map.generated";
import { BEACON_COLORS } from "../game/world/world-map-world";
import { WORLD_OVERVIEW } from "../game/map/world/world-overview.generated";
import { decodeSprite } from "../game/art/sprite";

let cached: { canvas: HTMLCanvasElement; w: number; h: number } | null = null;

/** 世界地図の全体図（1マス＝1ドット）。地形の色は、地図の `tileColors`。 */
function overviewCanvas(map: TileMap): HTMLCanvasElement | null {
  if (typeof document === "undefined") {
    return null;
  }
  const { width: w, height: h } = map.data;
  if (cached && cached.w === w && cached.h === h) {
    return cached.canvas;
  }
  const canvas = document.createElement("canvas");
  canvas.width = w;
  canvas.height = h;
  const c = canvas.getContext("2d");
  if (!c) {
    return null;
  }
  // 全体フィールドの見本の絵をトレースした全体図（地図と同じ大きさのとき）。なければ地形の色で描く。
  if (WORLD_OVERVIEW.width === w && WORLD_OVERVIEW.height === h) {
    const size = Math.max(w, h);
    const cells = decodeSprite({ size, palette: WORLD_OVERVIEW.palette, rle: WORLD_OVERVIEW.rle });
    const img = c.createImageData(w, h);
    for (let n = 0; n < w * h; n++) {
      const v = parseInt(WORLD_OVERVIEW.palette[cells[n]]?.slice(1) ?? "000000", 16);
      img.data[n * 4] = (v >> 16) & 255;
      img.data[n * 4 + 1] = (v >> 8) & 255;
      img.data[n * 4 + 2] = v & 255;
      img.data[n * 4 + 3] = 255;
    }
    c.putImageData(img, 0, 0);
    cached = { canvas, w, h };
    return canvas;
  }
  const ground = map.data.layers[0].data;
  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      c.fillStyle = map.data.tileColors[ground[y * w + x]] ?? "#000";
      c.fillRect(x, y, 1, 1);
    }
  }
  cached = { canvas, w, h };
  return canvas;
}

/** 全体図を置く位置と大きさ。上の見出し（14）と下のすき間（3）を残して、全体が入るようにする。 */
export function overviewLayout(mapWidth: number, mapHeight: number, screenWidth: number, screenHeight: number) {
  const top = 14;
  const room = screenHeight - top - 3;
  const scale = Math.min(1, (screenWidth - 8) / mapWidth, room / mapHeight);
  const width = Math.round(mapWidth * scale);
  const height = Math.round(mapHeight * scale);
  return { x: Math.floor((screenWidth - width) / 2), y: top + Math.floor((room - height) / 2), width, height, scale };
}

/** 世界地図の全体図を、画面いっぱいに出す。町・環灯台（ともっていれば神の色）・いまの位置を重ねる。 */
export function renderWorldOverview(
  ctx: CanvasRenderingContext2D,
  map: TileMap,
  playerTile: { x: number; y: number },
  lit: Set<number>,
  screenWidth: number,
  screenHeight: number,
  nowMs: number,
): void {
  const canvas = overviewCanvas(map);
  ctx.fillStyle = "#0c1020";
  ctx.fillRect(0, 0, screenWidth, screenHeight);
  if (!canvas) {
    return;
  }
  // 見出しの下に、地図の全体が入る大きさにする（地図が画面より大きいときは縮める）。
  const { x: ox, y: oy, scale, width, height } = overviewLayout(map.data.width, map.data.height, screenWidth, screenHeight);
  const px = (x: number) => ox + Math.round(x * scale);
  const py = (y: number) => oy + Math.round(y * scale);
  // 縮めるときは、ドットが間引かれないように、なめらかに描く。
  ctx.imageSmoothingEnabled = scale < 1;
  ctx.drawImage(canvas, ox, oy, width, height);
  ctx.imageSmoothingEnabled = false;
  ctx.strokeStyle = "#f2c14e";
  ctx.strokeRect(ox - 1.5, oy - 1.5, width + 3, height + 3);
  ctx.font = "8px monospace";
  ctx.textBaseline = "top";
  ctx.textAlign = "center";
  for (const [, t] of Object.entries(WORLD_TOWNS)) {
    const x = px(t.x);
    const y = py(t.y);
    ctx.fillStyle = "#e8483c";
    ctx.fillRect(x - 1, y - 1, 3, 3);
    ctx.fillStyle = "#000";
    ctx.fillText(t.name, x + 1, y + 3);
    ctx.fillStyle = "#fff";
    ctx.fillText(t.name, x, y + 2);
  }
  WORLD_BEACONS.forEach((b, i) => {
    ctx.fillStyle = lit.has(i + 1) ? BEACON_COLORS[i] : "#50566a";
    ctx.fillRect(px(b.x) - 1, py(b.y) - 1, 2, 2);
  });
  if (Math.floor(nowMs / 350) % 2 === 0) {
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(px(playerTile.x) - 2, py(playerTile.y) - 2, 5, 5);
    ctx.fillStyle = "#e8483c";
    ctx.fillRect(px(playerTile.x) - 1, py(playerTile.y) - 1, 3, 3);
  }
  ctx.textAlign = "left";
  ctx.fillStyle = "#f2c14e";
  ctx.font = "9px monospace";
  ctx.fillText(pickHint("世界地図（Vキー・決定でとじる）　赤＝町　点＝環灯台", "世界地図（決定でとじる）　赤＝町　点＝環灯台"), 8, 3);
}
