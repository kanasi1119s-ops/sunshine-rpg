import type { TileMapData } from "../types";
import { addCornerGroves } from "../organic";

const GRASS = 1;
const PATH = 2;
const WATER = 3;
const TREE = 4;
const HUT_WALL = 5;
const BRIDGE = 6;

const TILE_COLORS: Record<number, string> = {
  [GRASS]: "#4f8a45",
  [PATH]: "#b79a68",
  [WATER]: "#3a6ea5",
  [TREE]: "#1f5c33",
  [HUT_WALL]: "#6b5438",
  [BRIDGE]: "#a97c4f",
};

const TILE_ART_MAP: Record<number, string> = {
  [GRASS]: "grass",
  [PATH]: "path",
  [WATER]: "water",
  [TREE]: "treeCanopy",
};

const NON_WALKABLE = new Set([WATER, TREE, HUT_WALL]);

const WIDTH = 22;
const HEIGHT = 14;
const EAST_GATE = { x: WIDTH - 1, y: 7 };
const STREAM_X = 12;

/** 第1章の寄り道から本筋にした場所「水源の下手」。古い橋と舟小屋がある（roadmap 7-12ab）。 */
export function createMugikanoBrookData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(GRASS);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(0);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = NON_WALKABLE.has(tile) ? 1 : 0;
  };

  for (let x = 0; x < WIDTH; x++) {
    set(x, 0, TREE);
    set(x, HEIGHT - 1, TREE);
  }
  for (let y = 0; y < HEIGHT; y++) {
    set(0, y, TREE);
    set(WIDTH - 1, y, TREE);
  }
  // 南北に流れる沢。古い橋だけが渡れる。
  for (let y = 1; y < HEIGHT - 1; y++) set(STREAM_X, y, WATER);
  // 東の入口から橋を渡り、舟小屋と南の荷車道へ。
  for (let x = 4; x < WIDTH; x++) set(x, EAST_GATE.y, x === STREAM_X ? BRIDGE : PATH);
  for (let y = 4; y < EAST_GATE.y; y++) set(5, y, PATH);
  for (let y = EAST_GATE.y + 1; y <= 11; y++) set(4, y, PATH);
  // 舟小屋（外観のみ）。
  for (let x = 6; x <= 8; x++) {
    for (let y = 2; y <= 3; y++) set(x, y, HUT_WALL);
  }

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
    exits: [{ tileX: EAST_GATE.x, tileY: EAST_GATE.y, targetMapId: "mugikano-water-source", targetTileX: 1, targetTileY: 8 }],
  };
}

export const MUGIKANO_BROOK_ENTRY = { tileX: EAST_GATE.x - 2, tileY: EAST_GATE.y };

export const MUGIKANO_BROOK_LANDMARKS = {
  hut: { tileX: 5, tileY: 4 },
  tracks: { tileX: 4, tileY: 11 },
  chest: { tileX: 18, tileY: 3 },
};
