import { describe, expect, it } from "vitest";
import { allEntries, getTrack, SOFT_KEYS_IDS } from "./catalog";
import { scoreToMidiInfo } from "./midi-export";
import type { Instrument, Score } from "./score";

/** その楽器だけの曲を作り、残響の送り量（CC91）を読み出す。 */
function reverbOf(instrument: Instrument): number {
  const score: Score = { tempoBpm: 120, loop: true, tracks: [{ instrument, waveform: "sine", volume: 0.1, notes: [{ note: "C3", durationBeats: 1 }] }] };
  const { midi } = scoreToMidiInfo(score);
  for (let i = 0; i + 2 < midi.length; i++) {
    if ((midi[i] & 0xf0) === 0xb0 && midi[i + 1] === 91) return midi[i + 2];
  }
  throw new Error("残響の送り量がありません");
}

describe("残響の送り量（S-4）", () => {
  it("低音と打楽器は、弦・パッドより少ない", () => {
    for (const low of ["bass", "slap", "sub808", "kick", "snare"] as const) {
      expect(reverbOf(low)).toBeLessThan(reverbOf("strings"));
      expect(reverbOf(low)).toBeLessThan(reverbOf("pad"));
    }
  });
});

describe("鍵盤の高音を丸める曲（S-3）", () => {
  it("指定した曲だけに softKeys が付く", () => {
    for (const id of SOFT_KEYS_IDS) {
      expect(allEntries().some((e) => e.id === id)).toBe(true);
      expect(getTrack(id).softKeys).toBe(true);
    }
    expect(getTrack("battle").softKeys).toBeUndefined();
  });
});
