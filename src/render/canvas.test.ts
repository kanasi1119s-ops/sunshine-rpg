import { describe, expect, it } from "vitest";
import { computeDisplaySize, pickImageRendering, LOGICAL_WIDTH, LOGICAL_HEIGHT } from "./canvas";

describe("computeDisplaySize", () => {
  it("横長のコンテナでは高さいっぱいに合わせる", () => {
    const { width, height } = computeDisplaySize(2000, 225);
    expect(height).toBe(LOGICAL_HEIGHT);
    expect(width).toBe(LOGICAL_WIDTH);
  });

  it("縦長のコンテナ（スマホ）では横幅いっぱいに合わせる", () => {
    const { width, height } = computeDisplaySize(375, 812);
    expect(width).toBeCloseTo(375, 5);
    expect(height).toBeCloseTo((375 / LOGICAL_WIDTH) * LOGICAL_HEIGHT, 5);
    expect(height).toBeLessThan(812);
  });

  it("アスペクト比を常に保つ", () => {
    const { width, height } = computeDisplaySize(1000, 1000);
    expect(width / height).toBeCloseTo(LOGICAL_WIDTH / LOGICAL_HEIGHT, 5);
  });
});

describe("pickImageRendering", () => {
  it("実際の画素が足りているときは、くっきり出す", () => {
    expect(pickImageRendering(400, 1)).toBe("pixelated");
    expect(pickImageRendering(1280, 1)).toBe("pixelated");
    expect(pickImageRendering(375, 2)).toBe("pixelated");
  });

  it("実際の画素が論理解像度より少ないときは、文字が欠けないようになめらかにする", () => {
    expect(pickImageRendering(399, 1)).toBe("auto");
    expect(pickImageRendering(320, 1)).toBe("auto");
    expect(pickImageRendering(320, 1.25)).toBe("pixelated");
  });
});
