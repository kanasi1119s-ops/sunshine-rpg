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

describe("倒した敵と、立ち去った人の姿", () => {
  it("敵の姿の人物は、倒したあと姿が残らない", () => {
    const monsters = all.filter((n) => npcLook(n) === "monster");
    expect(monsters.length).toBeGreaterThan(10);
    for (const npc of monsters) {
      expect(npc.presence?.until, npc.id).toMatch(/_defeated$/);
      expect(lookOf(npc.id, { [npc.presence!.until!]: true }), npc.id).toBe("object");
    }
  });

  it.each([
    ["kiri-keeper", "chapter5_yugami_defeated"],
    ["side-s013-step1", "side_s013_step1"],
    ["side-s020-step1", "side_s020_done"],
    ["side-s030-step1", "side_s030_step1"],
    ["side-s032-step1", "side_s032_step1"],
  ])("%s は、立ち去ったあと人の姿ではなくなる", (id, gone) => {
    const accepted = { [`side_${id.split("-")[1]}_accepted`]: true };
    expect(lookOf(id, accepted)).toBe("person");
    expect(lookOf(id, { ...accepted, [gone]: true })).toBe("object");
  });

  it("虚灯宮のドルンは、エドレアが負けを認めてから姿を見せる", () => {
    const dorun = all.find((n) => n.id === "kyotoukyu-dorun")!;
    expect(visibleNpcs([dorun], {})).toHaveLength(0);
    expect(visibleNpcs([dorun], { chapter9_edrea_surrendered: true })).toHaveLength(1);
  });
});
