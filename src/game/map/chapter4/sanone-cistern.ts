import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const BLOCK = 3;
/** 水路の水（通れない）。 */
const WATER = 4;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#8a7858",
  [WALL]: "#33291c",
  [BLOCK]: "#6a5030",
  [WATER]: "#2a5570",
};

const WIDTH = 18;
const HEIGHT = 20;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 16, 9, 19], // 水道から下りる通路
  [3, 13, 14, 16], // 砂袋の置き場
  [3, 9, 4, 13], // 西の段
  [2, 7, 6, 9], // 西の荷札の間
  [13, 8, 14, 13], // 東の段
  [11, 6, 15, 8], // 東の荷札の間
  [9, 5, 9, 13], // 石の台へ渡る橋
  [10, 9, 10, 9], // 橋のわきの石の台
  [5, 1, 13, 4], // 一番奥の蔵
];

/** 水路（床より先に掘り、橋で上書きする）。 */
const CHANNELS: [number, number, number, number][] = [
  [5, 10, 12, 12],
];

/** 通れない置き物。 */
const BLOCKS: [number, number][] = [[5, 1], [6, 1], [5, 2], [13, 1], [13, 2], [2, 7], [15, 6]];

/**
 * 第4章の「地下水道の底の沈み蔵」（roadmap 7-12r）。涸れた地下水道のさらに下にある古い貯水槽。
 * 石の台に正しい重さの砂袋を載せると、奥の格子が上がる。
 */
export function createSanoneCisternData(): TileMapData {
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
    theme: "cave",
    collision,
    exits: [{ tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "sanone-channel", targetTileX: 9, targetTileY: 3 }],
  };
}

/** 上の階から下りてきたときの立ち位置。 */
export const SANONE_CISTERN_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・人・仕掛けを置く座標。 */
export const SANONE_CISTERN_LANDMARKS = {
  gateTag: { tileX: 3, tileY: 8 },
  townTag: { tileX: 14, tileY: 7 },
  sackThree: { tileX: 4, tileY: 14 },
  sackFive: { tileX: 7, tileY: 13 },
  sackSeven: { tileX: 12, tileY: 13 },
  plate: { tileX: 10, tileY: 9 },
  chest: { tileX: 12, tileY: 2 },
  dorun: { tileX: 9, tileY: 2 },
};
