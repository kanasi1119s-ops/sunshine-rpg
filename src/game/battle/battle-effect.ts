import { battleSeFor } from "./battle-se";

/**
 * 戦闘のメッセージ（ログ1行）から、画面に出す短い演出を決める。
 * 味方がダメージを受けたら画面がゆれ、敵に当てたら敵が白く光り、回復は緑に光る。
 * あわせて、誰に・何の術が当たったか・数字いくつかも返し、対象の上に絵と数字を出す。
 * 効果音（`battle-se.ts`）と同じく、メッセージが出るたびに1回だけ始める。
 */
export type BattleEffectKind = "shake" | "hit" | "crit" | "heal" | "down";

/** 対象の上に重ねて描く絵の種類。 */
export type BattleElement = "slash" | "fire" | "wind" | "ice" | "strike" | "heal" | "buff" | "debuff" | "sleep";

export interface BattleEffect {
  kind: BattleEffectKind;
  /** 画面全体の演出（ゆれ・光・消える）の長さ（ミリ秒） */
  duration: number;
  /** 演出の対象の名前 */
  target?: string;
  /** 対象の上に出す数字（ダメージ・回復量） */
  amount?: number;
  element?: BattleElement;
}

/** 対象の上の絵と数字を出しておく長さ（ミリ秒）。 */
export const TARGET_FX_DURATION = 650;

const DURATIONS: Record<BattleEffectKind, number> = {
  shake: 260,
  hit: 180,
  crit: 320,
  heal: 380,
  down: 500,
};

export function battleEffectFor(text: string, partyNames: string[]): BattleEffect | null {
  const make = (kind: BattleEffectKind, extra: Partial<BattleEffect> = {}): BattleEffect => ({
    kind,
    duration: DURATIONS[kind],
    ...extra,
  });
  // かばう構え・かばった瞬間・びっくり箱を開けた瞬間は、その人の上に光を出す。
  const covering =
    /^(.+) は仲間の前に立って、身を守っている$/.exec(text) ??
    /^(.+) が .+ をかばった！$/.exec(text) ??
    /^(.+) は .+ を開けた！$/.exec(text);
  if (covering) {
    return make("heal", { target: covering[1], element: "buff" });
  }
  const stat = /^(?:.*！ )?(.+) の(?:こうげき|しゅび|すばやさ)が(上がった|下がった)$/.exec(text);
  if (stat) {
    const up = stat[2] === "上がった";
    return make(up ? "heal" : "hit", { target: stat[1], element: up ? "buff" : "debuff" });
  }
  const sleep = /^(?:.*！ )?(.+) は眠ってしまった/.exec(text);
  if (sleep) {
    return make("hit", { target: sleep[1], element: "sleep" });
  }
  const heal = /^(?:.*[！。] ?)?(.+?) のHPが(?: (\d+) )?回復した/.exec(text);
  if (heal) {
    return make("heal", { target: heal[1], element: "heal", amount: heal[2] ? Number(heal[2]) : undefined });
  }
  const killed = /^(.+) を倒した！$/.exec(text);
  if (killed) {
    return partyNames.includes(killed[1]) ? null : make("down", { target: killed[1] });
  }
  const damage = /^(.+?) の(.+?)！ (?:会心の一撃！ )?(.+) に (\d+) のダメージ$/.exec(text);
  if (damage) {
    const target = damage[3];
    const amount = Number(damage[4]);
    if (partyNames.includes(target)) {
      return make("shake", { target, amount, element: "strike" });
    }
    // 術の属性は、効果音と同じ判定を使う（音と絵がずれないように）
    const se = battleSeFor(text, partyNames);
    const element: BattleElement = se === "fire" || se === "wind" || se === "ice" ? se : "slash";
    return make(text.includes("会心の一撃") ? "crit" : "hit", { target, amount, element });
  }
  return null;
}

/** 演出の経過（0〜1）から、画面のゆれ幅（ピクセル）を返す。だんだん小さくなる。 */
export function shakeOffset(progress: number, elapsedMs: number): number {
  if (progress >= 1) {
    return 0;
  }
  const amplitude = 4 * (1 - progress);
  return Math.round(Math.sin(elapsedMs / 16) * amplitude);
}
