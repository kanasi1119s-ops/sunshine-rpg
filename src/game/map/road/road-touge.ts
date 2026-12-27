import type { TileMapData } from "../types";

const GROUND = 1;
const PATH = 2;
const ROCK = 3;
const TREE = 4;

const TILE_COLORS: Record<number, string> = {
  [GROUND]: "#7d7468",
  [PATH]: "#b8a77c",
  [ROCK]: "#4a4640",
  [TREE]: "#2a4a30",
};

const TILE_ART_MAP: Record<number, string> = {
  [PATH]: "path",
  [TREE]: "treeCanopy",
};

const WIDTH = 24;
const HEIGHT = 16;
const WEST_GATE = { x: 0, y: 12 };
const EAST_GATE = { x: WIDTH - 1, y: 4 };

/** 掘って道や広場にする四角 [x1, y1, x2, y2, タイル]（両端を含む）。 */
const AREAS: [number, number, number, number, number][] = [
  [2, 9, 7, 13, GROUND], // 西の登り口の広場
  [0, 12, 7, 12, PATH],
  [6, 5, 7, 12, PATH], // 登り道
  [2, 2, 8, 5, GROUND], // 北の番小屋の台地
  [6, 8, 17, 9, PATH], // 中腹の道
  [13, 10, 18, 13, GROUND], // 南の岩棚
  [15, 2, 16, 9, PATH], // 上り返し
  [10, 2, 16, 3, GROUND], // 鐘の岩場
  [16, 4, 23, 4, PATH], // 東の下り口
  [18, 2, 21, 6, GROUND],
];

/** 第2章と第3章の間の街道「硝子湖の峠道」（roadmap 7-12x）。 */
export function createRoadTougeData(): TileMapData {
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
  for (const [x, y] of [[2, 9], [3, 9], [2, 13], [13, 13], [18, 13], [2, 2], [21, 2]]) {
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
      { tileX: WEST_GATE.x, tileY: WEST_GATE.y, targetMapId: "garasuko-town", targetTileX: 19, targetTileY: 8 },
      {
        tileX: EAST_GATE.x,
        tileY: EAST_GATE.y,
        targetMapId: "tetsukusari-town",
        targetTileX: 2,
        targetTileY: 10,
        requires: {
          anyFlag: ["road_pass_cleared", "chapter3_quest_accepted", "chapter3_yugami_defeated"],
          messages: ["霧が濃くて、この先の下り道が見えない。峠の番小屋で話を聞こう。"],
        },
      },
    ],
  };
}

export const ROAD_TOUGE_ENTRY = { tileX: WEST_GATE.x + 2, tileY: WEST_GATE.y };

export const ROAD_TOUGE_LANDMARKS = {
  keeper: { tileX: 5, tileY: 3 },
  diary: { tileX: 3, tileY: 4 },
  marker: { tileX: 17, tileY: 12 },
  lampFoot: { tileX: 4, tileY: 11 },
  lampMiddle: { tileX: 11, tileY: 8 },
  lampTop: { tileX: 11, tileY: 2 },
  child: { tileX: 20, tileY: 5 },
  chest: { tileX: 14, tileY: 12 },
};
