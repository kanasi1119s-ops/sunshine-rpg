import { describe, expect, it } from "vitest";
import { fxParticles, INTRO_DURATION, introStripeWidth } from "./battle-fx";

describe("戦闘の演出の形", () => {
  it("始まりの帯は、画面いっぱいから消えるまで引いていく", () => {
    expect(introStripeWidth(0, 320)).toBe(320);
    expect(introStripeWidth(INTRO_DURATION / 2, 320)).toBe(160);
    expect(introStripeWidth(INTRO_DURATION + 100, 320)).toBe(0);
  });
  it("部品は対象の四角の中におさまる", () => {
    const elements = ["slash", "strike", "fire", "wind", "ice", "heal", "buff", "debuff", "sleep"] as const;
    for (const element of elements) {
      for (const progress of [0, 0.3, 0.7, 1]) {
        for (const p of fxParticles(element, progress)) {
          expect(p.x).toBeGreaterThanOrEqual(0);
          expect(p.x).toBeLessThanOrEqual(1);
          expect(p.y).toBeGreaterThanOrEqual(0);
          expect(p.y).toBeLessThanOrEqual(1);
        }
      }
    }
  });
  it("炎は上がり、氷は落ちる", () => {
    expect(fxParticles("fire", 1)[0].y).toBeLessThan(fxParticles("fire", 0)[0].y);
    expect(fxParticles("ice", 1)[0].y).toBeGreaterThan(fxParticles("ice", 0)[0].y);
  });
});
