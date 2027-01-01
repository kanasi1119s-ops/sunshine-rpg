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
    ["side-s018-step1", "side_s018_step1"],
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

describe("仲間になった人と、クリア後の虚灯宮", () => {
  const shown = (id: string, flags: Record<string, boolean>): boolean =>
    visibleNpcs([all.find((n) => n.id === id)!], flags).length === 1;

  it.each([
    ["touri-reto", ["chapter0_reto_joined"]],
    ["mugikano-mina", ["chapter1_mina_joined", "chapter1_mina_friend_hint_seen"]],
    ["garasuko-guide", ["chapter2_guide_joined", "chapter2_guide_cousin_hint_seen"]],
    ["tetsukusari-orca", ["chapter3_orca_joined", "chapter3_orca_hint_seen"]],
    ["shimohara-ayame", ["chapter6_ayame_joined"]],
  ])("%s は、仲間になって町での話を聞き終えたら、町に立たない", (id, done) => {
    expect(shown(id, {})).toBe(true);
    expect(shown(id, Object.fromEntries(done.map((flag) => [flag, true])))).toBe(false);
    // 片方だけ（断った・まだ話を聞いていない）なら、町に残る
    if (done.length > 1) {
      for (const flag of done) expect(shown(id, { [flag]: true }), flag).toBe(true);
    }
  });

  it("クリア後、祖父は灯里へ帰り、エドレアとドルンは宮にいない", () => {
    const flags = { chapter9_edrea_surrendered: true, chapter9_cleared: true };
    expect(shown("kyotoukyu-edrea", flags)).toBe(false);
    expect(shown("kyotoukyu-dorun", flags)).toBe(false);
    expect(lookOf("kyotoukyu-grandfather", flags)).toBe("object");
    expect(shown("touri-souichi", {})).toBe(false);
    expect(shown("touri-souichi", flags)).toBe(true);
  });
});
