import { describe, expect, it } from "vitest";
import { WORLD_MAPS } from "./world";
import { CHAPTER8_MAPS, CHAPTER8_NPCS, CHAPTER8_OPENING_COMMANDS } from "./chapter8-world";
import { collectBattleIds, collectReferencedFlags, collectSetFlags, collectWarpTargets } from "../event/inspect";
import { createTileMap, exitProblems, isWalkable } from "../map/tile-map";
import { createEventRunner } from "../event/event-runner";
import type { Flags } from "../event/types";
import { visibleNpcs } from "../npc";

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

const KNOWN_BATTLE_IDS = new Set(["toushin-yugami"]);

/** main.ts側（戦闘勝利）で立てられるフラグと、前の章で立つフラグ。 */
const EXTERNALLY_SET_FLAGS = new Set([
  "chapter8_yugami_defeated", "chapter7_ledger_found", "chapter5_record_found",
  "chapter9_cleared", // 終章で立つ（クリア後の台詞の出し分け）
]);

function allNpcCommands() {
  return Object.values(CHAPTER8_NPCS).flatMap((npcs) => npcs.flatMap((npc) => npc.commands));
}

function npcById(mapId: string, id: string) {
  const npc = CHAPTER8_NPCS[mapId]?.find((n) => n.id === id);
  if (!npc) {
    throw new Error(`${id} が見つからない`);
  }
  return npc;
}

const clerk = () => npcById("toushin-town", "toushin-clerk");
const chair = () => npcById("toushin-hall", "toushin-chair");
const edrea = () => npcById("toushin-hall", "toushin-edrea");
const underEdrea = () => npcById("toushin-under", "toushin-under-edrea");

describe("第8章のイベントデータの整合性", () => {
  it("NPCはすべて実在するマップの、通行可能なタイルに置かれている", () => {
    for (const [mapId, npcs] of Object.entries(CHAPTER8_NPCS)) {
      const map = createTileMap(CHAPTER8_MAPS[mapId]);
      for (const npc of npcs) {
        expect(isWalkable(map, npc.tileX, npc.tileY), `${mapId} の ${npc.id} が通行不可タイルにある`).toBe(true);
      }
    }
  });

  it("参照するフラグは、どこかのsetFlagで立てられている", () => {
    const all = [...CHAPTER8_OPENING_COMMANDS, ...allNpcCommands()];
    const setFlags = collectSetFlags(all);
    for (const flag of collectReferencedFlags(all)) {
      if (!EXTERNALLY_SET_FLAGS.has(flag)) {
        expect(setFlags.has(flag), `フラグ "${flag}" がどこにも setFlag されていない`).toBe(true);
      }
    }
  });

  it("warpの移動先は実在し、startBattleの戦闘IDは登録済み", () => {
    for (const mapId of collectWarpTargets(allNpcCommands())) {
      expect(WORLD_MAPS[mapId]).toBeDefined();
    }
    for (const battleId of collectBattleIds(allNpcCommands())) {
      expect(KNOWN_BATTLE_IDS.has(battleId)).toBe(true);
    }
  });
});

describe("第8章の審問・エドレアの告白・章の引き", () => {
  it("議事官の依頼を受けると受注フラグが立つ。断ると立たない", () => {
    const a: Flags = {};
    runScripted(clerk().commands, a, [0]);
    expect(a.chapter8_quest_accepted).toBe(true);
    const b: Flags = {};
    runScripted(clerk().commands, b, [1]);
    expect(b.chapter8_quest_accepted).toBeUndefined();
  });

  it("依頼を受ける前は、議長は審問を始めない", () => {
    const flags: Flags = {};
    runScripted(chair().commands, flags);
    expect(flags.chapter8_hearing_done).toBeUndefined();
  });

  it("手がかりを持って正しい証拠を示すと、推理が2問とも成功する（正解の並びは2番目）", () => {
    const flags: Flags = { chapter8_quest_accepted: true, chapter7_ledger_found: true, chapter5_record_found: true };
    runScripted(chair().commands, flags, [1, 1]);
    expect(flags.chapter8_q1_ok).toBe(true);
    expect(flags.chapter8_q2_ok).toBe(true);
    expect(flags.chapter8_quiz_perfect).toBe(true);
    expect(flags.chapter8_hearing_done).toBe(true);
  });

  it("手がかりが無ければ正解を選んでも成功にならない。間違えても審問は進む（フェアプレイ）", () => {
    const flags: Flags = { chapter8_quest_accepted: true };
    runScripted(chair().commands, flags, [1, 1]);
    expect(flags.chapter8_q1_ok).toBeUndefined();
    expect(flags.chapter8_quiz_perfect).toBeUndefined();
    expect(flags.chapter8_hearing_done).toBe(true);
  });

  it("審問の前は、エドレアは戦いにならない。審問のあとは正体と動機を認め、大灯の間の番人戦につながる（C-016）", () => {
    const before: Flags = {};
    runScripted(edrea().commands, before);
    expect(before.chapter8_edrea_revealed).toBeUndefined();
    const after: Flags = { chapter8_hearing_done: true };
    const texts = runScripted(edrea().commands, after).join("");
    expect(after.chapter8_edrea_revealed).toBe(true);
    expect(texts).toContain("平和");
    runScripted(underEdrea().commands, after);
    expect(collectBattleIds(underEdrea().commands)).toEqual(new Set(["toushin-yugami"]));
  });

  it("番人を倒すとエドレアが虚灯宮へ去り、報告で終章への道が開く。逃亡の前に報告しても開かない", () => {
    const early: Flags = { chapter8_yugami_defeated: true };
    runScripted(chair().commands, early);
    expect(early.chapter8_kyotoukyu_open).toBeUndefined();
    const flags: Flags = { chapter8_yugami_defeated: true, chapter8_hearing_done: true };
    const texts = runScripted(underEdrea().commands, flags).join("");
    expect(texts).toContain("虚灯宮");
    expect(flags.chapter8_edrea_fled).toBe(true);
    runScripted(chair().commands, flags);
    expect(flags.chapter8_reported).toBe(true);
    expect(flags.chapter8_kyotoukyu_open).toBe(true);
  });
});

describe("第8章・議場裏の旧通り", () => {
  const door = () => CHAPTER8_MAPS["toushin-lane"].exits!.find((e) => e.targetMapId === "toushin-hall")!;
  const talk = (flags: Flags, id: string) => {
    const npc = CHAPTER8_NPCS["toushin-lane"].find((n) => n.id === id)!;
    const runner = createEventRunner(npc.commands, flags);
    for (let r = runner.next(); !r.done; r = runner.next(r.step?.kind === "choice" ? { kind: "choose", index: 0 } : { kind: "advance" }));
  };

  it("3つの手がかりがそろうまで、ドルンは見つからず、裏口は開かない", () => {
    const flags: Flags = { chapter8_quest_accepted: true };
    talk(flags, "toushin-lane-trace");
    talk(flags, "toushin-lane-record");
    talk(flags, "toushin-lane-crate");
    expect(flags.chapter8_dorn_found).toBeUndefined();
    expect(exitProblems(door(), flags).length).toBeGreaterThan(0);
    talk(flags, "toushin-lane-vendor");
    talk(flags, "toushin-lane-crate");
    expect(flags.chapter8_dorn_found).toBe(true);
    expect(exitProblems(door(), flags)).toEqual([]);
  });

  it("審問が済んだ古いセーブは、そのまま通れる", () => {
    expect(exitProblems(door(), { chapter8_hearing_done: true })).toEqual([]);
  });
});

describe("第8章・証人の取り下げ", () => {
  const talk = (id: string, flags: Flags, choices: number[] = []) =>
    runScripted(CHAPTER8_NPCS["toushin-town"].find((n) => n.id === id)!.commands, flags, choices).join("");
  const exit = CHAPTER8_MAPS["toushin-town"].exits!.find((e) => e.targetMapId === "toushin-lane")!;

  it("依頼を受けると段階が始まり、3つの手がかりがそろえば、どの答えでも先へ進める", () => {
    for (const answer of [0, 1, 2]) {
      const flags: Flags = {};
      talk("toushin-clerk", flags, [0]);
      expect(flags.chapter8_witness_started).toBe(true);
      talk("toushin-withdrawal", flags);
      talk("toushin-seal-scrap", flags);
      talk("toushin-clerk", flags, [answer]);
      expect(flags.chapter8_witness_solved).toBeUndefined();
      expect(exitProblems(exit, flags).length).toBeGreaterThan(0);
      talk("toushin-guard", flags);
      talk("toushin-clerk", flags, [answer]);
      expect(flags.chapter8_witness_solved).toBe(true);
      expect(exitProblems(exit, flags)).toEqual([]);
    }
  });

  it("依頼を受けただけの古いセーブは、話しかけると段階が始まる", () => {
    const flags: Flags = { chapter8_quest_accepted: true };
    talk("toushin-clerk", flags);
    expect(flags.chapter8_witness_started).toBe(true);
  });

  it("先へ進んだあとの古いセーブは通れる", () => {
    for (const flag of ["chapter8_dorn_found", "chapter8_hearing_done", "chapter8_lane_memo"]) {
      expect(exitProblems(exit, { [flag]: true })).toEqual([]);
    }
  });
});

describe("第8章・大灯の間の像の謎", () => {
  const npc = (id: string) => npcById("toushin-under", id);
  const talk = (id: string, flags: Flags) => runScripted(npc(id).commands, flags, [0]).join("");

  it("石の戸が開くまで、戦いにならない", () => {
    const flags: Flags = { chapter8_edrea_revealed: true };
    expect(talk("toushin-under-edrea", flags)).toContain("石の戸の向こう");
    expect(talk("toushin-under-edrea", flags)).not.toContain("番人が相手");
  });

  it("まことが一体だけになる台座は東。ほかの台座では開かない", () => {
    // 像の言葉（西にある／西にはない／東にはない）のうち、正しいものがちょうど一つになる場所。
    const truths = (at: string) => [at === "west", at !== "west", at !== "east"].filter(Boolean).length;
    expect(["west", "middle", "east"].filter((at) => truths(at) === 1)).toEqual(["east"]);
    const flags: Flags = {};
    talk("toushin-pedestal-west", flags);
    talk("toushin-pedestal-middle", flags);
    expect(flags.chapter8_seal_open).toBeUndefined();
    talk("toushin-pedestal-east", flags);
    expect(flags.chapter8_seal_open).toBe(true);
  });

  it("石段は、エドレアが認めるまで通れない。議場のエドレアは、下りたあと姿が消える", () => {
    const stairs = CHAPTER8_MAPS["toushin-hall"].exits!.find((e) => e.targetMapId === "toushin-under")!;
    expect(exitProblems(stairs, {}).length).toBeGreaterThan(0);
    expect(exitProblems(stairs, { chapter8_edrea_revealed: true })).toEqual([]);
    expect(visibleNpcs([edrea()], { chapter8_edrea_revealed: true })).toEqual([]);
    expect(visibleNpcs([underEdrea()], { chapter8_edrea_fled: true })).toEqual([]);
  });
});

describe("本編クリア後の灯芯都の人", () => {
  it.each([
    ["toushin-town", "toushin-clerk"],
    ["toushin-town", "toushin-guard"],
    ["toushin-town", "toushin-innkeeper"],
    ["toushin-hall", "toushin-chair"],
    ["toushin-hall", "toushin-hall-clerk"],
  ])("%s の %s は、事件が終わる前の話をしない", (mapId, id) => {
    const flags: Flags = { chapter8_reported: true, chapter9_cleared: true };
    const texts = runScripted(npcById(mapId, id).commands, flags, [1]).join("");
    expect(texts.length).toBeGreaterThan(0);
    expect(texts).not.toMatch(/審問がある|行方をくらました|代表の席が空いた|虚灯宮へ去った|最果てへ行かれる/);
  });
});
