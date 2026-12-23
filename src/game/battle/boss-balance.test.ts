import { describe, expect, it } from "vitest";
import { jobWinRate, partyAtLevel, winRate } from "./balance-helpers";
import type { Combatant } from "./types";
import { createMugikanoYugami } from "./chapter1-enemies";
import { createGarasukoYugami } from "./chapter2-enemies";
import { createTetsukusariYugami } from "./chapter3-enemies";
import { createSanoneSunaarashiYugami } from "./chapter4-enemies";
import { createKiriYogenYugami } from "./chapter5-enemies";
import { createShimoharaShisakukiYugami } from "./chapter6-enemies";
import { createFushimaKanshitakuYugami } from "./chapter7-enemies";
import { createToushinBanninYugami } from "./chapter8-enemies";
import { createKyotoukyuEdreaYugami } from "./chapter9-enemies";
import { createDeepEchoYugami, createShogenYugami } from "./chapter10-enemies";
import { createGodYugami, GODS } from "./chapter11-enemies";
import { createDungeonEnemy, DUNGEON_ENEMIES } from "./chapter12-enemies";

/**
 * 全ボスのバランス（roadmap 7-2・7-7）。各ボスは、「その章に着く頃の想定レベル」の仲間つきパーティ
 * （ユーリ＋加入済みの仲間、レベル相応の能力値。ユーリは「ひとつ前の町の店の装備」）が、手堅い戦い方で戦った勝率が目安に入るよう調整している。
 * 装備の段は、第N章のボスならN段目、クリア後は9段目（いちばん上）。
 * 装備を買わなくても、レベルを上げれば勝てることも確かめる。
 * 想定レベルは、ランダムエンカウントで1レベル上がるのに約5戦かかる前提（`docs/design/battle.md`）で、章ごとに約2レベルずつ上がる想定。
 * 序章のボスだけは、Lv1のユーリ1人で調整している（`chapter0-balance.test.ts`）。
 */
interface BossCase {
  name: string;
  level: number;
  companions: number;
  make: () => Combatant;
  /** 目安の勝率（±0.1の範囲に入っていればよい）。 */
  target: number;
  /** ユーリが持っている想定の、お店の装備の段（1〜9）。 */
  gear: number;
}

const dungeon = (id: string) => DUNGEON_ENEMIES.find((e) => e.id === id)!;

const CASES: BossCase[] = [
  { name: "第1章「水涸れの歪み」", level: 5, companions: 1, make: createMugikanoYugami, target: 0.78, gear: 1 },
  { name: "第2章「積荷の歪み」", level: 7, companions: 2, make: createGarasukoYugami, target: 0.83, gear: 2 },
  { name: "第3章「実験の歪み」", level: 9, companions: 3, make: createTetsukusariYugami, target: 0.78, gear: 3 },
  { name: "第4章「砂嵐の歪み」", level: 11, companions: 4, make: createSanoneSunaarashiYugami, target: 0.76, gear: 4 },
  { name: "第5章「予言の歪み」", level: 13, companions: 4, make: createKiriYogenYugami, target: 0.75, gear: 5 },
  { name: "第6章「試作機の歪み」", level: 15, companions: 4, make: createShimoharaShisakukiYugami, target: 0.72, gear: 6 },
  { name: "第7章「監視卓の歪み」", level: 17, companions: 5, make: createFushimaKanshitakuYugami, target: 0.75, gear: 7 },
  { name: "第8章「灯芯都の番人の歪み」", level: 19, companions: 5, make: createToushinBanninYugami, target: 0.74, gear: 8 },
  { name: "終章「虚灯をまとうエドレア」", level: 21, companions: 5, make: createKyotoukyuEdreaYugami, target: 0.74, gear: 9 },
  { name: "深部の中ボス「歪みの残響」", level: 23, companions: 5, make: createDeepEchoYugami, target: 0.89, gear: 9 },
  { name: "裏ボス「初源の歪み」", level: 25, companions: 5, make: createShogenYugami, target: 0.48, gear: 9 },
  ...GODS.map((god, i) => ({
    name: `8神 ${god.kind}「${god.name}」`,
    level: 28,
    companions: 5,
    make: () => createGodYugami(god),
    target: [0.74, 0.71, 0.7, 0.74, 0.72, 0.64, 0.71, 0.64][i],
    gear: 9,
  })),
  { name: "塔の強敵「雲路の結晶獣」", level: 30, companions: 5, make: () => createDungeonEnemy(dungeon("tower2-guard")), target: 0.84, gear: 9 },
  { name: "塔の宝の番人「環光の番人」", level: 32, companions: 5, make: () => createDungeonEnemy(dungeon("tower3-guard")), target: 0.67, gear: 9 },
  { name: "環奥の「裂け目の守り手」", level: 34, companions: 5, make: () => createDungeonEnemy(dungeon("kanou3-guard")), target: 0.6, gear: 9 },
  { name: "ラスト裏ボス「全環」", level: 36, companions: 5, make: () => createDungeonEnemy(dungeon("zenkan")), target: 0.36, gear: 9 },
];

describe("ボスのバランス（想定レベルの仲間つきパーティ、300回のシミュレーション）", () => {
  for (const c of CASES) {
    it(`${c.name}（Lv${c.level}）: 勝率が目安${Math.round(c.target * 100)}%の前後`, () => {
      const { rate } = winRate(partyAtLevel(c.level, c.companions, c.gear), () => [c.make()]);
      expect(rate, `勝率 ${(rate * 100).toFixed(1)}%`).toBeGreaterThanOrEqual(c.target - 0.1);
      expect(rate, `勝率 ${(rate * 100).toFixed(1)}%`).toBeLessThanOrEqual(c.target + 0.1);
    });
  }

  it("装備を買わなくても、本編のボスは想定より8レベル高ければ半分以上勝てる（詰まらない）", () => {
    for (const c of CASES.slice(0, 9)) {
      const { rate } = winRate(partyAtLevel(c.level + 8, c.companions), () => [c.make()]);
      expect(rate, `${c.name} 勝率 ${(rate * 100).toFixed(1)}%`).toBeGreaterThanOrEqual(0.5);
    }
  });

  it("ジョブ（アヤメ加入後の第7章から）を使うと、使わないより勝ちにくくなることはない", () => {
    // ☆の数は、その章までに勝つ回数の見積もり（仮）。ジョブ込みの勝率は `docs/design/battle.md` に記録している。
    const stars = [5, 7, 8];
    CASES.slice(6, 9).forEach((c, i) => {
      const plain = winRate(partyAtLevel(c.level, c.companions, c.gear), () => [c.make()]).rate;
      const withJobs = jobWinRate(c.level, c.companions, c.gear, stars[i], () => [c.make()]).rate;
      expect(withJobs, `${c.name} ジョブあり ${(withJobs * 100).toFixed(1)}%`).toBeGreaterThanOrEqual(plain);
    });
  });

  it("章が進むほど、ボスの体力は大きくなる（本編のボス）", () => {
    const hps = [createMugikanoYugami, createGarasukoYugami, createTetsukusariYugami, createSanoneSunaarashiYugami, createKiriYogenYugami, createShimoharaShisakukiYugami, createFushimaKanshitakuYugami, createToushinBanninYugami, createKyotoukyuEdreaYugami].map((f) => f().maxHp);
    for (let i = 1; i < hps.length; i++) {
      expect(hps[i], `第${i + 1}章のボスが、前の章より体力が小さい`).toBeGreaterThan(hps[i - 1]);
    }
  });
});
