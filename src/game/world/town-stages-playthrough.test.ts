import { describe, expect, it } from "vitest";
import { createEventRunner } from "../event/event-runner";
import type { EventCommand, Flags } from "../event/types";
import { exitProblems } from "../map/tile-map";
import type { Npc } from "../npc";
import { QUARREL_START_COMMANDS } from "./chapter1-quarrel";
import { SWAP_START_COMMANDS } from "./chapter2-swap";
import { ROSTER_START_COMMANDS } from "./chapter3-roster";
import { WATER_START_COMMANDS } from "./chapter4-water";
import { BELL_START_COMMANDS } from "./chapter5-bell";
import { FOOTPRINT_START_COMMANDS } from "./chapter6-footprints";
import { CARGO_START_COMMANDS } from "./chapter7-cargo";
import { WITNESS_START_COMMANDS } from "./chapter8-witness";
import { openMaps } from "./open-maps";
import { WORLD_MAPS, WORLD_NPCS } from "./world";

/**
 * 町の調査の段階を、始まりから解決まで通す（roadmap 7-20m）。
 * 手がかりは、その時点で行ける地図にあること。そろう前は解決せず、3つの答えのどれを選んでも解決して、道が開くこと。
 */
interface Stage {
  name: string;
  /** 答えを話す相手（NPCのid）。 */
  reporter: string;
  clues: [string, string, string];
  solved: string;
}

interface Chapter {
  name: string;
  /** 章の地図。最初が、歩いて行き来する起点。 */
  maps: string[];
  flags: string[];
  start: EventCommand[];
  /** 段階がつながる順。2つ目より後ろは、前の段階の解決で始まる。 */
  stages: Stage[];
}

const stage = (name: string, reporter: string, prefix: string, keys: [string, string, string], solved = `${prefix}_solved`): Stage => ({
  name,
  reporter,
  clues: keys.map((key) => `${prefix}_${key}`) as Stage["clues"],
  solved,
});

const CHAPTERS: Chapter[] = [
  {
    name: "第1章",
    maps: ["mugikano-village", "mugikano-water-source"],
    flags: ["chapter1_quest_accepted"],
    start: QUARREL_START_COMMANDS,
    stages: [stage("夜の灯り", "mugikano-farmer", "chapter1_quarrel", ["mill", "trace", "gauge"], "chapter1_quarrel_settled")],
  },
  {
    name: "第2章",
    maps: ["garasuko-town", "garasuko-warehouse"],
    flags: ["chapter2_quest_accepted"],
    start: SWAP_START_COMMANDS,
    stages: [
      stage("すり替えられた荷", "garasuko-inspector", "chapter2_swap", ["tag", "boat", "witness"]),
      stage("合わない大秤", "garasuko-inspector", "chapter2_scale", ["beam", "weights", "ledger"]),
    ],
  },
  {
    name: "第3章",
    maps: ["tetsukusari-town", "tetsukusari-mine"],
    flags: ["chapter3_quest_accepted", "chapter3_shaft_narrowed"],
    start: ROSTER_START_COMMANDS,
    stages: [
      stage("当番表", "tetsukusari-orca", "chapter3_roster", ["board", "ash", "witness"]),
      stage("合図鐘", "tetsukusari-orca", "chapter3_signal", ["bell", "rope", "rule"]),
    ],
  },
  {
    name: "第4章",
    maps: ["sanone-town", "sanone-camp"],
    flags: ["chapter4_quest_accepted"],
    start: WATER_START_COMMANDS,
    stages: [
      stage("水札", "sanone-water-keeper", "chapter4_water", ["tags", "chips", "witness"]),
      stage("ラクダの鈴", "sanone-camel-keeper", "chapter4_jingle", ["cloth", "post", "tracks"]),
    ],
  },
  {
    name: "第5章",
    maps: ["kiri-town", "kiri-archive"],
    flags: ["chapter5_quest_accepted", "chapter5_history_narrowed"],
    start: BELL_START_COMMANDS,
    stages: [
      stage("鐘", "kiri-priest", "chapter5_bell", ["plate", "tower", "witness"]),
      stage("削り刀", "kiri-priest", "chapter5_knife", ["shelf", "wash", "note"]),
    ],
  },
  {
    name: "第6章",
    maps: ["shimohara-town", "shimohara-field"],
    flags: ["chapter6_quest_accepted"],
    start: FOOTPRINT_START_COMMANDS,
    stages: [
      stage("足あと", "shimohara-watchman", "chapter6_steps", ["north", "swept", "witness"]),
      stage("道しるべの灯", "shimohara-watchman", "chapter6_guide", ["post", "tracks", "stock"]),
    ],
  },
  {
    name: "第7章",
    maps: ["fushima-town", "fushima-dock"],
    flags: ["chapter7_quest_accepted"],
    start: CARGO_START_COMMANDS,
    stages: [stage("数の合わない荷", "fushima-elder", "chapter7_cargo", ["tags", "rope", "witness"])],
  },
  {
    name: "第8章",
    maps: ["toushin-town", "toushin-lane"],
    flags: ["chapter8_quest_accepted"],
    start: WITNESS_START_COMMANDS,
    stages: [stage("証人の取り下げ", "toushin-clerk", "chapter8_witness", ["letter", "seal", "guard"])],
  },
  {
    name: "第8章と終章の間",
    maps: ["kyotoukyu-court", "kyotoukyu-under"],
    flags: ["chapter9_oil_asked"],
    start: [],
    stages: [stage("灯り油", "kyotoukyu-oil-basin", "chapter9_oil", ["jar", "trail", "log"], "chapter9_oil_filled")],
  },
];

function flagsSetBy(commands: EventCommand[]): string[] {
  return commands.flatMap((c) => {
    if (c.type === "setFlag") return c.value ? [c.flag] : [];
    if (c.type === "if") return [...flagsSetBy(c.then), ...flagsSetBy(c.else ?? [])];
    if (c.type === "choice") return c.options.flatMap((o) => flagsSetBy(o.commands));
    return [];
  });
}

/** 会話を最後まで進めて、出た文を返す。選択肢は `pick` 番目を選ぶ。 */
function talk(commands: EventCommand[], flags: Flags, pick = 0): string[] {
  const texts: string[] = [];
  const runner = createEventRunner(commands, flags, { onStartBattle: () => undefined });
  let result = runner.next();
  for (let guard = 0; !result.done; guard++) {
    expect(guard, "会話が終わらない").toBeLessThan(500);
    const step = result.step;
    if (step?.kind === "message") texts.push(step.text);
    result = runner.next(step?.kind === "choice" ? { kind: "choose", index: pick } : { kind: "advance" });
  }
  return texts;
}

/** いま行ける地図にいるNPCから、条件に合う人・物を探す。 */
function findOpen(maps: string[], flags: Flags, match: (npc: Npc) => boolean): Npc | undefined {
  return openMaps(maps, flags)
    .flatMap((id) => WORLD_NPCS[id] ?? [])
    .find(match);
}

/** この段階の解決で開く出入り口。 */
function gatesOf(maps: string[], solved: string) {
  return maps.flatMap((id) => WORLD_MAPS[id].exits ?? []).filter((exit) => exit.requires?.anyFlag.includes(solved));
}

describe("町の調査の段階を、始まりから解決まで通す（roadmap 7-20m）", () => {
  for (const chapter of CHAPTERS) {
    it(chapter.name, () => {
      const flags: Flags = Object.fromEntries(chapter.flags.map((flag) => [flag, true]));
      talk(chapter.start, flags);
      for (const current of chapter.stages) {
        const reporter = () => {
          const npc = findOpen(chapter.maps, flags, (n) => n.id === current.reporter);
          expect(npc, `${current.name}: 話す相手 ${current.reporter} がいない`).toBeDefined();
          return npc!;
        };
        const gates = gatesOf(chapter.maps, current.solved);
        // 章の最後の段階は、先へ進む道を止めている。
        if (current === chapter.stages.at(-1)) expect(gates.length, `${current.name}: 閉じる道がある`).toBeGreaterThan(0);
        for (const gate of gates) {
          expect(exitProblems(gate, flags), `${current.name}: 解決前は道が閉じている`).not.toEqual([]);
        }
        for (const clue of current.clues) {
          expect(talk(reporter().commands, flags).length, `${current.name}: ヒントが出る`).toBeGreaterThan(0);
          expect(flags[current.solved], `${current.name}: ${clue} の前に解決しない`).toBeFalsy();
          const npc = findOpen(chapter.maps, flags, (n) => flagsSetBy(n.commands).includes(clue));
          expect(npc, `${current.name}: ${clue} の手がかりに行けない`).toBeDefined();
          talk(npc!.commands, flags);
          expect(flags[clue], `${current.name}: ${clue} が立たない`).toBe(true);
        }
        // どの答えを選んでも解決する。最後の答えは、次の段階へ引き継ぐ。
        const commands = reporter().commands;
        for (const pick of [0, 1]) {
          const copy = { ...flags };
          talk(commands, copy, pick);
          expect(copy[current.solved], `${current.name}: 答え${pick}で解決する`).toBe(true);
        }
        talk(commands, flags, 2);
        expect(flags[current.solved], `${current.name}: 答え2で解決する`).toBe(true);
        for (const gate of gates) {
          expect(exitProblems(gate, flags), `${current.name}: 解決後は道が開く`).toEqual([]);
        }
      }
    });
  }
});
