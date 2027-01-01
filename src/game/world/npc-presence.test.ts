import { describe, expect, it } from "vitest";
import { visibleNpcs } from "../npc";
import { npcLook } from "../sprite/character-specs";
import { WORLD_NPCS } from "./world";

const all = Object.values(WORLD_NPCS).flat();

function lookOf(id: string, flags: Record<string, boolean>): string {
  const npc = all.find((n) => n.id === id);
  if (!npc) throw new Error(`${id} がありません`);
  const [shown] = visibleNpcs([npc], flags);
  return npcLook(shown);
}

describe("まだ現れていない人・立ち去った人の姿", () => {
  it.each([
    ["garasuko-dorun", "chapter2_yugami_defeated"],
    ["tetsukusari-dorun", "chapter3_yugami_defeated"],
    ["sanone-dorun", "chapter4_yugami_defeated"],
    ["shimohara-dorun", "chapter6_dorun_farewell"],
  ])("%s は、立ち去ったあと人の姿ではなくなる（調べることはできる）", (id, gone) => {
    expect(lookOf(id, {})).toBe("person");
    expect(lookOf(id, { [gone]: true })).toBe("object");
  });

  it("浮嶼のエドレアは、歪みを倒してから立ち去るまでの間だけ姿がある", () => {
    expect(lookOf("fushima-edrea", {})).toBe("object");
    expect(lookOf("fushima-edrea", { chapter7_yugami_defeated: true })).toBe("person");
    expect(lookOf("fushima-edrea", { chapter7_yugami_defeated: true, chapter7_edrea_appeared: true })).toBe("object");
  });
});
