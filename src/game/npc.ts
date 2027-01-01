import type { EventCommand } from "./event/types";
import type { Direction } from "../input/direction";
import type { PlayerState } from "./player";
import type { ObjectKind } from "../render/object-markers";
import type { Flags } from "./event/types";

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
  /** 見た目を決めて指定する（指定がなければ、IDの単語から決める。`npcLook`）。 */
  look?: "person" | "object";
  /** 物の絵の種類（指定がなければ、IDの単語から決める。`objectKindOf`）。 */
  objectKind?: ObjectKind;
  /** このフラグが立つまで、姿が無い（描かない・話しかけられない）。 */
  hiddenUntilFlag?: string;
  /** このフラグが立ったら、姿が消える（立ち去った人）。 */
  hiddenAfterFlag?: string;
  /** ここに並ぶフラグがすべて立ったら、姿が消える（仲間になり、町での話も聞き終えた人）。 */
  hiddenAfterAllFlags?: string[];
  /**
   * 人がいない間も、調べる場所は残したいときに使う（まだ現れていない人・立ち去った人）。
   * `from` のフラグが立つ前と、`until` のフラグが立った後は、人の姿の代わりに `trace` の物を描く。
   */
  presence?: { from?: string; until?: string; trace: ObjectKind };
}

/** 人がいない状態なら、残された物として描く形にする。調べたときの台詞は同じ。 */
function asShown(npc: Npc, flags: Flags): Npc {
  const p = npc.presence;
  if (!p || ((!p.from || flags[p.from]) && !(p.until && flags[p.until]))) {
    return npc;
  }
  return { ...npc, spriteName: undefined, look: "object", objectKind: p.trace };
}

/** 今の状態で、地図に姿のある人・物だけを返す。 */
export function visibleNpcs(npcs: Npc[], flags: Flags): Npc[] {
  return npcs
    .filter(
      (npc) =>
        (!npc.hiddenUntilFlag || flags[npc.hiddenUntilFlag]) &&
        !(npc.hiddenAfterFlag && flags[npc.hiddenAfterFlag]) &&
        !npc.hiddenAfterAllFlags?.every((flag) => flags[flag]),
    )
    .map((npc) => asShown(npc, flags));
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
