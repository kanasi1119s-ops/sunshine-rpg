import { describe, expect, it } from "vitest";
import { InputState } from "./input-state";

describe("InputState", () => {
  it("押した方向を返す", () => {
    const input = new InputState();
    input.press("left");
    expect(input.getDirection()).toBe("left");
  });

  it("離すとその方向は返さなくなる", () => {
    const input = new InputState();
    input.press("left");
    input.release("left");
    expect(input.getDirection()).toBeNull();
  });

  it("あとから押した方向を優先し、それを離すと前の方向に戻る", () => {
    const input = new InputState();
    input.press("up");
    input.press("right");
    expect(input.getDirection()).toBe("right");
    input.release("right");
    expect(input.getDirection()).toBe("up");
  });

  it("すぐ離しても、押した瞬間を1回だけ返す", () => {
    const input = new InputState();
    input.press("down");
    input.release("down");
    expect(input.getDirection()).toBeNull();
    expect(input.consumeTap()).toBe("down");
    expect(input.consumeTap()).toBeNull();
  });

  it("押しっぱなしのくり返しは、押した瞬間に数えない", () => {
    const input = new InputState();
    input.press("down");
    expect(input.consumeTap()).toBe("down");
    input.press("down");
    expect(input.consumeTap()).toBeNull();
    input.release("down");
    input.press("down");
    expect(input.consumeTap()).toBe("down");
  });

  it("別の画面に切り替えたら、すべて離したことになる", () => {
    const input = new InputState();
    input.press("left");
    input.releaseAll();
    expect(input.getDirection()).toBeNull();
    expect(input.consumeTap()).toBeNull();
    input.press("left");
    expect(input.consumeTap()).toBe("left");
  });
});
