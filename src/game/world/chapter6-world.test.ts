import { describe, expect, it } from "vitest";
import { CHAPTER6_MAPS, CHAPTER6_NPCS, CHAPTER6_OPENING_COMMANDS } from "./chapter6-world";
import { collectBattleIds, collectReferencedFlags, collectSetFlags, collectWarpTargets } from "../event/inspect";
import { createTileMap, exitProblems, isWalkable } from "../map/tile-map";
import { createEventRunner } from "../event/event-runner";
import type { Flags } from "../event/types";

/** メッセージ・選択肢のstepをすべて拾い集める。選択肢に出会うたびchoiceIndicesを順番に使う（足りなければ0番目）。 */
function runScripted(
  commands: Parameters<typeof createEventRunner>[0],
  flags: Flags,
  choiceIndices: number[] = [],
): string[] {
  const runner = createEventRunner(commands, flags);
  const texts: string[] = [];
  let choiceCount = 0;
  let result = runner.next();
  while (!result.done) {
    if (result.step?.kind === "message") {
      texts.push(result.step.text);
      result = runner.next({ kind: "advance" });
    } else if (result.step?.kind === "choice") {
      const index = choiceIndices[choiceCount] ?? 0;
      choiceCount++;
      result = runner.next({ kind: "choose", index });
    } else {
      break;
    }
  }
  return texts;
}

const KNOWN_BATTLE_IDS = new Set(["shimohara-yugami"]);

/** main.ts側（戦闘勝利）や、ほかの章（宿屋の語らいが参照する）で立てられるフラグ。 */
const EXTERNALLY_SET_FLAGS = new Set(["chapter6_yugami_defeated", "chapter9_cleared"]);

function allNpcCommands() {
  return Object.values(CHAPTER6_NPCS).flatMap((npcs) => npcs.flatMap((npc) => npc.commands));
}

function npcById(mapId: string, id: string) {
  const npc = CHAPTER6_NPCS[mapId]?.find((n) => n.id === id);
  if (!npc) {
    throw new Error(`${id} が見つからない`);
  }
  return npc;
}

const watchman = () => npcById("shimohara-town", "shimohara-watchman");
const ayame = () => npcById("shimohara-town", "shimohara-ayame");
const dorun = () => npcById("shimohara-core", "shimohara-dorun");

describe("第6章のイベントデータの整合性", () => {
  it("NPCはすべて実在するマップの、通行可能なタイルに置かれている", () => {
    for (const [mapId, npcs] of Object.entries(CHAPTER6_NPCS)) {
      const data = CHAPTER6_MAPS[mapId];
      expect(data, `${mapId} という地図が存在しない`).toBeDefined();
      const map = createTileMap(data);
      for (const npc of npcs) {
        expect(isWalkable(map, npc.tileX, npc.tileY), `${mapId} の ${npc.id} が通行不可タイルにある`).toBe(true);
      }
    }
  });

  it("会話・オープニングが参照するフラグは、どこかのsetFlagで立てられている", () => {
    const allCommands = [...CHAPTER6_OPENING_COMMANDS, ...allNpcCommands()];
    const setFlags = collectSetFlags(allCommands);
    for (const flag of collectReferencedFlags(allCommands)) {
      if (EXTERNALLY_SET_FLAGS.has(flag)) {
        continue;
      }
      expect(setFlags.has(flag), `フラグ "${flag}" がどこにも setFlag されていない`).toBe(true);
    }
  });

  it("warpの移動先は実在し、startBattleの戦闘IDは登録済み", () => {
    for (const mapId of collectWarpTargets(allNpcCommands())) {
      expect(CHAPTER6_MAPS[mapId], `${mapId} が存在しない`).toBeDefined();
    }
    for (const battleId of collectBattleIds(allNpcCommands())) {
      expect(KNOWN_BATTLE_IDS.has(battleId)).toBe(true);
    }
  });
});

describe("第6章の依頼と調査", () => {
  it("番所の依頼を受けると受注フラグが立つ。「少し考えます」では立たない", () => {
    const a: Flags = {};
    runScripted(watchman().commands, a, [0]);
    expect(a.chapter6_quest_accepted).toBe(true);
    const b: Flags = {};
    runScripted(watchman().commands, b, [1]);
    expect(b.chapter6_quest_accepted).toBeUndefined();
  });

  it("アヤメは初対面では観察者のようにふるまう（C-012）", () => {
    const flags: Flags = {};
    const texts = runScripted(ayame().commands, flags).join("");
    expect(flags.chapter6_ayame_met).toBe(true);
    expect(texts).toContain("深入りしません");
  });

  it("運用記録を調べると、歪みが人為的に作られたと分かる", () => {
    const flags: Flags = {};
    const texts = runScripted(npcById("shimohara-facility", "shimohara-log").commands, flags).join("");
    expect(flags.chapter6_log_found).toBe(true);
    expect(texts).toContain("発生装置");
  });

  it("ドルンは記録を調べる前は戦いにならず、調べた後は戦闘「試作機の歪み」につながる", () => {
    const before: Flags = {};
    before.chapter6_lamps_open = true;
    runScripted(dorun().commands, before);
    expect(before.chapter6_dorun_met).toBeUndefined();
    const after: Flags = { chapter6_log_found: true, chapter6_lamps_open: true };
    runScripted(dorun().commands, after);
    expect(after.chapter6_dorun_met).toBe(true);
    expect(collectBattleIds(dorun().commands)).toEqual(new Set(["shimohara-yugami"]));
  });
});

describe("第6章の報告・ドルンの捨て台詞・アヤメの加入", () => {
  it("ボスを倒す前に報告しても、章は進まない", () => {
    const flags: Flags = { chapter6_quest_accepted: true };
    runScripted(watchman().commands, flags);
    expect(flags.chapter6_reported).toBeUndefined();
  });

  it("ボス撃破後、ドルンが「あの方の領分」と言い残して姿を消す（C-013）", () => {
    const flags: Flags = { chapter6_yugami_defeated: true };
    const texts = runScripted(dorun().commands, flags).join("");
    expect(texts).toContain("あの方の領分");
    expect(flags.chapter6_dorun_farewell).toBe(true);
    expect(runScripted(dorun().commands, flags).join("")).not.toContain("あの方の領分");
  });

  it("報告後、アヤメが目的を打ち明け、誘うと仲間になる。断っても後で誘い直せる", () => {
    const flags: Flags = { chapter6_quest_accepted: true, chapter6_yugami_defeated: true };
    runScripted(watchman().commands, flags);
    expect(flags.chapter6_reported).toBe(true);
    runScripted(ayame().commands, flags, [1]);
    expect(flags.chapter6_ayame_joined).toBeUndefined();
    const texts = runScripted(ayame().commands, flags, [0]).join("");
    expect(texts).toContain("静まりの年");
    expect(flags.chapter6_ayame_joined).toBe(true);
  });
});

describe("第6章・雪の戦跡で扉を探す", () => {
  const spot = (id: string) => npcById("shimohara-field", id);
  const door = () => CHAPTER6_MAPS["shimohara-field"].exits!.find((e) => e.targetMapId === "shimohara-facility")!;
  const traces = ["shimohara-trace-pipe", "shimohara-tablet-post", "shimohara-trace-steps"];

  it("痕跡が1つでも足りないと、扉は見つからない", () => {
    const flags: Flags = { chapter6_quest_accepted: true };
    traces.slice(0, 2).forEach((id) => runScripted(spot(id).commands, flags));
    runScripted(spot("shimohara-mound").commands, flags);
    expect(flags.chapter6_door_found).toBeUndefined();
    expect(exitProblems(door(), flags).length).toBeGreaterThan(0);
  });

  it("3つ調べて考えれば、どの答えでも扉が開く", () => {
    for (const answer of [0, 1, 2]) {
      const flags: Flags = { chapter6_quest_accepted: true };
      traces.forEach((id) => runScripted(spot(id).commands, flags));
      runScripted(spot("shimohara-mound").commands, flags, [answer]);
      expect(exitProblems(door(), flags)).toEqual([]);
    }
  });

  it("倒したあとの古いセーブは通れる", () => {
    expect(exitProblems(door(), { chapter6_yugami_defeated: true })).toEqual([]);
  });
});

describe("第6章・片道の足あと", () => {
  const talk = (id: string, flags: Flags, choices: number[] = []) =>
    runScripted(CHAPTER6_NPCS["shimohara-town"].find((n) => n.id === id)!.commands, flags, choices).join("");
  const exit = CHAPTER6_MAPS["shimohara-town"].exits!.find((e) => e.targetMapId === "shimohara-field")!;

  it("依頼を受けると段階が始まり、3つの手がかりがそろえば、どの答えでも戦跡へ出られる", () => {
    for (const answer of [0, 1, 2]) {
      const flags: Flags = {};
      talk("shimohara-watchman", flags, [0]);
      expect(flags.chapter6_steps_started).toBe(true);
      talk("shimohara-oneway-trace", flags);
      talk("shimohara-swept-trace", flags);
      talk("shimohara-watchman", flags, [answer]);
      expect(flags.chapter6_steps_solved).toBeUndefined();
      expect(exitProblems(exit, flags).length).toBeGreaterThan(0);
      talk("shimohara-innkeeper", flags);
      talk("shimohara-watchman", flags, [answer]);
      expect(flags.chapter6_steps_solved).toBe(true);
      expect(flags.chapter6_guide_started).toBe(true);
      expect(exitProblems(exit, flags).length).toBeGreaterThan(0);
      talk("shimohara-guide-lamp", flags);
      talk("shimohara-drag-trace", flags);
      talk("shimohara-watchman", flags, [answer]);
      expect(flags.chapter6_guide_solved).toBeUndefined();
      talk("shimohara-stock-ledger", flags);
      talk("shimohara-watchman", flags, [answer]);
      expect(flags.chapter6_guide_solved).toBe(true);
      expect(exitProblems(exit, flags)).toEqual([]);
    }
  });

  it("依頼を受けただけの古いセーブは、番所で段階が始まる", () => {
    const flags: Flags = { chapter6_quest_accepted: true };
    talk("shimohara-watchman", flags);
    expect(flags.chapter6_steps_started).toBe(true);
  });

  it("道しるべの灯の段階ができる前に戦跡を調べていたセーブは、そのまま通れる", () => {
    const flags: Flags = { chapter6_quest_accepted: true, chapter6_steps_solved: true, chapter6_trace_post: true };
    expect(exitProblems(exit, flags)).toEqual([]);
    talk("shimohara-watchman", flags);
    expect(flags.chapter6_guide_started).toBeUndefined();
  });

  it("扉を見つけた・ボスを倒した古いセーブは通れる", () => {
    expect(exitProblems(exit, { chapter6_door_found: true })).toEqual([]);
    expect(exitProblems(exit, { chapter6_yugami_defeated: true })).toEqual([]);
  });
});

describe("第6章・動力室の三つの灯", () => {
  const talk = (id: string, flags: Flags) => runScripted(npcById("shimohara-core", id).commands, flags).join("");

  it("扉が上がるまで、ドルンに近づけない", () => {
    const flags: Flags = { chapter6_log_found: true };
    expect(talk("shimohara-dorun", flags)).toContain("防寒の扉の向こう");
    expect(flags.chapter6_dorun_met).toBeUndefined();
  });

  it("一番と三番で三つともともる。二番を引いてしまっても、もう一度引けば戻る", () => {
    const flags: Flags = {};
    expect(talk("shimohara-lever-two-console", flags)).toContain("赤の灯は消えている、青の灯はともっている");
    talk("shimohara-lever-two-console", flags);
    talk("shimohara-lever-one-console", flags);
    expect(flags.chapter6_lamps_open).toBeUndefined();
    talk("shimohara-lever-three-console", flags);
    expect(flags.chapter6_lamps_open).toBe(true);
    expect(talk("shimohara-lever-two-console", flags)).toContain("ともったまま");
  });

  it("施設の床の口は、記録を読むまで下りられない。戻れる", () => {
    const down = CHAPTER6_MAPS["shimohara-facility"].exits!.find((e) => e.targetMapId === "shimohara-core")!;
    expect(exitProblems(down, {}).length).toBeGreaterThan(0);
    expect(exitProblems(down, { chapter6_log_found: true })).toEqual([]);
    expect(CHAPTER6_MAPS["shimohara-core"].exits!.some((e) => e.targetMapId === "shimohara-facility")).toBe(true);
  });
});

describe("第6章・アヤメは、名乗ってから名前が出る（7-20au）", () => {
  /** アヤメが話した文を順に集める（選択肢は、指定がなければ1番目）。 */
  function ayameLines(commands: Parameters<typeof createEventRunner>[0], flags: Flags, choice = 0): string[] {
    const runner = createEventRunner(commands, flags);
    const lines: string[] = [];
    let result = runner.next();
    while (!result.done) {
      if (result.step?.kind === "choice") {
        result = runner.next({ kind: "choose", index: choice });
        continue;
      }
      if (result.step?.kind === "message" && result.step.speaker === "アヤメ") lines.push(result.step.text);
      result = runner.next({ kind: "advance" });
    }
    return lines;
  }
  const solveFootprints = (): Flags => ({
    chapter6_quest_accepted: true,
    chapter6_steps_started: true,
    chapter6_steps_north: true,
    chapter6_steps_swept: true,
    chapter6_steps_witness: true,
  });

  it("一度も話しかけていなければ、足あとの考えごと・依頼中の立ち話・打ち明け話で、最初に名乗る", () => {
    const cases: [string, Flags][] = [
      ["shimohara-watchman", solveFootprints()],
      ["shimohara-ayame", { chapter6_quest_accepted: true }],
      ["shimohara-ayame", { chapter6_reported: true }],
    ];
    for (const [id, flags] of cases) {
      const npc = npcById("shimohara-town", id);
      const lines = ayameLines(npc.commands, flags);
      expect(lines[0], id).toContain("アヤメです");
      expect(flags.chapter6_ayame_met, id).toBe(true);
    }
  });

  it("先に話しかけていれば、名乗りをくり返さない", () => {
    const flags: Flags = { ...solveFootprints(), chapter6_ayame_met: true };
    expect(ayameLines(watchman().commands, flags).join("")).not.toContain("アヤメです");
  });
});
