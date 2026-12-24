import type { TileMapData } from "../types";

const DECK = 1;
const CLOUD = 2;
const CRATE = 3;
const HANGAR_GATE = 4;

const TILE_COLORS: Record<number, string> = {
  [DECK]: "#b8a88a",
  [CLOUD]: "#cfe3f2",
  [CRATE]: "#9a8058",
  [HANGAR_GATE]: "#5a5a66",
};

const WIDTH = 22;
const HEIGHT = 20;
const SOUTH_GATE = { x: 10, y: HEIGHT - 1 };
const NORTH_GATE = { x: 10, y: 0 };

/** 雲の上の足場と橋 [x1, y1, x2, y2]（両端を含む）。 */
const DECKS: [number, number, number, number][] = [
  [10, 15, 10, 18], // 町からの桟橋
  [6, 13, 14, 15], // 荷下ろし場
  [3, 14, 5, 14], // 西への橋
  [2, 8, 4, 14], // 西の足場
  [15, 14, 18, 14], // 東への橋
  [17, 8, 19, 14], // 東の足場
  [10, 8, 10, 12], // 中の橋
  [7, 4, 13, 7], // 扉の前
  [10, 1, 10, 3],
];

/** 通れない荷。 */
const CRATES: [number, number][] = [[6, 13], [14, 13], [2, 14], [19, 14], [7, 4], [13, 4]];

/**
 * 第7章の「係留庫」（整備区画の手前。roadmap 7-12j）。3つの灯柱を正しい順にともすと、拠点の扉が開く。
 */
export function createFushimaDockData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(CLOUD);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(1);
  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = tile === CLOUD || tile === CRATE ? 1 : 0;
  };
  for (const [x1, y1, x2, y2] of DECKS) {
    for (let y = y1; y <= y2; y++) {
      for (let x = x1; x <= x2; x++) {
        set(x, y, DECK);
      }
    }
  }
  for (const [x, y] of CRATES) {
    set(x, y, CRATE);
  }
  set(SOUTH_GATE.x, SOUTH_GATE.y, DECK);
  set(NORTH_GATE.x, NORTH_GATE.y, HANGAR_GATE);

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    collision,
    exits: [
      { tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "fushima-town", targetTileX: 12, targetTileY: 2 },
      {
        tileX: NORTH_GATE.x,
        tileY: NORTH_GATE.y,
        targetMapId: "fushima-base",
        targetTileX: 9,
        targetTileY: 12,
        requires: {
          anyFlag: ["chapter7_dock_open", "chapter7_yugami_defeated"],
          messages: ["鉄の扉は固く閉じている。扉の上の三つの灯りが、消えたままだ。"],
        },
      },
    ],
  };
}

/** 町から来たときの立ち位置。 */
export const FUSHIMA_DOCK_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・仕掛けを置く座標。 */
export const FUSHIMA_DOCK_LANDMARKS = {
  note: { tileX: 8, tileY: 14 },
  eastLamp: { tileX: 18, tileY: 8 },
  westLamp: { tileX: 3, tileY: 8 },
  doorLamp: { tileX: 12, tileY: 5 },
  chest: { tileX: 19, tileY: 10 },
};
