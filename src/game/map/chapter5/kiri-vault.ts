import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const BLOCK = 3;
/** 原本の間の隅の、碑の間へ下りる石段。 */
const HOLE = 4;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#6e6a62",
  [WALL]: "#2e3038",
  [BLOCK]: "#6a4c34",
  [HOLE]: "#0e0b08",
};

const WIDTH = 18;
const HEIGHT = 18;
const SOUTH_GATE = { x: 9, y: HEIGHT - 1 };
const DEEP_HOLE = { x: 12, y: 4 };

/** 掘って床にする四角 [x1, y1, x2, y2]（両端を含む）。 */
const ROOMS: [number, number, number, number][] = [
  [9, 14, 9, 17], // 記録の間から下りる階段
  [3, 14, 14, 14],
  [3, 10, 4, 14], // 西の書架の道
  [2, 8, 7, 11], // 写しの作業部屋
  [13, 7, 14, 14], // 東の書架の道
  [11, 7, 15, 9], // 古い巻物の置き場
  [7, 8, 11, 8],
  [9, 5, 9, 8],
  [5, 2, 13, 5], // 原本の間
];

/** 通れない置き物。 */
const BLOCKS: [number, number][] = [[2, 8], [3, 8], [15, 7], [11, 7], [6, 2], [7, 2], [11, 2], [12, 2]];

/**
 * 第5章の「封じ書庫」（記録の間の下。roadmap 7-12h）。書き換える前の原本が、人目にふれないように移されている。
 */
export function createKiriVaultData(): TileMapData {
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
    theme: "ruins",
    collision,
    exits: [
      { tileX: SOUTH_GATE.x, tileY: SOUTH_GATE.y, targetMapId: "kiri-archive", targetTileX: 9, targetTileY: 2 },
      {
        tileX: DEEP_HOLE.x,
        tileY: DEEP_HOLE.y,
        targetMapId: "kiri-stele",
        targetTileX: 9,
        targetTileY: 16,
        requires: {
          anyFlag: ["chapter5_ledger_found", "chapter5_yugami_defeated"],
          messages: ["隅に、下りる石段がある。……その前に、書架の奥を調べよう。"],
        },
      },
    ],
  };
}

/** 上の階から下りてきたときの立ち位置。 */
export const KIRI_VAULT_ENTRY = { tileX: SOUTH_GATE.x, tileY: HEIGHT - 2 };

/** 調べる場所・人・仕掛けを置く座標。 */
export const KIRI_VAULT_LANDMARKS = {
  desk: { tileX: 4, tileY: 9 },
  chest: { tileX: 15, tileY: 9 },
  ledger: { tileX: 9, tileY: 2 },
};
