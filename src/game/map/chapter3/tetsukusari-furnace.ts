import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const BLOCK = 3;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#5a4c44",
  [WALL]: "#261d1a",
  [BLOCK]: "#6a3a2a",
};

const WIDTH = 18;
const HEIGHT = 18;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 13, 9, 17], // 実験区画から下りる通路
  [4, 12, 13, 13], // 風の集まる坑
  [3, 7, 4, 12], // 西の風道
  [2, 6, 6, 8], // 西の扉の間
  [13, 7, 14, 12], // 東の風道
  [11, 6, 15, 8], // 東の扉の間
  [9, 6, 9, 12], // 中の風道
  [10, 9, 10, 9], // 中の扉のくぼみ
  [5, 1, 13, 5], // 炉の間
];

/** 通れない置き物。 */
const BLOCKS: [number, number][] = [[8, 1], [9, 1], [10, 1], [5, 1], [13, 1], [2, 6], [11, 6], [5, 12]];

/**
 * 第3章の「地の底の炉室」（roadmap 7-12q）。実験区画の下、装置の熱を逃がす送風坑の奥。
 * 3つの風の扉を正しく開け閉めすると熱気が抜け、装置に近づける。
 */
export function createTetsukusariFurnaceData(): TileMapData {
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
  ROOMS.forEach((room) => fill(room, FLOOR));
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
    theme: "mine",
    collision,
    exits: [{ tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "tetsukusari-deep", targetTileX: 12, targetTileY: 3 }],
  };
}

/** 上の階から下りてきたときの立ち位置。 */
export const TETSUKUSARI_FURNACE_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・人・仕掛けを置く座標。 */
export const TETSUKUSARI_FURNACE_LANDMARKS = {
  chart: { tileX: 4, tileY: 13 },
  warning: { tileX: 12, tileY: 12 },
  westDoor: { tileX: 3, tileY: 7 },
  eastDoor: { tileX: 14, tileY: 7 },
  middleDoor: { tileX: 10, tileY: 9 },
  chest: { tileX: 15, tileY: 6 },
  machine: { tileX: 9, tileY: 2 },
  dorun: { tileX: 7, tileY: 3 },
};
