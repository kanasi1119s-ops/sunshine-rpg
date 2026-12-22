import { describe, expect, it } from "vitest";
import { addLowRoot, getTrack, LOW_ROOT_IDS, WIDEN_OVERRIDE } from "./catalog";
import { noteNameToMidi } from "./note";
import { getScoreDurationSec, type Score } from "./score";

const score: Score = {
  tempoBpm: 100,
  loop: true,
  tracks: [
    { instrument: "strings", waveform: "sawtooth", volume: 0.1, notes: [{ note: "A4", durationBeats: 4 }] },
    { instrument: "pad", waveform: "sine", volume: 0.1, notes: [{ note: "A2", durationBeats: 2 }, { note: "R", durationBeats: 1 }, { note: "D1", durationBeats: 1 }] },
  ],
};

describe("低音の支え（S-3）", () => {
  it("いちばん低いパートを1オクターブ下でなぞる（休みと、低すぎる音はそのまま）", () => {
    const added = addLowRoot(score).tracks.at(-1)!;
    expect(added.instrument).toBe("sub808");
    expect(added.notes.map((n) => n.note)).toEqual(["A1", "R", "D1"]);
    expect(added.notes.map((n) => n.durationBeats)).toEqual([2, 1, 1]);
  });

  it("弦もパッドもない曲は変えない", () => {
    const none: Score = { tempoBpm: 100, loop: true, tracks: [{ instrument: "lead", waveform: "square", volume: 0.1, notes: [{ note: "C4", durationBeats: 4 }] }] };
    expect(addLowRoot(none)).toBe(none);
  });

  it("対象の曲には低音のパートがあり、曲の長さは変わらない", () => {
    for (const id of LOW_ROOT_IDS) {
      const track = getTrack(id);
      const low = track.tracks.filter((t) => t.instrument === "sub808");
      expect(low, id).toHaveLength(1);
      expect(Math.min(...low[0].notes.filter((n) => n.note !== "R").map((n) => noteNameToMidi(n.note))), id).toBeLessThan(48);
      expect(getScoreDurationSec(track)).toBeCloseTo(getScoreDurationSec({ ...track, tracks: track.tracks.filter((t) => t !== low[0]) }));
    }
  });
});

describe("左右の広げ方の上書き（S-2）", () => {
  it("対象の曲は、ふだんより狭い倍率を持つ", () => {
    for (const [id, widen] of Object.entries(WIDEN_OVERRIDE)) {
      expect(getTrack(id).widen, id).toBe(widen);
      expect(widen).toBeGreaterThanOrEqual(1);
      expect(widen).toBeLessThan(1.6);
    }
    expect(getTrack("battle").widen).toBeUndefined();
  });
});
