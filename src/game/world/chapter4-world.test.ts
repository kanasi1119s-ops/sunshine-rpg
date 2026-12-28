import { describe, expect, it } from "vitest";
import { CHAPTER4_MAPS, CHAPTER4_NPCS, CHAPTER4_OPENING_COMMANDS } from "./chapter4-world";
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

const KNOWN_BATTLE_IDS = new Set(["chapter0-yugami", "mugikano-yugami", "garasuko-yugami", "tetsukusari-yugami", "sanone-yugami"]);

/** main.ts側（戦闘勝利）で立てられるフラグ。 */
const EXTERNALLY_SET_FLAGS = new Set(["chapter4_yugami_defeated"]);

function allNpcCommands() {
  return Object.values(CHAPTER4_NPCS).flatMap((npcs) => npcs.flatMap((npc) => npc.commands));
}

function npcById(mapId: string, id: string) {
  const npc = CHAPTER4_NPCS[mapId]?.find((n) => n.id === id);
  if (!npc) {
    throw new Error(`${id} が見つからない`);
  }
  return npc;
}

const guild = () => npcById("sanone-town", "sanone-guildmaster");

describe("第4章のイベントデータの整合性", () => {
  it("NPCはすべて実在するマップの、通行可能なタイルに置かれている", () => {
    for (const [mapId, npcs] of Object.entries(CHAPTER4_NPCS)) {
      const data = CHAPTER4_MAPS[mapId];
      expect(data, `${mapId} という地図が存在しない`).toBeDefined();
      const map = createTileMap(data);
      for (const npc of npcs) {
        expect(isWalkable(map, npc.tileX, npc.tileY), `${mapId} の ${npc.id} が通行不可タイルにある`).toBe(true);
      }
    }
  });

  it("会話・オープニングが参照するフラグは、どこかのsetFlagで立てられている", () => {
    const allCommands = [...CHAPTER4_OPENING_COMMANDS, ...allNpcCommands()];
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
      expect(CHAPTER4_MAPS[mapId], `${mapId} が存在しない`).toBeDefined();
    }
    for (const battleId of collectBattleIds(allNpcCommands())) {
      expect(KNOWN_BATTLE_IDS.has(battleId)).toBe(true);
    }
  });
});

describe("第4章の依頼と調査", () => {
  it("組合長の依頼を受けると受注フラグが立つ", () => {
    const flags: Flags = {};
    runScripted(guild().commands, flags, [0]);
    expect(flags.chapter4_quest_accepted).toBe(true);
  });

  it("「少し考えます」では受注されない", () => {
    const flags: Flags = {};
    runScripted(guild().commands, flags, [1]);
    expect(flags.chapter4_quest_accepted).toBeUndefined();
  });

  it("荷馬車を調べると帳面の偽の印が見つかる", () => {
    const flags: Flags = {};
    runScripted(npcById("sanone-camp", "sanone-wagon").commands, flags);
    expect(flags.chapter4_wagon_found).toBe(true);
  });

  it("荷馬車を調べる前のドルンは会話にならず、調べた後に「さらに上の方」と語る（C-008）", () => {
    const dorun = npcById("sanone-cistern", "sanone-dorun");
    const before: Flags = { chapter4_scale_open: true };
    runScripted(dorun.commands, before);
    expect(before.chapter4_dorun_met).toBeUndefined();

    const after: Flags = { chapter4_wagon_found: true, chapter4_scale_open: true };
    const texts = runScripted(dorun.commands, after);
    expect(after.chapter4_dorun_met).toBe(true);
    expect(texts.join("")).toContain("さらに上の方");
  });

  it("ドルンの場面は戦闘「砂嵐の歪み」につながる", () => {
    const dorun = npcById("sanone-cistern", "sanone-dorun");
    expect(collectBattleIds(dorun.commands)).toEqual(new Set(["sanone-yugami"]));
  });

  it("情報屋から合議会関係者の噂を聞ける（C-008）", () => {
    const flags: Flags = {};
    const texts = runScripted(npcById("sanone-town", "sanone-informant").commands, flags);
    expect(flags.chapter4_rumor_heard).toBe(true);
    expect(texts.join("")).toContain("合議会");
  });
});

describe("第4章の報告と章の引き", () => {
  it("ボスを倒す前に報告しても、章は進まない", () => {
    const flags: Flags = { chapter4_quest_accepted: true };
    runScripted(guild().commands, flags);
    expect(flags.chapter4_reported).toBeUndefined();
    expect(flags.chapter4_guide_cleared).toBeUndefined();
  });

  it("ボスを倒した後の報告で、ガイドの潔白（C-005回収）・帆走車入手・使者の登場まで進む", () => {
    const flags: Flags = { chapter4_quest_accepted: true, chapter4_dorun_met: true, chapter4_yugami_defeated: true };
    const texts = runScripted(guild().commands, flags).join("");
    expect(flags.chapter4_guide_cleared).toBe(true);
    expect(flags.chapter4_sailcar_obtained).toBe(true);
    expect(flags.chapter4_reported).toBe(true);
    expect(texts).toContain("エドレア");
  });

  it("報告後は、繰り返し話しても帆走車の入手が重複しない", () => {
    const flags: Flags = { chapter4_reported: true, chapter4_sailcar_obtained: true };
    const texts = runScripted(guild().commands, flags).join("");
    expect(texts).not.toContain("エドレア");
  });
});

describe("第4章・出かける前の聞き込みと、奥の階層", () => {
  const npc = (id: string) => CHAPTER4_NPCS["sanone-town"].find((n) => n.id === id)!;
  const exit = (from: string, to: string) => CHAPTER4_MAPS[from].exits!.find((e) => e.targetMapId === to)!;
  const ids = ["sanone-merchant", "sanone-camel-keeper", "sanone-water-seller"];

  it("1か所でも聞きもらすと、先へ進めない", () => {
    const flags: Flags = { chapter4_quest_accepted: true };
    ids.slice(0, 2).forEach((id) => runScripted(npc(id).commands, flags));
    runScripted(guild().commands, flags);
    expect(flags.chapter4_trail_narrowed).toBeUndefined();
    expect(exitProblems(exit("sanone-town", "sanone-camp"), flags).length).toBeGreaterThan(0);
  });

  it("3か所で聞いて考えれば、どの答えでも先へ進める", () => {
    for (const answer of [0, 1, 2]) {
      const flags: Flags = { chapter4_quest_accepted: true };
      ids.forEach((id) => runScripted(npc(id).commands, flags));
      runScripted(guild().commands, flags, [answer]);
      expect(flags.chapter4_trail_narrowed).toBe(true);
      expect(flags.chapter4_water_started).toBe(true);
      expect(exitProblems(exit("sanone-town", "sanone-camp"), flags).length).toBeGreaterThan(0);
    }
  });

  it("依頼の前に話しても、聞いたことにならない", () => {
    const flags: Flags = {};
    ids.forEach((id) => runScripted(npc(id).commands, flags));
    expect(Object.keys(flags)).toEqual([]);
  });

  it("奥の階層へは、条件がそろうまで下りられない。倒したあとの古いセーブは通れる", () => {
    const down = exit("sanone-camp", "sanone-channel");
    expect(exitProblems(down, {}).length).toBeGreaterThan(0);
    expect(exitProblems(down, { chapter4_wagon_found: true })).toEqual([]);
    expect(exitProblems(down, { chapter4_yugami_defeated: true })).toEqual([]);
  });
});

describe("第4章・にせの水札", () => {
  const talk = (id: string, flags: Flags, choices: number[] = []) =>
    runScripted(CHAPTER4_NPCS["sanone-town"].find((n) => n.id === id)!.commands, flags, choices);
  const exit = CHAPTER4_MAPS["sanone-town"].exits!.find((e) => e.targetMapId === "sanone-camp")!;

  it("3つの手がかりがそろうまで先へ進めず、どの答えでもそろえば進める", () => {
    for (const answer of [0, 1, 2]) {
      // 町の考えごとまで済んだ古いセーブから始める。
      const flags: Flags = { chapter4_quest_accepted: true, chapter4_trail_narrowed: true };
      expect(exitProblems(exit, flags).length).toBeGreaterThan(0);
      talk("sanone-guildmaster", flags);
      expect(flags.chapter4_water_started).toBe(true);
      talk("sanone-water-record", flags);
      talk("sanone-water-trace", flags);
      talk("sanone-water-keeper", flags, [answer]);
      expect(flags.chapter4_water_solved).toBeUndefined();
      talk("sanone-camel-keeper", flags);
      talk("sanone-water-keeper", flags, [answer]);
      expect(flags.chapter4_water_solved).toBe(true);
      expect(flags.chapter4_jingle_started).toBe(true);
      expect(exitProblems(exit, flags).length).toBeGreaterThan(0);
      talk("sanone-jingle-post", flags);
      talk("sanone-jingle-cloth", flags);
      expect(talk("sanone-camel-keeper", flags, [answer]).join("")).toContain("足あと");
      expect(flags.chapter4_jingle_solved).toBeUndefined();
      talk("sanone-jingle-footprint", flags);
      talk("sanone-camel-keeper", flags, [answer]);
      expect(flags.chapter4_jingle_solved).toBe(true);
      expect(exitProblems(exit, flags)).toEqual([]);
    }
  });

  it("ボスを倒したあとの古いセーブは通れる", () => {
    expect(exitProblems(exit, { chapter4_yugami_defeated: true })).toEqual([]);
  });

  it("鈴の段階ができる前に野営地を調べていたセーブは、そのまま通れる", () => {
    const flags: Flags = { chapter4_quest_accepted: true, chapter4_trail_narrowed: true, chapter4_water_solved: true, chapter4_wagon_found: true };
    expect(exitProblems(exit, flags)).toEqual([]);
    talk("sanone-guildmaster", flags);
    expect(flags.chapter4_jingle_started).toBeUndefined();
  });
});

describe("第4章・沈み蔵の石の台", () => {
  const talk = (id: string, flags: Flags) => runScripted(npcById("sanone-cistern", id).commands, flags).join("");
  const sack = (weight: string, flags: Flags) => talk(`sanone-crate-${weight}`, flags);

  it("格子が上がるまで、ドルンにも荷箱にも近づけない", () => {
    const flags: Flags = { chapter4_wagon_found: true };
    expect(talk("sanone-dorun", flags)).toContain("近づけない");
    expect(talk("sanone-cistern-chest", flags)).toContain("届かない");
    expect(flags.chapter4_dorun_met).toBeUndefined();
  });

  it("荷札の差の12（5と7）を載せたときだけ開く。3を載せてしまっても、下ろせば解ける", () => {
    const flags: Flags = {};
    sack("three", flags);
    sack("five", flags);
    sack("seven", flags);
    expect(flags.chapter4_scale_open).toBeUndefined();
    sack("three", flags);
    expect(flags.chapter4_scale_open).toBe(true);
    sack("five", flags);
    expect(flags.chapter4_sack_five).toBe(true);
  });

  it("地下水道の石段から沈み蔵へ下り、戻れる", () => {
    expect(CHAPTER4_MAPS["sanone-channel"].exits!.some((e) => e.targetMapId === "sanone-cistern")).toBe(true);
    expect(CHAPTER4_MAPS["sanone-cistern"].exits!.some((e) => e.targetMapId === "sanone-channel")).toBe(true);
  });
});
