import { describe, expect, it } from "vitest";
import type { EventCommand } from "../event/types";
import { QUARREL_START_COMMANDS } from "./chapter1-quarrel";
import { SWAP_START_COMMANDS } from "./chapter2-swap";
import { SCALE_START_COMMANDS } from "./chapter2-scale";
import { CARGO_START_COMMANDS } from "./chapter7-cargo";
import { WITNESS_START_COMMANDS } from "./chapter8-witness";
import { oilKeeperCommands } from "./chapter9-oil";
import { SIGNAL_START_COMMANDS } from "./chapter3-signal";
import { ROSTER_START_COMMANDS } from "./chapter3-roster";
import { WATER_START_COMMANDS } from "./chapter4-water";
import { JINGLE_START_COMMANDS } from "./chapter4-jingle";
import { BELL_START_COMMANDS } from "./chapter5-bell";
import { KNIFE_START_COMMANDS } from "./chapter5-knife";
import { FOOTPRINT_START_COMMANDS } from "./chapter6-footprints";
import { GUIDE_LAMP_START_COMMANDS } from "./chapter6-lamps";

describe("第3〜6章の町の段階の案内（roadmap 7-20a・7-20b）", () => {
  const stages: [string, EventCommand[]][] = [
    ["当番表", ROSTER_START_COMMANDS],
    ["合図鐘", SIGNAL_START_COMMANDS],
    ["水札", WATER_START_COMMANDS],
    ["ラクダの鈴", JINGLE_START_COMMANDS],
    ["鐘", BELL_START_COMMANDS],
    ["削り刀", KNIFE_START_COMMANDS],
    ["足あと", FOOTPRINT_START_COMMANDS],
    ["道しるべの灯", GUIDE_LAMP_START_COMMANDS],
  ];
  it.each(stages)("%s: 始まるときに、調べる場所と話す相手を知らせる", (_name, commands) => {
    const texts = commands.flatMap((c) => (c.type === "message" ? [c.text] : []));
    expect(texts.some((t) => t.startsWith("（調べる場所: ") && t.includes("に話す"))).toBe(true);
  });
});

/** 分かれ道の中も含めて、せりふと地の文を集める。 */
function allTexts(commands: EventCommand[]): string[] {
  return commands.flatMap((c) => {
    if (c.type === "message") return [c.text];
    if (c.type === "if") return [...allTexts(c.then), ...allTexts(c.else ?? [])];
    return [];
  });
}

describe("第1・2章と第7〜9章の町の段階の案内（roadmap 7-20c〜7-20e）", () => {
  const stages: [string, EventCommand[]][] = [
    ["夜の灯り", QUARREL_START_COMMANDS],
    ["すり替えられた荷", SWAP_START_COMMANDS],
    ["大秤", SCALE_START_COMMANDS],
    ["数の合わない荷", CARGO_START_COMMANDS],
    ["証人の取り下げ", WITNESS_START_COMMANDS],
  ];
  it.each(stages)("%s: 始まるときに、調べる場所と話す相手を知らせる", (_name, commands) => {
    expect(allTexts(commands).some((t) => t.startsWith("（調べる場所: ") && t.includes("に話す"))).toBe(true);
  });

  it("灯り油: 頼まれるときに、調べる場所と次に向かう所を知らせる", () => {
    const texts = allTexts(oilKeeperCommands([]));
    expect(texts.some((t) => t.startsWith("（調べる場所: ") && t.includes("油受けへ"))).toBe(true);
  });
});

/** 町の段階の途中で出るヒントは、どこへ行けばよいかが分かること（roadmap 7-20f）。 */
describe("町の段階の途中のヒントの場所（roadmap 7-20f）", () => {
  const sources = import.meta.glob("./*.ts", { query: "?raw", import: "default", eager: true }) as Record<string, string>;
  const hints = Object.entries(sources)
    .filter(([file]) => /\/(chapter\d|road-world)/.test(file) && !file.endsWith(".test.ts"))
    .flatMap(([file, source]) => [...source.matchAll(/hint: "([^"]+)"/g)].map((m) => [file, m[1]] as const));

  it("すべてのヒントに、方角か目印がある", () => {
    expect(hints.length).toBeGreaterThan(40);
    const PLACE = /[東西南北]|まん中|真ん中|市場|桟橋|広場|オアシス|宿坊|詰め所|しげみ|橋の手前|合議会堂の扉/;
    expect(hints.filter(([, hint]) => !PLACE.test(hint))).toEqual([]);
  });
});
