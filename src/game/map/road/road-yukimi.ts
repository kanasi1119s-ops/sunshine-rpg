import type { TileMapData } from "../types";

const GROUND = 1;
const PATH = 2;
const ROCK = 3;
const TREE = 4;

const TILE_COLORS: Record<number, string> = {
  [GROUND]: "#dfe6ee",
  [PATH]: "#c3ccd8",
  [ROCK]: "#5f6b7e",
  [TREE]: "#2f4a48",
};

const TILE_ART_MAP: Record<number, string> = {
  [TREE]: "treeCanopy",
};

const WIDTH = 24;
const HEIGHT = 16;
const WEST_GATE = { x: 0, y: 6 };
const EAST_GATE = { x: WIDTH - 1, y: 8 };

/** 掘って道や広場にする四角 [x1, y1, x2, y2, タイル]（両端を含む）。 */
const AREAS: [number, number, number, number, number][] = [
  [0, 6, 7, 6, PATH], // 西の道
  [2, 4, 7, 9, GROUND], // 橇小屋の前
  [0, 6, 7, 6, PATH], // 道をもう一度
  [8, 7, 11, 7, PATH], // 尾根道
  [10, 4, 15, 9, GROUND], // 風の原
  [12, 10, 12, 12, PATH], // 南の踏み分け
  [8, 11, 16, 14, GROUND], // 南の雪だまり
  [12, 2, 12, 3, PATH], // 北の踏み分け
  [9, 1, 16, 2, GROUND], // 北の見晴らし
  [16, 7, 19, 7, PATH], // 東の坂
  [18, 7, 21, 11, GROUND], // 東の窪地
  [21, 8, 23, 8, PATH], // 東の下り口
];

/** 第5章と第6章の間の街道「霜原への雪尾根」（roadmap 7-12ac）。 */
export function createRoadYukimiData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(ROCK);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(1);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = tile === ROCK || tile === TREE ? 1 : 0;
  };
  for (const [x1, y1, x2, y2, tile] of AREAS) {
    for (let y = y1; y <= y2; y++) {
      for (let x = x1; x <= x2; x++) set(x, y, tile);
    }
  }
  for (const [x, y] of [[2, 4], [7, 4], [8, 14], [16, 14], [21, 11], [10, 4]]) {
    set(x, y, TREE);
  }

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
      { tileX: WEST_GATE.x, tileY: WEST_GATE.y, targetMapId: "kiri-town", targetTileX: 21, targetTileY: 10 },
      {
        tileX: EAST_GATE.x,
        tileY: EAST_GATE.y,
        targetMapId: "shimohara-town",
        targetTileX: 2,
        targetTileY: 10,
        requires: {
          // 2つ目より後ろは、この街道ができる前のセーブ向け。
          anyFlag: ["road_snow_cleared", "chapter6_quest_accepted", "chapter6_yugami_defeated"],
          messages: ["吹きだまりで道が分からない。橇小屋の人に話を聞こう。"],
        },
      },
    ],
  };
}

export const ROAD_YUKIMI_ENTRY = { tileX: WEST_GATE.x + 2, tileY: WEST_GATE.y };

export const ROAD_YUKIMI_LANDMARKS = {
  driver: { tileX: 4, tileY: 7 },
  note: { tileX: 3, tileY: 5 },
  vaneNorth: { tileX: 12, tileY: 1 },
  vaneMiddle: { tileX: 13, tileY: 6 },
  vaneSouth: { tileX: 11, tileY: 13 },
  sled: { tileX: 20, tileY: 10 },
  chest: { tileX: 15, tileY: 12 },
};
