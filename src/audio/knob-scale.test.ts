import { describe, expect, it } from "vitest";
import { KNOB_CENTER, KNOB_MAX, KNOB_MIN, formatKnobValue, knobDecimals, knobToValue, roundForKnob, valueToKnob, type KnobScale } from "./knob-scale";
import { FX_KNOBS, FX_MIX_KNOB, PAN_SCALE, TRACK_KNOBS, volumeScale } from "./fx-knobs";

/** 作曲ソフトの画面で実際に使う目盛りを、全部あつめる。 */
function allScales(): { name: string; scale: KnobScale }[] {
  const out: { name: string; scale: KnobScale }[] = [];
  for (const [type, list] of Object.entries(FX_KNOBS)) for (const k of list ?? []) out.push({ name: `${type}.${k.key}`, scale: k });
  for (const [key, k] of Object.entries(TRACK_KNOBS)) out.push({ name: `track.${key}`, scale: k });
  out.push({ name: "fx.mix", scale: FX_MIX_KNOB }, { name: "pan", scale: PAN_SCALE }, { name: "volume", scale: volumeScale(0.2) }, { name: "volume(1.37)", scale: volumeScale(1.37) });
  return out;
}

describe("つまみの目盛り（1〜1000）と値", () => {
  it("目盛りは 1〜1000、まん中は 500", () => {
    expect([KNOB_MIN, KNOB_CENTER, KNOB_MAX]).toEqual([1, 500, 1000]);
  });

  it("はし（1・1000）は、ちょうど min・max になる", () => {
    for (const { name, scale } of allScales()) {
      expect(knobToValue(1, scale), name).toBe(scale.min);
      expect(knobToValue(1000, scale), name).toBe(scale.max);
    }
  });

  it("「そのまま」の値がある目盛りは、500 がちょうどその値になる（0dB・歪み1・左右のまん中）", () => {
    let n = 0;
    for (const { name, scale } of allScales()) {
      if (scale.center === undefined) continue;
      n++;
      expect(knobToValue(500, scale), name).toBe(scale.center);
      expect(valueToKnob(scale.center, scale), name).toBe(500);
    }
    expect(n).toBeGreaterThan(10);
    expect(knobToValue(500, PAN_SCALE)).toBe(0);
    expect(knobToValue(500, TRACK_KNOBS.gain)).toBe(0);
    expect(knobToValue(500, TRACK_KNOBS.drive)).toBe(1);
  });

  it("目盛り → 値 → 目盛り で、1000 個とも元の目盛りにもどる（刻みをそろえる目盛りはのぞく）", () => {
    for (const { name, scale } of allScales()) {
      if (scale.step) continue;
      for (let p = KNOB_MIN; p <= KNOB_MAX; p++) {
        const back = valueToKnob(knobToValue(p, scale), scale);
        if (back !== p) throw new Error(`${name}: 目盛り ${p} → 値 ${knobToValue(p, scale)} → 目盛り ${back}`);
      }
    }
  });

  it("目盛りを上げると、値は下がらない。となりどうしの値は、刻みのない目盛りなら全部ちがう（1000 段ある）", () => {
    for (const { name, scale } of allScales()) {
      const values = Array.from({ length: 1000 }, (_, i) => knobToValue(i + 1, scale));
      for (let i = 1; i < values.length; i++) expect(values[i], `${name} ${i + 1}`).toBeGreaterThanOrEqual(values[i - 1]);
      if (!scale.step) expect(new Set(values).size, name).toBe(1000);
    }
  });

  it("範囲の外の値は、はしの目盛りになる。目盛りの外は、はしの値になる", () => {
    expect(valueToKnob(-5, { min: 0, max: 1 })).toBe(1);
    expect(valueToKnob(7, { min: 0, max: 1 })).toBe(1000);
    expect(knobToValue(0, { min: 0, max: 1 })).toBe(0);
    expect(knobToValue(2000, { min: 0, max: 1 })).toBe(1);
    expect(knobToValue(250.4, { min: 0, max: 999 })).toBe(249);
  });

  it("log の目盛りは「何倍か」でならす（まん中が、かけ算のまん中）", () => {
    const s: KnobScale = { min: 100, max: 10000, curve: "log" };
    expect(knobToValue(1, s)).toBe(100);
    expect(knobToValue(1000, s)).toBe(10000);
    expect(knobToValue(500, s) / 1000).toBeGreaterThan(0.98);
    expect(knobToValue(501, s) / 1000).toBeLessThan(1.02);
    // 0 をふくむ範囲では log は使えないので、まっすぐにならす
    expect(knobToValue(500, { min: 0, max: 999, curve: "log" })).toBe(499);
  });

  it("刻み（step）のある目盛りは、値をその刻みにそろえる（ビット数は整数）", () => {
    const bits = FX_KNOBS.bitcrusher![0];
    const values = new Set(Array.from({ length: 1000 }, (_, i) => knobToValue(i + 1, bits)));
    expect([...values]).toEqual([2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]);
    expect(knobToValue(valueToKnob(6, bits), bits)).toBe(6);
  });

  it("値は、目盛り1つ分より1けた細かい所で丸める（0.30000000000000004 のような値を残さない）", () => {
    expect(knobDecimals({ min: 0, max: 1 })).toBe(4);
    expect(roundForKnob(0.1 + 0.2, { min: 0, max: 1 })).toBe(0.3);
    expect(knobDecimals({ min: -12, max: 18, center: 0 })).toBe(3);
    expect(knobDecimals({ min: 20, max: 1900, curve: "log" })).toBe(3);
    for (const { name, scale } of allScales()) {
      for (const p of [1, 2, 137, 499, 500, 501, 733, 999, 1000]) {
        const v = knobToValue(p, scale);
        expect(String(v).replace(/^-?\d+\.?/, "").length, `${name} ${p} → ${v}`).toBeLessThanOrEqual(6);
      }
    }
  });

  it("弾く強さの目盛りは、上の端が 0.25（頭打ちの少し上）。いまの値がそれをこえていたら、そこまで回せるように広がる", () => {
    expect(volumeScale(0.2)).toEqual({ min: 0, max: 0.25 });
    expect(volumeScale(0.24)).toEqual({ min: 0, max: 0.25 });
    expect(volumeScale(0.25)).toEqual({ min: 0, max: 0.25 });
    expect(volumeScale(0.26)).toEqual({ min: 0, max: 0.3 });
    expect(volumeScale(0.3)).toEqual({ min: 0, max: 0.3 });
    expect(volumeScale(0.3003)).toEqual({ min: 0, max: 0.4 });
    expect(volumeScale(1.37)).toEqual({ min: 0, max: 1.4 });
    // 録音トラックの音量（そのまま音の大きさ）は、上の端を 1.5 にして使う
    expect(volumeScale(0.2, 1.5)).toEqual({ min: 0, max: 1.5 });
    expect(valueToKnob(1.37, volumeScale(1.37))).toBeGreaterThan(970);
  });

  it("画面に出す文字（単位・＋の印・いらない 0 を落とす）", () => {
    expect(formatKnobValue(3, TRACK_KNOBS.gain, "dB", true)).toBe("+3dB");
    expect(formatKnobValue(-2.5, TRACK_KNOBS.gain, "dB", true)).toBe("-2.5dB");
    expect(formatKnobValue(0, TRACK_KNOBS.gain, "dB", true)).toBe("0dB");
    expect(formatKnobValue(-0.0001, TRACK_KNOBS.gain, "dB", true)).toBe("0dB");
    expect(formatKnobValue(375, FX_KNOBS.delay![0], "ms")).toBe("375ms");
    expect(formatKnobValue(0.35, FX_MIX_KNOB)).toBe("0.35");
    expect(formatKnobValue(0.1502, volumeScale(0.2, 1))).toBe("0.15");
    // 目盛りが細かい（0〜0.25 を 1000 段）と、そのぶん細かい桁まで出す
    expect(formatKnobValue(0.1502, volumeScale(0.2))).toBe("0.1502");
  });
});
