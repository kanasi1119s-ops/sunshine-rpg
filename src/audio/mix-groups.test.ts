import { describe, expect, it } from "vitest";
import { scoreToMidi, scoreToMidiInfo, volumeCeiling } from "./midi-export";
import { GAIN_DB_MAX, GAIN_DB_MIN, groupGainDb, mixGroupsOf, setGroupGainDb, trackNumbersLabel } from "./mix-groups";
import type { Score, Track } from "./score";

const tr = (instrument: Track["instrument"], extra: Partial<Track> = {}): Track => ({ waveform: "triangle", instrument, volume: 0.15, notes: [{ note: instrument === "kick" || instrument === "snare" || instrument === "hihat" ? "C2" : "C4", durationBeats: 4 }], ...extra });
const song = (tracks: Track[]): Score => ({ tempoBpm: 120, loop: false, tracks });

/** エンジンが、トラック i のチャンネルに実際にかける増幅（dB）。boost が無ければ 0。 */
function engineGainOf(score: Score, i: number): number {
  const info = scoreToMidiInfo(score);
  const chain = info.fx[info.trackChannels[i]] ?? [];
  const boost = chain.filter((f) => f.type === "boost" && !("level" in f));
  return boost.length ? boost[boost.length - 1].gain ?? 0 : 0;
}
/** エンジンが、トラック i のチャンネルにかけるエフェクター（増幅を除く）。 */
function engineFxOf(score: Score, i: number): string[] {
  const info = scoreToMidiInfo(score);
  return (info.fx[info.trackChannels[i]] ?? []).filter((f) => f.type !== "boost").map((f) => f.type);
}

describe("mixGroupsOf（通り道ごとのまとまり）", () => {
  it("楽器・左右が同じトラックは1つのまとまり。左右が違えば別", () => {
    const s = song([tr("piano"), tr("piano"), tr("piano", { pan: 0.3 }), tr("bass")]);
    expect(mixGroupsOf(s)).toEqual([{ tracks: [0, 1], drum: false }, { tracks: [2], drum: false }, { tracks: [3], drum: false }]);
  });
  it("ドラムは、太鼓の種類や左右が違っても、全部で1つ", () => {
    const s = song([tr("kick"), tr("lead"), tr("snare"), tr("hihat", { pan: 0.35 })]);
    expect(mixGroupsOf(s)).toEqual([{ tracks: [0, 2, 3], drum: true }, { tracks: [1], drum: false }]);
  });
  it("残響（空気感）が違うトラックは別になる", () => {
    const s = song([tr("piano"), tr("piano", { reverb: 0.2 })]);
    expect(mixGroupsOf(s).map((g) => g.tracks)).toEqual([[0], [1]]);
  });
  it("count より後ろのトラック（版が足した音）は入れない", () => {
    const s = song([tr("piano"), tr("bass"), tr("piano")]);
    expect(mixGroupsOf(s, 2).map((g) => g.tracks)).toEqual([[0], [1]]);
  });
  it("まとまりは、エンジンのチャンネルの分け方と同じ（同じまとまり＝同じチャンネル）", () => {
    const s = song([tr("piano"), tr("lead"), tr("piano"), tr("kick"), tr("lead", { pan: -0.2 }), tr("snare")]);
    const info = scoreToMidiInfo(s);
    const groups = mixGroupsOf(s);
    for (const g of groups) expect(new Set(g.tracks.map((i) => info.trackChannels[i])).size).toBe(1);
    expect(new Set(groups.map((g) => info.trackChannels[g.tracks[0]])).size).toBe(groups.length);
  });
});

describe("setGroupGainDb / groupGainDb（まとまりの音量）", () => {
  it("1トラックのまとまり: 書いた値を、エンジンがそのまま使う", () => {
    const s = song([tr("lead"), tr("bass")]);
    const [lead] = mixGroupsOf(s);
    setGroupGainDb(s.tracks, lead, -7.5);
    expect(groupGainDb(s.tracks, lead)).toBe(-7.5);
    expect(engineGainOf(s, 0)).toBe(-7.5);
    expect(engineGainOf(s, 1)).toBe(0);
  });
  it("0 は「そのまま」。値を消す", () => {
    const s = song([tr("lead", { gainDb: 6 })]);
    const [g] = mixGroupsOf(s);
    setGroupGainDb(s.tracks, g, 0);
    expect("gainDb" in s.tracks[0]).toBe(false);
    expect(engineGainOf(s, 0)).toBe(0);
  });
  it("範囲（-12〜+18）の外は、端に収める", () => {
    const s = song([tr("lead")]);
    const [g] = mixGroupsOf(s);
    setGroupGainDb(s.tracks, g, 99);
    expect(s.tracks[0].gainDb).toBe(GAIN_DB_MAX);
    setGroupGainDb(s.tracks, g, -99);
    expect(s.tracks[0].gainDb).toBe(GAIN_DB_MIN);
  });
  it("同じ通り道の2トラック: 片方をミュートしても、もう片方に同じ値が効く", () => {
    const s = song([tr("piano"), tr("piano")]);
    const [g] = mixGroupsOf(s);
    setGroupGainDb(s.tracks, g, 4);
    expect(engineGainOf(s, 0)).toBe(4);
    // 作曲ソフトのミュート・ソロは、鳴らす前にトラックを取りのぞく
    expect(engineGainOf(song([s.tracks[0]]), 0)).toBe(4);
    expect(engineGainOf(song([s.tracks[1]]), 0)).toBe(4);
  });
  it("前のトラックにエフェクターがあるとき: エフェクターを外さずに、値が効く", () => {
    const s = song([tr("piano", { fx: [{ type: "plate" }] }), tr("piano")]);
    const [g] = mixGroupsOf(s);
    expect(engineFxOf(s, 1)).toEqual(["plate"]);
    setGroupGainDb(s.tracks, g, 5);
    expect(engineFxOf(s, 1)).toEqual(["plate"]);
    expect(engineGainOf(s, 1)).toBe(5);
    expect(groupGainDb(s.tracks, g)).toBe(5);
    // エフェクターのないトラックには書かない（書くと、そのトラックが最後の書き手になって、plate が外れる）
    expect("gainDb" in s.tracks[1]).toBe(false);
  });
  it("あとのトラックにエフェクターがあるとき: 両方に書く（エフェクターのあるトラックをミュートしても、前のトラックに値が残る）", () => {
    const s = song([tr("piano", { gainDb: 6 }), tr("piano", { fx: [{ type: "spring" }] })]);
    const [g] = mixGroupsOf(s);
    // エンジンは、最後の書き手（エフェクターのあるトラック）を使うので、前のトラックの 6 は効いていない
    expect(groupGainDb(s.tracks, g)).toBe(0);
    expect(engineGainOf(s, 0)).toBe(0);
    setGroupGainDb(s.tracks, g, 3);
    expect(engineGainOf(s, 0)).toBe(3);
    expect(engineFxOf(s, 0)).toEqual(["spring"]);
    expect(s.tracks.map((t) => t.gainDb)).toEqual([3, 3]);
    expect(engineGainOf(song([s.tracks[0]]), 0)).toBe(3);
  });
  it("エフェクターの持ち方とミュートの全部の組み合わせで: 書いても、どのトラックのエフェクターも外れない。値を持つトラックが残っていれば、値が効く", () => {
    for (let n = 1; n <= 4; n++) {
      for (let pattern = 0; pattern < 1 << n; pattern++) {
        const make = (): Score => song(Array.from({ length: n }, (_, k) => tr("piano", pattern & (1 << k) ? { fx: [{ type: k % 2 ? "plate" : "spring" }] } : {})));
        const before = make();
        const after = make();
        const [g] = mixGroupsOf(after);
        expect(g.tracks.length).toBe(n);
        setGroupGainDb(after.tracks, g, 2.5);
        for (let keep = 1; keep < 1 << n; keep++) {
          const pick = (s: Score): Score => song(s.tracks.filter((_, k) => keep & (1 << k)));
          const tag = `本数 ${n}・エフェクター ${pattern.toString(2)}・鳴らす ${keep.toString(2)}`;
          expect(engineFxOf(pick(after), 0), tag).toEqual(engineFxOf(pick(before), 0));
          const holds = pick(after).tracks.some((t) => t.gainDb !== undefined);
          expect(engineGainOf(pick(after), 0), tag).toBe(holds ? 2.5 : 0);
        }
        // 全部鳴らすときは、いつも効く
        expect(engineGainOf(after, 0)).toBe(2.5);
        expect(groupGainDb(after.tracks, g)).toBe(2.5);
        // エフェクターを持つトラックは、いつも値を持つ。最初のトラックも、いつも値を持つ
        after.tracks.forEach((t, k) => { if (t.fx?.length || k === 0) expect(t.gainDb).toBe(2.5); });
      }
    }
  });
  it("読む値は、いつもエンジンが使う値と同じ（いろいろな書き方で）", () => {
    const cases: Partial<Track>[][] = [
      [{}, {}],
      [{ gainDb: 3 }, {}],
      [{}, { gainDb: -4 }],
      [{ gainDb: 3 }, { gainDb: 9 }],
      [{ gainDb: 3, fx: [{ type: "plate" }] }, {}],
      [{ gainDb: 3 }, { fx: [{ type: "plate" }] }],
      [{ fx: [{ type: "plate" }] }, { gainDb: 2 }, {}],
      [{ gainDb: 40 }, {}],
    ];
    for (const c of cases) {
      const s = song(c.map((extra) => tr("piano", extra)));
      const [g] = mixGroupsOf(s);
      expect(g.tracks.length).toBe(c.length);
      expect(groupGainDb(s.tracks, g), JSON.stringify(c)).toBe(engineGainOf(s, 0));
    }
  });
  it("ドラムのまとまりにも効く", () => {
    const s = song([tr("kick"), tr("snare"), tr("lead")]);
    const drums = mixGroupsOf(s).find((g) => g.drum)!;
    setGroupGainDb(s.tracks, drums, -3);
    expect(engineGainOf(s, 0)).toBe(-3);
    expect(engineGainOf(s, 1)).toBe(-3);
    expect(engineGainOf(s, 2)).toBe(0);
  });
});

describe("trackNumbersLabel（トラック番号の短い書き方）", () => {
  it("1つ・2つ・続き番号・とびとび", () => {
    expect(trackNumbersLabel([0])).toBe("1");
    expect(trackNumbersLabel([1, 2])).toBe("2・3");
    expect(trackNumbersLabel([4, 5, 6])).toBe("5〜7");
    expect(trackNumbersLabel([0, 1, 3, 10, 11, 12])).toBe("1・2・4・11〜13");
    expect(trackNumbersLabel([13, 15])).toBe("14・16");
  });
});

describe("volumeCeiling（弾く強さの頭打ち）", () => {
  const midiAt = (instrument: Track["instrument"], volume: number): string => {
    const notes = [0.4, 0.7, 1, 0.55].map((velocity) => ({ note: "C4", durationBeats: 1, velocity }));
    return Array.from(scoreToMidi(song([{ waveform: "triangle", instrument, volume, notes }]))).join(",");
  };
  it("頭打ちの値から上は、MIDI が1バイトも変わらない。下は変わる", () => {
    for (const inst of ["bass", "lead", "piano", "guitar", "hihat", "strings"] as const) {
      const c = volumeCeiling(inst);
      expect(c, inst).toBeGreaterThan(0.19);
      expect(c, inst).toBeLessThan(0.26);
      expect(midiAt(inst, c * 1.0001), inst).toBe(midiAt(inst, c * 4));
      expect(midiAt(inst, c * 1.0001), inst).toBe(midiAt(inst, 1));
      expect(midiAt(inst, c * 0.98), inst).not.toBe(midiAt(inst, c * 1.0001));
    }
  });
  it("0 でも、弱い音で鳴る（消えない）", () => {
    const bytes = scoreToMidi(song([{ waveform: "triangle", instrument: "piano", volume: 0, notes: [{ note: "C4", durationBeats: 1 }] }]));
    // ノートオン（0x90〜0x9f）の強さを集める
    const velocities: number[] = [];
    for (let i = 0; i + 2 < bytes.length; i++) if ((bytes[i] & 0xf0) === 0x90 && bytes[i + 1] === 60 && bytes[i + 2] > 0) velocities.push(bytes[i + 2]);
    expect(velocities.length).toBeGreaterThan(0);
    expect(Math.min(...velocities)).toBeGreaterThanOrEqual(18);
  });
});
