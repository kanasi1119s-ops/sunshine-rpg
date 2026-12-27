import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const BLOCK = 3;
/** 装置の間の隅にあいた、送風坑への縦穴。 */
const HOLE = 4;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#5b544a",
  [WALL]: "#2b2722",
  [BLOCK]: "#5a4a70",
  [HOLE]: "#0e0b08",
};

const WIDTH = 18;
const HEIGHT = 18;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 14, 9, 17], // 坑内から下りる通路
  [4, 14, 14, 14],
  [4, 9, 5, 14], // 西の坑道
  [2, 9, 7, 11], // 見張り部屋
  [13, 6, 14, 14], // 東の坑道
  [11, 6, 15, 8], // 灯り石の置き場
  [7, 7, 11, 7],
  [9, 5, 9, 7],
  [5, 2, 13, 5], // 装置の間
];

const DEEP_HOLE = { x: 12, y: 2 };

/** 通れない置き物。 */
const BLOCKS: [number, number][] = [[8, 2], [9, 2], [10, 2], [8, 3], [9, 3], [10, 3], [15, 6], [11, 6], [2, 9]];

/**
 * 第3章の「実験区画」（坑内の奥。roadmap 7-12f）。閉ざした坑道のさらに奥に、歪みを人の手で作る装置が隠されている。
 */
export function createTetsukusariDeepData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(WALL);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(1);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = tile === FLOOR ? 0 : 1;
  };
  for (const [x1, y1, x2, y2] of ROOMS) {
    for (let y = y1; y <= y2; y++) {
      for (let x = x1; x <= x2; x++) {
        set(x, y, FLOOR);
      }
    }
  }
  for (const [x, y] of BLOCKS) {
    set(x, y, BLOCK);
  }

  set(DEEP_HOLE.x, DEEP_HOLE.y, HOLE);
  collision[DEEP_HOLE.y * WIDTH + DEEP_HOLE.x] = 0;

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    theme: "mine",
    collision,
    exits: [
      { tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "tetsukusari-mine", targetTileX: 8, targetTileY: 3 },
      { tileX: DEEP_HOLE.x, tileY: DEEP_HOLE.y, targetMapId: "tetsukusari-furnace", targetTileX: 9, targetTileY: 16 },
    ],
  };
}

/** 上の階から下りてきたときの立ち位置。 */
export const TETSUKUSARI_DEEP_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・人・仕掛けを置く座標。 */
export const TETSUKUSARI_DEEP_LANDMARKS = {
  notice: { tileX: 3, tileY: 10 },
  chest: { tileX: 15, tileY: 8 },
};
