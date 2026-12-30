import { describe, expect, it } from "vitest";
import { CursorRepeat, REPEAT_DELAY_MS, REPEAT_INTERVAL_MS } from "./cursor-repeat";

const FRAME = 1000 / 60;

/** 押し続けたまま ms だけ進めて、カーソルが動いた回数を数える。 */
function hold(repeat: CursorRepeat, ms: number, screen: string | null = "shop"): number {
  let moves = 0;
  for (let t = 0; t < ms; t += FRAME) {
    if (repeat.update(null, "down", screen, FRAME)) moves += 1;
  }
  return moves;
}

describe("CursorRepeat（押しっぱなしのカーソル）", () => {
  it("押した瞬間に1回だけ動き、少し待つまでは動かない", () => {
    const repeat = new CursorRepeat();
    expect(repeat.update("down", "down", "shop", FRAME)).toBe("down");
    expect(hold(repeat, REPEAT_DELAY_MS - FRAME * 2)).toBe(0);
  });

  it("待ったあとは、決まった間隔で続けて動く", () => {
    const repeat = new CursorRepeat();
    repeat.update("down", "down", "shop", FRAME);
    const moves = hold(repeat, REPEAT_DELAY_MS + REPEAT_INTERVAL_MS * 5);
    expect(moves).toBeGreaterThanOrEqual(5);
    expect(moves).toBeLessThanOrEqual(6);
  });

  it("離すと止まり、押し直すと最初の待ち時間からになる", () => {
    const repeat = new CursorRepeat();
    repeat.update("down", "down", "shop", FRAME);
    hold(repeat, 600);
    expect(repeat.update(null, null, "shop", FRAME)).toBeNull();
    expect(hold(repeat, 1000)).toBe(0);
    expect(repeat.update("down", "down", "shop", FRAME)).toBe("down");
    expect(hold(repeat, REPEAT_DELAY_MS - FRAME * 2)).toBe(0);
  });

  it("歩きながら押したまま一覧が開いても、動かない", () => {
    const repeat = new CursorRepeat();
    expect(repeat.update("down", "down", null, FRAME)).toBe("down");
    expect(hold(repeat, 1000, "shop")).toBe(0);
  });

  it("画面が切り替わったら止まる（元の画面に戻っても、押し直すまで動かない）", () => {
    const repeat = new CursorRepeat();
    repeat.update("down", "down", "job:member", FRAME);
    expect(hold(repeat, 1000, "job:job")).toBe(0);
    expect(hold(repeat, 1000, "job:member")).toBe(0);
  });

  it("すぐ離しても、押した1回は返す", () => {
    const repeat = new CursorRepeat();
    expect(repeat.update("up", null, "shop", FRAME)).toBe("up");
  });
});
