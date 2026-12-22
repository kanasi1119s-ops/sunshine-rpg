/**
 * 作曲ソフトの画面に出す「つまみ」の一覧（エフェクター・パートに足す音・アンプ・音量と左右）。
 *
 * 2026-10-22 人間「エフェクトも自分で（つまみで）調整したい」、2026-12-15「つまみ全音源で使えるようにしましょう」。
 * これまで画面に出していたのは、エフェクターごとに「量」と、いちばん効く1つだけだった。ここに、エンジンが読む値を全部ならべる。
 *
 * 決まり（fx-knobs.test.ts が、エンジンの書き方と突き合わせて守る）:
 *   ・def は、エンジンが「書いていないとき」に使う値と同じにする（つまみを出しただけでは、音が変わらない）。
 *   ・min〜max は、エンジンが受けつける範囲の中にする。
 * 目盛り（1〜1000）と値のむすび方は knob-scale.ts。
 */
import type { FxSpec, FxType } from "./fx-chain";
import type { KnobScale } from "./knob-scale";
import { GAIN_DB_MAX, GAIN_DB_MIN } from "./mix-groups";

/** つまみ1つ。 */
export interface KnobSpec extends KnobScale {
  /** 画面に出す短い名前。 */
  label: string;
  /** 何が変わるか（マウスを乗せたとき・読み上げ用）。 */
  hint: string;
  /** つまみを出したときの値。 */
  def: number;
  /** 値の後ろにつける単位（"dB"・"Hz"・"ms" など）。 */
  unit?: string;
  /** 正の値に「+」をつける（dB の上げ下げ）。 */
  plus?: boolean;
  /** true なら、0 は「使わない」（値を書かない）。0 のときだけ、エンジンの受けつける範囲の外でもよい。 */
  zeroOff?: boolean;
}

/** エフェクターのつまみ（FxSpec の数の項目）。 */
export interface FxKnob extends KnobSpec {
  key: Exclude<{ [K in keyof FxSpec]-?: NonNullable<FxSpec[K]> extends number ? K : never }[keyof FxSpec], undefined>;
}

const rate = (min: number, max: number, def: number, hint = "ゆれの速さ（1秒に何回）"): FxKnob => ({ key: "rate", label: "速さ", hint, min, max, def, curve: "log", unit: "Hz" });
const depth = (def: number, hint = "ゆれの深さ", max = 1): FxKnob => ({ key: "depth", label: "深さ", hint, min: 0, max, def });
const ms = (min: number, max: number, def: number, label = "間隔", hint = "やまびこが返ってくるまでの時間"): FxKnob => ({ key: "ms", label, hint, min, max, def, curve: "log", unit: "ms" });
const feedback = (max: number, def: number): FxKnob => ({ key: "feedback", label: "くり返し", hint: "やまびこが何度も返る量", min: 0, max, def });
const tone = (min: number, max: number, def: number, hint = "高い音の丸め（小さいほど暗い）"): FxKnob => ({ key: "tone", label: "明るさ", hint, min, max, def, curve: "log", unit: "Hz" });
const freq = (min: number, max: number, def: number, label = "位置", hint = "効かせる音の高さ"): FxKnob => ({ key: "freq", label, hint, min, max, def, curve: "log", unit: "Hz" });
const q = (min: number, max: number, def: number): FxKnob => ({ key: "q", label: "鋭さ", hint: "効かせる幅（大きいほど狭く鋭い）", min, max, def, curve: "log" });
const dB = (key: FxKnob["key"], label: string, hint: string, min: number, max: number, def: number): FxKnob => ({ key, label, hint, min, max, def, unit: "dB", plus: true, ...(min < 0 && max > 0 ? { center: 0 } : {}) });
const sec = (key: "attack" | "release", label: string, hint: string, min: number, max: number, def: number): FxKnob => ({ key, label, hint, min, max, def, curve: "log", unit: "秒" });

/** 響き（ホール・プレート・スプリング・ルーム）のつまみ。 */
const REVERB_KNOBS: FxKnob[] = [
  { key: "size", label: "広さ", hint: "響きの長さ（1＝ふつう）", min: 0.3, max: 3, def: 1, center: 1, unit: "倍" },
  { key: "tone", label: "明るさ", hint: "響きの高い音の丸め（0＝種類ごとの標準。小さいほど暗い）", min: 0, max: 12000, def: 0, unit: "Hz", zeroOff: true },
  { key: "predelay", label: "始まりの遅れ", hint: "響きが始まるまでの遅れ。音の頭をにじませずに残す（0＝遅らせない）", min: 0, max: 120, def: 0, unit: "ms", zeroOff: true },
  { key: "lowcut", label: "低音は響かせない", hint: "これより低い音は響きに入れない＝こもらない（0＝全部響かせる）", min: 0, max: 2000, def: 0, unit: "Hz", zeroOff: true },
];

/**
 * エフェクターごとのつまみ（「量」＝mix は、どのエフェクターにも別に出す）。
 * 並びは、画面に出す順。書いていない種類（広げ・せばめ・キャビネットIR）は「量」だけ。
 */
export const FX_KNOBS: Partial<Record<FxType, FxKnob[]>> = {
  delay: [ms(20, 1900, 375), feedback(0.9, 0.35), tone(500, 12000, 3500, "やまびこの高い音の丸め（小さいほど暗い）")],
  pingpong: [ms(20, 1900, 375), feedback(0.9, 0.4), tone(500, 12000, 3500, "やまびこの高い音の丸め（小さいほど暗い）")],
  reverb: REVERB_KNOBS,
  plate: REVERB_KNOBS,
  spring: REVERB_KNOBS,
  room: REVERB_KNOBS,
  chorus: [rate(0.05, 8, 0.8), depth(0.6)],
  flanger: [rate(0.05, 5, 0.3), depth(0.7)],
  phaser: [rate(0.05, 6, 0.4), depth(0.7)],
  tremolo: [rate(0.1, 20, 5, "音量が震える速さ"), depth(0.5, "音量が震える深さ")],
  vibrato: [rate(0.5, 10, 5.5, "音程が震える速さ"), depth(0.4, "音程が震える深さ")],
  wah: [freq(250, 2800, 900, "位置", "ワウのペダルの位置（高いほど口が開いた音）"), q(0.5, 12, 5)],
  autowah: [rate(0.1, 10, 1.6, "ワウが動く速さ"), depth(0.8, "ワウが動く幅"), q(0.5, 12, 4)],
  compressor: [
    dB("threshold", "しきい値", "これより大きい音をおさえる（下げるほど強くかかる）", -60, 0, -24),
    { key: "ratio", label: "圧縮の比", hint: "おさえる強さ（大きいほど強い）", min: 1, max: 20, def: 4, curve: "log" },
    sec("attack", "反応", "おさえ始めるまでの時間（短いほど音の頭もおさえる）", 0.0005, 0.2, 0.012),
    sec("release", "戻り", "おさえるのをやめるまでの時間", 0.02, 1, 0.2),
  ],
  eq: [
    dB("low", "低音", "低い音（150Hz から下）の上げ下げ", -15, 15, 0),
    dB("mid", "中音", "中くらいの音の上げ下げ", -15, 15, 0),
    { key: "midHz", label: "中音の位置", hint: "中音として上げ下げする音の高さ", min: 200, max: 6000, def: 1000, curve: "log", unit: "Hz" },
    dB("high", "高音", "高い音（4500Hz から上）の上げ下げ", -15, 15, 0),
  ],
  boost: [dB("gain", "増幅", "音量を上げる量", -12, 24, 6), dB("level", "出力", "出るときの大きさ", -12, 12, 0)],
  tubescreamer: [dB("gain", "歪み", "歪みの深さ", 0, 30, 12), tone(1000, 10000, 4200), dB("level", "出力", "出るときの大きさ", -24, 6, -10)],
  fuzz: [dB("gain", "歪み", "歪みの深さ", 0, 36, 18), tone(1000, 10000, 4800), dB("level", "出力", "出るときの大きさ", -30, 6, -12)],
  bitcrusher: [{ key: "bits", label: "ビット数", hint: "小さいほど粗い音", min: 2, max: 12, def: 6, step: 1 }],
  ringmod: [freq(20, 3000, 300, "高さ", "かけ合わせる音の高さ")],
  filter: [freq(40, 16000, 3000, "位置", "削り始める音の高さ"), q(0.3, 12, 0.9)],
  peq: [freq(30, 16000, 1000, "位置", "上げ下げする音の高さ"), dB("gain", "上げ下げ", "その高さを上げる・下げる量", -18, 12, 0), q(0.3, 12, 1)],
  lshelf: [freq(30, 16000, 150, "位置", "これより低い音をまとめて上げ下げ"), dB("gain", "上げ下げ", "低い側を上げる・下げる量", -18, 12, 0)],
  hshelf: [freq(30, 16000, 6000, "位置", "これより高い音をまとめて上げ下げ"), dB("gain", "上げ下げ", "高い側を上げる・下げる量", -18, 12, 0)],
  tape: [ms(40, 1900, 350), feedback(0.88, 0.45), tone(800, 9000, 2800, "くり返すたびに暗くなる度合い（小さいほど暗い）"), rate(0.1, 3, 0.55, "テープの回転むらの速さ"), depth(0.35, "テープの回転むらの深さ")],
  rotary: [rate(0.2, 8, 0.8, "スピーカーが回る速さ（0.8＝ゆっくり・6.7＝速い）"), depth(0.7, "回るうねりの深さ")],
  doubler: [ms(6, 40, 14, "ずらし", "二重にする音の遅れ"), rate(0.05, 4, 0.4, "ゆれの速さ"), depth(0.5, "ゆれの深さ")],
  pcomp: [
    dB("threshold", "しきい値", "これより大きい音を強く潰して足す", -60, 0, -32),
    { key: "ratio", label: "圧縮の比", hint: "潰す強さ", min: 1, max: 20, def: 10, curve: "log" },
    sec("attack", "反応", "潰し始めるまでの時間", 0.0005, 0.2, 0.005),
    sec("release", "戻り", "潰すのをやめるまでの時間", 0.02, 1, 0.12),
    dB("level", "足す音の大きさ", "潰した音を足すときの大きさ", -24, 6, 0),
  ],
  harmtrem: [rate(0.5, 12, 4.5, "震える速さ"), depth(0.6, "震える深さ")],
  octup: [dB("gain", "入力", "整流する前の増幅", -6, 24, 6), tone(1500, 9000, 5200), dB("level", "出力", "足す音の大きさ", -24, 12, -2)],
  springx: [{ key: "size", label: "長さ", hint: "ばねの響きの長さ（1＝ふつう）", min: 0.4, max: 2.5, def: 1, center: 1, unit: "倍" }, tone(1500, 12000, 4800)],
  envwah: [freq(120, 1500, 350, "閉じた位置", "弾いていないときのフィルターの位置"), q(0.7, 12, 4.5), rate(3, 40, 14, "音の大きさを追いかける速さ"), depth(0.7, "強く弾いたときに開く幅")],
  transgate: [ms(20, 2000, 150, "1歩の長さ", "pattern の1文字ぶんの時間"), depth(1, "切る深さ（1＝完全に切る）")],
  syncfilter: [ms(50, 16000, 2000, "1往復の長さ", "フィルターが1往復する時間"), freq(80, 12000, 1200, "中心", "動きの中心の高さ"), depth(0.8, "動く幅", 0.95)],
  pluckfilter: [
    freq(200, 8000, 1800, "閉じた位置", "音がのびている間のフィルターの位置"),
    q(0.5, 4, 0.8),
    rate(5, 80, 30, "立ち上がりを追いかける速さ"),
    { key: "hold", label: "閉じる速さ", hint: "開いたフィルターが閉じる速さ（大きいほど早く閉じる）", min: 0.5, max: 15, def: 4, curve: "log", unit: "Hz" },
    depth(0.6, "音の頭で開く幅"),
  ],
};

/** どのエフェクターにもある「量」（元の音との混ぜ具合）。def は種類ごと（FX_INFO の mix）。 */
export const FX_MIX_KNOB: Omit<KnobSpec, "def"> = { label: "量", hint: "元の音との混ぜ具合", min: 0, max: 1 };

/** パートに足す音・アンプのつまみ（作曲ソフトの「ミキサー」「音づくり」）。 */
export const TRACK_KNOBS = {
  drive: { label: "歪み", hint: "上げるほど深く歪む（1＝そのまま）", min: 0.5, max: 2, def: 1, center: 1 },
  tone: { label: "明るさ", hint: "高い音の量", min: -6, max: 6, def: 0, center: 0, unit: "dB", plus: true },
  level: { label: "出力", hint: "アンプを出るときの大きさ（1＝そのまま）", min: 0.5, max: 1.5, def: 1, center: 1 },
  gain: { label: "音量", hint: "音の大きさ（dB）。500＝そのまま。アンプとエフェクターのあとで変えるので、音色は変わらない", min: GAIN_DB_MIN, max: GAIN_DB_MAX, def: 0, center: 0, unit: "dB", plus: true },
  reverb: { label: "空気感", hint: "残響（リバーブ）の量", min: 0, max: 0.6, def: 0.15 },
  human: { label: "人間らしさ", hint: "出だしのずれ・強さのゆらぎ（1＝ふつう）", min: 0, max: 2, def: 1, center: 1 },
  tight: { label: "タイト", hint: "歪みの前の締め（0＝既定）", min: 0, max: 1, def: 0, zeroOff: true },
  gate: { label: "ノイズゲート", hint: "ノイズゲートの深さ（0＝既定）", min: 0, max: 60, def: 0, unit: "dB", zeroOff: true },
} satisfies Record<string, KnobSpec>;

/** 左右の位置（-1＝左・0＝まん中・1＝右）。目盛り 500 がまん中。 */
export const PAN_SCALE: KnobScale = { min: -1, max: 1, center: 0 };

/**
 * 「弾く強さ」（Track.volume）のつまみの、目盛りの上の端。
 * volume は 0.20〜0.25 で頭打ちになる（src/audio/midi-export.ts の volumeCeiling）ので、効く範囲がつまみ全体に広がるよう 0.25 にする。
 */
export const STRENGTH_TOP = 0.25;

/**
 * 「弾く強さ」（Track.volume）のつまみ。いまの値が上の端をこえていたら、その値まで回せるように上を広げる（0.1 きざみで切り上げ）。
 * 録音トラック（音量がそのまま大きさになる）は、floorMax に 1.5 などを渡す。
 */
export function volumeScale(current: number, floorMax = STRENGTH_TOP): KnobScale {
  return { min: 0, max: current <= floorMax + 1e-9 ? floorMax : Math.ceil(current * 10 - 1e-9) / 10 };
}
