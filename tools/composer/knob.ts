// 作曲ソフトの画面の「つまみ」（1〜1000）。
//
// 2026-10-22 人間「音の調整は、1〜10 のような大ざっぱな刻みではなく 1〜1000 くらいの細かさで詰めてほしい。自分でもつまみで細かく調整したい」。
// 2026-12-23「全部」: ミキサー（mixer.html）で作ったつまみを、作曲ソフトの本体にも入れた。
//
// 動かし方（パソコンでもスマホでも使えるように、4つ用意する）:
//   ・つまみをなぞる … 上か右へなぞると上がる（1ドットで2目盛り）。Shift を押しながらだと細かく動く（5ドットで1目盛り）
//   ・＋／− のボタン … 1目盛りずつ。押しつづけると続けて動き、だんだん速くなる
//   ・数字を打つ     … 1〜1000 を打って Enter（か、ほかの所をさわる）
//   ・キーボード     … つまみを選んで ↑↓←→（1目盛り）、Shift＋やじるし（10目盛り）、PageUp／PageDown（50目盛り）、Home／End（はし）
//   ・ダブルクリック（スマホは、つまみを2回続けてたたく） … 元の値にもどす（元の値があるつまみだけ）
// 目盛りと値のむすび方（はし・まん中の 500・丸め方）は src/audio/knob-scale.ts（テストあり）。
import { KNOB_CENTER, KNOB_MAX, KNOB_MIN, formatKnobValue, knobToValue, valueToKnob, type KnobScale } from "../../src/audio/knob-scale";

export interface KnobOptions {
  /** つまみの名前（下に出る。読み上げにも使う）。 */
  label: string;
  /** 何が変わるかの説明（マウスを乗せたときに出る）。 */
  hint?: string;
  /** 目盛りと値のむすび方。 */
  scale: KnobScale;
  /** いまの値（目盛りにちょうど乗っていなくてもよい。さわるまでは、この値のまま）。 */
  value: number;
  /** ダブルクリックでもどる値。省略すると、もどす操作はない。 */
  def?: number;
  /** 値の後ろにつける単位。 */
  unit?: string;
  /** 正の値に「+」をつける（dB など）。 */
  plus?: boolean;
  /** 値の文字を自分で作る（左右の位置など）。 */
  format?: (value: number) => string;
  /** 値が変わるたびに呼ばれる。reset＝true は、ダブルクリックで元の値にもどしたとき。 */
  onInput: (value: number, info: { reset: boolean }) => void;
}

export interface KnobHandle {
  /** 画面に置く部品。 */
  el: HTMLElement;
  /** 外から値を合わせる（ほかの所で同じ値を変えたとき）。onInput は呼ばれない。 */
  setValue(value: number): void;
  /** いまの目盛り（1〜1000）。 */
  position(): number;
}

const SVG = "http://www.w3.org/2000/svg";
/** つまみが回る範囲: 真上を 0 度として、左下（-135 度）から右下（+135 度）まで。 */
const SWEEP = 135;
const R_ARC = 26;
const clampPos = (p: number): number => Math.min(KNOB_MAX, Math.max(KNOB_MIN, Math.round(p)));
const angleOf = (pos: number): number => -SWEEP + (2 * SWEEP * (pos - KNOB_MIN)) / (KNOB_MAX - KNOB_MIN);
/** 真上を 0 度・時計回りを＋とした角度の、円の上の点。 */
const point = (deg: number, r: number): [number, number] => {
  const a = ((deg - 90) * Math.PI) / 180;
  return [32 + r * Math.cos(a), 32 + r * Math.sin(a)];
};
/** 角度 a0 から a1 までの弧（a0 < a1）。 */
const arcPath = (a0: number, a1: number, r: number): string => {
  const [x0, y0] = point(a0, r), [x1, y1] = point(a1, r);
  return `M ${x0.toFixed(2)} ${y0.toFixed(2)} A ${r} ${r} 0 ${a1 - a0 > 180 ? 1 : 0} 1 ${x1.toFixed(2)} ${y1.toFixed(2)}`;
};
const svg = <K extends keyof SVGElementTagNameMap>(tag: K, attrs: Record<string, string>): SVGElementTagNameMap[K] => {
  const el = document.createElementNS(SVG, tag);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
  return el;
};

export function createKnob(o: KnobOptions): KnobHandle {
  const scale = o.scale;
  /** まん中（500）に「そのまま」の値がある目盛りか。あれば、光る弧をまん中から伸ばす（左右どちらに回したかが分かる）。 */
  const hasCenter = scale.center !== undefined && scale.center > Math.min(scale.min, scale.max) && scale.center < Math.max(scale.min, scale.max);
  let value = o.value;
  let pos = valueToKnob(value, scale);

  const el = document.createElement("div");
  el.className = "kn";
  const valueText = document.createElement("span");
  valueText.className = "kn-val";

  const dial = document.createElement("div");
  dial.className = "kn-dial";
  dial.tabIndex = 0;
  dial.setAttribute("role", "slider");
  dial.setAttribute("aria-label", o.label);
  dial.setAttribute("aria-valuemin", String(KNOB_MIN));
  dial.setAttribute("aria-valuemax", String(KNOB_MAX));
  dial.title = `${o.hint ? `${o.hint}\n` : ""}なぞって回す（Shift で細かく）・やじるしキー・数字や＋／−でも動かせます${o.def !== undefined ? "・ダブルクリックで元の値" : ""}`;
  const pic = svg("svg", { viewBox: "0 0 64 64", "aria-hidden": "true", focusable: "false" });
  const track = svg("path", { class: "kn-track", d: arcPath(-SWEEP, SWEEP, R_ARC) });
  const arc = svg("path", { class: "kn-arc", d: "" });
  const cap = svg("circle", { class: "kn-cap", cx: "32", cy: "32", r: "18" });
  const pointer = svg("line", { class: "kn-ptr", x1: "32", y1: "32", x2: "32", y2: "32" });
  pic.append(track, arc);
  if (hasCenter) {
    const [mx0, my0] = point(0, R_ARC - 4), [mx1, my1] = point(0, R_ARC + 4);
    pic.append(svg("line", { class: "kn-mid", x1: mx0.toFixed(2), y1: my0.toFixed(2), x2: mx1.toFixed(2), y2: my1.toFixed(2) }));
  }
  pic.append(cap, pointer);
  dial.append(pic);

  const minus = document.createElement("button");
  minus.type = "button"; minus.className = "kn-step"; minus.textContent = "−";
  minus.setAttribute("aria-label", `${o.label} を1目盛り下げる`);
  const plus = document.createElement("button");
  plus.type = "button"; plus.className = "kn-step"; plus.textContent = "＋";
  plus.setAttribute("aria-label", `${o.label} を1目盛り上げる`);
  const num = document.createElement("input");
  num.type = "number"; num.min = String(KNOB_MIN); num.max = String(KNOB_MAX); num.step = "1"; num.inputMode = "numeric";
  num.setAttribute("aria-label", `${o.label} の目盛り（1〜1000）`);
  num.title = "目盛り（1〜1000）を打って Enter";
  const numRow = document.createElement("div");
  numRow.className = "kn-num";
  numRow.append(minus, num, plus);

  const name = document.createElement("span");
  name.className = "kn-name";
  name.textContent = o.label;
  name.title = o.hint ? `${o.label}（${o.hint}）` : o.label;
  el.append(valueText, dial, numRow, name);

  const text = (): string => (o.format ? o.format(value) : formatKnobValue(value, scale, o.unit ?? "", o.plus ?? false));
  const render = (): void => {
    const a = angleOf(pos);
    const from = hasCenter ? Math.min(0, a) : -SWEEP, to = hasCenter ? Math.max(0, a) : a;
    arc.setAttribute("d", to - from < 0.5 ? "" : arcPath(from, to, R_ARC));
    const [px0, py0] = point(a, 7), [px1, py1] = point(a, 16);
    pointer.setAttribute("x1", px0.toFixed(2)); pointer.setAttribute("y1", py0.toFixed(2));
    pointer.setAttribute("x2", px1.toFixed(2)); pointer.setAttribute("y2", py1.toFixed(2));
    const t = text();
    valueText.textContent = t;
    dial.setAttribute("aria-valuenow", String(pos));
    dial.setAttribute("aria-valuetext", `${t}（目盛り ${pos}）`);
    if (document.activeElement !== num) num.value = String(pos);
    el.classList.toggle("at-center", hasCenter && pos === KNOB_CENTER);
  };
  /** 利用者が動かした: 目盛りが変わったときだけ、値を目盛りの値にして知らせる。 */
  const moveTo = (p: number): void => {
    const next = clampPos(p);
    if (next === pos) return;
    pos = next;
    value = knobToValue(pos, scale);
    render();
    o.onInput(value, { reset: false });
  };
  const reset = (): void => {
    if (o.def === undefined) return;
    value = o.def;
    pos = valueToKnob(value, scale);
    render();
    o.onInput(value, { reset: true });
  };

  // ── なぞって回す（マウス・指・ペン） ──
  // at＝なぞっている間の「小数つきの目盛り」。Shift を途中で押したり放したりしても、つまみが飛ばないように、動いた分だけ足していく
  // travel＝なぞった長さ（ほとんど動かさずに放したら「たたいた」とみなす。2回続けてたたくと、元の値にもどす。スマホの2回タップでも効くように、自分で数える）
  let drag: { id: number; x: number; y: number; at: number; travel: number; t0: number } | null = null;
  let lastTap = 0;
  dial.addEventListener("pointerdown", (e) => {
    if (e.button !== undefined && e.button !== 0) return;
    drag = { id: e.pointerId, x: e.clientX, y: e.clientY, at: pos, travel: 0, t0: performance.now() };
    dial.setPointerCapture?.(e.pointerId);
    dial.focus({ preventScroll: true });
    e.preventDefault();
  });
  dial.addEventListener("pointermove", (e) => {
    if (!drag || e.pointerId !== drag.id) return;
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    const d = dx - dy; // 右と上が＋
    drag.travel += Math.abs(dx) + Math.abs(dy);
    drag.x = e.clientX; drag.y = e.clientY;
    drag.at = Math.min(KNOB_MAX, Math.max(KNOB_MIN, drag.at + d * (e.shiftKey ? 0.2 : 2)));
    moveTo(drag.at);
  });
  const endDrag = (e: PointerEvent, cancelled: boolean): void => {
    if (!drag || e.pointerId !== drag.id) return;
    dial.releasePointerCapture?.(e.pointerId);
    const now = performance.now();
    const tapped = !cancelled && drag.travel < 4 && now - drag.t0 < 350;
    drag = null;
    if (!tapped) { lastTap = 0; return; }
    if (now - lastTap < 450) { lastTap = 0; reset(); } else lastTap = now;
  };
  dial.addEventListener("pointerup", (e) => endDrag(e, false));
  dial.addEventListener("pointercancel", (e) => endDrag(e, true));

  // ── キーボードと、マウスのホイール（つまみを選んでいるときだけ。ページを流すのをじゃましない） ──
  dial.addEventListener("keydown", (e) => {
    const big = e.shiftKey ? 10 : 1;
    const step: Record<string, number> = { ArrowUp: big, ArrowRight: big, ArrowDown: -big, ArrowLeft: -big, PageUp: 50, PageDown: -50 };
    if (e.key in step) { moveTo(pos + step[e.key]); e.preventDefault(); }
    else if (e.key === "Home") { moveTo(KNOB_MIN); e.preventDefault(); }
    else if (e.key === "End") { moveTo(KNOB_MAX); e.preventDefault(); }
    else if ((e.key === "Delete" || e.key === "Backspace") && o.def !== undefined) { reset(); e.preventDefault(); }
  });
  dial.addEventListener("wheel", (e) => {
    if (document.activeElement !== dial) return;
    moveTo(pos + (e.deltaY < 0 ? 1 : -1) * (e.shiftKey ? 10 : 1));
    e.preventDefault();
  }, { passive: false });

  // ── ＋／−（押しつづけると続けて動く。0.4 秒後から 1秒に約16回、1.6 秒後からは5目盛りずつ） ──
  const hold = (btn: HTMLButtonElement, dir: number): void => {
    let timer = 0, started = 0;
    const stop = (): void => { window.clearTimeout(timer); timer = 0; };
    const tick = (): void => {
      moveTo(pos + dir * (performance.now() - started > 1600 ? 5 : 1));
      timer = window.setTimeout(tick, 60);
    };
    btn.addEventListener("pointerdown", (e) => {
      if (e.button !== undefined && e.button !== 0) return;
      e.preventDefault();
      stop();
      started = performance.now();
      moveTo(pos + dir);
      timer = window.setTimeout(tick, 400);
    });
    for (const ev of ["pointerup", "pointerleave", "pointercancel", "blur"] as const) btn.addEventListener(ev, stop);
    // キーボードで押したとき（Enter・スペース）は、pointerdown が来ないので click で1目盛り
    btn.addEventListener("click", (e) => { if (e.detail === 0) moveTo(pos + dir); });
  };
  hold(minus, -1);
  hold(plus, 1);

  // ── 数字を打つ ──
  const commit = (): void => {
    const v = Number(num.value);
    if (num.value.trim() !== "" && Number.isFinite(v)) moveTo(v);
    num.value = String(pos);
  };
  num.addEventListener("change", commit);
  num.addEventListener("keydown", (e) => { if (e.key === "Enter") { commit(); num.blur(); } });
  num.addEventListener("blur", () => { num.value = String(pos); });

  render();
  return {
    el,
    setValue(v: number): void {
      value = v;
      pos = valueToKnob(v, scale);
      render();
    },
    position: () => pos,
  };
}
