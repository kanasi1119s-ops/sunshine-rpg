import { readFileSync } from "fs";
import { describe, expect, it } from "vitest";

// 2026-12-07: spessasynth の既定（最初の音までの無音を飛ばす）のままだと、組に分けて書き出す曲で、
// 最初の音が遅い組だけが前へずれて、楽器の時間が合わなくなった（21曲で起きていた）。飛ばさない設定が消えないように見張る
describe("書き出し（offline-render）", () => {
  it("最初の音までの無音を飛ばさない（skipToFirstNoteOn: false）", () => {
    const src = readFileSync(new URL("./offline-render.ts", import.meta.url), "utf8");
    expect(src).toMatch(/sequencerOptions:\s*\{\s*skipToFirstNoteOn:\s*false\s*\}/);
  });
});
