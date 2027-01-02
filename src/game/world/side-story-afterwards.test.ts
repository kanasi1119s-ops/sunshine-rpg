import { describe, expect, it } from "vitest";
import { createEventRunner } from "../event/event-runner";
import type { Flags } from "../event/types";
import { WORLD_NPCS } from "./world";

function talk(npcId: string, flags: Flags): string {
  const npc = Object.values(WORLD_NPCS).flat().find((n) => n.id === npcId);
  if (!npc) throw new Error(`${npcId} がありません`);
  const runner = createEventRunner(npc.commands, { ...flags });
  const texts: string[] = [];
  let result = runner.next();
  while (!result.done && result.step?.kind === "message") {
    texts.push(result.step.text);
    result = runner.next({ kind: "advance" });
  }
  return texts.join("\n");
}

describe("寄り道を終えたあと、話が先へ進んだら台詞も変わる", () => {
  it.each([
    ["side-s004-giver", "side_s004_done", "side_s010_step1", "信じて待つ"],
    ["side-s007-giver", "side_s007_done", "chapter4_reported", "噂は噂だ"],
    ["side-s018-giver", "side_s018_done", "side_s027_step5", "いつか"],
    ["side-s024-giver", "side_s024_done", "chapter9_cleared", "どうなってしまうのか"],
    ["side-s026-giver", "side_s026_done", "chapter9_cleared", "頼んだぞ"],
    ["side-s028-giver", "side_s028_done", "deep_yugami_defeated", "旅は、まだ続いています"],
    ["side-s029-giver", "side_s029_done", "side_s030_done", "まだ変わらないらしい"],
    ["side-s031-giver", "side_s031_done", "side_s032_done", "頼りたくなる"],
  ])("%s の依頼人", (id, done, later, old) => {
    expect(talk(id, { [done]: true })).toContain(old);
    const after = talk(id, { [done]: true, [later]: true });
    expect(after).not.toContain(old);
    expect(after.length).toBeGreaterThan(0);
  });

  it.each([
    ["side-s029-step1", "side_s029", "side_s030_done"],
    ["side-s031-step1", "side_s031", "side_s032_done"],
  ])("%s の村の人は、教団の話が終わると、自分の言葉で話す", (id, key, later) => {
    const asked = { [`${key}_accepted`]: true, [`${key}_step1`]: true };
    expect(talk(id, asked)).toContain("もう聞かせてもらった");
    expect(talk(id, { ...asked, [later]: true })).not.toContain("もう聞かせてもらった");
  });
});
