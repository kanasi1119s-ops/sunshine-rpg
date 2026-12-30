import { describe, expect, it } from "vitest";
import {
  canOpenJobMenu,
  canOpenPauseMenu,
  canOpenWorldOverview,
  showsJobButton,
  showsMapButton,
  showsMenuButton,
  type ScreenScene,
} from "./screen-rules";

const walking: ScreenScene = {
  title: false,
  staffRoll: false,
  battle: false,
  battleCanGoBack: false,
  dialogue: false,
  pauseMenu: "closed",
  shopMenu: false,
  jobMenu: false,
  debugMenu: false,
  worldOverview: false,
  onWorldMap: true,
};

const otherScreens: [string, Partial<ScreenScene>][] = [
  ["タイトル", { title: true }],
  ["スタッフロール", { staffRoll: true }],
  ["戦闘", { battle: true }],
  ["会話", { dialogue: true }],
  ["メニュー", { pauseMenu: "open" }],
  ["つよさ画面", { pauseMenu: "status" }],
  ["お店", { shopMenu: true }],
  ["ジョブ画面", { jobMenu: true }],
  ["デバッグメニュー", { debugMenu: true }],
  ["全体図", { worldOverview: true }],
];

describe("キーと画面上のボタンが使える場面", () => {
  it("地図を歩いているときは、どれも使える", () => {
    for (const rule of [canOpenPauseMenu, canOpenJobMenu, canOpenWorldOverview, showsJobButton, showsMapButton, showsMenuButton]) {
      expect(rule(walking)).toBe(true);
    }
  });

  it.each(otherScreens)("%sを開いているあいだは、別の画面を重ねて開けない", (_name, change) => {
    const scene = { ...walking, ...change };
    expect(canOpenPauseMenu(scene)).toBe(false);
    expect(canOpenJobMenu(scene)).toBe(false);
    expect(canOpenWorldOverview(scene)).toBe(false);
  });

  it("世界地図の外では、地図のキーもボタンも使えない", () => {
    const scene = { ...walking, onWorldMap: false };
    expect(canOpenWorldOverview(scene)).toBe(false);
    expect(showsMapButton(scene)).toBe(false);
    expect(showsMenuButton(scene)).toBe(true);
  });

  it("開いている画面を閉じるためのボタンだけが残る", () => {
    const shown = (change: Partial<ScreenScene>) => {
      const scene = { ...walking, ...change };
      return [showsMenuButton(scene), showsJobButton(scene), showsMapButton(scene)];
    };
    expect(shown({ pauseMenu: "open" })).toEqual([true, false, false]);
    expect(shown({ shopMenu: true })).toEqual([true, false, false]);
    expect(shown({ jobMenu: true })).toEqual([false, true, false]);
    expect(shown({ worldOverview: true })).toEqual([false, false, true]);
    for (const change of [{ title: true }, { staffRoll: true }, { dialogue: true }, { battle: true }, { pauseMenu: "status" as const }]) {
      expect(shown(change)).toEqual([false, false, false]);
    }
  });
});

describe("戦闘の「もどる」ボタン", () => {
  it("選び直せるときだけ出す", () => {
    expect(showsMenuButton({ ...walking, battle: true, battleCanGoBack: true })).toBe(true);
    expect(showsMenuButton({ ...walking, battle: true })).toBe(false);
  });
});
