import { describe, expect, it } from "vitest";
import { WORLD_MAPS, WORLD_NPCS } from "./world";
import { CHAPTER0_OPENING_COMMANDS } from "./chapter0-world";
import { CHAPTER7_OPENING_COMMANDS } from "./chapter7-world";
import { CHAPTER8_OPENING_COMMANDS } from "./chapter8-world";
import { CHAPTER9_OPENING_COMMANDS } from "./chapter9-world";
import { createEventRunner } from "../event/event-runner";
import type { EventCommand, Flags } from "../event/types";
import { createTileMap, isWalkable } from "../map/tile-map";
import { ENCOUNTER_ZONES, MAX_STEPS, MIN_STEPS } from "../encounter/encounter";
import type { Npc } from "../npc";
import { openMaps } from "./open-maps";

/**
 * プレイ時間の見積もりを、いま入っている会話の量と地図の広さから計算する（`docs/playtime-budget.md` 6章）。
 * 人が遊んだ実測ではない。`PLAYTIME_REPORT=1 npx vitest run playtime-estimate --disableConsoleIntercept` で内訳が出る。
 * 前提（読む速さ・1戦の長さは、予算表の見積もりルールの長い側）:
 * - 会話は1分に400字。歩く速さは1秒に4マス。雑魚戦45秒、ボス戦10分
 * - 「まっすぐ」: 本筋の人だけに話し、各地図の歩ける場所を1回分歩く
 * - 「じっくり」: 町の人・寄り道を含む全員の会話を読み、各地図を4回分歩き、本筋の時間の1割をレベル上げに足す
 */
const CHARS_PER_MIN = 400;
const TILES_PER_SEC = 4;
const MOB_BATTLE_MIN = 0.75;
const BOSS_BATTLE_MIN = 10;

const MAIN_MAPS: string[][] = [
  ["touri-town", "touri-branch", "touri-outskirts"],
  ["mugikano-village", "mugikano-water-source", "mugikano-pit", "mugikano-depths", "mugikano-brook", "road-mugikano"],
  ["garasuko-town", "garasuko-warehouse", "garasuko-cellar", "garasuko-lockyard", "road-touge"],
  ["tetsukusari-town", "tetsukusari-mine", "tetsukusari-deep", "tetsukusari-furnace", "road-sunaji"],
  ["sanone-town", "sanone-camp", "sanone-channel", "sanone-cistern", "road-nobori"],
  ["kiri-town", "kiri-archive", "kiri-vault", "kiri-stele", "road-yukimi"],
  ["shimohara-town", "shimohara-field", "shimohara-facility", "shimohara-core", "road-tsuri"],
  ["fushima-town", "fushima-dock", "fushima-base", "fushima-engine"],
  ["toushin-town", "toushin-lane", "toushin-hall", "toushin-under"],
  ["kyotoukyu-court", "kyotoukyu-under", "kyotoukyu-corridor", "kyotoukyu-sleep", "kyotoukyu-sanctum"],
];

/** 本筋ではないNPC（寄り道・町の人・お店・クリア後の入口）。 */
const isExtra = (npc: Npc): boolean =>
  // 霜原の宿屋の主人は、本筋の手がかりを持つ（7-14h）。
  npc.id !== "shimohara-innkeeper" &&
  // ミナの幼なじみ捜し（S-004）は本筋（7-12aa）。
  !npc.id.startsWith("side-s004") && /^(side-|ambient-|shop-|god-|inn-)|-innkeeper$/.test(npc.id);

/** 会話を最後まで進め、画面に出た文を `seen` に集める。同じ文は1回だけ数える。 */
function play(commands: EventCommand[], flags: Flags, seen: Set<string>, onBattle: (id: string) => void): void {
  const runner = createEventRunner(commands, flags, { onStartBattle: onBattle });
  let result = runner.next();
  for (let guard = 0; !result.done && guard < 500; guard++) {
    const step = result.step;
    if (step) {
      seen.add(step.kind === "choice" ? `${step.text}${step.labels.join("")}` : step.text);
    }
    result = runner.next(step?.kind === "choice" ? { kind: "choose", index: 0 } : { kind: "advance" });
  }
}

function mainStory(includeExtra: boolean): { chars: number; bosses: number } {
  const flags: Flags = {};
  const seen = new Set<string>();
  const bosses = new Set<string>();
  const onBattle = (id: string): void => {
    bosses.add(id);
    const chapter = { "chapter0-yugami": 0, "mugikano-yugami": 1, "garasuko-yugami": 2, "tetsukusari-yugami": 3, "sanone-yugami": 4, "kiri-yugami": 5, "shimohara-yugami": 6, "fushima-yugami": 7, "toushin-yugami": 8, "kyotoukyu-yugami": 9 }[id];
    if (chapter !== undefined) {
      flags[`chapter${chapter}_yugami_defeated`] = true;
    }
  };
  for (const opening of [CHAPTER0_OPENING_COMMANDS, CHAPTER7_OPENING_COMMANDS, CHAPTER8_OPENING_COMMANDS, CHAPTER9_OPENING_COMMANDS]) {
    play(opening, flags, seen, onBattle);
  }
  for (const maps of MAIN_MAPS) {
    for (let pass = 0; pass < 12; pass++) {
      // 通行条件を満たした地図だけを回る（途中の段階を飛ばさないように）。
      const npcs = openMaps(maps, flags).flatMap((id) => WORLD_NPCS[id] ?? []).filter((npc) => includeExtra || !isExtra(npc));
      for (const npc of npcs) {
        play(npc.commands, flags, seen, onBattle);
      }
    }
  }
  expect(flags["chapter9_cleared"]).toBe(true);
  return { chars: [...seen].join("").length, bosses: bosses.size };
}

/** 地図の歩けるマスの数。 */
function walkableTiles(mapId: string): number {
  const map = createTileMap(WORLD_MAPS[mapId]);
  let count = 0;
  for (let y = 0; y < WORLD_MAPS[mapId].height; y++) {
    for (let x = 0; x < WORLD_MAPS[mapId].width; x++) {
      if (isWalkable(map, x, y)) count++;
    }
  }
  return count;
}

function estimate(thorough: boolean): { chars: number; bosses: number; steps: number; mobBattles: number; minutes: number } {
  const laps = thorough ? 4 : 1;
  const maps = MAIN_MAPS.flat();
  const steps = laps * maps.reduce((sum, id) => sum + walkableTiles(id), 0);
  const mobBattles = (laps * maps.filter((id) => ENCOUNTER_ZONES[id]).reduce((sum, id) => sum + walkableTiles(id), 0)) / ((MIN_STEPS + MAX_STEPS) / 2);
  const { chars, bosses } = mainStory(thorough);
  const base = chars / CHARS_PER_MIN + steps / TILES_PER_SEC / 60 + mobBattles * MOB_BATTLE_MIN + bosses * BOSS_BATTLE_MIN;
  return { chars, bosses, steps, mobBattles: Math.round(mobBattles), minutes: Math.round(base * (thorough ? 1.1 : 1)) };
}

describe("本編のプレイ時間の見積もり（いまの中身から）", () => {
  const straight = estimate(false);
  const thorough = estimate(true);
  if (import.meta.env?.PLAYTIME_REPORT) {
    console.log({ straight, thorough });
  }

  it("本編のボスは10体で、じっくり遊ぶほうが長い", () => {
    expect(straight.bosses).toBe(10);
    expect(thorough.minutes).toBeGreaterThan(straight.minutes);
  });

  it("48時間以内にクリアできる（CLAUDE.md の上限）", () => {
    expect(thorough.minutes).toBeLessThan(48 * 60);
  });
});
