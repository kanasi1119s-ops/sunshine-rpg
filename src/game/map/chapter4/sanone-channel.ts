import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const BLOCK = 3;
/** 積み替えの広間の奥にある、下の貯水槽への石段。 */
const HOLE = 4;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#8a7048",
  [WALL]: "#3a2e1e",
  [BLOCK]: "#6a5030",
  [HOLE]: "#0e0b08",
};

const WIDTH = 18;
const HEIGHT = 20;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 16, 9, 19], // 野営地から下りる通路
  [3, 16, 14, 16],
  [3, 10, 4, 16], // 西の水路
  [2, 7, 7, 10], // 荷ほどきの場
  [13, 8, 14, 16], // 東の水路
  [11, 8, 16, 10], // 隠し荷の置き場
  [5, 7, 9, 7],
  [9, 5, 9, 7],
  [5, 2, 13, 5], // 積み替えの広間
];

const DEEP_HOLE = { x: 9, y: 2 };

/** 通れない置き物。 */
const BLOCKS: [number, number][] = [[2, 7], [3, 7], [16, 8], [16, 9], [6, 2], [7, 2], [11, 2], [12, 2]];

/**
 * 第4章の「涸れた地下水道」（野営地の下。roadmap 7-12g）。隊商の目にふれずに荷を運ぶ、抜け道になっている。
 */
export function createSanoneChannelData(): TileMapData {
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

  set(DEEP_HOLE.x, DEEP_HOLE.y, HOLE);
  collision[DEEP_HOLE.y * WIDTH + DEEP_HOLE.x] = 0;

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    theme: "cave",
    collision,
    exits: [
      { tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "sanone-camp", targetTileX: 9, targetTileY: 13 },
      { tileX: DEEP_HOLE.x, tileY: DEEP_HOLE.y, targetMapId: "sanone-cistern", targetTileX: 9, targetTileY: 18 },
    ],
  };
}

/** 上の階から下りてきたときの立ち位置。 */
export const SANONE_CHANNEL_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・人・仕掛けを置く座標。 */
export const SANONE_CHANNEL_LANDMARKS = {
  marks: { tileX: 4, tileY: 8 },
  chest: { tileX: 15, tileY: 8 },
};
