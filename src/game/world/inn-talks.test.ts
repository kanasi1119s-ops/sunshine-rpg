import { describe, expect, it } from "vitest";
import { INN_TALKS } from "./inn-talks";
import { WORLD_NPCS } from "./world";
import { createEventRunner } from "../event/event-runner";
import type { Flags } from "../event/types";

const INN_IDS: Record<number, string> = {
  1: "inn-1",
  2: "inn-2",
  3: "inn-3",
  4: "inn-4",
  5: "inn-5",
  6: "shimohara-innkeeper",
  7: "fushima-innkeeper",
};

function talkTo(chapter: number, flags: Flags, pick = 0): { choices: string[]; speakers: Set<string>; battles: number } {
  const npc = Object.values(WORLD_NPCS)
    .flat()
    .find((n) => n.id === INN_IDS[chapter]);
  expect(npc).toBeDefined();
  let battles = 0;
  const runner = createEventRunner(npc!.commands, flags, { onStartBattle: () => battles++ });
  const choices: string[] = [];
  const speakers = new Set<string>();
  let result = runner.next();
  while (!result.done) {
    const step = result.step!;
    if (step.kind === "choice") {
      choices.push(step.text);
      result = runner.next({ kind: "choose", index: pick });
    } else {
      if (step.speaker) speakers.add(step.speaker);
      result = runner.next({ kind: "advance" });
    }
  }
  return { choices, speakers, battles };
}

describe("宿屋での語らい", () => {
  it("第1〜7章に1つずつある", () => {
    expect(INN_TALKS.map((t) => t.chapter)).toEqual([1, 2, 3, 4, 5, 6, 7]);
  });

  for (const talk of INN_TALKS) {
    describe(`第${talk.chapter}章`, () => {
      const ready = (): Flags => ({ [talk.reported]: true, [talk.joined]: true });
      const seen = `chapter${talk.chapter}_inn_talk_seen`;

      it("章の報告の前、または仲間がいないときは、選べない", () => {
        expect(talkTo(talk.chapter, { [talk.joined]: true }).choices).toEqual([]);
        expect(talkTo(talk.chapter, { [talk.reported]: true }).choices).toEqual([]);
      });

      it("報告のあとは語らえて、戦いは起きない", () => {
        for (const pick of [0, 1]) {
          const flags = ready();
          const r = talkTo(talk.chapter, flags, 0);
          expect(r.choices[0]).toBe(talk.prompt);
          expect(r.battles).toBe(0);
          expect(flags[seen]).toBe(true);
          const after = talkTo(talk.chapter, { ...ready(), chapter4_reported: true, chapter9_cleared: pick === 1 });
          expect(after.battles).toBe(0);
          expect(after.speakers.has("ユーリ")).toBe(true);
        }
      });

      it("「また今度」を選ぶと、何も進まない", () => {
        const flags = ready();
        const r = talkTo(talk.chapter, flags, 1);
        expect(r.choices).toHaveLength(1);
        expect(flags[seen]).toBeUndefined();
      });
    });
  }
});
