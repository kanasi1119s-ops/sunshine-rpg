import { describe, expect, it } from "vitest";
import { findNpcAt, getFacingTile, type Npc, findNpcToTalk } from "./npc";
import { createPlayer } from "./player";

describe("getFacingTile", () => {
  it("下を向いているとき、1つ下のタイルを返す", () => {
    const player = createPlayer(16, 16);
    player.direction = "down";
    expect(getFacingTile(player, 16, 16)).toEqual({ tileX: 1, tileY: 2 });
  });

  it("左を向いているとき、1つ左のタイルを返す", () => {
    const player = createPlayer(32, 16);
    player.direction = "left";
    expect(getFacingTile(player, 16, 16)).toEqual({ tileX: 1, tileY: 1 });
  });
});

describe("findNpcAt", () => {
  it("指定タイルにいるNPCを返す", () => {
    const npcs: Npc[] = [{ id: "a", tileX: 2, tileY: 3, color: "#fff", commands: [] }];
    expect(findNpcAt(npcs, 2, 3)?.id).toBe("a");
  });

  it("誰もいなければundefined", () => {
    const npcs: Npc[] = [{ id: "a", tileX: 2, tileY: 3, color: "#fff", commands: [] }];
    expect(findNpcAt(npcs, 0, 0)).toBeUndefined();
  });
});

describe("findNpcToTalk", () => {
  const npc = (id: string, tileX: number, tileY: number) => ({ id, tileX, tileY, color: "#000000", commands: [] });
  const player = { x: 16, y: 16, width: 12, height: 14, direction: "up" as const, moving: false, animationMs: 0 };

  it("向いている先の相手を先に選ぶ", () => {
    expect(findNpcToTalk([npc("here", 1, 1), npc("front", 1, 0)], player, 16, 16)?.id).toBe("front");
  });

  it("向いている先にいなければ、足元の相手を選ぶ", () => {
    expect(findNpcToTalk([npc("here", 1, 1)], player, 16, 16)?.id).toBe("here");
    expect(findNpcToTalk([npc("side", 2, 1)], player, 16, 16)).toBeUndefined();
  });
});
