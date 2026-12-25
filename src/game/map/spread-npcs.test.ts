import { describe, expect, it } from "vitest";
import { WORLD_MAPS, WORLD_NPCS } from "../world/world";
import { spreadMapNpcs } from "./spread-npcs";
import type { TileMapData } from "./types";
import type { Npc } from "../npc";

const npc = (id: string, tileX: number, tileY: number): Npc => ({ id, tileX, tileY, color: "#000", commands: [] });
const field: TileMapData = { width: 10, height: 8, tileWidth: 16, tileHeight: 16, layers: [{ name: "ground", data: new Array(80).fill(0) }], tileColors: { 0: "#000" }, collision: new Array(80).fill(0) };

describe("町の人の置き場所の間隔", () => {
  it("どの地図でも、人や調べる物が、となり合わない", () => {
    const crowded: string[] = [];
    for (const [mapId, npcs] of Object.entries(WORLD_NPCS)) {
      if (mapId === "world-map") continue;
      npcs.forEach((a, i) => {
        for (const b of npcs.slice(i + 1)) {
          if (Math.abs(a.tileX - b.tileX) <= 1 && Math.abs(a.tileY - b.tileY) <= 1) crowded.push(`${mapId}: ${a.id} と ${b.id}`);
        }
      });
    }
    expect(crowded).toEqual([]);
  });

  it("前の人は動かさず、後の人だけを近くの空きマスへずらす", () => {
    const [first, second] = spreadMapNpcs({ test: field }, "test", [npc("a", 4, 4), npc("b", 5, 4)]);
    expect([first.tileX, first.tileY]).toEqual([4, 4]);
    expect(Math.max(Math.abs(second.tileX - 4), Math.abs(second.tileY - 4))).toBe(2);
  });

  it("地図ごとの人数は変わらない", () => {
    expect(Object.keys(WORLD_MAPS).length).toBeGreaterThan(0);
    const input = [npc("a", 1, 1), npc("b", 1, 2), npc("c", 2, 1)];
    expect(spreadMapNpcs({ test: field }, "test", input).map((n) => n.id)).toEqual(["a", "b", "c"]);
  });
});
