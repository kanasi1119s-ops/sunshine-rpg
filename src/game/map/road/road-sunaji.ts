import type { TileMapData } from "../types";

const GROUND = 1;
const PATH = 2;
const ROCK = 3;
const TREE = 4;

const TILE_COLORS: Record<number, string> = {
  [GROUND]: "#d9bf82",
  [PATH]: "#b89a5e",
  [ROCK]: "#8a6a4a",
  [TREE]: "#3f6b3a",
};

const TILE_ART_MAP: Record<number, string> = {
  [TREE]: "treeCanopy",
};

const WIDTH = 24;
const HEIGHT = 16;
const WEST_GATE = { x: 0, y: 9 };
const EAST_GATE = { x: WIDTH - 1, y: 9 };

/** 掘って道や広場にする四角 [x1, y1, x2, y2, タイル]（両端を含む）。 */
const AREAS: [number, number, number, number, number][] = [
  [0, 9, 23, 9, PATH], // 東西の道
  [1, 8, 22, 10, GROUND], // 道のわき
  [0, 9, 23, 9, PATH], // 道をもう一度
  [8, 2, 16, 6, GROUND], // 北の水場
  [11, 6, 13, 8, PATH], // 水場への道
  [16, 11, 21, 13, GROUND], // 南の岩かげ
  [18, 10, 19, 11, PATH], // 岩かげへの道
];

/** 第3章と第4章の間の街道「砂音の乾いた道」（roadmap 7-12y）。 */
export function createRoadSunajiData(): TileMapData {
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
  for (const [x, y] of [[8, 2], [9, 2], [15, 2], [16, 2], [16, 3]]) {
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
      { tileX: WEST_GATE.x, tileY: WEST_GATE.y, targetMapId: "tetsukusari-town", targetTileX: 19, targetTileY: 10 },
      {
        tileX: EAST_GATE.x,
        tileY: EAST_GATE.y,
        targetMapId: "sanone-town",
        targetTileX: 2,
        targetTileY: 10,
        requires: {
          // 2つ目より後ろは、この街道ができる前のセーブ向け。
          anyFlag: ["road_jar_cleared", "chapter4_quest_accepted", "chapter4_yugami_defeated"],
          messages: ["日ざしが強い。水も無しに、この先の砂地は越えられない。水売りに声をかけよう。"],
        },
      },
    ],
  };
}

export const ROAD_SUNAJI_ENTRY = { tileX: WEST_GATE.x + 2, tileY: WEST_GATE.y };

export const ROAD_SUNAJI_LANDMARKS = {
  seller: { tileX: 5, tileY: 8 },
  note: { tileX: 9, tileY: 3 },
  jarBig: { tileX: 11, tileY: 3 },
  jarSmall: { tileX: 13, tileY: 3 },
  camel: { tileX: 15, tileY: 5 },
  chest: { tileX: 20, tileY: 13 },
};
