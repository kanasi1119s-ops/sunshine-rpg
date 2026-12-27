import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const PILLAR = 3;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#8a8478",
  [WALL]: "#2e2e3e",
  [PILLAR]: "#6a6a7e",
};

const WIDTH = 20;
const HEIGHT = 16;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 12, 9, 15], // 議場から下りる石段
  [3, 9, 16, 11], // 番人の像の広間
  [5, 8, 5, 8], // 西の台座のくぼみ
  [9, 8, 9, 8], // 中の台座のくぼみ
  [13, 8, 13, 8], // 東の台座のくぼみ
  [3, 6, 3, 9], // 書庫への道
  [2, 4, 5, 6], // 古い書庫
  [15, 4, 15, 9], // 石の戸の先の道
  [8, 1, 17, 4], // 大灯の間
];

/** 通れない柱。 */
const PILLARS: [number, number][] = [[8, 1], [8, 4], [17, 1], [17, 4], [2, 4]];

/**
 * 第8章の「大灯の間」（roadmap 7-12v）。合議会堂の地下。正しい台座を選ぶと、石の戸が開く。
 */
export function createToushinUnderData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(WALL);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(1);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = tile === FLOOR ? 0 : 1;
  };
  for (const [x1, y1, x2, y2] of ROOMS) {
    for (let y = y1; y <= y2; y++) {
      for (let x = x1; x <= x2; x++) {
        set(x, y, FLOOR);
      }
    }
  }
  for (const [x, y] of PILLARS) {
    set(x, y, PILLAR);
  }

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    theme: "cave",
    collision,
    exits: [{ tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "toushin-hall", targetTileX: 19, targetTileY: 4 }],
  };
}

/** 上の階から下りてきたときの立ち位置。 */
export const TOUSHIN_UNDER_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・人・仕掛けを置く座標。 */
export const TOUSHIN_UNDER_LANDMARKS = {
  note: { tileX: 3, tileY: 5 },
  statueWest: { tileX: 5, tileY: 11 },
  statueMiddle: { tileX: 9, tileY: 10 },
  statueEast: { tileX: 13, tileY: 11 },
  pedestalWest: { tileX: 5, tileY: 8 },
  pedestalMiddle: { tileX: 9, tileY: 8 },
  pedestalEast: { tileX: 13, tileY: 8 },
  chest: { tileX: 16, tileY: 11 },
  edrea: { tileX: 12, tileY: 2 },
};
