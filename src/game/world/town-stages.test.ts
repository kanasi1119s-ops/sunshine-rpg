import { describe, expect, it } from "vitest";
import type { EventCommand } from "../event/types";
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
