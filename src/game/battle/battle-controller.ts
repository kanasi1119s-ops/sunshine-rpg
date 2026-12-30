import {
  chooseEnemyAction,
  createBattleState,
  runTurn,
  checkOutcome,
  type BattleOutcome,
} from "./battle-engine";
import type { BattleAction, BattleItem, BattleState, Combatant, Skill } from "./types";
import { isAlive } from "./types";

export type CommandKind = "attack" | "skill" | "item" | "defend" | "flee";

export const COMMANDS: { kind: CommandKind; label: string }[] = [
  { kind: "attack", label: "たたかう" },
  { kind: "skill", label: "とくぎ" },
  { kind: "item", label: "どうぐ" },
  { kind: "defend", label: "ぼうぎょ" },
  { kind: "flee", label: "にげる" },
];

export type BattleUiState =
  | {
      kind: "command";
      actorId: string;
      cursor: number;
      /** この戦闘で、あと何個どうぐを使えるか（数を決めていない戦闘では無し）。 */
      itemStock?: number;
      /** 「とくぎ」が1つだけの人で、MPが足りず選べないとき true。 */
      skillDisabled?: boolean;
    }
  | { kind: "skillList"; actorId: string; skills: Skill[]; cursor: number }
  | {
      kind: "target";
      actorId: string;
      commandKind: "attack" | "skill" | "item";
      candidateIds: string[];
      cursor: number;
      /** 「とくぎ」のとき、選んだ特技。 */
      skill?: Skill;
    }
  | { kind: "message"; text: string }
  | { kind: "finished"; outcome: BattleOutcome };

/** 使える人がいない場合の最後の手段。何も設定し忘れたときに戦闘が壊れないようにするための保険。 */
const FALLBACK_SKILL: Skill = { id: "fallback", name: "とくぎ", mpCost: 0, powerMultiplier: 1 };

export interface BattleControllerOptions {
  /** 味方1人ごとのとくぎ（キャラクターIDをキーにする）。複数人パーティでは各キャラが別のとくぎを持つ。 */
  skills: Record<string, Skill>;
  item: BattleItem;
  /** 1回の戦闘で使えるどうぐの数（パーティ全員で共有）。指定しなければ無制限。 */
  itemStock?: number;
  /** ジョブで覚えた特技（キャラクターIDをキーにする）。あれば「とくぎ」を選んだとき一覧が出る。 */
  extraSkills?: Record<string, Skill[]>;
}

/** ある時点の全員のHP・MP（IDをキーにする）。 */
type HpFrame = Map<string, { hp: number; mp: number }>;

function frameOf(state: BattleState): HpFrame {
  return new Map([...state.party, ...state.enemies].map((c) => [c.id, { hp: c.hp, mp: c.mp }]));
}

/**
 * 戦闘のUI進行（コマンド選択→対象選択→行動確定を全員分→処理→ログ表示）を管理する。
 * 実際の勝敗・ダメージ計算は battle-engine（純粋関数）に任せる。
 */
export class BattleController {
  private state: BattleState;
  private readonly rng: () => number;
  private readonly skills: Record<string, Skill>;
  private readonly item: BattleItem;
  private itemStock: number | undefined;
  private readonly extraSkills: Record<string, Skill[]>;

  private pendingActions: BattleAction[] = [];
  /** このターンでまだコマンドを選んでいない、生きている味方のID一覧。先頭が今選んでいる人。 */
  private turnQueue: string[] = [];
  private messageQueue: string[] = [];
  /** messageQueue と同じ順の、その文を出すときのHP・MP。 */
  private frameQueue: HpFrame[] = [];
  private currentFrame: HpFrame | null = null;
  private phase: BattleUiState;

  constructor(
    party: Combatant[],
    enemies: Combatant[],
    rng: () => number,
    options: BattleControllerOptions,
  ) {
    this.state = createBattleState(party, enemies);
    this.rng = rng;
    this.skills = options.skills;
    this.item = options.item;
    this.itemStock = options.itemStock;
    this.extraSkills = options.extraSkills ?? {};
    this.turnQueue = this.state.party.filter(isAlive).map((c) => c.id);
    this.phase = this.currentCommandPhase();
  }

  getState(): BattleState {
    return this.state;
  }

  /**
   * 画面に見せる状態。計算はターンごとにまとめて終わっているので、メッセージを出しているあいだは
   * その文の時点のHP・MPに戻して見せる（あとの文で倒れる相手は、その文が出るまで立たせておく）。
   */
  getDisplayState(): BattleState {
    const frame = this.currentFrame;
    if (this.phase.kind !== "message" || !frame) {
      return this.state;
    }
    const show = (c: Combatant): Combatant => {
      const at = frame.get(c.id);
      if (!at) {
        return c;
      }
      const fallsLater = this.messageQueue.includes(`${c.name} を倒した！`);
      return { ...c, hp: fallsLater ? Math.max(1, at.hp) : at.hp, mp: at.mp };
    };
    return { ...this.state, party: this.state.party.map(show), enemies: this.state.enemies.map(show) };
  }

  getUiState(): BattleUiState {
    return this.phase;
  }

  /** いまの画面から、1つ前にもどれるか。 */
  canCancel(): boolean {
    if (this.phase.kind === "skillList" || this.phase.kind === "target") {
      return true;
    }
    return this.phase.kind === "command" && this.pendingActions.length > 0;
  }

  /**
   * 選び直し。対象選びは、とくぎの一覧かコマンドへ。とくぎの一覧はコマンドへ。
   * コマンドでは、ひとつ前の仲間の行動を取り消して、その人の番にもどす。
   * もどれないときは false。
   */
  cancel(): boolean {
    if (!this.canCancel()) {
      return false;
    }
    const phase = this.phase;
    if (phase.kind === "skillList") {
      this.phase = this.commandPhaseAt(phase.actorId, "skill");
      return true;
    }
    if (phase.kind === "target") {
      const list = phase.commandKind === "skill" ? this.skillListFor(phase.actorId) : null;
      this.phase = list
        ? { kind: "skillList", actorId: phase.actorId, skills: list, cursor: Math.max(0, list.findIndex((s) => s.id === phase.skill?.id)) }
        : this.commandPhaseAt(phase.actorId, phase.commandKind);
      return true;
    }
    const last = this.pendingActions.pop();
    if (!last) {
      return false;
    }
    if (last.type === "item" && this.itemStock !== undefined) {
      this.itemStock += 1;
    }
    this.turnQueue.unshift(last.actorId);
    this.phase = this.commandPhaseAt(last.actorId, last.type);
    return true;
  }

  moveCursor(delta: number): void {
    if (this.phase.kind === "command") {
      const count = COMMANDS.length;
      this.phase = { ...this.phase, cursor: (this.phase.cursor + delta + count) % count };
    } else if (this.phase.kind === "skillList") {
      const count = this.phase.skills.length;
      this.phase = { ...this.phase, cursor: (this.phase.cursor + delta + count) % count };
    } else if (this.phase.kind === "target") {
      const count = this.phase.candidateIds.length;
      if (count === 0) {
        return;
      }
      this.phase = { ...this.phase, cursor: (this.phase.cursor + delta + count) % count };
    }
  }

  /**
   * 決定。MPが足りない特技や、使い切ったどうぐを選んだときは、何も進めずに false。
   */
  confirm(): boolean {
    if (this.phase.kind === "command") {
      return this.confirmCommand(this.phase.actorId, COMMANDS[this.phase.cursor].kind);
    }
    if (this.phase.kind === "skillList") {
      const skill = this.phase.skills[this.phase.cursor];
      const actorId = this.phase.actorId;
      if (!this.hasMpFor(actorId, skill)) {
        return false;
      }
      // 敵全体・味方全体に効く特技、かばう、びっくり箱は、対象を選ばずに決まる。
      if (skill.effect === "damageAll" || skill.effect === "debuffAll" || skill.effect === "healAll" || skill.effect === "buffAll" || skill.effect === "cover" || skill.effect === "surprise") {
        const towardEnemies = skill.effect === "damageAll" || skill.effect === "debuffAll";
        const anyTarget = towardEnemies ? this.state.enemies.find(isAlive)?.id : actorId;
        if (anyTarget) {
          this.pushAction(actorId, "skill", anyTarget, skill);
          this.phase = this.advanceAfterAction();
        }
        return true;
      }
      this.phase = this.targetPhase(actorId, "skill", skill);
      return true;
    }
    if (this.phase.kind === "target") {
      const targetId = this.phase.candidateIds[this.phase.cursor];
      if (!targetId) {
        return true;
      }
      this.pushAction(this.phase.actorId, this.phase.commandKind, targetId, this.phase.skill);
      this.phase = this.advanceAfterAction();
      return true;
    }
    if (this.phase.kind === "message") {
      this.phase = this.popMessageOrAdvance();
    }
    // finished: 呼び出し側が戦闘終了処理をする（ここでは何もしない）
    return true;
  }

  private hasMpFor(actorId: string, skill: Skill): boolean {
    const actor = this.state.party.find((c) => c.id === actorId);
    return !actor || actor.mp >= skill.mpCost;
  }

  private confirmCommand(actorId: string, commandKind: CommandKind): boolean {
    if (commandKind === "defend" || commandKind === "flee") {
      this.pendingActions.push({ type: commandKind, actorId });
      this.phase = this.advanceAfterAction();
      return true;
    }

    if (commandKind === "skill") {
      const skills = this.skillListFor(actorId);
      if (skills) {
        this.phase = { kind: "skillList", actorId, skills, cursor: 0 };
        return true;
      }
      if (!this.hasMpFor(actorId, this.skills[actorId] ?? FALLBACK_SKILL)) {
        return false;
      }
    }
    // どうぐを使い切っていたら、コマンドを選び直してもらう。
    if (commandKind === "item" && this.itemStock !== undefined && this.itemStock <= 0) {
      return false;
    }
    this.phase = this.targetPhase(actorId, commandKind);
    return true;
  }

  /** とくぎを2つ以上持つ人の一覧。1つだけなら null（一覧を出さない）。 */
  private skillListFor(actorId: string): Skill[] | null {
    const extras = this.extraSkills[actorId] ?? [];
    return extras.length > 0 ? [this.skills[actorId] ?? FALLBACK_SKILL, ...extras] : null;
  }

  /** 指定したコマンドにカーソルを合わせた、コマンド選びの画面。 */
  private commandPhaseAt(actorId: string, commandKind: CommandKind): BattleUiState {
    const cursor = Math.max(0, COMMANDS.findIndex((c) => c.kind === commandKind));
    return { kind: "command", actorId, cursor, ...this.commandExtras(actorId) };
  }

  private targetPhase(actorId: string, commandKind: "attack" | "skill" | "item", skill?: Skill): BattleUiState {
    const candidateIds =
      commandKind === "item" || skill?.effect === "heal" || skill?.effect === "buff"
        ? this.state.party.filter(isAlive).map((c) => c.id)
        : this.state.enemies.filter(isAlive).map((c) => c.id);
    return { kind: "target", actorId, commandKind, candidateIds, cursor: 0, skill };
  }

  private pushAction(
    actorId: string,
    commandKind: "attack" | "skill" | "item",
    targetId: string,
    chosenSkill?: Skill,
  ): void {
    if (commandKind === "attack") {
      this.pendingActions.push({ type: "attack", actorId, targetId });
    } else if (commandKind === "skill") {
      const skill = chosenSkill ?? this.skills[actorId] ?? FALLBACK_SKILL;
      this.pendingActions.push({ type: "skill", actorId, targetId, skill });
    } else {
      // 次の人が同じ1個を選ばないように、選んだ時点で数を減らす。
      if (this.itemStock !== undefined) {
        this.itemStock -= 1;
      }
      this.pendingActions.push({ type: "item", actorId, targetId, item: this.item });
    }
  }

  /** コマンド画面で暗く出すための情報（どうぐの残り数・とくぎが使えるか）。 */
  private commandExtras(actorId: string): { itemStock?: number; skillDisabled?: boolean } {
    const stock = this.itemStock === undefined ? {} : { itemStock: this.itemStock };
    const single = this.skillListFor(actorId) ? null : this.skills[actorId] ?? FALLBACK_SKILL;
    return single && !this.hasMpFor(actorId, single) ? { ...stock, skillDisabled: true } : stock;
  }

  /** 今、先頭にいる人のコマンド選択フェーズを返す。誰も残っていなければ集計へ進む。 */
  private currentCommandPhase(): BattleUiState {
    const actorId = this.turnQueue[0];
    if (!actorId) {
      return this.resolveRound();
    }
    return { kind: "command", actorId, cursor: 0, ...this.commandExtras(actorId) };
  }

  /** 今の人の行動が決まったので、キューから外して次の人へ進む。 */
  private advanceAfterAction(): BattleUiState {
    this.turnQueue.shift();
    return this.currentCommandPhase();
  }

  private resolveRound(): BattleUiState {
    const enemyActions = this.state.enemies
      .filter(isAlive)
      .map((enemy) => chooseEnemyAction(enemy, this.state.party, this.rng));
    const allActions = [...this.pendingActions, ...enemyActions];
    const logBefore = this.state.log.length;
    const frames: HpFrame[] = [];
    this.state = runTurn(this.state, allActions, this.rng, (step) => {
      // この行動で増えた文には、行動が終わった時点のHPを対応させる
      const frame = frameOf(step);
      while (frames.length < step.log.length - logBefore) {
        frames.push(frame);
      }
    });
    // 使う前に倒れた・戦いが終わったぶんのどうぐは、減らさずに戻す。
    if (this.itemStock !== undefined) {
      const chosen = this.pendingActions.filter((a) => a.type === "item").length;
      const used = this.state.log.slice(logBefore).filter((line) => line.includes(` は ${this.item.name} を使った`)).length;
      this.itemStock += chosen - used;
    }
    this.pendingActions = [];
    this.messageQueue = this.state.log.slice(logBefore);
    this.frameQueue = frames;
    return this.popMessageOrAdvance();
  }

  private popMessageOrAdvance(): BattleUiState {
    const next = this.messageQueue.shift();
    this.currentFrame = this.frameQueue.shift() ?? null;
    if (next) {
      return { kind: "message", text: next };
    }
    const outcome = checkOutcome(this.state);
    if (outcome !== "ongoing") {
      return { kind: "finished", outcome };
    }
    this.turnQueue = this.state.party.filter(isAlive).map((c) => c.id);
    return this.currentCommandPhase();
  }
}
