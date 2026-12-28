import type { TileMapData } from "../types";

const GROUND = 1;
const PATH = 2;
const ROCK = 3;
const TREE = 4;

const TILE_COLORS: Record<number, string> = {
  [GROUND]: "#b9a98a",
  [PATH]: "#d8c9a4",
  [ROCK]: "#7c94b8",
  [TREE]: "#3a5a40",
};

const TILE_ART_MAP: Record<number, string> = {
  [PATH]: "plank",
  [ROCK]: "cloud",
  [TREE]: "treeCanopy",
};

const WIDTH = 24;
const HEIGHT = 16;
const WEST_GATE = { x: 0, y: 9 };
const EAST_GATE = { x: WIDTH - 1, y: 6 };

/** 掘って道や広場にする四角 [x1, y1, x2, y2, タイル]（両端を含む）。 */
const AREAS: [number, number, number, number, number][] = [
  [0, 9, 6, 9, PATH], // 西の板道
  [2, 7, 7, 12, GROUND], // 渡し場の詰め所
  [0, 9, 6, 9, PATH], // 道をもう一度
  [8, 9, 10, 9, PATH], // 一の吊り橋
  [11, 6, 15, 11, GROUND], // 中の浮き島
  [13, 4, 13, 5, PATH], // 北の板道
  [11, 1, 17, 3, GROUND], // 石置き場
  [13, 12, 13, 12, PATH], // 南の板道
  [10, 13, 16, 14, GROUND], // 南の張り出し
  [16, 8, 18, 8, PATH], // 二の吊り橋
  [19, 5, 21, 10, GROUND], // 東の渡し口
  [21, 6, 23, 6, PATH], // 東の板道
];

/** 第6章と第7章の間の街道「浮嶼への吊り道」（roadmap 7-12ad）。 */
export function createRoadTsuriData(): TileMapData {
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
  for (const [x, y] of [[2, 7], [7, 12], [11, 1], [17, 1], [19, 10]]) {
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
      { tileX: WEST_GATE.x, tileY: WEST_GATE.y, targetMapId: "shimohara-town", targetTileX: 21, targetTileY: 10 },
      {
        tileX: EAST_GATE.x,
        tileY: EAST_GATE.y,
        targetMapId: "fushima-town",
        targetTileX: 2,
        targetTileY: 10,
        requires: {
          // 2つ目より後ろは、この街道ができる前のセーブ向け。
          anyFlag: ["road_lift_cleared", "chapter7_cargo_solved", "chapter7_yugami_defeated"],
          messages: ["吊りかごが下りたままだ。詰め所の渡し守に話を聞こう。"],
        },
      },
    ],
  };
}

export const ROAD_TSURI_ENTRY = { tileX: WEST_GATE.x + 2, tileY: WEST_GATE.y };

export const ROAD_TSURI_LANDMARKS = {
  keeper: { tileX: 4, tileY: 8 },
  board: { tileX: 6, tileY: 11 },
  stoneTwo: { tileX: 12, tileY: 2 },
  stoneThree: { tileX: 14, tileY: 2 },
  stoneSix: { tileX: 16, tileY: 2 },
  stoneFour: { tileX: 11, tileY: 7 },
  stoneTwelve: { tileX: 13, tileY: 14 },
  basket: { tileX: 20, tileY: 8 },
  chest: { tileX: 11, tileY: 13 },
};
