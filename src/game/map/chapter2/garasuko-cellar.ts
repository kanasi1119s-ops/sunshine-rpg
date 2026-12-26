import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const BLOCK = 3;
/** 水門蔵へ続く穴。 */
const HOLE = 4;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#5e5a52",
  [WALL]: "#22303a",
  [BLOCK]: "#8a6a3f",
  [HOLE]: "#0c141a",
};

const WIDTH = 18;
const HEIGHT = 18;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 14, 9, 17], // はしごの下
  [2, 12, 14, 14], // 手前の水路ぞいの通路
  [2, 7, 3, 12], // 西の細道
  [2, 6, 7, 8], // 帳場
  [13, 8, 14, 12], // 東の細道
  [11, 7, 15, 9], // 荷置き場
  [7, 8, 11, 8], // 渡り板
  [9, 4, 9, 8],
  [5, 1, 13, 5], // 一番奥の船着き場
];

/** 船着き場の奥から、水門蔵へ続く口。 */
const DEEP_GATE = { x: 9, y: 1 };

/** 通れない置き物。 */
const BLOCKS: [number, number][] = [[5, 1], [6, 1], [13, 1], [13, 2], [11, 7], [2, 6], [5, 12], [6, 12]];

/**
 * 第2章の「倉庫の地下水路」（roadmap 7-12d）。密輸の荷は、舟で湖の下の古い水路を通り、倉庫の床下から運び上げられていた。
 * 一番奥の口から、水門蔵へ続く。
 */
export function createGarasukoCellarData(): TileMapData {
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
  set(DEEP_GATE.x, DEEP_GATE.y, HOLE);
  collision[DEEP_GATE.y * WIDTH + DEEP_GATE.x] = 0;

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
      { tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "garasuko-warehouse", targetTileX: 7, targetTileY: 3 },
      { tileX: DEEP_GATE.x, tileY: DEEP_GATE.y, targetMapId: "garasuko-lockyard", targetTileX: 9, targetTileY: 16 },
    ],
  };
}

/** 上の階から下りてきたときの立ち位置。 */
export const GARASUKO_CELLAR_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・人・仕掛けを置く座標。 */
export const GARASUKO_CELLAR_LANDMARKS = {
  labels: { tileX: 4, tileY: 6 },
  boat: { tileX: 3, tileY: 14 },
  chest: { tileX: 15, tileY: 7 },
};
