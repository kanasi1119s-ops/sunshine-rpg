import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const BLOCK = 3;
/** 水路の水（通れない）。 */
const WATER = 4;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#66615a",
  [WALL]: "#1c2a34",
  [BLOCK]: "#8a6a3f",
  [WATER]: "#2a5570",
};

const WIDTH = 18;
const HEIGHT = 18;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 14, 9, 17], // 水路からの階段
  [3, 12, 14, 14], // 水門の前の足場
  [3, 8, 4, 12], // 西の見張り台への道
  [2, 6, 6, 8], // 見張り台
  [13, 8, 14, 12], // 東の道
  [11, 6, 15, 8], // 水位を測る壁
  [9, 4, 9, 12], // 水門の先へのびる橋
  [5, 1, 13, 4], // 一番奥の荷蔵
];

/** 水路（床より先に掘り、橋で上書きする）。 */
const CHANNELS: [number, number, number, number][] = [
  [5, 9, 12, 11],
];

/** 通れない置き物（積み荷）。 */
const BLOCKS: [number, number][] = [[5, 1], [6, 1], [5, 2], [12, 1], [13, 1], [13, 2], [2, 6]];

/**
 * 第2章の「水路の奥の水門蔵」（roadmap 7-12p）。地下水路のさらに奥、水門で閉じられた荷蔵。
 * 手がかりを見て正しい舵輪を回すと格子が上がり、一番奥でドルンと出会う。
 */
export function createGarasukoLockyardData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(WALL);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(1);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = tile === FLOOR ? 0 : 1;
  };
  const fill = ([x1, y1, x2, y2]: [number, number, number, number], tile: number): void => {
    for (let y = y1; y <= y2; y++) {
      for (let x = x1; x <= x2; x++) {
        set(x, y, tile);
      }
    }
  };
  CHANNELS.forEach((channel) => fill(channel, WATER));
  ROOMS.forEach((room) => fill(room, FLOOR));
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
    theme: "mine",
    collision,
    exits: [
      { tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "garasuko-cellar", targetTileX: 9, targetTileY: 2 },
    ],
  };
}

/** 水路から下りてきたときの立ち位置。 */
export const GARASUKO_LOCKYARD_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・人・仕掛けを置く座標。 */
export const GARASUKO_LOCKYARD_LANDMARKS = {
  signboard: { tileX: 3, tileY: 7 },
  waterline: { tileX: 14, tileY: 6 },
  wheel: { tileX: 7, tileY: 12 },
  dorun: { tileX: 9, tileY: 2 },
};
