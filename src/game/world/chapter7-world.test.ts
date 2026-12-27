import { describe, expect, it } from "vitest";
import { WORLD_MAPS } from "./world";
import { AIRSHIP_DESTINATIONS, CHAPTER7_MAPS, CHAPTER7_NPCS, CHAPTER7_OPENING_COMMANDS } from "./chapter7-world";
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

const KNOWN_BATTLE_IDS = new Set(["fushima-yugami"]);

/** main.ts側（戦闘勝利）や、ほかの章（宿屋の語らいが参照する）で立てられるフラグ。 */
const EXTERNALLY_SET_FLAGS = new Set(["chapter7_yugami_defeated", "chapter8_kyotoukyu_open", "chapter3_orca_joined"]);

function allNpcCommands() {
  return Object.values(CHAPTER7_NPCS).flatMap((npcs) => npcs.flatMap((npc) => npc.commands));
}

function npcById(mapId: string, id: string) {
  const npc = CHAPTER7_NPCS[mapId]?.find((n) => n.id === id);
  if (!npc) {
    throw new Error(`${id} が見つからない`);
  }
  return npc;
}


const elder = () => npcById("fushima-town", "fushima-elder");
const ledger = () => npcById("fushima-base", "fushima-ledger");
const konsole = () => npcById("fushima-engine", "fushima-console");
const edrea = () => npcById("fushima-engine", "fushima-edrea");

describe("第7章のイベントデータの整合性", () => {
  it("NPCはすべて実在するマップの、通行可能なタイルに置かれている", () => {
    for (const [mapId, npcs] of Object.entries(CHAPTER7_NPCS)) {
      const map = createTileMap(CHAPTER7_MAPS[mapId]);
      for (const npc of npcs) {
        expect(isWalkable(map, npc.tileX, npc.tileY), `${mapId} の ${npc.id} が通行不可タイルにある`).toBe(true);
      }
    }
  });

  it("参照するフラグは、どこかのsetFlagで立てられている", () => {
    const all = [...CHAPTER7_OPENING_COMMANDS, ...allNpcCommands()];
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

describe("空の乗り物での移動（4-35）", () => {
  const ferryman = () => CHAPTER7_NPCS["fushima-town"].find((n) => n.id === "fushima-ferryman")!;

  it("入手前は行き先の選択肢が出ない", () => {
    const texts = runScripted(ferryman().commands, {}, [0, 0]);
    expect(texts.some((t) => t.includes("向かいます"))).toBe(false);
  });

  it("入手後は、選んだ町へ向かうと知らせる。「やめる」なら何も起きない", () => {
    const flags: Flags = { chapter7_airship_obtained: true };
    expect(runScripted(ferryman().commands, flags, [1, 1]).some((t) => t.includes("砂音の町へ向かいます"))).toBe(true);
    expect(runScripted(ferryman().commands, flags, [5]).some((t) => t.includes("向かいます"))).toBe(false);
  });

  it("行き先のwarpは、すべて実在する地図で歩ける場所を指す", () => {
    const targets = collectWarpTargets(ferryman().commands);
    expect(targets.size).toBe(9);
    for (const town of AIRSHIP_DESTINATIONS.flatMap((a) => a.towns)) {
      const map = createTileMap(WORLD_MAPS[town.mapId]);
      expect(isWalkable(map, town.tileX, town.tileY)).toBe(true);
    }
  });
});

describe("第7章の依頼・拠点調査・章の引き", () => {
  it("長老の依頼を受けると受注フラグが立つ。「少し考えます」では立たない", () => {
    const a: Flags = {};
    runScripted(elder().commands, a, [0]);
    expect(a.chapter7_quest_accepted).toBe(true);
    const b: Flags = {};
    runScripted(elder().commands, b, [1]);
    expect(b.chapter7_quest_accepted).toBeUndefined();
  });

  it("帳簿で、各地の事件が計画されていたと分かる（C-014）", () => {
    const flags: Flags = {};
    const texts = runScripted(ledger().commands, flags).join("");
    expect(flags.chapter7_ledger_found).toBe(true);
    expect(texts).toContain("計画");
  });

  it("監視卓は帳簿を調べる前は戦いにならず、調べた後は戦闘「監視卓の歪み」につながる", () => {
    const before: Flags = { chapter7_bridge_open: true };
    runScripted(konsole().commands, before);
    expect(before.chapter7_console_found).toBeUndefined();
    const after: Flags = { chapter7_ledger_found: true, chapter7_bridge_open: true };
    runScripted(konsole().commands, after);
    expect(after.chapter7_console_found).toBe(true);
    expect(collectBattleIds(konsole().commands)).toEqual(new Set(["fushima-yugami"]));
  });

  it("ボスを倒すと、エドレアが姿を見せ、灯芯都で待つと告げる（C-015）", () => {
    const flags: Flags = { chapter7_yugami_defeated: true };
    const texts = runScripted(edrea().commands, flags).join("");
    expect(texts).toContain("灯芯都");
    expect(flags.chapter7_edrea_appeared).toBe(true);
  });

  it("エドレアと会う前に報告しても章は進まない。会った後は報告でき、空の乗り物を得る", () => {
    const early: Flags = { chapter7_quest_accepted: true };
    runScripted(elder().commands, early);
    expect(early.chapter7_reported).toBeUndefined();
    const flags: Flags = { chapter7_quest_accepted: true, chapter7_edrea_appeared: true };
    runScripted(elder().commands, flags);
    expect(flags.chapter7_reported).toBe(true);
    expect(flags.chapter7_airship_obtained).toBe(true);
  });
});

describe("第7章・係留庫の灯り", () => {
  const door = () => CHAPTER7_MAPS["fushima-dock"].exits!.find((e) => e.targetMapId === "fushima-base")!;
  const press = (flags: Flags, ...names: string[]) => {
    for (const name of names) {
      const npc = CHAPTER7_NPCS["fushima-dock"].find((n) => n.id === `fushima-lamp-${name}`)!;
      const runner = createEventRunner(npc.commands, flags);
      for (let r = runner.next(); !r.done; r = runner.next({ kind: "advance" }));
    }
  };

  it("東・西・扉の前の順にともすと、扉が開く", () => {
    const flags: Flags = { chapter7_quest_accepted: true };
    press(flags, "east", "west", "door");
    expect(exitProblems(door(), flags)).toEqual([]);
  });

  it("順をまちがえると消えて、やり直せる", () => {
    const flags: Flags = { chapter7_quest_accepted: true };
    press(flags, "east", "door");
    expect(flags.chapter7_lamp_east).toBe(false);
    expect(exitProblems(door(), flags).length).toBeGreaterThan(0);
    press(flags, "west", "east", "west", "door");
    expect(flags.chapter7_dock_open).toBe(true);
  });

  it("依頼の前は、ともらない。倒したあとの古いセーブは通れる", () => {
    const flags: Flags = {};
    press(flags, "east", "west", "door");
    expect(Object.keys(flags)).toEqual([]);
    expect(exitProblems(door(), { chapter7_yugami_defeated: true })).toEqual([]);
  });
});

describe("第7章・数の合わない荷", () => {
  const talk = (id: string, flags: Flags, choices: number[] = []) =>
    runScripted(CHAPTER7_NPCS["fushima-town"].find((n) => n.id === id)!.commands, flags, choices).join("");
  const exit = CHAPTER7_MAPS["fushima-town"].exits!.find((e) => e.targetMapId === "fushima-dock")!;

  it("依頼を受けると段階が始まり、3つの手がかりがそろえば、どの答えでも先へ進める", () => {
    for (const answer of [0, 1, 2]) {
      const flags: Flags = {};
      talk("fushima-elder", flags, [0]);
      expect(flags.chapter7_cargo_started).toBe(true);
      talk("fushima-cargo-tags", flags);
      talk("fushima-cargo-rope", flags);
      talk("fushima-elder", flags, [answer]);
      expect(flags.chapter7_cargo_solved).toBeUndefined();
      expect(exitProblems(exit, flags).length).toBeGreaterThan(0);
      talk("fushima-ferryman", flags);
      talk("fushima-elder", flags, [answer]);
      expect(flags.chapter7_cargo_solved).toBe(true);
      expect(exitProblems(exit, flags)).toEqual([]);
    }
  });

  it("依頼を受けただけの古いセーブは、話しかけると段階が始まる", () => {
    const flags: Flags = { chapter7_quest_accepted: true };
    talk("fushima-elder", flags);
    expect(flags.chapter7_cargo_started).toBe(true);
  });

  it("先へ進んだあとの古いセーブは通れる", () => {
    for (const flag of ["chapter7_dock_open", "chapter7_yugami_defeated"]) {
      expect(exitProblems(exit, { [flag]: true })).toEqual([]);
    }
  });
});

describe("第7章・浮き橋の鎖車", () => {
  const talk = (id: string, flags: Flags) => runScripted(npcById("fushima-engine", id).commands, flags).join("");
  const up = (f: Flags) => talk("fushima-winch-up-console", f);
  const down = (f: Flags) => talk("fushima-winch-down-console", f);

  it("橋がかかるまで、監視卓に近づけない。端をこえては動かない", () => {
    const flags: Flags = { chapter7_ledger_found: true };
    expect(talk("fushima-console", flags)).toContain("浮き橋の向こう");
    expect(flags.chapter7_console_found).toBeUndefined();
    expect(down(flags)).toContain("今は0番");
    up(flags);
    up(flags);
    expect(up(flags)).toContain("今は4番");
    expect(flags.chapter7_bridge_open).toBeUndefined();
  });

  it("三番の止まりに合わせると開く（巻き上げ二回と戻し一回。順はどちらでも）", () => {
    for (const steps of [[up, up, down], [up, down, up]]) {
      const flags: Flags = {};
      steps.forEach((step) => step(flags));
      expect(flags.chapter7_bridge_open).toBe(true);
      expect(up(flags)).toContain("しっかりかかっている");
    }
  });

  it("床の口は、帳簿を調べるまで開かない。倒したあとの古いセーブは通れる", () => {
    const hatch = CHAPTER7_MAPS["fushima-base"].exits!.find((e) => e.targetMapId === "fushima-engine")!;
    expect(exitProblems(hatch, {}).length).toBeGreaterThan(0);
    expect(exitProblems(hatch, { chapter7_ledger_found: true })).toEqual([]);
    expect(exitProblems(hatch, { chapter7_yugami_defeated: true })).toEqual([]);
  });
});
