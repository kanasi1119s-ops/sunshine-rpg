import { describe, expect, it } from "vitest";
import type { EventCommand } from "../event/types";
import { lateJoinCommands, LATE_JOINS } from "./late-join";
import { WORLD_MAPS, WORLD_NPCS } from "./world";
import { createEventRunner } from "../event/event-runner";
import { visibleNpcs } from "../npc";

type Flags = Record<string, boolean | undefined>;

function apply(commands: EventCommand[], flags: Flags): void {
  for (const c of commands) {
    if (c.type === "setFlag") flags[c.flag] = c.value;
  }
}

const joined = (flags: Flags) => LATE_JOINS.filter((j) => flags[j.joinedFlag]).map((j) => j.name);

describe("誘いを断った仲間が、次の章の町で追いついてくる", () => {
  it("誘いを全部断っても、次の章の町に着くたびに、1人ずつ加わる", () => {
    const flags: Flags = { chapter1_mina_declined: true };
    const route: [string, string | null][] = [
      ["chapter1_yugami_defeated", "garasuko-town"],
      ["chapter2_yugami_defeated", "tetsukusari-town"],
      ["chapter3_yugami_defeated", "sanone-town"],
      ["chapter4_yugami_defeated", "kiri-town"],
      ["chapter5_yugami_defeated", "shimohara-town"],
      ["chapter6_yugami_defeated", "fushima-town"],
    ];
    const counts: number[] = [];
    for (const [defeated, town] of route) {
      flags[defeated] = true;
      expect(WORLD_MAPS[town!], `${town} が地図に無い`).toBeDefined();
      apply(lateJoinCommands(town!, flags), flags);
      counts.push(joined(flags).length);
    }
    expect(counts).toEqual([1, 2, 3, 3, 3, 4]);
    expect(flags.chapter1_mina_declined).toBe(false);
  });

  it("ボスを倒した章の町や、町ではない場所では、加わらない（まだ断れる）", () => {
    const flags: Flags = { chapter1_yugami_defeated: true, chapter2_yugami_defeated: true, chapter1_mina_joined: true };
    expect(lateJoinCommands("garasuko-town", flags)).toEqual([]);
    expect(lateJoinCommands("world-map", flags)).toEqual([]);
    expect(lateJoinCommands("road-touge", flags)).toEqual([]);
  });

  it("ボスを倒していなければ、先の町へ寄り道しても加わらない", () => {
    expect(lateJoinCommands("kyotoukyu-court", {})).toEqual([]);
  });

  it("仲間が少ないまま先へ進んだ記録でも、先の町でまとめて加わる。二度は加わらない", () => {
    const flags: Flags = Object.fromEntries([1, 2, 3, 6].map((n) => [`chapter${n}_yugami_defeated`, true]));
    apply(lateJoinCommands("toushin-town", flags), flags);
    expect(joined(flags)).toEqual(["ミナ", "ガイド", "オルカ", "アヤメ"]);
    expect(lateJoinCommands("toushin-town", flags)).toEqual([]);
  });

  it("追いついて加わった人は、気がかりの話もその場で済ませるので、町には立たない", () => {
    const flags: Record<string, boolean> = { chapter1_yugami_defeated: true, chapter2_yugami_defeated: true, chapter3_yugami_defeated: true };
    apply(lateJoinCommands("sanone-town", flags), flags);
    for (const id of ["mugikano-mina", "garasuko-guide", "tetsukusari-orca"]) {
      const npc = Object.values(WORLD_NPCS).flat().find((n) => n.id === id)!;
      expect(visibleNpcs([npc], flags), id).toHaveLength(0);
    }
  });

  it("断ったあと町で聞いた気がかりの話は、追いついたときにくり返さない", () => {
    const commands = lateJoinCommands("tetsukusari-town", {
      chapter1_mina_joined: true,
      chapter2_yugami_defeated: true,
      chapter2_guide_cousin_hint_seen: true,
    });
    expect(commands.map((c) => (c.type === "message" ? c.text : "")).join("")).not.toContain("怪しい男");
  });

  const spoken = (commands: EventCommand[]) => commands.map((c) => (c.type === "message" ? c.text : "")).join("");

  it("アヤメの打ち明け話を聞かずに来たときは、祖父の話をしてから加わる", () => {
    const flags: Flags = { chapter6_yugami_defeated: true };
    const commands = lateJoinCommands("fushima-town", flags);
    expect(commands[0]).toMatchObject({ speaker: "アヤメ", text: expect.stringContaining("アヤメです") });
    expect(spoken(commands)).toContain("わたしの祖父は");
    // 一度話したことがあれば、名乗らない
    expect(spoken(lateJoinCommands("fushima-town", { chapter6_yugami_defeated: true, chapter6_ayame_met: true }))).not.toContain("アヤメです");
    apply(commands, flags);
    expect(flags.chapter6_ayame_confessed).toBe(true);
  });

  it("打ち明け話を聞いて断った人には、同じ話をくり返さない", () => {
    const flags: Record<string, boolean> = { chapter6_reported: true };
    const ayame = WORLD_NPCS["shimohara-town"].find((n) => n.id === "shimohara-ayame")!;
    const runner = createEventRunner(ayame.commands, flags);
    let result = runner.next();
    while (!result.done) {
      result = runner.next(result.step?.kind === "choice" ? { kind: "choose", index: 1 } : { kind: "advance" });
    }
    expect(flags.chapter6_ayame_joined).toBeFalsy();
    flags.chapter6_yugami_defeated = true;
    const commands = lateJoinCommands("fushima-town", flags);
    expect(spoken(commands)).not.toContain("わたしの祖父は");
    expect(spoken(commands)).toContain("追ってきました");
  });

  it("第7章・第8章の町では、誘いを全部断っていても仲間がそろう（この章からの会話は、全員いる前提）", () => {
    for (const town of ["fushima-town", "toushin-town"]) {
      const flags: Flags = Object.fromEntries([1, 2, 3, 4, 5, 6].map((n) => [`chapter${n}_yugami_defeated`, true]));
      apply(lateJoinCommands(town, flags), flags);
      expect(joined(flags), town).toEqual(LATE_JOINS.map((j) => j.name));
    }
  });
});
