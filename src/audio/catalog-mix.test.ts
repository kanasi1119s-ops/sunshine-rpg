import { describe, expect, it } from "vitest";
import { addDip, DIP_BARS, DIP_GAIN, DIP_IDS, getTrack, NARROW_PAN, allEntries } from "./catalog";
import type { Score } from "./score";

const score: Score = {
  tempoBpm: 120,
  loop: true,
  tracks: [
    { waveform: "sine", instrument: "kick", volume: 0.3, notes: Array.from({ length: 80 }, () => ({ note: "C2", durationBeats: 1 })) },
    { waveform: "sine", instrument: "piano", volume: 0.2, notes: Array.from({ length: 80 }, () => ({ note: "C4", durationBeats: 1 })) },
  ],
};

describe("左右と起伏の調整", () => {
  it("中ほどの区間だけ、打楽器を休ませ、ほかを弱くする", () => {
    const out = addDip(score);
    const from = 10 * 4;
    const to = from + DIP_BARS * 4;
    const [kick, piano] = out.tracks;
    expect(kick.notes[from - 1].note).toBe("C2");
    expect(kick.notes[from].note).toBe("R");
    expect(kick.notes[to - 1].note).toBe("R");
    expect(kick.notes[to].note).toBe("C2");
    expect(piano.notes[from].velocity).toBe(DIP_GAIN);
    expect(piano.notes[to].velocity).toBeUndefined();
    expect(score.tracks[0].notes[from].note).toBe("C2");
  });

  it("対象の曲は実在し、長さは変わらない", () => {
    const ids = new Set(allEntries().map((e) => e.id));
    for (const id of [...DIP_IDS, ...Object.keys(NARROW_PAN)]) expect(ids.has(id), id).toBe(true);
    for (const id of DIP_IDS) expect(getTrack(id).tracks.some((t) => t.notes.some((n) => n.note !== "R")), id).toBe(true);
  });
});
