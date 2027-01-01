import type { Npc } from "../npc";
import type { ObjectKind } from "../../render/object-markers";
import { npcLook } from "../sprite/character-specs";

/** 倒したあとに残る物。神々と裏ボスは光の台座、庭の守り手は花、ほかは焼け跡。 */
function traceOf(id: string): ObjectKind {
  if (/^(god-\d-boss|deep4-boss|kanou4-boss)$/.test(id)) return "altar";
  return id === "kanou3-guard" ? "flowers" : "scorch";
}

/**
 * 敵の姿の人物は、倒した印（はじめの分かれ道の `*_defeated`）が立ったら、姿の代わりに跡を描く
 * （「もういない」と言われる場所に、敵が立ったままにならないように。調べた台詞は同じ）。
 */
export function leaveDefeatedTraces(npcsByMap: Record<string, Npc[]>): void {
  for (const npc of Object.values(npcsByMap).flat()) {
    const first = npc.commands[0];
    if (npcLook(npc) === "monster" && first?.type === "if" && first.flag.endsWith("_defeated")) {
      npc.presence = { until: first.flag, trace: traceOf(npc.id) };
    }
  }
}
