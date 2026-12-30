import { describe, expect, it } from "vitest";
import list from "./pro-sounds.json";
import { SYNTH_PATCHES, aiSongToScore } from "./ai-song";

describe("プロ音源（見本帳の番号つき）", () => {
  it("番号は1つずつで、音色番号は 400＋番号（ドラムは音色番号なし）", () => {
    expect(new Set(list.map((p) => p.no)).size).toBe(list.length);
    for (const p of list) expect(p.program).toBe(p.cat === "ドラム" ? null : 400 + p.no);
  });
  it("ほかの音色の番号と重ならない", () => {
    const mine = new Set(list.filter((p) => p.program !== null).map((p) => `pro${p.no}`));
    const used = new Set(Object.entries(SYNTH_PATCHES).filter(([k]) => !mine.has(k)).map(([, v]) => v));
    for (const p of list) if (p.program !== null) expect(used.has(p.program)).toBe(false);
  });
  it("曲のパートに patch: \"pro番号\" と書くと、その音色番号で鳴る", () => {
    const p = list.find((q) => q.program !== null)!;
    const { score, warnings } = aiSongToScore({ title: "t", bpm: 120, beats: 4, repeats: 1, barsPerChord: 1, chords: "C G Am F", parts: [{ instrument: "lead", patch: `pro${p.no}`, notes: "C5:4 D5:4 E5:4 F5:4" }] } as never);
    expect(score.tracks.some((t) => t.program === p.program)).toBe(true);
    expect(warnings.filter((w) => w.includes("シンセ音色"))).toEqual([]);
  });
});
