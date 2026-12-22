import { describe, expect, it } from "vitest";
import fxChainSrc from "./fx-chain.ts?raw";
import fxExtraSrc from "./fx-extra.ts?raw";
import { FX_INFO, FX_TYPES, type FxType } from "./fx-chain";
import { FX_KNOBS, FX_MIX_KNOB, TRACK_KNOBS } from "./fx-knobs";
import { knobToValue, valueToKnob } from "./knob-scale";

/**
 * エンジンの書き方（fx-chain.ts・fx-extra.ts の switch）から、エフェクターの種類ごとの「この種類を作る所の文字」を取り出す。
 * `case "reverb": case "plate": …` のように並んだ種類は、同じ所を使う。
 */
function engineBlocks(): Map<string, string> {
  const blocks = new Map<string, string>();
  for (const src of [fxChainSrc, fxExtraSrc]) {
    const labels = [...src.matchAll(/case "([a-z]+)":/g)].map((m) => ({ type: m[1], at: m.index, end: m.index + m[0].length }));
    for (let i = 0; i < labels.length; i++) {
      // 並んだ種類（あいだが空白だけ）の、最後のラベルから次のラベルまでが中身
      let last = i;
      while (last + 1 < labels.length && src.slice(labels[last].end, labels[last + 1].at).trim() === "") last++;
      const stop = last + 1 < labels.length ? labels[last + 1].at : src.indexOf("default:", labels[last].end) > 0 ? src.indexOf("default:", labels[last].end) : src.length;
      blocks.set(labels[i].type, src.slice(labels[last].end, stop));
    }
  }
  return blocks;
}

const escapeRe = (s: string): string => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

describe("エフェクターのつまみの一覧は、エンジンの読み方と合っている", () => {
  const blocks = engineBlocks();

  it("一覧にある種類は、全部エンジンにある", () => {
    for (const type of Object.keys(FX_KNOBS)) {
      expect(FX_TYPES as readonly string[], type).toContain(type);
      expect(blocks.has(type), `${type} の作り方がエンジンに見つからない`).toBe(true);
    }
  });

  it("つまみを出したときの値（def）は、エンジンが「書いていないとき」に使う値と同じ（出しただけでは音が変わらない）", () => {
    let checked = 0;
    for (const [type, list] of Object.entries(FX_KNOBS)) {
      const block = blocks.get(type)!;
      for (const k of list!) {
        const defs = [...block.matchAll(new RegExp(`num\\(spec\\.${escapeRe(k.key)}, (-?[\\d.]+)\\)`, "g"))].map((m) => Number(m[1]));
        if (defs.length === 0) {
          // 棚の EQ だけは、種類で既定がちがう書き方（低い棚 150・高い棚 6000）
          expect(`${type}.${k.key}`, "エンジンに既定の値が見つからない").toMatch(/^(lshelf|hshelf)\.freq$/);
          expect(block).toContain('num(spec.freq, spec.type === "lshelf" ? 150 : 6000)');
          expect(k.def).toBe(type === "lshelf" ? 150 : 6000);
        } else {
          for (const d of defs) expect(d, `${type}.${k.key} の既定`).toBe(k.def);
        }
        checked++;
      }
    }
    expect(checked).toBeGreaterThan(80);
  });

  it("つまみの範囲は、エンジンが受けつける範囲の中（0＝使わない、の 0 はのぞく）", () => {
    let checked = 0;
    for (const [type, list] of Object.entries(FX_KNOBS)) {
      const block = blocks.get(type)!;
      for (const k of list!) {
        const m = new RegExp(`clamp\\(num\\(spec\\.${escapeRe(k.key)}, [^)]*\\), (-?[\\d.]+), (-?[\\d.]+)\\)`).exec(block);
        if (!m) continue;
        const lo = Number(m[1]), hi = Number(m[2]);
        if (!(k.zeroOff && k.min === 0)) expect(k.min, `${type}.${k.key} の下`).toBeGreaterThanOrEqual(lo);
        expect(k.max, `${type}.${k.key} の上`).toBeLessThanOrEqual(hi);
        checked++;
      }
    }
    expect(checked).toBeGreaterThan(60);
  });

  it("エンジンが読む数の項目は、全部つまみになっている（足し忘れを見つける）", () => {
    // つまみにしない項目: 拍に合わせるフィルターの鋭さ（既定が種類で変わる）
    const skip: Record<string, string[]> = { syncfilter: ["q"] };
    for (const type of FX_TYPES) {
      const block = blocks.get(type);
      if (!block) continue;
      const used = new Set([...block.matchAll(/num\(spec\.([a-zA-Z]+),/g)].map((m) => m[1]));
      used.delete("mix");
      const have = new Set((FX_KNOBS[type as FxType] ?? []).map((k) => k.key as string));
      for (const key of used) {
        if (skip[type]?.includes(key)) continue;
        expect(have.has(key), `${type} の ${key} が、つまみの一覧にない`).toBe(true);
      }
    }
  });

  it("「量」（mix）は 0〜1 で、既定は種類ごとの標準", () => {
    expect(fxChainSrc).toContain("clamp(num(spec.mix, FX_INFO[spec.type]?.mix ?? 0.3), 0, 1)");
    expect([FX_MIX_KNOB.min, FX_MIX_KNOB.max]).toEqual([0, 1]);
    for (const type of FX_TYPES) expect(FX_INFO[type].mix, type).toBeGreaterThanOrEqual(0);
  });

  it("どのつまみも、名前と説明があり、既定の値が範囲の中にあり、同じ種類の中で項目が重ならない", () => {
    const all = [...Object.entries(FX_KNOBS).flatMap(([type, list]) => list!.map((k) => ({ name: `${type}.${k.key}`, k }))), ...Object.entries(TRACK_KNOBS).map(([key, k]) => ({ name: `track.${key}`, k }))];
    for (const { name, k } of all) {
      expect(k.label.length, name).toBeGreaterThan(0);
      expect(k.hint.length, name).toBeGreaterThan(0);
      expect(k.min, name).toBeLessThan(k.max);
      expect(k.def, name).toBeGreaterThanOrEqual(k.min);
      expect(k.def, name).toBeLessThanOrEqual(k.max);
      // 既定の値を目盛りにして、値にもどすと、目盛り1つ分より近い
      const back = knobToValue(valueToKnob(k.def, k), k);
      const stepNear = Math.abs(knobToValue(Math.min(1000, valueToKnob(k.def, k) + 1), k) - knobToValue(Math.max(1, valueToKnob(k.def, k) - 1), k));
      expect(Math.abs(back - k.def), name).toBeLessThanOrEqual(stepNear);
    }
    for (const [type, list] of Object.entries(FX_KNOBS)) expect(new Set(list!.map((k) => k.key)).size, type).toBe(list!.length);
  });
});
