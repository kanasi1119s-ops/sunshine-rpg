import type { TileMapData } from "../types";

const GROUND = 1;
const PATH = 2;
const ROCK = 3;
const TREE = 4;

const TILE_COLORS: Record<number, string> = {
  [GROUND]: "#a7a9ad",
  [PATH]: "#c9c4b4",
  [ROCK]: "#5b5f68",
  [TREE]: "#2a4a30",
};

const TILE_ART_MAP: Record<number, string> = {
  [PATH]: "path",
  [TREE]: "treeCanopy",
};

const WIDTH = 24;
const HEIGHT = 16;
const WEST_GATE = { x: 0, y: 12 };
const EAST_GATE = { x: WIDTH - 1, y: 3 };

/** 掘って道や広場にする四角 [x1, y1, x2, y2, タイル]（両端を含む）。 */
const AREAS: [number, number, number, number, number][] = [
  [0, 12, 7, 12, PATH], // 西の上り口
  [2, 10, 7, 14, GROUND], // 登り口の広場
  [0, 12, 7, 12, PATH], // 道をもう一度
  [7, 9, 8, 12, PATH], // 一の坂
  [8, 8, 12, 10, GROUND], // 一の辻
  [12, 9, 15, 9, PATH], // 尾根道
  [14, 6, 17, 9, GROUND], // 二の辻
  [15, 4, 16, 6, PATH], // 二の坂
  [12, 2, 17, 4, GROUND], // 三の辻
  [17, 3, 23, 3, PATH], // 東の下り口
  [18, 2, 21, 5, GROUND], // 崖の棚
  [3, 3, 7, 6, GROUND], // 石仏の台
  [5, 6, 5, 10, PATH], // 台への道
];

/** 第4章と第5章の間の街道「霧断崖の上り道」（roadmap 7-12z）。 */
export function createRoadNoboriData(): TileMapData {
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
  for (const [x, y] of [[2, 10], [2, 14], [3, 3], [7, 3], [21, 5]]) {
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
      { tileX: WEST_GATE.x, tileY: WEST_GATE.y, targetMapId: "sanone-town", targetTileX: 21, targetTileY: 10 },
      {
        tileX: EAST_GATE.x,
        tileY: EAST_GATE.y,
        targetMapId: "kiri-town",
        targetTileX: 2,
        targetTileY: 10,
        requires: {
          // 2つ目より後ろは、この街道ができる前のセーブ向け。
          anyFlag: ["road_climb_cleared", "chapter5_quest_accepted", "chapter5_yugami_defeated"],
          messages: ["霧で道の先が見えない。闇雲に進むのはあぶない。登り口の宿番に話を聞こう。"],
        },
      },
    ],
  };
}

export const ROAD_NOBORI_ENTRY = { tileX: WEST_GATE.x + 2, tileY: WEST_GATE.y };

export const ROAD_NOBORI_LANDMARKS = {
  host: { tileX: 4, tileY: 11 },
  staff: { tileX: 4, tileY: 4 },
  cairnOne: { tileX: 10, tileY: 8 },
  cairnTwo: { tileX: 17, tileY: 8 },
  cairnThree: { tileX: 13, tileY: 2 },
  courier: { tileX: 20, tileY: 4 },
  chest: { tileX: 6, tileY: 5 },
};
