import { propFootprintTiles, propOverhangTiles } from "./map-props";
import type { TileMapData } from "./types";
import type { Npc } from "../npc";

/**
 * 町の人や調べる物が、となり合って置かれて混み合うのを直す。
 * 後から足した人（サブストーリー・お店・町の人・宿屋など）を、もとの場所から近い空きマスへ少しだけずらす。
 * 「となり」は、ななめを含む周り8マス。
 */

/** もとの場所から、歩いて何歩までの範囲で探すか。 */
const MAX_STEPS = 6;

const AROUND: Array<[number, number]> = [[1, 0], [-1, 0], [0, 1], [0, -1]];

const isAdjacent = (a: { tileX: number; tileY: number }, x: number, y: number): boolean =>
  Math.abs(a.tileX - x) <= 1 && Math.abs(a.tileY - y) <= 1;

/** ほかの地図の出入り口から、この地図に着くマス。人を置かない。 */
function arrivalTiles(maps: Record<string, TileMapData>, mapId: string): Array<{ x: number; y: number }> {
  return Object.values(maps).flatMap((data) =>
    (data.exits ?? []).filter((e) => e.targetMapId === mapId).map((e) => ({ x: e.targetTileX, y: e.targetTileY })),
  );
}

/** 飾りの絵に隠れるマス（足元と、その上へはみ出すぶん）。 */
function hiddenByProp(data: TileMapData, x: number, y: number): boolean {
  return (data.props ?? []).some((prop) => {
    const tiles = propFootprintTiles(prop);
    if (!tiles.length) {
      return prop.tileX === x && prop.tileY === y;
    }
    const xs = tiles.map((t) => t.x);
    const top = Math.min(...tiles.map((t) => t.y)) - propOverhangTiles(prop.kind, data.tileHeight);
    // 木は枝が左右に広がるので、横も1マス余分に見る。
    const side = prop.kind === "tree" ? 1 : 0;
    return x >= Math.min(...xs) - side && x <= Math.max(...xs) + side && y >= top && y <= prop.tileY;
  });
}

/** 人の並びの順が「優先順」。前の人は動かさず、後の人が前の人のとなりなら、後の人をずらす。 */
export function spreadMapNpcs(maps: Record<string, TileMapData>, mapId: string, npcs: Npc[]): Npc[] {
  const data = maps[mapId];
  if (!data || mapId === "world-map") {
    return npcs;
  }
  const { width: w, height: h } = data;
  const walkable = (x: number, y: number): boolean => x >= 0 && y >= 0 && x < w && y < h && !data.collision?.[y * w + x];
  const exits = data.exits ?? [];
  const arrivals = arrivalTiles(maps, mapId);
  const result: Npc[] = [];
  npcs.forEach((npc) => {
    const crowded = result.some((other) => isAdjacent(other, npc.tileX, npc.tileY));
    if (!crowded || !walkable(npc.tileX, npc.tileY)) {
      result.push(npc);
      return;
    }
    // まだ置いていない人の場所も避けて、ずらした先が新しい混み合いを作らないようにする。
    const others = [...result, ...npcs.slice(result.length + 1)];
    const free = (x: number, y: number): boolean =>
      !others.some((o) => isAdjacent(o, x, y)) &&
      !exits.some((e) => Math.abs(e.tileX - x) + Math.abs(e.tileY - y) <= 1) &&
      !arrivals.some((a) => a.x === x && a.y === y) &&
      !hiddenByProp(data, x, y);
    // もとの場所から歩ける近い順（幅優先）で探すので、壁の向こう側へは移らない。
    const queue: Array<[number, number, number]> = [[npc.tileX, npc.tileY, 0]];
    const seen = new Set<number>([npc.tileY * w + npc.tileX]);
    for (let i = 0; i < queue.length; i++) {
      const [x, y, steps] = queue[i];
      if (free(x, y)) {
        result.push({ ...npc, tileX: x, tileY: y });
        return;
      }
      if (steps >= MAX_STEPS) continue;
      for (const [dx, dy] of AROUND) {
        const nx = x + dx;
        const ny = y + dy;
        if (walkable(nx, ny) && !seen.has(ny * w + nx)) {
          seen.add(ny * w + nx);
          queue.push([nx, ny, steps + 1]);
        }
      }
    }
    result.push(npc);
  });
  return result;
}

export function spreadNpcs(maps: Record<string, TileMapData>, npcsByMap: Record<string, Npc[]>): void {
  for (const mapId of Object.keys(npcsByMap)) {
    npcsByMap[mapId] = spreadMapNpcs(maps, mapId, npcsByMap[mapId]);
  }
}
