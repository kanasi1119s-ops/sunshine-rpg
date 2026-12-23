import type { Combatant } from "./types";

/**
 * 芯環塔・環奥の敵（`docs/story/secret-boss.md` 4・5章、roadmap 6-8〜6-11）。
 * 数値は自動シミュレーション300回（`chapter12-balance.test.ts`）で調整する。Lv1の6人パーティに対する勝率の目安は、
 * 塔の強敵が約75〜85%、宝の番人・裂け目の守り手が約60〜70%、ラスト裏ボス「全環」が約30〜50%。
 */
export interface DungeonEnemyData {
  id: string;
  name: string;
  maxHp: number;
  attack: number;
  defense: number;
  speed: number;
  expReward: number;
}

export const DUNGEON_ENEMIES: DungeonEnemyData[] = [
  { id: "tower2-guard", name: "雲路の結晶獣", maxHp: 8956, attack: 114, defense: 34, speed: 29, expReward: 12633 },
  { id: "tower3-guard", name: "環光の番人", maxHp: 9957, attack: 121, defense: 35, speed: 30, expReward: 13896 },
  { id: "kanou3-guard", name: "裂け目の守り手", maxHp: 10526, attack: 127, defense: 37, speed: 31, expReward: 15198 },
  { id: "zenkan", name: "全環", maxHp: 11538, attack: 134, defense: 39, speed: 33, expReward: 16539 },
];

export function createDungeonEnemy(data: DungeonEnemyData): Combatant {
  return {
    id: data.id,
    name: data.name,
    maxHp: data.maxHp,
    hp: data.maxHp,
    maxMp: 0,
    mp: 0,
    attack: data.attack,
    defense: data.defense,
    speed: data.speed,
    isEnemy: true,
    guarding: false,
    expReward: data.expReward,
  };
}
