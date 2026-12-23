import type { TileMapData } from "../types";

const FLOOR = 1;
const WALL = 2;
const SHELF = 3;
const TABLE = 4;
const DOOR = 5;
/** 封じ書庫へ下りる階段。 */
const STAIRS = 6;

const TILE_COLORS: Record<number, string> = {
  [FLOOR]: "#8a8578",
  [WALL]: "#4a4c54",
  [SHELF]: "#6a4c34",
  [TABLE]: "#7a6248",
  [DOOR]: "#6a5a4a",
  [STAIRS]: "#1a1816",
};

const NON_WALKABLE = new Set([WALL, SHELF, TABLE]);

const WIDTH = 20;
const HEIGHT = 14;

const SOUTH_DOOR = { x: 9, y: HEIGHT - 1 };
/** 閲覧机の奥の、封じ書庫へ下りる階段。 */
const STAIRS_POS = { x: 9, y: 1 };
/** 奥の閲覧机（3x2）。改ざんされた記録が広げられている。 */
const TABLE_ORIGIN = { x: 8, y: 3 };

/**
 * 第5章の事件現場、断崖の岩壁を掘った記録の間（古文書庫）。
 * 環信仰の古い記録が納められ、その一部が書き換えられている。
 */
export function createKiriArchiveData(): TileMapData {
  const ground: number[] = new Array(WIDTH * HEIGHT).fill(FLOOR);
  const collision: number[] = new Array(WIDTH * HEIGHT).fill(0);

  const set = (x: number, y: number, tile: number): void => {
    ground[y * WIDTH + x] = tile;
    collision[y * WIDTH + x] = NON_WALKABLE.has(tile) ? 1 : 0;
  };

  for (let x = 0; x < WIDTH; x++) {
    set(x, 0, WALL);
    set(x, HEIGHT - 1, x === SOUTH_DOOR.x ? DOOR : WALL);
  }
  for (let y = 0; y < HEIGHT; y++) {
    set(0, y, WALL);
    set(WIDTH - 1, y, WALL);
  }

  // 左右の壁ぎわの書架。
  for (let y = 2; y < 10; y++) {
    set(2, y, SHELF);
    set(WIDTH - 3, y, SHELF);
  }
  // 奥の閲覧机。
  for (let dx = 0; dx < 3; dx++) {
    for (let dy = 0; dy < 2; dy++) {
      set(TABLE_ORIGIN.x + dx, TABLE_ORIGIN.y + dy, TABLE);
    }
  }

  set(STAIRS_POS.x, STAIRS_POS.y, STAIRS);

  return {
    width: WIDTH,
    height: HEIGHT,
    tileWidth: 16,
    tileHeight: 16,
    layers: [{ name: "ground", data: ground }],
    tileColors: TILE_COLORS,
    collision,
    exits: [
      {
        // 南の戸口から、霧断崖の町へ。
        tileX: SOUTH_DOOR.x,
        tileY: SOUTH_DOOR.y,
        targetMapId: "kiri-town",
        targetTileX: 12,
        targetTileY: 2,
      },
      {
        // 閲覧机の奥の階段から、封じ書庫へ。
        tileX: STAIRS_POS.x,
        tileY: STAIRS_POS.y,
        targetMapId: "kiri-vault",
        targetTileX: 9,
        targetTileY: 16,
        requires: {
          anyFlag: ["chapter5_record_found", "chapter5_yugami_defeated"],
          messages: ["閲覧机の奥に、下りる階段がある。……その前に、机の上の写しを確かめよう。"],
        },
      },
    ],
  };
}

/** 町から入ってきたときの立ち位置。 */
export const KIRI_ARCHIVE_ENTRY = { tileX: SOUTH_DOOR.x, tileY: SOUTH_DOOR.y - 2 };

/** 記録の間のNPC・仕掛けを置く座標（イベントデータ側で使う）。 */
export const KIRI_ARCHIVE_LANDMARKS = {
  record: { tileX: TABLE_ORIGIN.x + 1, tileY: TABLE_ORIGIN.y + 2 },
  margin: { tileX: 4, tileY: 5 },
};
