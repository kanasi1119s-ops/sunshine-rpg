import type { EventCommand } from "./event/types";
import type { Direction } from "../input/direction";
import type { PlayerState } from "./player";

export interface Npc {
  id: string;
  tileX: number;
  tileY: number;
  /** 顔グラフィック（`spriteName`）が無いときの、仮の色。 */
  color: string;
  /** `game/portrait/portraits.ts`のPORTRAITSに登録されている名前。あればマップ上もそのキャラクターのドット絵で表示する。 */
  spriteName?: string;
  commands: EventCommand[];
  /** true なら、家の近くをぶらぶら歩く（`npc-wander.ts`）。町の人だけ。 */
  wander?: boolean;
}

const FACING_OFFSET: Record<Direction, { dx: number; dy: number }> = {
  up: { dx: 0, dy: -1 },
  down: { dx: 0, dy: 1 },
  left: { dx: -1, dy: 0 },
  right: { dx: 1, dy: 0 },
};

/** プレイヤーが向いている方向の、すぐ前のタイル座標。 */
export function getFacingTile(
  player: PlayerState,
  tileWidth: number,
  tileHeight: number,
): { tileX: number; tileY: number } {
  const centerTileX = Math.floor((player.x + player.width / 2) / tileWidth);
  const centerTileY = Math.floor((player.y + player.height / 2) / tileHeight);
  const offset = FACING_OFFSET[player.direction];
  return { tileX: centerTileX + offset.dx, tileY: centerTileY + offset.dy };
}

export function findNpcAt(npcs: Npc[], tileX: number, tileY: number): Npc | undefined {
  return npcs.find((npc) => npc.tileX === tileX && npc.tileY === tileY);
}

/**
 * 「決定」で話す・調べる相手。向いている先を先に見て、いなければ足元を見る
 * （人や物は通り抜けられるので、上に重なったままでも調べられるようにする）。
 */
export function findNpcToTalk(npcs: Npc[], player: PlayerState, tileWidth: number, tileHeight: number): Npc | undefined {
  const facing = getFacingTile(player, tileWidth, tileHeight);
  const here = {
    tileX: Math.floor((player.x + player.width / 2) / tileWidth),
    tileY: Math.floor((player.y + player.height / 2) / tileHeight),
  };
  return findNpcAt(npcs, facing.tileX, facing.tileY) ?? findNpcAt(npcs, here.tileX, here.tileY);
}
