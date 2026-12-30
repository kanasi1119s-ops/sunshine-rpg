import { describe, expect, it } from "vitest";
import { battleSkillsOf } from "../job/party-job";
import { ADVANCED_JOBS, DIVINE_JOBS, INITIAL_JOBS, LEGEND_JOBS } from "../job/jobs";
import { BattleController } from "./battle-controller";
import type { Combatant } from "./types";

const jobs = [...INITIAL_JOBS, ...ADVANCED_JOBS, ...DIVINE_JOBS, ...LEGEND_JOBS];
const mastery = Object.fromEntries(jobs.map((j) => [j.id, 999999]));
const ALL_SKILLS = jobs.flatMap((job) => battleSkillsOf({ equipped: job.id, mastery }, true));

/** 毎回同じ並びになる乱数。 */
function seeded(seed: number): () => number {
  let s = seed;
  return () => {
    s = (s * 48271) % 2147483647;
    return s / 2147483647;
  };
}

const unit = (id: string, isEnemy: boolean, rng: () => number): Combatant => {
  const hp = isEnemy ? 200 + Math.floor(rng() * 800) : 80 + Math.floor(rng() * 200);
  const mp = Math.floor(rng() * 20);
  return { id, name: id, maxHp: hp, hp, maxMp: mp, mp, attack: 30, defense: 10, speed: 1 + Math.floor(rng() * 20), isEnemy, guarding: false };
};

describe("戦闘をでたらめに操作しても、止まらず、数がおかしくならない", () => {
  it("全ジョブの特技・MP不足・もどる・どうぐを混ぜた300戦", () => {
    let rejected = 0;
    for (let seed = 1; seed <= 300; seed++) {
      const rng = seeded(seed);
      const party = ["a", "b", "c"].map((id) => unit(id, false, rng));
      const pick = () => ALL_SKILLS[Math.floor(rng() * ALL_SKILLS.length)];
      const controller = new BattleController(party, [unit("x", true, rng), unit("y", true, rng)], rng, {
        skills: { a: pick(), b: pick(), c: pick() },
        item: { id: "herb", name: "灯り草", healAmount: 20 },
        itemStock: 3,
        extraSkills: { a: [pick(), pick(), pick()], b: [pick()] },
      });
      let steps = 0;
      while (controller.getUiState().kind !== "finished" && steps++ < 20000) {
        const r = rng();
        if (r < 0.3) controller.moveCursor(rng() < 0.5 ? 1 : -1);
        else if (r < 0.36) controller.cancel();
        else if (!controller.confirm()) rejected++;
        for (const c of [...controller.getState().party, ...controller.getState().enemies]) {
          expect(c.mp, `seed ${seed}`).toBeGreaterThanOrEqual(0);
          expect(c.hp, `seed ${seed}`).toBeGreaterThanOrEqual(0);
          expect(c.hp, `seed ${seed}`).toBeLessThanOrEqual(c.maxHp);
        }
        const ui = controller.getUiState();
        if (ui.kind === "command" && ui.itemStock !== undefined) expect(ui.itemStock).toBeGreaterThanOrEqual(0);
      }
      expect(controller.getUiState().kind, `seed ${seed}`).toBe("finished");
    }
    // MP不足で断る場面も、実際に通っている。
    expect(rejected).toBeGreaterThan(0);
  });
});
