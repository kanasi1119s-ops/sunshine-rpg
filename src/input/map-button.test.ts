import { describe, expect, it } from "vitest";
import { canOpenWorldOverview, showsMapButton } from "./map-button";

describe("世界地図の「地図」ボタン", () => {
  const base = { onWorldMap: true, busy: false, overviewOpen: false };

  it("世界地図を歩いているときだけ出る", () => {
    expect(showsMapButton(base)).toBe(true);
    expect(canOpenWorldOverview(base)).toBe(true);
    expect(showsMapButton({ ...base, onWorldMap: false })).toBe(false);
  });

  it("会話・戦闘・メニューなどを開いているあいだは出ない", () => {
    expect(showsMapButton({ ...base, busy: true })).toBe(false);
    expect(canOpenWorldOverview({ ...base, busy: true })).toBe(false);
  });

  it("全体図を開いているあいだは、閉じるために出る（二重には開かない）", () => {
    expect(showsMapButton({ ...base, overviewOpen: true })).toBe(true);
    expect(canOpenWorldOverview({ ...base, overviewOpen: true })).toBe(false);
  });
});
