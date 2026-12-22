/**
 * つまみの目盛り（1〜1000）と、実際の値（dB・Hz・ミリ秒・割合など）をむすぶ決まり。
 *
 * 2026-10-22 人間「音の調整は、1〜10 のような大ざっぱな刻みではなく 1〜1000 くらいの細かさで詰めてほしい。
 * 自分でもつまみで細かく調整したい」。作曲ソフトの画面のつまみ（tools/composer/knob.ts）が使う。
 * 画面の部品から分けてあるのは、決まり（はし・まん中・行って戻って同じ）をテストで守るため。
 */

/** つまみの目盛りの、いちばん下・いちばん上・まん中。 */
export const KNOB_MIN = 1;
export const KNOB_MAX = 1000;
export const KNOB_CENTER = 500;

export interface KnobScale {
  /** 目盛り 1 のときの値。 */
  min: number;
  /** 目盛り 1000 のときの値。 */
  max: number;
  /**
   * 「そのまま」の値（例: 0dB、歪み 1.0、左右のまん中）。書くと、目盛り 500 がちょうどこの値になる
   * （1〜500 が min〜center、500〜1000 が center〜max。上と下で、1目盛りの幅がちがってよい）。
   */
  center?: number;
  /** "log" は、周波数や時間のように「何倍か」で感じる値（min・max・center が 0 より大きいときだけ使える）。省略は "linear"。 */
  curve?: "linear" | "log";
  /** 値をこの刻みにそろえる（例: ビット数は 1）。省略は、目盛り1つ分より細かいけたに丸めるだけ。 */
  step?: number;
}

const clamp = (v: number, lo: number, hi: number): number => Math.min(hi, Math.max(lo, v));

/** center が使えるか（min と max のあいだにあるときだけ）。 */
function centerOf(s: KnobScale): number | undefined {
  return s.center !== undefined && s.center > Math.min(s.min, s.max) && s.center < Math.max(s.min, s.max) ? s.center : undefined;
}

function isLog(s: KnobScale): boolean {
  return s.curve === "log" && s.min > 0 && s.max > 0 && (s.center === undefined || s.center > 0);
}

/** a〜b のあいだの t（0〜1）の所。log なら「何倍か」でならす。はし（t＝0・1）は、ちょうど a・b を返す。 */
function mix(a: number, b: number, t: number, log: boolean): number {
  if (t <= 0) return a;
  if (t >= 1) return b;
  return log ? Math.exp(Math.log(a) + (Math.log(b) - Math.log(a)) * t) : a + (b - a) * t;
}
/** mix の逆（値 → 0〜1）。 */
function unmix(a: number, b: number, v: number, log: boolean): number {
  if (a === b) return 0;
  return log ? (Math.log(v) - Math.log(a)) / (Math.log(b) - Math.log(a)) : (v - a) / (b - a);
}

/** 目盛り1つ分で、値がどれだけ動くか（いちばん細かい所）。丸めるけたを決めるのに使う。 */
function finestStep(s: KnobScale): number {
  const c = centerOf(s);
  const log = isLog(s);
  const spans: [number, number, number][] = c === undefined ? [[s.min, s.max, KNOB_MAX - KNOB_MIN]] : [[s.min, c, KNOB_CENTER - KNOB_MIN], [c, s.max, KNOB_MAX - KNOB_CENTER]];
  let best = Infinity;
  for (const [a, b, n] of spans) {
    // log のときは、小さい値の側がいちばん細かい
    const d = log ? Math.abs(Math.min(a, b) * (Math.exp(Math.abs(Math.log(b) - Math.log(a)) / n) - 1)) : Math.abs(b - a) / n;
    if (d > 0) best = Math.min(best, d);
  }
  return Number.isFinite(best) ? best : 1;
}

/** 値を丸める小数のけた数（目盛り1つ分より1けた細かく。0〜6）。 */
export function knobDecimals(s: KnobScale): number {
  return clamp(Math.ceil(-Math.log10(finestStep(s))) + 1, 0, 6);
}

/** 値を、この目盛りで意味のあるけたに丸める（保存する値を 0.30000000000000004 のようにしない）。step があれば、その刻みにそろえる。 */
export function roundForKnob(value: number, s: KnobScale): number {
  let v = value;
  if (s.step && s.step > 0) v = Math.round(v / s.step) * s.step;
  const k = 10 ** knobDecimals(s);
  v = Math.round(v * k) / k;
  return clamp(v, Math.min(s.min, s.max), Math.max(s.min, s.max));
}

/** 目盛り（1〜1000）→ 値。はし（1・1000）とまん中（500。center があるとき）は、ちょうどその値になる。 */
export function knobToValue(pos: number, s: KnobScale): number {
  const p = clamp(Math.round(pos), KNOB_MIN, KNOB_MAX);
  const c = centerOf(s);
  const log = isLog(s);
  let v: number;
  if (c === undefined) v = mix(s.min, s.max, (p - KNOB_MIN) / (KNOB_MAX - KNOB_MIN), log);
  else if (p <= KNOB_CENTER) v = mix(s.min, c, (p - KNOB_MIN) / (KNOB_CENTER - KNOB_MIN), log);
  else v = mix(c, s.max, (p - KNOB_CENTER) / (KNOB_MAX - KNOB_CENTER), log);
  return roundForKnob(v, s);
}

/** 値 → 目盛り（1〜1000 の整数）。範囲の外の値は、はしの目盛りになる。 */
export function valueToKnob(value: number, s: KnobScale): number {
  const lo = Math.min(s.min, s.max), hi = Math.max(s.min, s.max);
  const v = clamp(value, lo, hi);
  const c = centerOf(s);
  const log = isLog(s);
  let p: number;
  if (c === undefined) p = KNOB_MIN + unmix(s.min, s.max, v, log) * (KNOB_MAX - KNOB_MIN);
  else if ((v <= c) === (s.min <= c)) p = KNOB_MIN + unmix(s.min, c, v, log) * (KNOB_CENTER - KNOB_MIN);
  else p = KNOB_CENTER + unmix(c, s.max, v, log) * (KNOB_MAX - KNOB_CENTER);
  return clamp(Math.round(p), KNOB_MIN, KNOB_MAX);
}

/** 画面に出す値の文字（けたをそろえ、いらない 0 を落とす。単位があれば後ろにつける）。plus＝true なら、正の値に「+」をつける（dB など）。 */
export function formatKnobValue(value: number, s: KnobScale, unit = "", plus = false): string {
  const d = Math.max(0, knobDecimals(s) - 1);
  const text = (Math.round(value * 10 ** d) / 10 ** d).toFixed(d).replace(/(\.\d*?)0+$/, "$1").replace(/\.$/, "");
  const sign = plus && value > 0 && Number(text) !== 0 ? "+" : "";
  return `${sign}${text === "-0" ? "0" : text}${unit}`;
}
