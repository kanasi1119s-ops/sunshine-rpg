import { describe, expect, it } from "vitest";
import { perMapCache } from "./per-map-cache";
import { WORLD_MAPS } from "../game/world/world";

describe("地図ごとに分けた、絵のおぼえ（per-map-cache）", () => {
  it("同じ地図には同じおぼえ、ちがう地図には別のおぼえを渡す（同じ名前でも、まざらない）", () => {
    const cacheOf = perMapCache<string>();
    const a = {}, b = {};
    cacheOf(a).set("3,4", "地図Aの絵");
    cacheOf(b).set("3,4", "地図Bの絵");
    expect(cacheOf(a).get("3,4")).toBe("地図Aの絵");
    expect(cacheOf(b).get("3,4")).toBe("地図Bの絵");
    expect(cacheOf(a)).toBe(cacheOf(a));
    expect(cacheOf(a)).not.toBe(cacheOf(b));
  });

  it("持っておくのは、新しく使った順に決めた数の地図ぶんだけ（古いものは捨て、もどってきたら空から）", () => {
    const cacheOf = perMapCache<number>(2);
    const a = {}, b = {}, c = {};
    cacheOf(a).set("k", 1);
    cacheOf(b).set("k", 2);
    cacheOf(a);              // a を使い直す → いちばん古いのは b
    cacheOf(c).set("k", 3);  // 3つめ → b を捨てる
    expect(cacheOf(a).get("k")).toBe(1);
    expect(cacheOf(c).get("k")).toBe(3);
    expect(cacheOf(b).has("k")).toBe(false);
  });

  it("広さも左上のタイルも同じ地図がある（だから、広さや座標を名前にしたおぼえは、地図どうしでぶつかる）", () => {
    // 灯里の森1・森2・麦香野の用水路は、どれも 45×37 で、左上は木。地図のデータは別のもの
    const f1 = WORLD_MAPS["touri-forest-1"], f2 = WORLD_MAPS["touri-forest-2"], canal = WORLD_MAPS["mugikano-canal"];
    for (const m of [f2, canal]) {
      expect([m.width, m.height, m.layers[0].data[0]]).toEqual([f1.width, f1.height, f1.layers[0].data[0]]);
      expect(m).not.toBe(f1);
      expect(m.layers[0].data).not.toEqual(f1.layers[0].data);
    }
    const cacheOf = perMapCache<string>();
    cacheOf(f1).set("22,35", "森1");
    expect(cacheOf(f2).has("22,35")).toBe(false);
    expect(cacheOf(canal).has("22,35")).toBe(false);
  });
});
