import type { TileMapData } from "../types";

const COBBLE = 1;
const WALL = 2;
const HOUSE = 3;
const CRATE = 4;
const DOOR = 5;

const TILE_COLORS: Record<number, string> = {
  [COBBLE]: "#98948a",
  [WALL]: "#5a5a66",
  [HOUSE]: "#8a7a6a",
  [CRATE]: "#9a8058",
  [DOOR]: "#4a5a86",
};

const WIDTH = 24;
const HEIGHT = 18;
const SOUTH_GATE = { x: 12, y: HEIGHT - 1 };
const NORTH_GATE = { x: 12, y: 0 };

/** 路地の両側に立つ家の固まり [x1, y1, x2, y2]（両端を含む）。 */
const HOUSES: [number, number, number, number][] = [
  [2, 2, 8, 4],
  [15, 2, 21, 4],
  [2, 8, 5, 10],
  [8, 8, 10, 10],
  [14, 8, 16, 10],
  [19, 8, 21, 10],
  [2, 14, 9, 15],
  [15, 14, 21, 15],
];

/** 通れない荷箱。 */
const CRATES: [number, number][] = [[1, 5], [2, 5], [21, 6], [22, 6], [10, 13], [14, 5]];

/**
 * 第8章の「議場裏の旧通り」（広場と合議会堂の間。roadmap 7-12k）。
 * ドルンの足取りを3つ調べて隠れ場所を見つけると、合議会堂の裏口が開く。
 */
export function createToushinLaneData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(COBBLE);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(0);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = tile === COBBLE || tile === DOOR ? 0 : 1;
  };
  for (let x = 0; x < WIDTH; x++) {
    set(x, 0, WALL);
    set(x, HEIGHT - 1, WALL);
  }
  for (let y = 0; y < HEIGHT; y++) {
    set(0, y, WALL);
    set(WIDTH - 1, y, WALL);
  }
  for (const [x1, y1, x2, y2] of HOUSES) {
    for (let y = y1; y <= y2; y++) {
      for (let x = x1; x <= x2; x++) {
        set(x, y, HOUSE);
      }
    }
  }
  for (const [x, y] of CRATES) {
    set(x, y, CRATE);
  }
  set(SOUTH_GATE.x, SOUTH_GATE.y, DOOR);
  set(NORTH_GATE.x, NORTH_GATE.y, DOOR);

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    collision,
    exits: [
      { tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "toushin-town", targetTileX: 13, targetTileY: 2 },
      {
        tileX: NORTH_GATE.x,
        tileY: NORTH_GATE.y,
        targetMapId: "toushin-hall",
        targetTileX: 10,
        targetTileY: 13,
        requires: {
          anyFlag: ["chapter8_dorn_found", "chapter8_hearing_done", "chapter8_yugami_defeated"],
          messages: ["合議会堂の裏口だ。審問の前に、この通りに潜んでいるというドルンを捜そう。"],
        },
      },
    ],
  };
}

/** 広場から来たときの立ち位置。 */
export const TOUSHIN_LANE_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所と人を置く座標。 */
export const TOUSHIN_LANE_LANDMARKS = {
  vendor: { tileX: 7, tileY: 12 },
  cloak: { tileX: 20, tileY: 12 },
  record: { tileX: 4, tileY: 6 },
  hideout: { tileX: 20, tileY: 6 },
};
