import { createBattleState, checkOutcome, runTurn, chooseEnemyAction } from "./battle-engine";
import type { BattleAction, Combatant } from "./types";
import { createRng } from "../random";
import { CHAPTER0_ITEM, CHAPTER0_SKILL, CHAPTER0_STARTING_ITEM_COUNT, createChapter0Party } from "./chapter0-enemies";
import { COMPANIONS, createCompanionCombatant } from "./companions";
import { createInitialHeroStats, SAMPLE_GROWTH, SAMPLE_WEAPON } from "./sample-battle";
import { statsAtLevel } from "../growth/level-up";
import { SHOP_ITEMS_BY_ID } from "../economy/shop";
import { battleSkillsOf, withJobBonus } from "../job/party-job";
import { masteryExpForStar } from "../job/mastery";
import type { JobId, JobState } from "../job/types";
import type { Skill } from "./types";

/**
 * バランス調整の自動シミュレーション用の共通部品（QA roles.md 3-6）。
 * 「その章に着く頃の想定レベル」のパーティ（ユーリ＋加入済みの仲間、レベル相応の能力値。装備は引数で指定）が、
 * 手堅い戦い方（HPが4割を切ったら灯り草、MPがあればとくぎ、それ以外はたたかう）で戦った結果を数える。
 */

/** 仲間の加入順（本編の順）。 */
export const JOIN_ORDER = ["reto", "mina", "guide", "orca", "ayame"] as const;

/**
 * 想定レベルのユーリと、加入済みの仲間 `companionCount` 人のパーティ。
 * `gearTier` が0なら最初の剣（+4）だけ。1〜9なら、お店のその段の武器・防具・飾りをユーリが持つ
 * （仲間は装備できない）。
 */
export function partyAtLevel(level: number, companionCount: number, gearTier = 0, jobStars = 0): Combatant[] {
  const heroStats = statsAtLevel(createInitialHeroStats(), SAMPLE_GROWTH, level);
  const bonus = (kind: "weapon" | "armor" | "charm", key: "attack" | "defense" | "maxHp") =>
    gearTier > 0 ? (SHOP_ITEMS_BY_ID[`${kind}-${gearTier}`].statBonus[key] ?? 0) : 0;
  const attack = gearTier > 0 ? bonus("weapon", "attack") : (SAMPLE_WEAPON.statBonus.attack ?? 0);
  const maxHp = heroStats.maxHp + bonus("charm", "maxHp");
  const equipped = {
    ...heroStats,
    attack: heroStats.attack + attack,
    defense: heroStats.defense + bonus("armor", "defense"),
    maxHp,
    hp: maxHp,
  };
  const party = createChapter0Party(level, withJobBonus(equipped, jobStateFor("hero", jobStars), jobStars > 0));
  for (const id of JOIN_ORDER.slice(0, companionCount)) {
    const def = COMPANIONS[id];
    const stats = statsAtLevel(def.createInitialStats(), def.growth, level);
    party.push(createCompanionCombatant(def, withJobBonus(stats, jobStateFor(id, jobStars), jobStars > 0)));
  }
  return party;
}

/** ジョブ込みの計算で使う、役割に合わせた標準的な初期ジョブの割り当て。 */
export const SIM_JOBS: Record<string, JobId> = {
  hero: "sword-guard",
  reto: "fist-fighter",
  mina: "ripple-mage",
  guide: "archer",
  orca: "earth-guard",
  ayame: "flame-mage",
};

/** そのキャラクターが、標準のジョブを☆`stars`まで育てた状態。0ならジョブなし。 */
function jobStateFor(id: string, stars: number): JobState | undefined {
  const job = SIM_JOBS[id];
  return stars > 0 ? { equipped: job, mastery: { [job]: masteryExpForStar(stars) } } : undefined;
}

function skillOf(id: string) {
  return id === "hero" ? CHAPTER0_SKILL : COMPANIONS[id].skill;
}

export interface FightResult {
  won: boolean;
  /** 戦闘後の、味方のHPの合計÷最大HPの合計。 */
  hpRatio: number;
}

/** 1回の戦闘を最後まで進める。敵は先頭の生きている1体を全員で狙う。 */
export function simulateFight(party: Combatant[], enemies: Combatant[], seed: number, jobStars = 0): FightResult {
  const rng = createRng(seed);
  let state = createBattleState(party.map((c) => ({ ...c })), enemies.map((c) => ({ ...c })));
  let itemCharges = CHAPTER0_STARTING_ITEM_COUNT;
  for (let turn = 0; turn < 100 && checkOutcome(state) === "ongoing"; turn++) {
    const actions: BattleAction[] = [];
    const target = state.enemies.find((e) => e.hp > 0);
    const lowest = [...state.party].filter((c) => c.hp > 0).sort((a, b) => a.hp / a.maxHp - b.hp / b.maxHp)[0];
    for (const member of state.party) {
      if (member.hp <= 0 || !target) {
        continue;
      }
      if (member.id === lowest?.id && member.hp <= member.maxHp * 0.4 && itemCharges > 0) {
        actions.push({ type: "item", actorId: member.id, targetId: member.id, item: CHAPTER0_ITEM });
        itemCharges--;
        continue;
      }
      const jobSkills: Skill[] = battleSkillsOf(jobStateFor(member.id, jobStars), jobStars > 0).filter((s) => s.mpCost <= member.mp);
      const heal = jobSkills.filter((s) => s.effect === "heal" || s.effect === "healAll").at(-1);
      if (heal && lowest && lowest.hp <= lowest.maxHp * 0.5) {
        actions.push({ type: "skill", actorId: member.id, targetId: lowest.id, skill: heal });
        continue;
      }
      // ダメージの特技は、自分のとくぎと比べて、合計の倍率がいちばん高いものを使う。
      const power = (s: Skill) => s.powerMultiplier * (s.effect === "multi" ? (s.hits ?? 1) : 1);
      const skill = jobSkills
        .filter((s) => s.effect === undefined || s.effect === "multi" || s.effect === "damageAll")
        .reduce((best, s) => (power(s) > power(best) || best.mpCost > member.mp ? s : best), skillOf(member.id));
      if (member.mp >= skill.mpCost) {
        actions.push({ type: "skill", actorId: member.id, targetId: target.id, skill });
      } else {
        actions.push({ type: "attack", actorId: member.id, targetId: target.id });
      }
    }
    for (const enemy of state.enemies) {
      if (enemy.hp > 0) {
        actions.push(chooseEnemyAction(enemy, state.party, rng));
      }
    }
    state = runTurn(state, actions, rng);
  }
  const maxSum = party.reduce((sum, c) => sum + c.maxHp, 0);
  const hpSum = state.party.reduce((sum, c) => sum + Math.max(0, c.hp), 0);
  return { won: checkOutcome(state) === "won", hpRatio: hpSum / maxSum };
}

/** ジョブを装備し、覚えた特技も使う場合の勝率。 */
export function jobWinRate(level: number, companionCount: number, gearTier: number, jobStars: number, makeEnemies: () => Combatant[]): { rate: number; hpRatio: number } {
  return winRate(partyAtLevel(level, companionCount, gearTier, jobStars), makeEnemies, 300, jobStars);
}

export function winRate(party: Combatant[], makeEnemies: () => Combatant[], trials = 300, jobStars = 0): { rate: number; hpRatio: number } {
  let wins = 0;
  let hp = 0;
  for (let seed = 0; seed < trials; seed++) {
    const result = simulateFight(party, makeEnemies(), seed, jobStars);
    if (result.won) {
      wins++;
      hp += result.hpRatio;
    }
  }
  return { rate: wins / trials, hpRatio: wins > 0 ? hp / wins : 0 };
}
