import { describe, expect, it } from "vitest";
import { canopyKindAt } from "./canopy-kind";
import { createTouriForest1Data, createTouriForest2Data } from "../game/map/chapter0/touri-forest";
import { createTouriTownData } from "../game/map/chapter0/touri-town";
import { createMugikanoCanalData } from "../game/map/chapter1/mugikano-dungeon";
import type { TileMapData } from "../game/map/types";

/** ゆれの値を、はしからはしまで細かくためす */
const STEPS = Array.from({ length: 21 }, (_, i) => i / 20);

describe("canopyKindAt（草むらと芝のさかいの、草の高さ）", () => {
  it("迷路の森は、木の壁の中なら、ゆれがどんな値でも必ずこんもりした木になる", () => {
    for (let depth = 0; depth <= 16; depth += 0.5) {
      for (const noise of STEPS) for (const grain of STEPS) {
        expect(canopyKindAt(depth, noise, grain, true)).toBe("full");
      }
    }
  });

  it("迷路の森でも、壁から10ドット以上はなれた所は必ず芝のまま（幅3マス＝48ドットの道の、まんなか28ドットは必ずあく）", () => {
    for (let depth = -24; depth <= -10; depth += 0.5) {
      for (const noise of STEPS) for (const grain of STEPS) {
        expect(canopyKindAt(depth, noise, grain, true)).toBe("lawn");
      }
    }
  });

  it("迷路の森は、壁のすぐ外に、短い草のふちが少しだけつく", () => {
    expect(canopyKindAt(-1, 0.5, 0.5, true)).toBe("full");
    expect(canopyKindAt(-3.5, 0.5, 0.5, true)).toBe("mid");
    expect(canopyKindAt(-5.5, 0.5, 0.5, true)).toBe("low");
    expect(canopyKindAt(-7, 0.5, 0.5, true)).toBe("lawn");
  });

  it("町のしげみは、これまでどおり、端ほど草が短い（0〜6 低い・6〜13 中くらい・その奥がふつう）", () => {
    expect(canopyKindAt(-1, 0.5, 0.5, false)).toBe("lawn");
    expect(canopyKindAt(3, 0.5, 0.5, false)).toBe("low");
    expect(canopyKindAt(10, 0.5, 0.5, false)).toBe("mid");
    expect(canopyKindAt(20, 0.5, 0.5, false)).toBe("full");
  });
});

describe("迷路の地図は、木の壁をこんもりした木で描く（denseTrees）", () => {
  /** 上下左右のどちらかで、両がわが歩ける道にはさまれた「厚さ1マスの木の壁」があるか */
  const hasThinTreeWall = (d: TileMapData): boolean => {
    const ground = d.layers[0].data;
    const isCanopy = (x: number, y: number): boolean => d.tileArt?.[ground[y * d.width + x]] === "treeCanopy";
    const walkable = (x: number, y: number): boolean => x >= 0 && y >= 0 && x < d.width && y < d.height && d.collision?.[y * d.width + x] !== 1;
    for (let y = 1; y < d.height - 1; y++) {
      for (let x = 1; x < d.width - 1; x++) {
        if (!isCanopy(x, y)) continue;
        if ((walkable(x - 1, y) && walkable(x + 1, y)) || (walkable(x, y - 1) && walkable(x, y + 1))) return true;
      }
    }
    return false;
  };

  it("灯里の森1・森2・麦香野の用水路の迷路は、厚さ1マスの木の壁があり、denseTrees がついている", () => {
    for (const d of [createTouriForest1Data(), createTouriForest2Data(), createMugikanoCanalData()]) {
      expect(hasThinTreeWall(d)).toBe(true);
      expect(d.denseTrees).toBe(true);
    }
  });

  it("町のしげみは、これまでどおりの描き方（denseTrees はつけない）", () => {
    expect(createTouriTownData().denseTrees).toBeUndefined();
  });
});
