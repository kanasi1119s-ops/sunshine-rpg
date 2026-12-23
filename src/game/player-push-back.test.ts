import { describe, expect, it } from "vitest";
import { createPlayer, pushBack } from "./player";

describe("通れない出入り口からの押し戻し", () => {
  it("来た向きの逆へ1マス戻る", () => {
    const at = createPlayer(100, 100);
    expect(pushBack({ ...at, direction: "up" }, 16).y).toBe(116);
    expect(pushBack({ ...at, direction: "down" }, 16).y).toBe(84);
    expect(pushBack({ ...at, direction: "left" }, 16).x).toBe(116);
    expect(pushBack({ ...at, direction: "right" }, 16).x).toBe(84);
  });
});
