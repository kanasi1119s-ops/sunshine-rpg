import { describe, expect, it } from "vitest";
import { computeBattleInsets } from "./battle-insets";

const rect = (left: number, top: number, width: number, height: number) => ({
  left,
  top,
  right: left + width,
  bottom: top + height,
});
const HIDDEN = rect(0, 0, 0, 0);

describe("computeBattleInsets", () => {
  it("左右に余白が無い画面では、ボタンがかぶる幅を返す", () => {
    const insets = computeBattleInsets(rect(0, 0, 800, 450), rect(4, 100, 44, 100), rect(724, 200, 60, 56), 400);
    expect(insets).toEqual({ left: 24, right: 38 });
  });

  it("余白の中に収まるボタンは数えない", () => {
    const insets = computeBattleInsets(rect(75, 0, 693, 390), rect(4, 100, 44, 100), rect(772, 194, 56, 56), 400);
    expect(insets).toEqual({ left: 0, right: 0 });
  });

  it("上下がずれているボタン（縦向き）や、出ていないボタンは数えない", () => {
    const insets = computeBattleInsets(rect(0, 300, 400, 225), rect(4, 700, 44, 100), HIDDEN, 400);
    expect(insets).toEqual({ left: 0, right: 0 });
  });
});
