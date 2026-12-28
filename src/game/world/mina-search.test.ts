import { describe, expect, it } from "vitest";
import { WORLD_MAPS, WORLD_NPCS } from "./world";
import { createEventRunner } from "../event/event-runner";
import { exitProblems } from "../map/tile-map";
import type { Flags } from "../event/types";

function talk(mapId: string, id: string, flags: Flags, choice = 0): void {
  const npc = WORLD_NPCS[mapId].find((n) => n.id === id)!;
  const runner = createEventRunner(npc.commands, flags);
  let result = runner.next();
  while (!result.done) {
    result = runner.next(result.step?.kind === "choice" ? { kind: "choose", index: choice } : { kind: "advance" });
  }
}

const exitTo = (mapId: string, target: string) => WORLD_MAPS[mapId].exits!.find((e) => e.targetMapId === target)!;
const eastGate = () => exitTo("mugikano-village", "road-mugikano");
const brookGate = () => exitTo("mugikano-water-source", "mugikano-brook");

describe("第1章: ミナの幼なじみ捜し（本筋）", () => {
  it("ミナが仲間なら、手がかりを4つ追うまで村の東へ進めない", () => {
    const flags: Flags = { chapter1_reported_to_elder: true };
    talk("mugikano-village", "mugikano-mina", flags, 0);
    expect(flags["chapter1_mina_joined"]).toBe(true);
    expect(exitProblems(eastGate(), flags)).not.toEqual([]);
    expect(exitProblems(brookGate(), flags)).not.toEqual([]);
    talk("mugikano-village", "side-s004-giver", flags, 0);
    expect(exitProblems(brookGate(), flags)).toEqual([]);
    talk("mugikano-village", "side-s004-step1", flags);
    talk("mugikano-water-source", "side-s004-step2", flags);
    talk("mugikano-brook", "side-s004-step3", flags);
    talk("mugikano-village", "side-s004-giver", flags);
    expect(exitProblems(eastGate(), flags)).not.toEqual([]);
    talk("mugikano-brook", "side-s004-step4", flags, 0);
    talk("mugikano-village", "side-s004-giver", flags);
    expect(exitProblems(eastGate(), flags)).toEqual([]);
  });

  it("ミナの同行を断った人は、そのまま進める（詰まらない）", () => {
    const flags: Flags = { chapter1_reported_to_elder: true };
    talk("mugikano-village", "mugikano-mina", flags, 1);
    expect(flags["chapter1_mina_joined"]).toBeFalsy();
    expect(exitProblems(eastGate(), flags)).toEqual([]);
  });

  it("一度断ってから仲間にした場合も、手がかりを追うまで進めない", () => {
    const flags: Flags = { chapter1_reported_to_elder: true };
    talk("mugikano-village", "mugikano-mina", flags, 1);
    talk("mugikano-village", "mugikano-mina", flags, 0);
    expect(flags["chapter1_mina_joined"]).toBe(true);
    expect(exitProblems(eastGate(), flags)).not.toEqual([]);
  });

  it("第2章に入った古いセーブは、そのまま通れる", () => {
    expect(exitProblems(eastGate(), { chapter2_intro_seen: true })).toEqual([]);
  });
});
