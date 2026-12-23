import { describe, expect, it } from "vitest";
import { AMBIENT_NPCS } from "./ambient-world";
import { createEventRunner } from "../event/event-runner";
import type { Flags } from "../event/types";
import type { Npc } from "../npc";

function lines(npc: Npc, flags: Flags): string[] {
  const out: string[] = [];
  const runner = createEventRunner(npc.commands, { ...flags }, {});
  let result = runner.next();
  for (let guard = 0; !result.done && guard < 20; guard++) {
    if (result.step) out.push(result.step.text);
    result = runner.next({ kind: "advance" });
  }
  return out;
}

describe("町の人のセリフ", () => {
  const reported: Flags = Object.fromEntries(
    [0, 1, 2, 3, 4, 5, 6, 7, 8].flatMap((n) =>
      ["reported", "reported_to_kasen", "reported_to_elder", "reported_to_guide", "reported_to_orca"].map((s) => [`chapter${n}_${s}`, true]),
    ),
  );

  it("章の報告のあとと、本編クリアのあとで、町の人の話が変わる", () => {
    const npcs = Object.values(AMBIENT_NPCS).flat();
    expect(npcs.length).toBe(27);
    for (const npc of npcs) {
      const before = lines(npc, {});
      const after = lines(npc, reported);
      const ending = lines(npc, { ...reported, chapter9_cleared: true });
      expect(before.length, npc.id).toBeGreaterThan(0);
      expect(after.join(""), npc.id).not.toBe(before.join(""));
      expect(ending.join(""), npc.id).not.toBe(after.join(""));
    }
  });
});
