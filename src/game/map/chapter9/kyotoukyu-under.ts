import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const PILLAR = 3;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#77738a",
  [WALL]: "#22202e",
  [PILLAR]: "#57546c",
};

const WIDTH = 22;
const HEIGHT = 16;
/** 外庭へ上がる石段。 */
const STAIRS = { x: 3, y: 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [3, 1, 3, 3], // 石段
  [1, 3, 8, 6], // 灯守りの蔵
  [8, 5, 14, 6], // ゆるく下る通路
  [13, 6, 14, 10], // 曲がり角
  [4, 9, 14, 10], // 下の通路
  [2, 9, 5, 13], // 西の小部屋（古い日誌の棚）
  [12, 10, 20, 14], // 油受けの間
];

/** 通れない柱。 */
const PILLARS: [number, number][] = [[1, 3], [8, 3], [12, 14], [20, 10]];

/**
 * 第8章と終章の間の地下道「虚灯宮の下道」（roadmap 7-12ae）。外庭の石段から下りる。
 */
export function createKyotoukyuUnderData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(WALL);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(1);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = tile === FLOOR ? 0 : 1;
  };
  for (const [x1, y1, x2, y2] of ROOMS) {
    for (let y = y1; y <= y2; y++) {
      for (let x = x1; x <= x2; x++) set(x, y, FLOOR);
    }
  }
  for (const [x, y] of PILLARS) set(x, y, PILLAR);

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    theme: "cave",
    collision,
    exits: [{ tileX: STAIRS.x, tileY: STAIRS.y, targetMapId: "kyotoukyu-court", targetTileX: 17, targetTileY: 9 }],
  };
}

/** 外庭の石段を下りてきたときの立ち位置。 */
export const KYOTOUKYU_UNDER_ENTRY = { tileX: STAIRS.x, tileY: STAIRS.y + 2 };

/** 調べる場所を置く座標。 */
export const KYOTOUKYU_UNDER_LANDMARKS = {
  jar: { tileX: 6, tileY: 4 },
  trail: { tileX: 11, tileY: 6 },
  log: { tileX: 3, tileY: 12 },
  basin: { tileX: 17, tileY: 12 },
  chest: { tileX: 19, tileY: 13 },
};
