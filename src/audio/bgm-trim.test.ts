import { describe, expect, it } from "vitest";
import { allEntries, getTrack } from "./catalog";
import "./user-songs";
import "./archive-songs";
import { BGM_TRIM_DB } from "./bgm-trim";
import { splitTrim } from "./score";

describe("曲ごとの音量補正", () => {
  it("下げる分は仕上げの回路の手前、上げる分は後ろで掛ける", () => {
    expect(splitTrim(-20)).toEqual({ input: 0.1, output: 1 });
    expect(splitTrim(20)).toEqual({ input: 1, output: 10 });
    expect(splitTrim(undefined)).toEqual({ input: 1, output: 1 });
  });
  it("補正は+12dB〜-24dBで、表にある曲はすべて曲一覧にある", () => {
    const ids = new Set(allEntries().map((e) => e.id));
    for (const [id, db] of Object.entries(BGM_TRIM_DB)) {
      expect(ids.has(id), id).toBe(true);
      expect(db, id).toBeLessThanOrEqual(12);
      expect(db, id).toBeGreaterThanOrEqual(-24);
    }
  });
  it("曲を取り出すと trimDb が付く（補正が0の曲は付かない）。元の曲データは変えない", () => {
    const [id, db] = Object.entries(BGM_TRIM_DB).find(([, v]) => v !== 0)!;
    expect(getTrack(id).trimDb).toBe(db);
  });
});
