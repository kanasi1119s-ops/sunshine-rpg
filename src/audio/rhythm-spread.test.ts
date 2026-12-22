import { describe, expect, it } from "vitest";
import { getTrack, getTrackEdition, WIDE_PAN_IDS, widenAccompaniment } from "./catalog";
import { scoreToMidiInfo, spreadRhythmGuitars } from "./midi-export";

describe("刻みの歪みギターの左右の置き方（S-2）", () => {
  it("1本だけなら、左右の2本に分けて片側を少し遅らせる", () => {
    const [a, b] = spreadRhythmGuitars(new Map([[2, -0.55]]))[2];
    expect(a.pan).toBeLessThan(0);
    expect(b.pan).toBe(-a.pan);
    expect(a.delaySec).toBe(0);
    expect(b.delaySec).toBeGreaterThan(0);
  });
  it("左右に2本あるなら、それぞれの側に置く", () => {
    const out = spreadRhythmGuitars(new Map([[2, -0.55], [3, 0.55]]));
    expect(out[2]).toHaveLength(1);
    expect(out[2][0].pan).toBeLessThan(0);
    expect(out[3][0].pan).toBeGreaterThan(0);
  });
  it("戦闘曲の刻みは、音源では中央で鳴らす", () => {
    const { midi, spreads } = scoreToMidiInfo(getTrackEdition("battle", "real"));
    const channels = Object.keys(spreads).map(Number);
    expect(channels.length).toBeGreaterThan(0);
    for (const ch of channels) {
      const i = midi.findIndex((v, k) => v === 0xb0 + ch && midi[k + 1] === 10);
      expect(midi[i + 2]).toBe(64);
    }
  });
});

describe("伴奏を左右に開く曲（S-2）", () => {
  it("伴奏は左右に置き、低音と打楽器は変えない", () => {
    const base = getTrack("warehouse");
    const out = widenAccompaniment(base);
    out.tracks.forEach((t, i) => {
      if (t.instrument === "keys" || t.instrument === "pad") expect(Math.abs(t.pan ?? 0)).toBeGreaterThan(0.8);
      if (t.instrument === "bass" || t.instrument === "kick") expect(t.pan).toBe(base.tracks[i].pan);
    });
    for (const id of WIDE_PAN_IDS) expect(getTrack(id).tracks.some((t) => Math.abs(t.pan ?? 0) === 0.9), id).toBe(true);
  });
});
