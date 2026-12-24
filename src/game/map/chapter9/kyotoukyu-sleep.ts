import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const PILLAR = 3;
const VOID = 4;
const DOOR = 5;
const GLOW = 6;
const BED = 8;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#8e8aa0",
  [WALL]: "#2e2c3c",
  [PILLAR]: "#5c5a72",
  [VOID]: "#14121e",
  [DOOR]: "#c8b46a",
  [GLOW]: "#a8d4e8",
  7: "#7a5a8a", // 壁画（共通の模様の指定に合わせる）
  [BED]: "#b8a8c8",
};

const WIDTH = 21;
const HEIGHT = 18;
const SOUTH = { x: 10, y: HEIGHT - 1 };
const NORTH = { x: 10, y: 0 };

/**
 * 終章の「眠りの間」（環の回廊と奥の間の間。roadmap 7-12l）。
 * 静めの仕組みで眠らされた二人の寝台がある。名簿を読み、二人の名を呼ぶと奥の扉が開く。
 */
export function createKyotoukyuSleepData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(FLOOR);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(0);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = tile === FLOOR || tile === DOOR || tile === GLOW ? 0 : 1;
  };
  for (let x = 0; x < WIDTH; x++) {
    set(x, 0, WALL);
    set(x, HEIGHT - 1, WALL);
  }
  for (let y = 0; y < HEIGHT; y++) {
    set(0, y, WALL);
    set(WIDTH - 1, y, WALL);
  }
  // 左右の底の見えない溝と、柱の列。
  for (let y = 9; y < 15; y++) {
    for (const x of [2, 3, 17, 18]) {
      set(x, y, VOID);
    }
  }
  for (const y of [4, 9, 13]) {
    set(7, y, PILLAR);
    set(13, y, PILLAR);
  }
  // 二つの寝台（2x1）。
  for (const x of [3, 4, 16, 17]) {
    set(x, 4, BED);
  }
  for (let y = 1; y < HEIGHT - 1; y++) {
    set(10, y, GLOW);
  }
  set(SOUTH.x, SOUTH.y, DOOR);
  set(NORTH.x, NORTH.y, DOOR);

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    collision,
    exits: [
      { tileX: SOUTH.x, tileY: SOUTH.y, targetMapId: "kyotoukyu-corridor", targetTileX: 6, targetTileY: 2 },
      {
        tileX: NORTH.x,
        tileY: NORTH.y,
        targetMapId: "kyotoukyu-sanctum",
        targetTileX: 9,
        targetTileY: 11,
        requires: {
          anyFlag: ["chapter9_names_called", "chapter9_edrea_told", "chapter9_yugami_defeated"],
          messages: ["奥の扉は、眠りの光に閉ざされている。この部屋で眠る人たちの名を、呼んでみよう。"],
        },
      },
    ],
  };
}

/** 回廊から来たときの立ち位置。 */
export const KYOTOUKYU_SLEEP_ENTRY = { tileX: SOUTH.x, tileY: HEIGHT - 2 };

/** 調べる場所を置く座標。 */
export const KYOTOUKYU_SLEEP_LANDMARKS = {
  roster: { tileX: 8, tileY: 12 },
  westBed: { tileX: 4, tileY: 5 },
  eastBed: { tileX: 16, tileY: 5 },
  chest: { tileX: 17, tileY: 15 },
};
