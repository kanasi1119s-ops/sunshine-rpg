import { describe, expect, it } from "vitest";
import { ROAD_MAPS, ROAD_NPCS } from "./road-world";
import { WORLD_MAPS } from "./world";
import { createEventRunner } from "../event/event-runner";
import { exitProblems } from "../map/tile-map";
import type { Flags } from "../event/types";

function talk(mapId: string, id: string, flags: Flags, choice = 0): void {
  const npc = ROAD_NPCS[mapId].find((n) => n.id === id)!;
  const runner = createEventRunner(npc.commands, flags);
  let result = runner.next();
  while (!result.done) {
    result = runner.next(result.step?.kind === "choice" ? { kind: "choose", index: choice } : { kind: "advance" });
  }
}

const eastGate = (mapId: string, target: string) => ROAD_MAPS[mapId].exits!.find((e) => e.targetMapId === target)!;

describe("章と章の間の街道", () => {
  it("町の街道の出入り口は、街道を通ってつながる", () => {
    const targets = (id: string) => (WORLD_MAPS[id].exits ?? []).map((e) => e.targetMapId);
    expect(targets("mugikano-village")).toContain("road-mugikano");
    expect(targets("garasuko-town")).toEqual(expect.arrayContaining(["road-mugikano", "road-touge"]));
    expect(targets("tetsukusari-town")).toContain("road-touge");
    expect(targets("mugikano-village")).not.toContain("garasuko-town");
    expect(targets("garasuko-town")).not.toContain("tetsukusari-town");
  });

  it("荷車の事件を解くまで、硝子湖へは進めない（まちがった呼び方でも解ける）", () => {
    const flags: Flags = {};
    const gate = eastGate("road-mugikano", "garasuko-town");
    for (const id of ["road-cart-hoofprint", "road-cart-pin"]) {
      talk("road-mugikano", id, flags);
    }
    expect(flags["road_cart_pin"]).toBeFalsy();
    for (const id of ["road-cart-peddler", "road-cart-hoofprint", "road-cart-leaves", "road-cart-pin"]) {
      talk("road-mugikano", id, flags);
    }
    talk("road-mugikano", "road-cart-donkey", flags, 1);
    expect(exitProblems(gate, flags)).not.toEqual([]);
    talk("road-mugikano", "road-cart-peddler", flags);
    expect(exitProblems(gate, flags)).toEqual([]);
  });

  it("峠の合図灯は、順がちがうと消え、高い灯・低い灯・中の灯の順で子が戻る", () => {
    const flags: Flags = {};
    const gate = eastGate("road-touge", "tetsukusari-town");
    talk("road-touge", "road-pass-keeper", flags);
    talk("road-touge", "road-pass-lamp-foot", flags);
    expect(flags["road_pass_lamp_foot"]).toBeFalsy();
    talk("road-touge", "road-pass-lamp-top", flags);
    talk("road-touge", "road-pass-lamp-middle", flags);
    expect(flags["road_pass_lamp_top"]).toBeFalsy();
    for (const id of ["road-pass-lamp-top", "road-pass-lamp-foot", "road-pass-lamp-middle"]) {
      talk("road-touge", id, flags);
    }
    expect(exitProblems(gate, flags)).not.toEqual([]);
    talk("road-touge", "road-pass-child", flags);
    expect(exitProblems(gate, flags)).toEqual([]);
  });

  it("2つのかめで4杓を量ると、乾いた道を越えられる", () => {
    const flags: Flags = {};
    const gate = eastGate("road-sunaji", "sanone-town");
    talk("road-sunaji", "road-jar-seller", flags);
    const [fill, pour, empty] = [0, 1, 2];
    const steps: [string, number][] = [["big", fill], ["big", pour], ["small", empty], ["big", pour], ["big", fill], ["big", pour]];
    for (const [jar, choice] of steps) {
      expect(flags["road_jar_solved"]).toBeFalsy();
      talk("road-sunaji", `road-jar-${jar}`, flags, choice);
    }
    expect(flags["road_jar_solved"]).toBe(true);
    expect(exitProblems(gate, flags)).not.toEqual([]);
    talk("road-sunaji", "road-jar-seller", flags);
    expect(exitProblems(gate, flags)).toEqual([]);
  });

  it("霧の辻は、まちがえると最初からになり、正しく選ぶと手紙運びが見つかる", () => {
    const flags: Flags = {};
    const gate = eastGate("road-nobori", "kiri-town");
    talk("road-nobori", "road-climb-host", flags);
    talk("road-nobori", "road-climb-cairn-one", flags, 0);
    talk("road-nobori", "road-climb-cairn-two", flags, 0);
    expect(flags["road_climb_one"]).toBe(false);
    talk("road-nobori", "road-climb-cairn-one", flags, 0);
    talk("road-nobori", "road-climb-cairn-two", flags, 1);
    talk("road-nobori", "road-climb-cairn-three", flags, 1);
    expect(exitProblems(gate, flags)).not.toEqual([]);
    talk("road-nobori", "road-climb-courier", flags);
    expect(exitProblems(gate, flags)).toEqual([]);
  });

  it("3本の風見を札の形にそろえると、雪尾根を越えられる", () => {
    const flags: Flags = {};
    const gate = eastGate("road-yukimi", "shimohara-town");
    talk("road-yukimi", "road-snow-driver", flags);
    for (let turn = 0; turn < 2; turn++) {
      for (const name of ["north", "middle", "south"]) {
        expect(flags["road_snow_solved"]).toBeFalsy();
        talk("road-yukimi", `road-snow-vane-${name}`, flags);
      }
    }
    expect(flags["road_snow_solved"]).toBe(true);
    expect(exitProblems(gate, flags)).not.toEqual([]);
    talk("road-yukimi", "road-snow-driver", flags);
    expect(exitProblems(gate, flags)).toEqual([]);
  });

  it("重り石を13貫にすると、吊りかごが動く（余分な石は下ろせば解ける）", () => {
    const flags: Flags = {};
    const gate = eastGate("road-tsuri", "fushima-town");
    talk("road-tsuri", "road-lift-keeper", flags);
    for (const id of ["twelve", "three", "four", "six"]) {
      talk("road-tsuri", `road-lift-stone-${id}`, flags);
    }
    expect(flags["road_lift_solved"]).toBeFalsy();
    talk("road-tsuri", "road-lift-stone-twelve", flags);
    expect(flags["road_lift_solved"]).toBe(true);
    talk("road-tsuri", "road-lift-keeper", flags);
    expect(exitProblems(gate, flags)).toEqual([]);
  });

  it("街道ができる前のセーブ（次の章を始めた後）は、そのまま通れる", () => {
    expect(exitProblems(eastGate("road-mugikano", "garasuko-town"), { chapter2_yugami_defeated: true })).toEqual([]);
    expect(exitProblems(eastGate("road-touge", "tetsukusari-town"), { chapter3_yugami_defeated: true })).toEqual([]);
    expect(exitProblems(eastGate("road-sunaji", "sanone-town"), { chapter4_yugami_defeated: true })).toEqual([]);
    expect(exitProblems(eastGate("road-nobori", "kiri-town"), { chapter5_yugami_defeated: true })).toEqual([]);
    expect(exitProblems(eastGate("road-yukimi", "shimohara-town"), { chapter6_yugami_defeated: true })).toEqual([]);
    expect(exitProblems(eastGate("road-tsuri", "fushima-town"), { chapter7_yugami_defeated: true })).toEqual([]);
  });
});
