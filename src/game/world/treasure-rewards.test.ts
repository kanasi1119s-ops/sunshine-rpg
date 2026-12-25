import { describe, expect, it } from "vitest";
import type { EventCommand } from "../event/types";
import { TREASURE_ITEMS_BY_ID } from "../economy/treasure";
import { CHAPTER11_NPCS } from "./chapter11-world";
import { CHAPTER12_NPCS } from "./chapter12-world";
import { ISLET_NPCS } from "./islets-world";
import { SIDE_STORY_NPCS } from "./side-stories";

/** 会話の命令を、分岐の中まで含めてすべて並べる。 */
function flatten(commands: EventCommand[]): EventCommand[] {
  return commands.flatMap((c) => {
    if (c.type === "if") return [...flatten(c.then), ...flatten(c.else ?? [])];
    if (c.type === "choice") return c.options.flatMap((o) => flatten(o.commands));
    return [c];
  });
}

const all = [CHAPTER11_NPCS, CHAPTER12_NPCS, ISLET_NPCS, SIDE_STORY_NPCS]
  .flatMap((maps) => Object.values(maps).flat())
  .flatMap((npc) => flatten(npc.commands));

describe("ごほうびの装備", () => {
  const given = all.flatMap((c) => (c.type === "giveEquipment" ? [c.itemId] : []));

  it("用意した装備は、どれも1か所でだけ手に入る", () => {
    expect([...given].sort()).toEqual(Object.keys(TREASURE_ITEMS_BY_ID).sort());
  });

  it("8神・塔・環奥の会話に、仮のごほうびが残っていない", () => {
    const texts = all.flatMap((c) => (c.type === "message" ? [c.text] : []));
    expect(texts.filter((t) => t.includes("ごほうび（仮）") || t.includes("装備（仮）"))).toEqual([]);
  });
});
