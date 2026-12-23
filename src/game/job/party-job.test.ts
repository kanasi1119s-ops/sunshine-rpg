import { describe, expect, it } from "vitest";
import { createInitialHeroStats } from "../battle/sample-battle";
import { battleSkillsOf, awardVictoryMastery, changeJob, isJobSystemUnlocked, MASTERY_PER_VICTORY, withJobBonus } from "./party-job";
import { createJobState, equipJob, starsOf } from "./mastery";

describe("ジョブの戦闘への接続", () => {
  it("アヤメ加入前は解禁されず、加入後に解禁される", () => {
    expect(isJobSystemUnlocked({})).toBe(false);
    expect(isJobSystemUnlocked({ chapter6_ayame_joined: true })).toBe(true);
  });

  it("未解禁・未装備なら能力値は変わらず、解禁＋装備でボーナスが乗る", () => {
    const base = createInitialHeroStats();
    const state = equipJob(createJobState(), "sword-guard");
    expect(withJobBonus(base, state, false)).toBe(base);
    expect(withJobBonus(base, createJobState(), true)).toBe(base);
    const boosted = withJobBonus(base, state, true);
    expect(boosted.attack).toBeGreaterThan(base.attack);
    expect(boosted.defense).toBeGreaterThan(base.defense);
  });

  it("勝利で、装備中のジョブだけ熟練度が増える", () => {
    const states = {
      hero: equipJob(createJobState(), "archer"),
      reto: createJobState(),
    };
    const next = awardVictoryMastery(states, ["hero", "reto", "nobody"]);
    expect(next.hero.mastery.archer).toBe(MASTERY_PER_VICTORY);
    expect(next.reto.mastery).toEqual({});
    expect(states.hero.mastery.archer).toBeUndefined();
  });

  it("勝った回数に合わせて☆が上がる（1回で☆2、8回で☆5、32回で☆9、98回で☆15。数戦では最大にならない）", () => {
    let states = changeJob({}, "hero", "flame-mage");
    const starsAt: Record<number, number> = {};
    for (let wins = 1; wins <= 98; wins++) {
      states = awardVictoryMastery(states, ["hero"]);
      starsAt[wins] = starsOf(states.hero, "flame-mage");
    }
    expect(starsAt[1]).toBe(2);
    expect(starsAt[4]).toBeLessThan(5);
    expect(starsAt[8]).toBe(5);
    expect(starsAt[32]).toBe(9);
    expect(starsAt[97]).toBe(14);
    expect(starsAt[98]).toBe(15);
  });

  it("効果つきの特技（全体攻撃・複数回・回復）も、戦闘用の特技として効果の種類が引き継がれる", () => {
    const fist = { equipped: "fist-fighter" as const, mastery: { "fist-fighter": 100000 } };
    const ripple = { equipped: "ripple-mage" as const, mastery: { "ripple-mage": 100000 } };
    const wave = battleSkillsOf({ equipped: "flame-mage" as const, mastery: { "flame-mage": 100000 } }, true).find((x) => x.name === "火照の波");
    expect(wave?.effect).toBe("damageAll");
    const combo = battleSkillsOf(fist, true).find((x) => x.name === "乱れ打ち");
    expect(combo).toMatchObject({ effect: "multi", hits: 3 });
    const heal = battleSkillsOf(ripple, true).find((x) => x.name === "水紋の癒し");
    expect(heal).toMatchObject({ effect: "heal", healRatio: 1.6 });
  });

  it("changeJob は状態のないキャラクターにも装備させる", () => {
    const states = changeJob({}, "mina", "ripple-mage");
    expect(states.mina.equipped).toBe("ripple-mage");
  });

  it("習得済みで戦闘に使える特技だけが、戦闘用の特技になる", () => {
    const learned = { equipped: "flame-mage" as const, mastery: { "flame-mage": 100000 } };
    const names = battleSkillsOf(learned, true).map((x) => x.name);
    expect(names).toContain("火照の灯");
    expect(names).toContain("火照の波");
    expect(names).toContain("火照の奔流");
    expect(battleSkillsOf(learned, false)).toEqual([]);
    expect(battleSkillsOf(undefined, true)).toEqual([]);
    expect(battleSkillsOf(createJobState(), true)).toEqual([]);
  });
});
