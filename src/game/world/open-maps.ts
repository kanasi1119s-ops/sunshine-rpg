import { WORLD_MAPS, WORLD_NPCS } from "./world";
import { exitProblems } from "../map/tile-map";
import { collectWarpTargets } from "../event/inspect";
import type { Flags } from "../event/types";

/**
 * 章の地図のうち、いまの印（flags）で出入り口を通って行ける地図（テスト用）。
 * 章の最初の地図（町）から、通行条件を満たす出入り口と、会話の中の移動（warp）をたどる。
 */
export function openMaps(chapterMaps: string[], flags: Flags): string[] {
  const open = [chapterMaps[0]];
  for (const id of open) {
    const exits = (WORLD_MAPS[id].exits ?? []).filter((exit) => exitProblems(exit, flags).length === 0);
    const warps = collectWarpTargets((WORLD_NPCS[id] ?? []).flatMap((npc) => npc.commands));
    for (const next of [...exits.map((exit) => exit.targetMapId), ...warps]) {
      if (chapterMaps.includes(next) && !open.includes(next)) {
        open.push(next);
      }
    }
  }
  return chapterMaps.filter((id) => open.includes(id));
}
