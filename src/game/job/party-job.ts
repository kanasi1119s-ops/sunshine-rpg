import { applyStatBonus } from "../items/equipment";
import type { LeveledStats } from "../growth/types";
import type { Skill } from "../battle/types";
import { computeJobBonus, equipJob, gainMastery, createJobState, learnedSkills } from "./mastery";
import type { JobId, JobState } from "./types";

/** このフラグが立つと、ジョブチェンジ機能が使える（第6章でアヤメが仲間に加わったとき）。 */
export const JOB_UNLOCK_FLAG = "chapter6_ayame_joined";

/** ジョブ画面に並べるキャラクター（主人公は "hero"）。 */
export function isJobSystemUnlocked(flags: Record<string, boolean | undefined>): boolean {
  return flags[JOB_UNLOCK_FLAG] === true;
}

/** 戦闘用の能力値に、装備中ジョブのボーナスを足す。ジョブ未装備・機能未解禁ならそのまま返す。 */
export function withJobBonus(
  stats: LeveledStats,
  state: JobState | undefined,
  unlocked: boolean,
): LeveledStats {
  if (!unlocked || !state?.equipped) {
    return stats;
  }
  return applyStatBonus(stats, computeJobBonus(state));
}

/**
 * 1回の勝利で入る熟練度経験値（数値は仮）。敵の強さや経験値に関係なく、いつも同じ。
 * ☆2は1回、☆5は8回、☆9は32回、☆15は98回の勝利で届く。
 * 以前は「経験値の半分」だったので、ジョブ解禁後の数戦で☆15になっていた（`docs/decisions.md`）。
 */
export const MASTERY_PER_VICTORY = 12;

export function awardVictoryMastery(
  states: Record<string, JobState>,
  memberIds: string[],
): Record<string, JobState> {
  const next = { ...states };
  for (const id of memberIds) {
    const state = next[id];
    if (state) {
      next[id] = gainMastery(state, MASTERY_PER_VICTORY);
    }
  }
  return next;
}

/** ジョブ画面で選ぶ。まだ状態を持たないキャラクターには新しい状態を作る。 */
export function changeJob(
  states: Record<string, JobState>,
  memberId: string,
  jobId: JobId,
): Record<string, JobState> {
  return { ...states, [memberId]: equipJob(states[memberId] ?? createJobState(), jobId) };
}

/** 習得済みの特技のうち、戦闘で使えるものを戦闘用の形にして返す。機能が未解禁なら空。 */
export function battleSkillsOf(state: JobState | undefined, unlocked: boolean): Skill[] {
  if (!unlocked || !state) {
    return [];
  }
  return learnedSkills(state).flatMap((skill) =>
    skill.battle
      ? [{ id: `job:${skill.name}`, name: skill.name, ...skill.battle }]
      : [],
  );
}
