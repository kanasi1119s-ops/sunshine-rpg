import { computeDamage, computeFleeChance } from "./formulas";
import type { BattleAction, BattleState, Combatant, Skill } from "./types";
import { effectiveStat, findCombatant, isAlive, STAT_LABELS } from "./types";

export function createBattleState(party: Combatant[], enemies: Combatant[]): BattleState {
  return {
    party: party.map((c) => ({ ...c, guarding: false, covering: false })),
    enemies: enemies.map((c) => ({ ...c, guarding: false, covering: false })),
    log: [],
    fled: false,
  };
}

export type BattleOutcome = "won" | "lost" | "fled" | "ongoing";

export function checkOutcome(state: BattleState): BattleOutcome {
  if (state.fled) {
    return "fled";
  }
  if (state.party.every((c) => !isAlive(c))) {
    return "lost";
  }
  if (state.enemies.every((c) => !isAlive(c))) {
    return "won";
  }
  return "ongoing";
}

/** すばやさが高い順に並べる。行動不能（戦闘不能）は除く。同速は乱数で決める。 */
export function resolveTurnOrder(combatants: Combatant[], rng: () => number): Combatant[] {
  return [...combatants]
    .filter(isAlive)
    .map((c) => ({ c, tiebreak: rng() }))
    .sort((a, b) => effectiveStat(b.c, "speed") - effectiveStat(a.c, "speed") || b.tiebreak - a.tiebreak)
    .map(({ c }) => c);
}

function averageSpeed(combatants: Combatant[]): number {
  const alive = combatants.filter(isAlive);
  if (alive.length === 0) {
    return 0;
  }
  return alive.reduce((sum, c) => sum + c.speed, 0) / alive.length;
}

/** 敵が味方をねらったとき、かばっている仲間がいれば、その仲間が代わりに受ける。 */
function coveredTarget(next: BattleState, actor: Combatant, target: Combatant): Combatant {
  if (!actor.isEnemy || target.isEnemy) {
    return target;
  }
  const coverer = next.party.find((c) => c.covering && isAlive(c) && c.id !== target.id);
  if (!coverer) {
    return target;
  }
  next.log.push(`${coverer.name} が ${target.name} をかばった！`);
  return coverer;
}

/**
 * 「びっくり箱」。6通りのうち1つが起きる（良いこと4つ・困ること2つ。数値は仮）。
 * 困ることでも、味方が倒れることはない。
 */
function openSurpriseBox(next: BattleState, actor: Combatant, skill: Skill, rng: () => number): void {
  const allies = (actor.isEnemy ? next.enemies : next.party).filter(isAlive);
  const foes = (actor.isEnemy ? next.party : next.enemies).filter(isAlive);
  next.log.push(`${actor.name} は ${skill.name} を開けた！`);
  switch (Math.min(5, Math.floor(rng() * 6))) {
    case 0:
      next.log.push("花火が飛び出した！");
      for (const foe of foes) {
        // 名前に「花火」を入れて、火の音と絵が出るようにする。
        dealDamage(next, actor, foe, `${skill.name}の花火`, 1.6, rng);
      }
      return;
    case 1:
      next.log.push("あまいお菓子が降ってきた！");
      for (const ally of allies) {
        healOne(next, actor, ally, { ...skill, healRatio: 1.2 });
      }
      return;
    case 2:
      next.log.push("にぎやかな笛の音がひびいた！");
      for (const ally of allies) {
        applyMod(next, actor, ally, { ...skill, stat: "attack", mult: 1.3, turns: 3 });
      }
      return;
    case 3:
      next.log.push("大きなお面が飛び出して、敵がひるんだ！");
      for (const foe of foes) {
        applyMod(next, actor, foe, { ...skill, stat: "attack", mult: 0.7, turns: 3 });
      }
      return;
    case 4:
      next.log.push("けむりがもくもくと出てきた！");
      for (const ally of allies) {
        const amount = Math.min(Math.ceil(ally.maxHp * 0.08), Math.max(0, ally.hp - 1));
        ally.hp -= amount;
        next.log.push(`${actor.name} の ${skill.name}！ ${ally.name} に ${amount} のダメージ`);
      }
      return;
    default:
      next.log.push("紙ふぶきが舞っただけだった……");
  }
}

/** 1体にダメージを与え、ログに書く（防御中は半分）。倒したらそのログも書く。 */
function dealDamage(next: BattleState, actor: Combatant, target: Combatant, skillName: string, powerMultiplier: number, rng: () => number): void {
  const { amount, critical } = computeDamage(effectiveStat(actor, "attack"), effectiveStat(target, "defense"), powerMultiplier, rng);
  const finalAmount = target.guarding ? Math.ceil(amount / 2) : amount;
  target.hp = Math.max(0, target.hp - finalAmount);
  next.log.push(`${actor.name} の ${skillName}！ ${critical ? "会心の一撃！ " : ""}${target.name} に ${finalAmount} のダメージ`);
  if (!isAlive(target)) {
    next.log.push(`${target.name} を倒した！`);
  }
}

/** 味方のHPを回復し、ログに書く。 */
function healOne(next: BattleState, actor: Combatant, target: Combatant, skill: Skill): void {
  const amount = Math.max(1, Math.round(actor.attack * (skill.healRatio ?? 1)));
  const before = target.hp;
  target.hp = Math.min(target.maxHp, target.hp + amount);
  next.log.push(`${actor.name} の ${skill.name}！ ${target.name} のHPが ${target.hp - before} 回復した`);
}

/** 能力の強化・弱体をかけ、ログに書く。同じ能力にかけ直すと、上書きする。 */
function applyMod(next: BattleState, actor: Combatant, target: Combatant, skill: Skill): void {
  const stat = skill.stat ?? "attack";
  const mult = skill.mult ?? 1.3;
  target.mods = { ...target.mods, [stat]: { mult, turns: skill.turns ?? 3 } };
  next.log.push(`${actor.name} の ${skill.name}！ ${target.name} の${STAT_LABELS[stat]}が${mult >= 1 ? "上がった" : "下がった"}`);
}

/** ターンの終わりに、強化・弱体と眠りの残りターンを1ずつ減らす（0になったら消える）。 */
function tickStatuses(state: BattleState): void {
  for (const c of [...state.party, ...state.enemies]) {
    if (c.mods) {
      const mods: NonNullable<Combatant["mods"]> = {};
      for (const [key, mod] of Object.entries(c.mods) as [keyof typeof STAT_LABELS, { mult: number; turns: number }][]) {
        if (mod.turns > 1) {
          mods[key] = { mult: mod.mult, turns: mod.turns - 1 };
        }
      }
      c.mods = Object.keys(mods).length > 0 ? mods : undefined;
    }
    if (c.sleep) {
      c.sleep = c.sleep > 1 ? c.sleep - 1 : undefined;
    }
  }
}

/** 効果つきの特技（複数回・敵全体・回復・強化・弱体・眠り・かばう・びっくり箱）を適用する。MPが足りない・対象がいないときは何も起きない。 */
function applyEffectSkill(next: BattleState, actor: Combatant, skill: Skill, targetId: string, rng: () => number): BattleState {
  const allies = actor.isEnemy ? next.enemies : next.party;
  const foes = actor.isEnemy ? next.party : next.enemies;
  if (actor.mp < skill.mpCost) {
    next.log.push(`${actor.name} はMPが足りず ${skill.name} を使えなかった`);
    return next;
  }
  if (skill.hpCost) {
    const cost = Math.min(Math.round(actor.maxHp * skill.hpCost), Math.max(0, actor.hp - 1));
    actor.hp -= cost;
    next.log.push(`${actor.name} は ${cost} のHPを支払った`);
  }
  switch (skill.effect) {
    case "cover": {
      actor.mp -= skill.mpCost;
      actor.covering = true;
      // かばっているあいだは、ぼうぎょと同じく受けるダメージが半分になる。
      actor.guarding = true;
      next.log.push(`${actor.name} は仲間の前に立って、身を守っている`);
      return next;
    }
    case "surprise": {
      actor.mp -= skill.mpCost;
      openSurpriseBox(next, actor, skill, rng);
      return next;
    }
    case "multi": {
      const target = findCombatant(next, targetId);
      if (!target || !isAlive(target)) {
        return next;
      }
      actor.mp -= skill.mpCost;
      for (let i = 0; i < (skill.hits ?? 2) && isAlive(target); i++) {
        dealDamage(next, actor, target, skill.name, skill.powerMultiplier, rng);
      }
      return next;
    }
    case "damageAll": {
      actor.mp -= skill.mpCost;
      for (const foe of foes.filter(isAlive)) {
        dealDamage(next, actor, foe, skill.name, skill.powerMultiplier, rng);
      }
      return next;
    }
    case "heal": {
      const target = allies.find((c) => c.id === targetId);
      if (!target || !isAlive(target)) {
        return next;
      }
      actor.mp -= skill.mpCost;
      healOne(next, actor, target, skill);
      return next;
    }
    case "healAll": {
      actor.mp -= skill.mpCost;
      for (const ally of allies.filter(isAlive)) {
        healOne(next, actor, ally, skill);
      }
      return next;
    }
    case "buff":
    case "buffAll": {
      const targets = skill.effect === "buffAll" ? allies.filter(isAlive) : allies.filter((c) => c.id === targetId && isAlive(c));
      if (targets.length === 0) {
        return next;
      }
      actor.mp -= skill.mpCost;
      for (const ally of targets) {
        applyMod(next, actor, ally, skill);
      }
      return next;
    }
    case "debuff":
    case "debuffAll": {
      const targets = skill.effect === "debuffAll" ? foes.filter(isAlive) : foes.filter((c) => c.id === targetId && isAlive(c));
      if (targets.length === 0) {
        return next;
      }
      actor.mp -= skill.mpCost;
      for (const foe of targets) {
        if (rng() < (skill.chance ?? 1)) {
          applyMod(next, actor, foe, skill);
        } else {
          next.log.push(`${actor.name} の ${skill.name}！ ${foe.name} には効かなかった`);
        }
      }
      return next;
    }
    case "sleep": {
      const target = foes.find((c) => c.id === targetId);
      if (!target || !isAlive(target)) {
        return next;
      }
      actor.mp -= skill.mpCost;
      if (target.maxHp > 500 || rng() >= (skill.chance ?? 0.6)) {
        next.log.push(`${actor.name} の ${skill.name}！ ${target.name} には効かなかった`);
      } else {
        target.sleep = skill.turns ?? 2;
        next.log.push(`${actor.name} の ${skill.name}！ ${target.name} は眠ってしまった`);
      }
      return next;
    }
    default: {
      // 効果の種類が無い特技（HPを支払う・一撃で倒すチャンスつき）は、敵1体を狙う。
      const target = findCombatant(next, targetId);
      if (!target || !isAlive(target)) {
        return next;
      }
      actor.mp -= skill.mpCost;
      if (skill.koChance && target.maxHp <= 500 && rng() < skill.koChance) {
        target.hp = 0;
        next.log.push(`${actor.name} の ${skill.name}！ ${target.name} は一撃で倒れた`);
        next.log.push(`${target.name} を倒した！`);
        return next;
      }
      dealDamage(next, actor, target, skill.name, skill.powerMultiplier, rng);
      return next;
    }
  }
}

/** 1つの行動を適用し、更新後の状態を返す（元の状態は変更しない）。 */
export function applyAction(state: BattleState, action: BattleAction, rng: () => number): BattleState {
  const actor = findCombatant(state, action.actorId);
  if (!actor || !isAlive(actor)) {
    return state;
  }

  const next: BattleState = {
    party: state.party.map((c) => ({ ...c })),
    enemies: state.enemies.map((c) => ({ ...c })),
    log: [...state.log],
    fled: state.fled,
  };
  const nextActor = findCombatant(next, action.actorId)!;

  switch (action.type) {
    case "attack":
    case "skill": {
      if (action.type === "skill" && (action.skill.effect || action.skill.hpCost || action.skill.koChance)) {
        return applyEffectSkill(next, nextActor, action.skill, action.targetId, rng);
      }
      let target = findCombatant(next, action.targetId);
      if (!target || !isAlive(target)) {
        return next;
      }
      target = coveredTarget(next, nextActor, target);
      const powerMultiplier = action.type === "skill" ? action.skill.powerMultiplier : 1;
      if (action.type === "skill") {
        if (nextActor.mp < action.skill.mpCost) {
          next.log.push(`${nextActor.name} はMPが足りず ${action.skill.name} を使えなかった`);
          return next;
        }
        nextActor.mp -= action.skill.mpCost;
      }
      const { amount, critical } = computeDamage(
        effectiveStat(nextActor, "attack"),
        effectiveStat(target, "defense"),
        powerMultiplier,
        rng,
      );
      const finalAmount = target.guarding ? Math.ceil(amount / 2) : amount;
      target.hp = Math.max(0, target.hp - finalAmount);
      const skillName = action.type === "skill" ? action.skill.name : "たたかう";
      const criticalNote = critical ? "会心の一撃！ " : "";
      next.log.push(
        `${nextActor.name} の ${skillName}！ ${criticalNote}${target.name} に ${finalAmount} のダメージ`,
      );
      if (!isAlive(target)) {
        next.log.push(`${target.name} を倒した！`);
      }
      return next;
    }

    case "item": {
      const target = findCombatant(next, action.targetId);
      if (!target) {
        return next;
      }
      // 使う前に倒れた仲間は、回復できない。
      if (!isAlive(target)) {
        next.log.push(`${nextActor.name} は ${action.item.name} を使った。しかし ${target.name} には効かなかった`);
        return next;
      }
      const before = target.hp;
      target.hp = Math.min(target.maxHp, target.hp + action.item.healAmount);
      next.log.push(`${nextActor.name} は ${action.item.name} を使った。${target.name} のHPが ${target.hp - before} 回復した`);
      return next;
    }

    case "defend": {
      nextActor.guarding = true;
      next.log.push(`${nextActor.name} は身を守っている`);
      return next;
    }

    case "flee": {
      const chance = computeFleeChance(averageSpeed(next.party), averageSpeed(next.enemies));
      if (rng() < chance) {
        next.fled = true;
        next.log.push("うまく逃げ切った！");
      } else {
        next.log.push("しかし逃げられなかった！");
      }
      return next;
    }
  }
}

/**
 * 1ターン分（全員の行動）をまとめて処理する。
 * すばやさ順に並べ、途中で決着がついたら残りの行動は行わない。
 */
export function runTurn(
  state: BattleState,
  actions: BattleAction[],
  rng: () => number,
  /** 1人の行動が終わるたびに、その時点の状態を受け取る（画面のHPを文に合わせて減らすため）。 */
  onStep?: (state: BattleState) => void,
): BattleState {
  let current: BattleState = {
    party: state.party.map((c) => ({ ...c, guarding: false, covering: false })),
    enemies: state.enemies.map((c) => ({ ...c, guarding: false, covering: false })),
    log: [...state.log],
    fled: state.fled,
  };

  const actors = [...current.party, ...current.enemies];
  // 「かばう」は、すばやさに関係なく、ターンのはじめに構える。
  const covers = (c: Combatant) => actions.some((a) => a.actorId === c.id && a.type === "skill" && a.skill.effect === "cover");
  const sorted = resolveTurnOrder(actors, rng);
  const order = [...sorted.filter(covers), ...sorted.filter((c) => !covers(c))];

  for (const combatant of order) {
    if (checkOutcome(current) !== "ongoing") {
      break;
    }
    const action = actions.find((a) => a.actorId === combatant.id);
    if (!action) {
      continue;
    }
    const livingActor = findCombatant(current, combatant.id);
    if (!livingActor || !isAlive(livingActor)) {
      continue;
    }
    if (livingActor.sleep) {
      current.log.push(`${livingActor.name} は眠っている`);
      onStep?.(current);
      continue;
    }
    current = applyAction(current, action, rng);
    onStep?.(current);
  }
  tickStatuses(current);

  return current;
}

/** 勝利時に入手する経験値の合計（倒した敵の経験値をすべて合算する）。 */
export function computeVictoryExp(state: BattleState): number {
  return state.enemies.reduce((sum, enemy) => sum + (enemy.expReward ?? 0), 0);
}

/** 生きている敵の中からランダムに1体を狙う、簡単な敵AI。 */
export function chooseEnemyAction(enemy: Combatant, party: Combatant[], rng: () => number): BattleAction {
  const aliveParty = party.filter(isAlive);
  const target = aliveParty[Math.floor(rng() * aliveParty.length)] ?? party[0];
  return { type: "attack", actorId: enemy.id, targetId: target.id };
}
