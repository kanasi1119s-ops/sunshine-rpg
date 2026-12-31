import { describe, expect, it } from "vitest";
import type { EventCommand } from "../event/types";
import { lateJoinCommands, LATE_JOINS } from "./late-join";
import { WORLD_MAPS } from "./world";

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
});
