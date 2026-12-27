import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const BLOCK = 3;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#7a8a98",
  [WALL]: "#2a3240",
  [BLOCK]: "#5c6b78",
};

const WIDTH = 20;
const HEIGHT = 18;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 13, 9, 17], // 施設から下りるはしご
  [3, 11, 16, 13], // てこの広間
  [5, 10, 5, 10], // 一番てこのくぼみ
  [7, 10, 7, 10], // 二番てこのくぼみ
  [9, 10, 9, 10], // 三番てこのくぼみ
  [3, 8, 3, 11], // 西への道
  [2, 4, 5, 8], // 見張りの詰め所
  [16, 8, 16, 11], // 東への道
  [15, 4, 17, 8], // 部品の倉庫
  [12, 5, 12, 11], // 防寒の扉の先の道
  [7, 1, 14, 5], // 試作機の本体の間
];

/** 通れない置き物。 */
const BLOCKS: [number, number][] = [[2, 4], [17, 4], [7, 1], [8, 1], [13, 1], [14, 1]];

/**
 * 第6章の「凍った動力室」（roadmap 7-12t）。戦跡の施設の床下。三つのてこで三つの灯をすべてともすと、防寒の扉が上がる。
 */
export function createShimoharaCoreData(): TileMapData {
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

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    theme: "cave",
    collision,
    exits: [{ tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "shimohara-facility", targetTileX: 9, targetTileY: 2 }],
  };
}

/** 上の階から下りてきたときの立ち位置。 */
export const SHIMOHARA_CORE_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・人・仕掛けを置く座標。 */
export const SHIMOHARA_CORE_LANDMARKS = {
  note: { tileX: 3, tileY: 5 },
  mural: { tileX: 16, tileY: 12 },
  leverOne: { tileX: 5, tileY: 10 },
  leverTwo: { tileX: 7, tileY: 10 },
  leverThree: { tileX: 9, tileY: 10 },
  chest: { tileX: 16, tileY: 5 },
  machine: { tileX: 10, tileY: 1 },
  dorun: { tileX: 10, tileY: 2 },
};
