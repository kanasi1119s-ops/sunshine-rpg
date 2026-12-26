import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const ORE = 3;
/** 流れる水（通れない）。 */
const WATER = 4;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#5c5244",
  [WALL]: "#241f18",
  [ORE]: "#6fa8c8",
  [WATER]: "#2e5f80",
};

const WIDTH = 18;
const HEIGHT = 18;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 14, 9, 17], // 上の坑から下りる道
  [2, 13, 15, 14], // 手前の回廊
  [2, 4, 3, 13], // 西の水ぞいの道
  [14, 4, 15, 13], // 東の水ぞいの道
  [2, 3, 15, 4], // 奥の回廊
  [7, 1, 11, 3], // 一番奥の湧き口
  [9, 9, 9, 13], // 中の島へ渡る道
  [7, 8, 11, 9], // 中の島
];

/** 水がたまっている四角（床より先に掘り、床で上書きする）。 */
const POOLS: [number, number, number, number][] = [
  [5, 6, 12, 11],
];

/** 光る灯り石（通れない）。 */
const ORES: [number, number][] = [[7, 1], [11, 1], [2, 3], [15, 3]];

/**
 * 第1章の「坑の底の掘り場」（roadmap 7-12o）。坑のさらに下にある、大昔の灯り石の掘り場。
 * 水を抜く3つの栓を順に抜くと、一番奥の湧き口に近づける。ボス「水涸れの歪み」はここにいる。
 */
export function createMugikanoDepthsData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(WALL);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(1);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = tile === FLOOR ? 0 : 1;
  };
  const fill = ([x1, y1, x2, y2]: [number, number, number, number], tile: number): void => {
    for (let y = y1; y <= y2; y++) {
      for (let x = x1; x <= x2; x++) {
        set(x, y, tile);
      }
    }
  };
  POOLS.forEach((pool) => fill(pool, WATER));
  ROOMS.forEach((room) => fill(room, FLOOR));
  for (const [x, y] of ORES) {
    set(x, y, ORE);
  }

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
      { tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "mugikano-pit", targetTileX: 9, targetTileY: 2 },
    ],
  };
}

/** 上の坑から下りてきたときの立ち位置。 */
export const MUGIKANO_DEPTHS_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・栓・歪み本体を置く座標。 */
export const MUGIKANO_DEPTHS_LANDMARKS = {
  carving: { tileX: 11, tileY: 14 },
  lowPlug: { tileX: 8, tileY: 8 },
  westPlug: { tileX: 2, tileY: 9 },
  eastPlug: { tileX: 15, tileY: 6 },
  yugami: { tileX: 9, tileY: 2 },
};
