import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const BLOCK = 3;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#66706a",
  [WALL]: "#262c30",
  [BLOCK]: "#5a5a50",
};

const WIDTH = 18;
const HEIGHT = 18;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 13, 9, 17], // 書庫から下りる階段
  [3, 11, 15, 13], // 回し石の広間
  [5, 10, 5, 10], // 西の回し石のくぼみ
  [8, 10, 8, 10], // 中の回し石のくぼみ
  [13, 10, 13, 10], // 東の回し石のくぼみ
  [3, 8, 3, 11], // 西への道
  [2, 5, 5, 8], // 歌を写した小部屋
  [15, 8, 15, 11], // 東への道
  [13, 5, 16, 8], // 供え物の小部屋
  [11, 4, 11, 11], // 石の戸の先の道
  [6, 1, 12, 4], // 一番奥の碑の間
];

/** 通れない置き物。 */
const BLOCKS: [number, number][] = [[2, 5], [16, 5], [6, 1], [12, 1]];

/**
 * 第5章の「霧の底の碑の間」（roadmap 7-12s）。封じ書庫のさらに下。三つの回し石を歌の順に合わせると、石の戸が開く。
 */
export function createKiriSteleData(): TileMapData {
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
  for (const [x, y] of BLOCKS) {
    set(x, y, BLOCK);
  }

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    theme: "ruins",
    collision,
    exits: [{ tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "kiri-vault", targetTileX: 12, targetTileY: 5 }],
  };
}

/** 上の階から下りてきたときの立ち位置。 */
export const KIRI_STELE_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・人・仕掛けを置く座標。 */
export const KIRI_STELE_LANDMARKS = {
  song: { tileX: 3, tileY: 5 },
  mural: { tileX: 15, tileY: 12 },
  dialWest: { tileX: 5, tileY: 10 },
  dialMiddle: { tileX: 8, tileY: 10 },
  dialEast: { tileX: 13, tileY: 10 },
  chest: { tileX: 15, tileY: 6 },
  keeper: { tileX: 9, tileY: 2 },
};
