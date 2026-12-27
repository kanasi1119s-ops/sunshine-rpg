import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const GEAR = 3;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#6f7a86",
  [WALL]: "#2a3040",
  [GEAR]: "#5c6b78",
};

const WIDTH = 20;
const HEIGHT = 16;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 12, 9, 15], // 整備区画から下りるはしご
  [3, 10, 16, 11], // 鎖車の広間
  [5, 9, 5, 9], // 巻き上げてこのくぼみ
  [7, 9, 7, 9], // 戻しのてこのくぼみ
  [3, 6, 3, 10], // 西への道
  [2, 4, 5, 6], // 番人の詰め所
  [16, 6, 16, 10], // 東への道
  [15, 3, 17, 6], // 部品置き場
  [11, 4, 11, 10], // 浮き橋
  [8, 1, 14, 3], // 監視卓の間
];

/** 通れない置き物。 */
const BLOCKS: [number, number][] = [[2, 4], [17, 3], [8, 1], [14, 1]];

/**
 * 第7章の「浮き橋の機関室」（roadmap 7-12u）。整備区画の床下。浮き橋を奥の止まりに合わせると、監視卓の間へ渡れる。
 */
export function createFushimaEngineData(): TileMapData {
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
    set(x, y, GEAR);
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
    exits: [{ tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "fushima-base", targetTileX: 15, targetTileY: 10 }],
  };
}

/** 上の階から下りてきたときの立ち位置。 */
export const FUSHIMA_ENGINE_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・人・仕掛けを置く座標。 */
export const FUSHIMA_ENGINE_LANDMARKS = {
  note: { tileX: 3, tileY: 5 },
  mural: { tileX: 14, tileY: 11 },
  winchUp: { tileX: 5, tileY: 9 },
  winchDown: { tileX: 7, tileY: 9 },
  chest: { tileX: 16, tileY: 4 },
  console: { tileX: 10, tileY: 1 },
  edrea: { tileX: 12, tileY: 2 },
};
