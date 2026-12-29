import { describe, expect, it } from "vitest";
import { SPRITE_DATA } from "../art/sprite-data.generated";
import { PORTRAITS } from "../portrait/portraits";
import { PORTRAIT_PIXEL_WIDTH } from "../../render/portrait-renderer";
import { wrapText } from "../../render/text-wrap";
import { LOGICAL_WIDTH } from "../../render/canvas";
import type { EventCommand } from "../event/types";

/**
 * 会話文が、ふきだしの枠に収まるか（roadmap 7-20i）。
 * 枠は話し手の名前＋本文3行、話し手なしは本文4行。選択肢の問いと項目は折り返さないので1行。
 * 幅は、全角10px・半角6pxで数える。
 */
const measure = (text: string): number => [...text].reduce((sum, c) => sum + (c.charCodeAt(0) < 128 ? 6 : 10), 0);

/** 枠の中の幅（左右の余白6pxを引く）。 */
const TEXT_WIDTH = LOGICAL_WIDTH - 16 - 12;

/** 右下の「▼」の左端（本文の幅の左端から数えた位置）。 */
const MARK_LEFT = TEXT_WIDTH - 8;

/** 世界のすべての定義から、会話の命令を集める（場面つなぎや、町の段階の定数も含む）。 */
const modules = import.meta.glob(["./*.ts", "!./*.test.ts"], { eager: true }) as Record<string, Record<string, unknown>>;

const messages = new Map<string, { speaker?: string; text: string }>();
const choices = new Set<string>();

function walk(value: unknown, seen: Set<object>): void {
  if (typeof value !== "object" || value === null || seen.has(value)) return;
  seen.add(value);
  const command = value as EventCommand;
  if (command.type === "message" && typeof command.text === "string") {
    messages.set(`${command.speaker ?? ""}:${command.text}`, command);
  }
  if (command.type === "choice" && Array.isArray(command.options)) {
    choices.add(command.text);
    for (const option of command.options) choices.add(`▶ ${option.label}`);
  }
  for (const child of Object.values(value)) walk(child, seen);
}

const seen = new Set<object>();
for (const exported of Object.values(modules)) walk(Object.values(exported), seen);

function hasPortrait(speaker: string): boolean {
  return speaker in PORTRAITS || `char:${speaker}` in SPRITE_DATA;
}

describe("会話文が枠に収まる", () => {
  it("会話文を集められている", () => {
    expect(messages.size).toBeGreaterThan(1000);
    expect(choices.size).toBeGreaterThan(10);
  });

  it("本文は、話し手ありで3行、なしで4行まで。▼に重ならない", () => {
    const tooLong: string[] = [];
    for (const { speaker, text } of messages.values()) {
      const indent = speaker && hasPortrait(speaker) ? PORTRAIT_PIXEL_WIDTH + 4 : 0;
      const lines = wrapText(text, TEXT_WIDTH - indent, measure);
      const limit = speaker ? 3 : 4;
      const hitsMark = lines.length === limit && indent + measure(lines[limit - 1]) > MARK_LEFT;
      if (lines.length > limit || hitsMark) tooLong.push(`${speaker ?? "（地の文）"}「${text}」${lines.length}行`);
    }
    expect(tooLong).toEqual([]);
  });

  it("選択肢の問いと項目は、1行に収まる", () => {
    expect([...choices].filter((text) => measure(text) > TEXT_WIDTH - 4)).toEqual([]);
  });
});
