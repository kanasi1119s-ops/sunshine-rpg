import { describe, expect, it } from "vitest";
import { COMPANIONS, createCompanionCombatant, MINA, RETO } from "./companions";
import { createChapter0Party } from "./chapter0-enemies";
import { createInitialHeroStats } from "./sample-battle";

describe("companions", () => {
  it("COMPANIONSにレトとミナが登録されている", () => {
    expect(COMPANIONS[RETO.id]).toBe(RETO);
    expect(COMPANIONS[MINA.id]).toBe(MINA);
  });

  it("createCompanionCombatantが現在のステータスを反映したCombatantを作る", () => {
    const stats = RETO.createInitialStats();
    const combatant = createCompanionCombatant(RETO, stats);
    expect(combatant.id).toBe("reto");
    expect(combatant.name).toBe("レト");
    expect(combatant.maxHp).toBe(stats.maxHp);
    expect(combatant.isEnemy).toBe(false);
  });

  it("ミナは水紋系の固有のとくぎを持つ", () => {
    expect(MINA.skill.name).toBe("水紋ノ波");
    const combatant = createCompanionCombatant(MINA, MINA.createInitialStats());
    expect(combatant.id).toBe("mina");
    expect(combatant.name).toBe("ミナ");
  });
});

describe("戦闘に出る名前", () => {
  it("レベルが上がっても、名前にレベルは付かない（知らせは名前だけで読めるようにする）", () => {
    for (const companion of Object.values(COMPANIONS)) {
      const stats = { ...companion.createInitialStats(), level: 12 };
      expect(createCompanionCombatant(companion, stats).name).toBe(companion.name);
    }
    const [hero] = createChapter0Party({ ...createInitialHeroStats(), level: 12 });
    expect(hero.name).toBe("ユーリ");
  });
});
