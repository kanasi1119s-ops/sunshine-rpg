import { describe, expect, it } from "vitest";
import { visibleNpcs } from "../npc";
import { npcLook } from "../sprite/character-specs";
import { drawObjectMarker, objectKindOf } from "../../render/object-markers";
import { WORLD_NPCS } from "./world";

const all = Object.values(WORLD_NPCS).flat();
const byId = (id: string) => all.find((n) => n.id === id)!;

describe("サブストーリーの品と人の見た目", () => {
  it("調べる物・仕掛けは、どれも色の四角のままにならない（専用の絵がある）", () => {
    const ctx = { fillStyle: "", fillRect() {}, save() {}, restore() {}, createRadialGradient: () => ({ addColorStop() {} }) };
    for (const npc of all.filter((n) => npcLook(n) === "object")) {
      const kind = npc.objectKind ?? objectKindOf(npc.id);
      expect(drawObjectMarker(ctx as unknown as CanvasRenderingContext2D, kind, "#888888", 0, 0, 16, 16, npc.id), npc.id).toBe(true);
    }
  });

  it("話す相手は、人の姿になる。依頼を受けるまでは、姿が無い", () => {
    const fish = byId("side-s006-step1");
    expect(npcLook(fish)).toBe("person");
    expect(visibleNpcs([fish], {})).toEqual([]);
    expect(visibleNpcs([fish], { side_s006_accepted: true })).toEqual([fish]);
    expect(byId("side-s027-step2").spriteName).toBe("ミナ");
  });

  it("品は、依頼の前から見えている", () => {
    const board = byId("side-s003-step1");
    expect(visibleNpcs([board], {})).toEqual([board]);
  });
});
