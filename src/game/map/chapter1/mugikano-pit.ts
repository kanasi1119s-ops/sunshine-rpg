import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const ORE = 3;
/** 坑の底の掘り場へ下りる穴。 */
const HOLE = 4;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#6a5c48",
  [WALL]: "#2c251c",
  [ORE]: "#6fa8c8",
  [HOLE]: "#0e0b08",
};

const WIDTH = 18;
const HEIGHT = 18;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。全体は壁から掘り出す。 */
const ROOMS: [number, number, number, number][] = [
  [9, 14, 9, 17], // 入口の通路
  [3, 13, 14, 14], // 手前の広間
  [3, 8, 3, 13], // 西の坑道
  [2, 6, 6, 8], // 西の小部屋
  [7, 6, 9, 6], // 奥へ曲がる道
  [9, 4, 9, 6],
  [6, 1, 12, 4], // 一番奥の水たまり
  [14, 9, 14, 13], // 東の寄り道
  [12, 7, 15, 9], // 道具置き場
];

/** 一番奥の水たまりにあいた、下の掘り場への穴。 */
const DEEP_HOLE = { x: 9, y: 1 };

/** 光る灯り石（通れない）。 */
const ORES: [number, number][] = [[6, 1], [12, 1], [6, 4], [12, 4], [2, 8], [12, 7]];

/**
 * 第1章の「採掘跡の坑」（水源の穴の下。roadmap 7-12b）。村の水路の掘り足し工事が、
 * 忘れられた古い坑につながり、水が流れこんでいた。一番奥の穴の下に、さらに古い掘り場がある。
 */
export function createMugikanoPitData(): TileMapData {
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
  for (const [x, y] of ORES) {
    set(x, y, ORE);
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
    theme: "mine",
    collision,
    exits: [
      {
        tileX: SOUTH_GATE.x,
        tileY: SOUTH_GATE.y,
        targetMapId: "mugikano-water-source",
        targetTileX: 9,
        targetTileY: 3,
      },
      { tileX: DEEP_HOLE.x, tileY: DEEP_HOLE.y, targetMapId: "mugikano-depths", targetTileX: 9, targetTileY: 16 },
    ],
  };
}

/** 水源の穴から下りてきたときの立ち位置。 */
export const MUGIKANO_PIT_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・道具箱を置く座標。 */
export const MUGIKANO_PIT_LANDMARKS = {
  collapse: { tileX: 12, tileY: 13 },
  timber: { tileX: 2, tileY: 6 },
  chest: { tileX: 15, tileY: 7 },
};
