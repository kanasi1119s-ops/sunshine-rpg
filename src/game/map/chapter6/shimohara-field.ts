import type { TileMapData } from "../types";

const SNOW = 1;
const DRIFT = 2;
const PINE = 3;
const RUIN = 4;
const TRENCH = 5;
const DOOR = 6;

const TILE_COLORS: Record<number, string> = {
  [SNOW]: "#e8eef2",
  [DRIFT]: "#b8c6d2",
  [PINE]: "#3f5f52",
  [RUIN]: "#6a6a74",
  [TRENCH]: "#c8d2da",
  [DOOR]: "#5a5a66",
};

const NON_WALKABLE = new Set([DRIFT, PINE, RUIN]);

const WIDTH = 24;
const HEIGHT = 20;
const SOUTH_GATE = { x: 11, y: HEIGHT - 1 };
const NORTH_DOOR = { x: 11, y: 0 };

/** 通れない雪の壁・崩れた防壁 [x1, y1, x2, y2, タイル]（両端を含む）。 */
const BLOCKS: [number, number, number, number, number][] = [
  [1, 14, 8, 14, DRIFT],
  [14, 14, 22, 14, DRIFT],
  [5, 9, 5, 13, RUIN],
  [6, 9, 9, 9, RUIN],
  [14, 9, 18, 9, RUIN],
  [18, 10, 18, 11, RUIN],
  [1, 5, 7, 5, DRIFT],
  [10, 5, 17, 5, DRIFT],
  [20, 5, 22, 5, DRIFT],
  [8, 1, 8, 3, RUIN],
  [14, 1, 14, 3, RUIN],
];

/**
 * 第6章の「雪の戦跡」（霜原の町の北。roadmap 7-12i）。雪の下の施設の扉を、残った痕跡から探す。
 */
export function createShimoharaFieldData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(SNOW);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(0);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = NON_WALKABLE.has(tile) ? 1 : 0;
  };
  for (let x = 0; x < WIDTH; x++) {
    set(x, 0, PINE);
    set(x, HEIGHT - 1, PINE);
  }
  for (let y = 0; y < HEIGHT; y++) {
    set(0, y, PINE);
    set(WIDTH - 1, y, PINE);
  }
  for (const [x1, y1, x2, y2, tile] of BLOCKS) {
    for (let y = y1; y <= y2; y++) {
      for (let x = x1; x <= x2; x++) {
        set(x, y, tile);
      }
    }
  }
  // 昔の塹壕の跡（通れる）。
  for (let x = 2; x < 22; x++) {
    set(x, 12, x === 5 || x === 18 ? RUIN : TRENCH);
  }
  set(SOUTH_GATE.x, SOUTH_GATE.y, SNOW);
  set(NORTH_DOOR.x, NORTH_DOOR.y, DOOR);

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    snowy: true,
    collision,
    exits: [
      { tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "shimohara-town", targetTileX: 12, targetTileY: 2 },
      {
        tileX: NORTH_DOOR.x,
        tileY: NORTH_DOOR.y,
        targetMapId: "shimohara-facility",
        targetTileX: 9,
        targetTileY: 12,
        requires: {
          anyFlag: ["chapter6_door_found", "chapter6_yugami_defeated"],
          messages: ["厚い雪の壁があるだけだ。……扉の場所は、まだ分からない。"],
        },
      },
    ],
  };
}

/** 町から来たときの立ち位置。 */
export const SHIMOHARA_FIELD_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・仕掛けを置く座標。 */
export const SHIMOHARA_FIELD_LANDMARKS = {
  pipe: { tileX: 3, tileY: 10 },
  post: { tileX: 20, tileY: 10 },
  steps: { tileX: 9, tileY: 7 },
  mound: { tileX: 12, tileY: 2 },
  chest: { tileX: 21, tileY: 2 },
};
