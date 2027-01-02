import { describe, expect, it } from "vitest";
import { createEventRunner } from "../event/event-runner";
import type { Flags } from "../event/types";
import { VILLAGE_NPCS } from "./villages-world";

function talk(npcId: string, flags: Flags): string {
  const npc = Object.values(VILLAGE_NPCS).flat().find((n) => n.id === npcId);
  if (!npc) throw new Error(`${npcId} がありません`);
  const runner = createEventRunner(npc.commands, { ...flags });
  const texts: string[] = [];
  let result = runner.next();
  while (!result.done && result.step?.kind === "message") {
    texts.push(result.step.text);
    result = runner.next({ kind: "advance" });
  }
  return texts.join("\n");
}

/** クリア後の寄り道まで、ひととおり進んだときの印。 */
const ALL: Flags = { has_ship: true, has_airship: true, chapter9_cleared: true, deep_yugami_defeated: true, vortex_route_open: true };

describe("村の人の台詞", () => {
  it("船を手に入れる前と後で、船の話が変わる", () => {
    expect(talk("village-namioto-folk3", {})).toContain("船がないと行けない");
    expect(talk("village-namioto-folk3", { has_ship: true })).not.toContain("船がないと");
    expect(talk("village-tomoshimori-folk2", { has_ship: true })).toContain("船で海を渡っている");
    expect(talk("village-tomoshimori-folk2", { has_ship: true, has_airship: true })).toContain("空を飛ぶ船");
  });

  it("環灯台の話は、航路が開くまでと開いたあとで変わる", () => {
    expect(talk("village-tomoshimori-folk3", {})).toContain("いまは、光がない");
    expect(talk("village-tomoshimori-folk3", { deep_yugami_defeated: true })).toContain("言い伝え");
    expect(talk("village-tomoshimori-folk3", { deep_yugami_defeated: true, vortex_route_open: true })).toContain("ひとつの光の環になった");
  });

  it("すべて進んだあと、乗り物や光が無いという話は残らない", () => {
    for (const npc of Object.values(VILLAGE_NPCS).flat()) {
      const text = talk(npc.id, ALL);
      expect(text, npc.id).not.toMatch(/光がない|船がない|舵がなくて|船がいる|空からでないと|空から行くしかない/);
      expect(text.length, npc.id).toBeGreaterThan(0);
    }
  });
});
