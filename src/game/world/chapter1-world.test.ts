import { describe, expect, it } from "vitest";
import { CHAPTER1_MAPS, CHAPTER1_NPCS, CHAPTER1_OPENING_COMMANDS } from "./chapter1-world";
import { collectBattleIds, collectReferencedFlags, collectSetFlags, collectWarpTargets } from "../event/inspect";
import { createTileMap, exitProblems, isWalkable } from "../map/tile-map";
import { createEventRunner } from "../event/event-runner";
import type { Flags } from "../event/types";
import { visibleNpcs } from "../npc";

function elderNpc() {
  const elder = CHAPTER1_NPCS["mugikano-village"]?.find((npc) => npc.id === "mugikano-elder");
  if (!elder) {
    throw new Error("mugikano-elder が見つからない");
  }
  return elder;
}

function minaNpc() {
  const mina = CHAPTER1_NPCS["mugikano-village"]?.find((npc) => npc.id === "mugikano-mina");
  if (!mina) {
    throw new Error("mugikano-mina が見つからない");
  }
  return mina;
}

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

const KNOWN_BATTLE_IDS = new Set(["chapter0-yugami", "mugikano-yugami"]);

/** イベントスクリプトのsetFlagではなく、main.ts側（戦闘勝利など）で立てられるフラグ。 */
const EXTERNALLY_SET_FLAGS = new Set(["chapter1_yugami_defeated"]);

function allNpcCommands() {
  return Object.values(CHAPTER1_NPCS).flatMap((npcs) => npcs.flatMap((npc) => npc.commands));
}

describe("第1章のイベントデータの整合性", () => {
  it("NPCはすべて実在するマップの、通行可能なタイルに置かれている", () => {
    for (const [mapId, npcs] of Object.entries(CHAPTER1_NPCS)) {
      const data = CHAPTER1_MAPS[mapId];
      expect(data, `${mapId} という地図が存在しない`).toBeDefined();
      const map = createTileMap(data);
      for (const npc of npcs) {
        expect(
          isWalkable(map, npc.tileX, npc.tileY),
          `${mapId} の ${npc.id} (${npc.tileX},${npc.tileY}) が通行不可タイルに置かれている`,
        ).toBe(true);
      }
    }
  });

  it("会話・オープニングが参照するフラグは、どこかのsetFlagで立てられている", () => {
    const allCommands = [...CHAPTER1_OPENING_COMMANDS, ...allNpcCommands()];
    const setFlags = collectSetFlags(allCommands);
    const referencedFlags = collectReferencedFlags(allCommands);
    for (const flag of referencedFlags) {
      if (EXTERNALLY_SET_FLAGS.has(flag)) {
        continue;
      }
      expect(setFlags.has(flag), `フラグ "${flag}" がどこにも setFlag されていない`).toBe(true);
    }
  });

  it("warpコマンドの移動先は、すべて実在するマップ", () => {
    const targets = collectWarpTargets(allNpcCommands());
    for (const mapId of targets) {
      expect(CHAPTER1_MAPS[mapId], `${mapId} という地図が存在しない`).toBeDefined();
    }
  });

  it("startBattleコマンドが指す戦闘IDは、main.ts側に登録されているものと一致する", () => {
    const battleIds = collectBattleIds(allNpcCommands());
    for (const battleId of battleIds) {
      expect(KNOWN_BATTLE_IDS.has(battleId), `${battleId} という戦闘データが登録されていない`).toBe(true);
    }
  });
});

describe("第1章・村長とのやり取り", () => {
  it("依頼を受ける前は、水路の事情を説明して依頼を持ちかける", () => {
    const flags: Flags = {};
    const texts = runScripted(elderNpc().commands, flags, [0]);
    expect(flags.chapter1_quest_accepted).toBe(true);
    expect(texts.join("")).toContain("水源の様子を見てきてほしい");
  });

  it("歪みを倒したあと、採掘跡を見つけていなければ、もう一度見てくるよう促す（報告フラグは立たない）", () => {
    const flags: Flags = { chapter1_yugami_defeated: true };
    runScripted(elderNpc().commands, flags);
    expect(flags.chapter1_reported_to_elder).toBeUndefined();
  });

  it("採掘跡を見つけたあとに報告すると、伏線C-002のフラグが立ち、報告済みになる", () => {
    const flags: Flags = { chapter1_yugami_defeated: true, chapter1_excavation_found: true };
    const texts = runScripted(elderNpc().commands, flags);
    expect(flags.chapter1_clue_c002_found).toBe(true);
    expect(flags.chapter1_reported_to_elder).toBe(true);
    expect(texts.join("")).toContain("採掘跡");
  });
});

describe("第1章・ミナとのやり取り", () => {
  it("報告前は、まだ仲間にならない", () => {
    const flags: Flags = { chapter1_quest_accepted: true };
    runScripted(minaNpc().commands, flags);
    expect(flags.chapter1_mina_joined).toBeUndefined();
  });

  it("報告後に同行を申し出て「一緒に来てください」を選ぶと、仲間になる", () => {
    const flags: Flags = { chapter1_reported_to_elder: true };
    const texts = runScripted(minaNpc().commands, flags, [0]);
    expect(flags.chapter1_mina_joined).toBe(true);
    expect(texts.join("")).toContain("足を引っ張らないよう");
  });

  it("同行を断ると、まだ仲間にならない", () => {
    const flags: Flags = { chapter1_reported_to_elder: true };
    const texts = runScripted(minaNpc().commands, flags, [1]);
    expect(flags.chapter1_mina_joined).toBeUndefined();
    expect(texts.join("")).toContain("気が変わったら");
  });

  it("仲間になった後、最初の会話で幼なじみを匂わせる伏線が一度だけ出る", () => {
    const flags: Flags = { chapter1_reported_to_elder: true, chapter1_mina_joined: true };
    const firstVisit = runScripted(minaNpc().commands, flags);
    expect(flags.chapter1_mina_friend_hint_seen).toBe(true);
    expect(firstVisit.join("")).toContain("表情を曇らせた");

    const secondVisit = runScripted(minaNpc().commands, flags);
    expect(secondVisit.join("")).not.toContain("表情を曇らせた");
  });
});

describe("第1章・水源へ行く前の聞き込み", () => {
  function npc(mapId: string, id: string) {
    return CHAPTER1_NPCS[mapId].find((n) => n.id === id)!;
  }
  const northExit = CHAPTER1_MAPS["mugikano-village"].exits!.find((e) => e.targetMapId === "mugikano-water-source")!;

  it("村の3か所を調べるまで、村長は原因を聞かず、北の道は通れない", () => {
    const flags: Flags = { chapter1_quest_accepted: true };
    runScripted(npc("mugikano-village", "mugikano-miller").commands, flags);
    runScripted(npc("mugikano-village", "mugikano-sluice-crate").commands, flags);
    const texts = runScripted(elderNpc().commands, flags);
    expect(texts.join("")).toContain("まだ西の井戸端");
    expect(flags.chapter1_cause_narrowed).toBeUndefined();
    expect(exitProblems(northExit, flags).length).toBeGreaterThan(0);
  });

  it("3か所を調べて村長に話すと、どの答えを選んでも北の道が通れる", () => {
    for (const answer of [0, 1, 2]) {
      const flags: Flags = { chapter1_quest_accepted: true };
      for (const id of ["mugikano-miller", "mugikano-sluice-crate", "mugikano-well-woman"]) {
        runScripted(npc("mugikano-village", id).commands, flags);
      }
      runScripted(elderNpc().commands, flags, [answer]);
      expect(flags.chapter1_cause_narrowed).toBe(true);
      expect(flags.chapter1_quarrel_started).toBe(true);
      expect(exitProblems(northExit, flags).length).toBeGreaterThan(0);
    }
  });

  it("夜の灯りの言い争いは、3つの手がかりがそろうまで収まらず、どの答えでも収まれば北の道が通れる", () => {
    for (const answer of [0, 1, 2]) {
      const flags: Flags = { chapter1_quest_accepted: true, chapter1_cause_narrowed: true };
      runScripted(elderNpc().commands, flags);
      expect(flags.chapter1_quarrel_started).toBe(true);
      runScripted(npc("mugikano-village", "mugikano-quarrel-trace").commands, flags);
      runScripted(npc("mugikano-village", "mugikano-gauge-record").commands, flags);
      const early = runScripted(npc("mugikano-village", "mugikano-farmer").commands, flags, [answer]);
      expect(early.join("")).toContain("水車番の言い分");
      expect(flags.chapter1_quarrel_settled).toBeUndefined();
      runScripted(npc("mugikano-village", "mugikano-miller").commands, flags);
      const texts = runScripted(npc("mugikano-village", "mugikano-farmer").commands, flags, [answer]);
      expect(texts.join("")).toContain("夜の灯りは、わたしです");
      expect(flags.chapter1_quarrel_settled).toBe(true);
      expect(exitProblems(northExit, flags)).toEqual([]);
    }
  });

  it("依頼を受ける前に調べても、調べたことにはならない", () => {
    const flags: Flags = {};
    runScripted(npc("mugikano-village", "mugikano-miller").commands, flags);
    expect(flags.chapter1_ask_mill).toBeUndefined();
  });

  it("ボスを倒し済みの古いセーブでは、北の道が通れる", () => {
    expect(exitProblems(northExit, { chapter1_yugami_defeated: true })).toEqual([]);
  });

  it("栓は順に抜かないと開かず、開くまでボスと戦えない", () => {
    const flags: Flags = {};
    const talk = (id: string) => runScripted(npc("mugikano-depths", id).commands, flags).join("");
    expect(talk("mugikano-yugami")).toContain("近づけない");
    talk("mugikano-depths-machine-low");
    talk("mugikano-depths-machine-east");
    expect(flags.chapter1_plug_low).toBe(false);
    expect(flags.chapter1_drain_open).toBeUndefined();
    ["low", "west", "east"].forEach((plug) => talk(`mugikano-depths-machine-${plug}`));
    expect(flags.chapter1_drain_open).toBe(true);
    expect(talk("mugikano-yugami")).toContain("姿を現した");
  });

  it("水源の穴から坑へ下り、その下の掘り場の一番奥にボスがいる", () => {
    const down = CHAPTER1_MAPS["mugikano-water-source"].exits!.find((e) => e.targetMapId === "mugikano-pit");
    expect(down).toBeDefined();
    expect(CHAPTER1_MAPS["mugikano-pit"].exits!.find((e) => e.targetMapId === "mugikano-depths")).toBeDefined();
    expect(npc("mugikano-depths", "mugikano-yugami")).toBeDefined();
  });
});

describe("第1章・ミナを誘った直後", () => {
  it("気がかりの話をその場で聞くので、町には立ったままにならない", () => {
    const flags: Flags = { chapter1_reported_to_elder: true };
    const texts = runScripted(minaNpc().commands, flags, [0]);
    expect(texts.join("")).toContain("表情を曇らせた");
    expect(flags.chapter1_mina_friend_hint_seen).toBe(true);
    expect(visibleNpcs([minaNpc()], flags)).toHaveLength(0);
  });
});
