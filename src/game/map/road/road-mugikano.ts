import type { TileMapData } from "../types";
import { addCornerGroves } from "../organic";

const GRASS = 1;
const PATH = 2;
const WATER = 3;
const TREE = 4;

const TILE_COLORS: Record<number, string> = {
  [GRASS]: "#5a9a4a",
  [PATH]: "#c9a86a",
  [WATER]: "#3a6ea5",
  [TREE]: "#1f5c33",
};

const TILE_ART_MAP: Record<number, string> = {
  [GRASS]: "grass",
  [PATH]: "path",
  [WATER]: "water",
  [TREE]: "treeCanopy",
};

const WIDTH = 24;
const HEIGHT = 14;
const WEST_GATE = { x: 0, y: 7 };
const EAST_GATE = { x: WIDTH - 1, y: 7 };
/** 北のやぶへ入る分かれ道。 */
const NORTH_BRANCH_X = 8;
/** 南の水たまりのほうへ下りる分かれ道。 */
const SOUTH_BRANCH_X = 14;

/** 第1章と第2章の間の街道「麦香野の街道」（roadmap 7-12w）。 */
export function createRoadMugikanoData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(GRASS);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(0);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = tile === WATER || tile === TREE ? 1 : 0;
  };

  for (let x = 0; x < WIDTH; x++) {
    set(x, 0, TREE);
    set(x, HEIGHT - 1, TREE);
  }
  for (let y = 0; y < HEIGHT; y++) {
    set(0, y, TREE);
    set(WIDTH - 1, y, TREE);
  }
  // 北のやぶと街道を分ける林（分かれ道の所だけ切れている）。
  for (let x = 2; x < 20; x++) {
    if (x !== NORTH_BRANCH_X) set(x, 4, TREE);
  }
  // 南東の水たまり。
  for (let y = 9; y <= 11; y++) {
    for (let x = 17; x <= 21; x++) set(x, y, WATER);
  }
  for (let x = 0; x < WIDTH; x++) set(x, WEST_GATE.y, PATH);
  for (let y = 2; y < WEST_GATE.y; y++) set(NORTH_BRANCH_X, y, PATH);
  for (let y = WEST_GATE.y + 1; y <= 11; y++) set(SOUTH_BRANCH_X, y, PATH);

  addCornerGroves(WIDTH, HEIGHT, (x, y) => set(x, y, TREE), (x, y) => ground[y * WIDTH + x] !== GRASS, true);

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    tileArt: TILE_ART_MAP,
    collision,
    exits: [
      { tileX: WEST_GATE.x, tileY: WEST_GATE.y, targetMapId: "mugikano-village", targetTileX: 20, targetTileY: 8 },
      {
        tileX: EAST_GATE.x,
        tileY: EAST_GATE.y,
        targetMapId: "garasuko-town",
        targetTileX: 2,
        targetTileY: 8,
        requires: {
          // 2つ目より後ろは、この街道ができる前のセーブ向け。
          anyFlag: ["road_cart_cleared", "chapter2_quest_accepted", "chapter2_yugami_defeated"],
          messages: ["壊れた荷車が道をふさいでいる。持ち主が困っているようだ。"],
        },
      },
    ],
  };
}

export const ROAD_MUGIKANO_ENTRY = { tileX: WEST_GATE.x + 2, tileY: WEST_GATE.y };

export const ROAD_MUGIKANO_LANDMARKS = {
  peddler: { tileX: 19, tileY: 6 },
  cart: { tileX: 21, tileY: 6 },
  hoofprint: { tileX: 10, tileY: 6 },
  leaves: { tileX: 9, tileY: 3 },
  donkey: { tileX: 5, tileY: 2 },
  pin: { tileX: 13, tileY: 10 },
  chest: { tileX: 18, tileY: 2 },
};
