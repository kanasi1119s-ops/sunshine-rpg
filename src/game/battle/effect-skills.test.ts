import { describe, expect, it } from "vitest";
import { applyAction, createBattleState, runTurn } from "./battle-engine";
import { BattleController } from "./battle-controller";
import { battleSeFor } from "./battle-se";
import { battleEffectFor } from "./battle-effect";
import type { Combatant, Skill } from "./types";

function make(overrides: Partial<Combatant> & { id: string }): Combatant {
  return { name: overrides.id, maxHp: 100, hp: 100, maxMp: 20, mp: 20, attack: 20, defense: 4, speed: 10, isEnemy: false, guarding: false, ...overrides };
}
const rng = () => 0.5;

const combo: Skill = { id: "combo", name: "二連打", mpCost: 3, powerMultiplier: 1.0, effect: "multi", hits: 2 };
const wave: Skill = { id: "wave", name: "火照の波", mpCost: 5, powerMultiplier: 1.0, effect: "damageAll" };
const heal: Skill = { id: "heal", name: "水紋の癒し", mpCost: 3, powerMultiplier: 0, effect: "heal", healRatio: 1.5 };
const rain: Skill = { id: "rain", name: "水紋の慈雨", mpCost: 8, powerMultiplier: 0, effect: "healAll", healRatio: 1.0 };

describe("効果つきの特技（エンジン）", () => {
  it("multi: 敵1体に指定回数ぶんダメージを与え、MPを1回だけ使う。途中で倒したら止まる", () => {
    const state = createBattleState([make({ id: "hero" })], [make({ id: "e1", isEnemy: true }), make({ id: "e2", isEnemy: true })]);
    const after = applyAction(state, { type: "skill", actorId: "hero", targetId: "e1", skill: combo }, rng);
    const dmg = 100 - after.enemies[0].hp;
    expect(dmg).toBeGreaterThan(20); // 1回ぶんより多い（2回ぶん）
    expect(after.enemies[1].hp).toBe(100);
    expect(after.party[0].mp).toBe(17);
    expect(after.log.filter((l) => l.includes("二連打")).length).toBe(2);
    const weak = createBattleState([make({ id: "hero" })], [make({ id: "e1", isEnemy: true, hp: 3 })]);
    const killed = applyAction(weak, { type: "skill", actorId: "hero", targetId: "e1", skill: combo }, rng);
    expect(killed.log.filter((l) => l.includes("二連打")).length).toBe(1);
  });

  it("damageAll: 生きている敵全員にダメージを与え、倒れた敵は狙わない", () => {
    const state = createBattleState(
      [make({ id: "hero" })],
      [make({ id: "e1", isEnemy: true }), make({ id: "e2", isEnemy: true }), make({ id: "e3", isEnemy: true, hp: 0 })],
    );
    const after = applyAction(state, { type: "skill", actorId: "hero", targetId: "e1", skill: wave }, rng);
    expect(after.enemies[0].hp).toBeLessThan(100);
    expect(after.enemies[1].hp).toBeLessThan(100);
    expect(after.enemies[2].hp).toBe(0);
    expect(after.party[0].mp).toBe(15);
  });

  it("heal: 味方1人を「こうげき×割合」だけ回復する（最大HPまで）。倒れている味方には使えない", () => {
    const state = createBattleState([make({ id: "hero" }), make({ id: "ally", hp: 40 })], [make({ id: "e", isEnemy: true })]);
    const after = applyAction(state, { type: "skill", actorId: "hero", targetId: "ally", skill: heal }, rng);
    expect(after.party[1].hp).toBe(70); // 20 × 1.5 = 30
    expect(after.party[0].mp).toBe(17);
    const full = applyAction(state, { type: "skill", actorId: "hero", targetId: "hero", skill: heal }, rng);
    expect(full.party[0].hp).toBe(100);
    const dead = createBattleState([make({ id: "hero" }), make({ id: "ally", hp: 0 })], [make({ id: "e", isEnemy: true })]);
    const none = applyAction(dead, { type: "skill", actorId: "hero", targetId: "ally", skill: heal }, rng);
    expect(none.party[1].hp).toBe(0);
    expect(none.party[0].mp).toBe(20);
  });

  it("healAll: 生きている味方全員を回復する。倒れている味方は回復しない", () => {
    const state = createBattleState(
      [make({ id: "hero", hp: 10 }), make({ id: "a", hp: 50 }), make({ id: "b", hp: 0 })],
      [make({ id: "e", isEnemy: true })],
    );
    const after = applyAction(state, { type: "skill", actorId: "hero", targetId: "hero", skill: rain }, rng);
    expect(after.party[0].hp).toBe(30);
    expect(after.party[1].hp).toBe(70);
    expect(after.party[2].hp).toBe(0);
  });

  it("MPが足りないと、何も起きない", () => {
    const state = createBattleState([make({ id: "hero", mp: 1 })], [make({ id: "e", isEnemy: true })]);
    const after = applyAction(state, { type: "skill", actorId: "hero", targetId: "e", skill: wave }, rng);
    expect(after.enemies[0].hp).toBe(100);
    expect(after.log.at(-1)).toContain("MPが足りず");
  });
});

describe("HPを支払う特技・一撃で倒すチャンスつきの特技", () => {
  const breaker: Skill = { id: "b", name: "破戒の一撃", mpCost: 3, powerMultiplier: 2.5, hpCost: 0.1 };
  const bug: Skill = { id: "k", name: "羽音", mpCost: 8, powerMultiplier: 1.0, koChance: 0.5 };

  it("HPを支払ってから、強くダメージを与える。HPは1より下がらない", () => {
    const state = createBattleState([make({ id: "hero", hp: 100 })], [make({ id: "e", isEnemy: true })]);
    const after = applyAction(state, { type: "skill", actorId: "hero", targetId: "e", skill: breaker }, rng);
    expect(after.party[0].hp).toBe(90);
    expect(after.enemies[0].hp).toBeLessThan(100 - 30);
    const low = createBattleState([make({ id: "hero", hp: 5 })], [make({ id: "e", isEnemy: true })]);
    const lowAfter = applyAction(low, { type: "skill", actorId: "hero", targetId: "e", skill: breaker }, rng);
    expect(lowAfter.party[0].hp).toBe(1);
  });

  it("一撃で倒すチャンス: 乱数が当たりなら倒れ、外れなら普通のダメージ。強敵（最大HP500超）には効かない", () => {
    const state = createBattleState([make({ id: "hero" })], [make({ id: "e", isEnemy: true })]);
    const hit = applyAction(state, { type: "skill", actorId: "hero", targetId: "e", skill: bug }, () => 0.1);
    expect(hit.enemies[0].hp).toBe(0);
    const miss = applyAction(state, { type: "skill", actorId: "hero", targetId: "e", skill: bug }, () => 0.9);
    expect(miss.enemies[0].hp).toBeGreaterThan(0);
    expect(miss.enemies[0].hp).toBeLessThan(100);
    const boss = createBattleState([make({ id: "hero" })], [make({ id: "boss", isEnemy: true, maxHp: 800, hp: 800 })]);
    const immune = applyAction(boss, { type: "skill", actorId: "hero", targetId: "boss", skill: bug }, () => 0.1);
    expect(immune.enemies[0].hp).toBeGreaterThan(0);
  });
});

describe("効果つきの特技（コマンド選択）", () => {
  const skills = { hero: { id: "base", name: "とくぎ", mpCost: 1, powerMultiplier: 1.2 } };
  const item = { id: "i", name: "薬", healAmount: 10 };
  const start = (extra: Skill[]) =>
    new BattleController(
      [make({ id: "hero" }), make({ id: "ally", hp: 50 })],
      [make({ id: "e1", isEnemy: true, hp: 1000, speed: 1 }), make({ id: "e2", isEnemy: true, hp: 1000, speed: 1 })],
      rng,
      { skills, item, extraSkills: { hero: extra } },
    );
  const chooseSkill = (controller: BattleController, index: number) => {
    controller.moveCursor(1); // 「とくぎ」
    controller.confirm();
    for (let i = 0; i < index; i++) {
      controller.moveCursor(1);
    }
    controller.confirm();
  };

  it("回復の特技は、味方を対象に選ぶ", () => {
    const controller = start([heal]);
    chooseSkill(controller, 1);
    const ui = controller.getUiState();
    expect(ui.kind).toBe("target");
    if (ui.kind === "target") {
      expect(ui.candidateIds).toEqual(["hero", "ally"]);
    }
  });

  it("敵全体・味方全体の特技は、対象を選ばずに、次の人のコマンドへ進む", () => {
    for (const skill of [wave, rain]) {
      const controller = start([skill]);
      chooseSkill(controller, 1);
      expect(controller.getUiState()).toEqual({ kind: "command", actorId: "ally", cursor: 0 });
    }
  });

  it("1体を狙う特技は、これまでどおり敵を対象に選ぶ", () => {
    const controller = start([combo]);
    chooseSkill(controller, 1);
    const ui = controller.getUiState();
    expect(ui.kind === "target" && ui.candidateIds).toEqual(["e1", "e2"]);
  });
});

describe("かばう・びっくり箱", () => {
  const cover: Skill = { id: "c", name: "かばう", mpCost: 2, powerMultiplier: 0, effect: "cover" };
  const box: Skill = { id: "s", name: "びっくり箱", mpCost: 5, powerMultiplier: 0, effect: "surprise" };
  const base = () =>
    createBattleState(
      [make({ id: "guard", speed: 1 }), make({ id: "ally", hp: 60 })],
      [make({ id: "e", isEnemy: true, speed: 99 })],
    );
  const hitAlly = { type: "attack", actorId: "e", targetId: "ally" } as const;

  it("かばう: 敵より遅くても先に構え、仲間の代わりに半分のダメージを受ける。次のターンには効かない", () => {
    const after = runTurn(base(), [{ type: "skill", actorId: "guard", targetId: "guard", skill: cover }, hitAlly], rng);
    expect(after.party[1].hp).toBe(60);
    const plain = runTurn(base(), [hitAlly], rng);
    const full = 60 - plain.party[1].hp;
    expect(100 - after.party[0].hp).toBe(Math.ceil(full / 2));
    expect(after.log).toContain("guard が ally をかばった！");
    expect(after.party[0].mp).toBe(18);
    const next = runTurn(after, [hitAlly], rng);
    expect(next.party[1].hp).toBeLessThan(60);
  });

  it("びっくり箱: 6通りのどれが出ても、MPを使い、味方は倒れない", () => {
    for (let i = 0; i < 6; i++) {
      const state = createBattleState([make({ id: "hero", hp: 1 })], [make({ id: "e", isEnemy: true })]);
      const after = applyAction(state, { type: "skill", actorId: "hero", targetId: "hero", skill: box }, () => (i + 0.5) / 6);
      expect(after.party[0].mp).toBe(15);
      expect(after.party[0].hp).toBeGreaterThanOrEqual(1);
      expect(after.log.length).toBeGreaterThanOrEqual(2);
    }
  });

  it("かばう・びっくり箱は、対象を選ばずに決まる", () => {
    for (const skill of [cover, box]) {
      const controller = new BattleController([make({ id: "hero" }), make({ id: "ally" })], [make({ id: "e", isEnemy: true })], rng, {
        skills: {},
        item: { id: "i", name: "薬", healAmount: 1 },
        extraSkills: { hero: [skill] },
      });
      controller.moveCursor(1);
      controller.confirm();
      controller.moveCursor(1);
      controller.confirm();
      expect(controller.getUiState()).toEqual({ kind: "command", actorId: "ally", cursor: 0 });
    }
  });
});

describe("かばう・びっくり箱の知らせの音と演出", () => {
  it("どの知らせにも、音か、続く文の音がある", () => {
    const party = ["ユーリ", "ミナ"];
    expect(battleSeFor("ユーリ が ミナ をかばった！", party)).toBe("guard");
    expect(battleSeFor("ユーリ は びっくり箱 を開けた！", party)).toBe("chest");
    expect(battleSeFor("けむりがもくもくと出てきた！", party)).toBe("poison");
    expect(battleSeFor("紙ふぶきが舞っただけだった……", party)).toBe("miss");
    expect(battleSeFor("ユーリ の びっくり箱の花火！ 敵 に 12 のダメージ", party)).toBe("fire");
  });

  it("かばう・びっくり箱の人の上に光を出す", () => {
    const party = ["ユーリ", "ミナ"];
    for (const text of ["ユーリ は仲間の前に立って、身を守っている", "ユーリ が ミナ をかばった！", "ユーリ は びっくり箱 を開けた！"]) {
      expect(battleEffectFor(text, party)).toMatchObject({ target: "ユーリ", element: "buff" });
    }
  });
});
