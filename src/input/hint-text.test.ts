import { describe, expect, it } from "vitest";
import { isTouchOnly, pickHint } from "./hint-text";

describe("操作の案内文", () => {
  it("キーボードの端末には、キーの名前を出す", () => {
    expect(pickHint("Xでもどる", "決定でもどる", false)).toBe("Xでもどる");
  });

  it("指で遊ぶ端末には、画面上のボタンの名前を出す", () => {
    expect(pickHint("Xでもどる", "決定でもどる", true)).toBe("決定でもどる");
  });

  it("画面が無いところでは、キーボード向けになる", () => {
    expect(isTouchOnly()).toBe(false);
  });
});
