import { describe, expect, it } from "vitest";
import { aiSongToScore, fitToLength } from "./ai-song";
import { AmpRack, applySynthGain } from "./amp-rack";
import type { FxSpec } from "./fx-chain";
import { scoreToMidi, scoreToMidiInfo } from "./midi-export";
import { mixRulesChange } from "./mix-groups";
import { realEdition } from "./real-edition";
import { REST, type NoteEvent, type Score, type Track } from "./score";

/**
 * ミキサーの新しい決まり（Score.mixRules: 2。2026-12-24）と、曲の終わりの「書いていない音」。
 *
 * 直したこと（人間「直して」）:
 *   1. 音量（Track.gainDb）を下げても、シンセの中の残響・コーラスが残っていた
 *      → 音量を k 倍にするチャンネルは、シンセの中のチャンネルの音量も k 倍にする（残響・コーラスへ送る音も k 倍になる。synthGainDb）。
 *        アンプの入口で 1/k 倍にもどすので、アンプとエフェクターに入る音は、前と同じ大きさ。MIDI は変えない。
 *   2. ベース・キーボード・パッドの「重ねの音」（別のチャンネルで薄く重なる音色）に、音量とエフェクターが効かなかった
 *      → 重ねの音のチャンネルを、元のチャンネルのエフェクターと音量へつなぐ（layerOf）。
 *   3. 曲のいちばん終わりに、書いていない音が1つ鳴り、止める合図が効かなかった
 *      → 計算の端数を、音ではなく休みで埋める（fitToLength）。曲の終わりの時刻より後ろに始まる音は、MIDI に書かない。
 *
 * 1 と 2 は、曲に mixRules: 2 と書いたときだけ（前に作った曲は、前の決まりで大きさと残響を決めてあるので、書かないかぎり音を変えない）。
 * 3 は、どの曲にも効く。
 * 音そのもの（残響が同じだけ下がるか）は、できあがった作曲ソフトで鳴らしてはかる（tools/composer/ui-check/mix-rules-audio.mjs）。
 */

const PPQ = 480;

interface MidiEv { trk: number; tick: number; status: number; ch: number; kind: number; d1: number; d2: number }
/** MIDI の合図を、トラックの並びのまま全部読む（メタイベントはのぞく）。end＝いちばん後ろの「トラックの終わり」の時刻。 */
function midiEvents(bytes: Uint8Array): { list: MidiEv[]; end: number } {
  const list: MidiEv[] = [];
  const dv = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  let pos = 14, endAll = 0;
  for (let t = 0; t < dv.getUint16(10); t++) {
    const len = dv.getUint32(pos + 4);
    let p = pos + 8;
    const end = p + len;
    let tick = 0;
    while (p < end) {
      let delta = 0, b: number;
      do { b = bytes[p++]; delta = (delta << 7) | (b & 0x7f); } while (b & 0x80);
      tick += delta;
      if (bytes[p] === 0xff) { if (bytes[p + 1] === 0x2f) endAll = Math.max(endAll, tick); p += 3 + bytes[p + 2]; continue; }
      const status = bytes[p++];
      const kind = status & 0xf0;
      const two = kind !== 0xc0 && kind !== 0xd0;
      list.push({ trk: t, tick, status, ch: status & 0x0f, kind, d1: bytes[p], d2: two ? bytes[p + 1] : 0 });
      p += two ? 2 : 1;
    }
    pos = end;
  }
  return { list, end: endAll };
}
/** チャンネル ch の、時刻 0 のコントロールチェンジ cc の値（無ければ undefined）。 */
const cc0 = (bytes: Uint8Array, ch: number, cc: number): number | undefined => midiEvents(bytes).list.find((e) => e.tick === 0 && e.kind === 0xb0 && e.ch === ch && e.d1 === cc)?.d2;
/** MIDI の全バイトの指紋（FNV-1a を2通りの種で。合わせて 64 ビット）。 */
function fingerprint(bytes: Uint8Array): string {
  let a = 0x811c9dc5, b = 0x01000193 ^ bytes.length;
  for (let i = 0; i < bytes.length; i++) {
    a = Math.imul(a ^ bytes[i], 0x01000193) >>> 0;
    b = Math.imul(b ^ bytes[i] ^ (i & 0xff), 0x85ebca6b) >>> 0;
  }
  return a.toString(16).padStart(8, "0") + b.toString(16).padStart(8, "0");
}

const n = (note: string, durationBeats: number): NoteEvent => ({ note, durationBeats });
/** human: 0 で、タイミングと長さのゆらぎを止める（時刻をぴったり確かめるため）。 */
const tr = (instrument: Track["instrument"], notes: NoteEvent[], extra: Partial<Track> = {}): Track => ({ waveform: "sawtooth", instrument, volume: 0.15, human: 0, notes, ...extra });
const song = (tracks: Track[], extra: Partial<Score> = {}): Score => ({ tempoBpm: 120, loop: false, tracks, ...extra });
const k = (db: number): number => Math.pow(10, db / 20);

/** いろいろな音量のパートが入った曲（4拍）。 */
const BAND: Track[] = [
  tr("lead", [n("C5", 2), n("E5", 2)], { gainDb: 6, noRestrike: true }), // 0: 残響 40
  tr("keys", [n("C4", 4)], { gainDb: -6, noRestrike: true }), // 1: 残響 35・コーラス 22（重ねの音: ピアノ）
  tr("pad", [n("C3", 4)], { gainDb: 12 }), // 2: 残響 70・コーラス 35（重ねの音: 弦）
  tr("bass", [n("C2", 4)], { gainDb: -12, fx: [{ type: "compressor" }] }), // 3: 残響 30（重ねの音: アコースティックベース）
  tr("piano", [n("G4", 4)], { reverb: 0.5, chorus: 0.25, gainDb: -12 }), // 4: 残響 64・コーラス 32
  tr("guitar", [n("E3", 4)], { fx: [{ type: "chorus", mix: 0.3 }] }), // 5: エフェクターだけ（音量はそのまま）
  tr("strings", [n("E4", 4)]), // 6: 何も書いていない
  tr("kick", [n("C2", 1), n("C2", 1), n("C2", 1), n("C2", 1)]),
  tr("snare", [n(REST, 1), n("C2", 1), n(REST, 1), n("C2", 1)], { gainDb: -6 }),
  tr("hihat", [n("C2", 0.5), n("C2", 0.5), n("C2", 0.5), n("C2", 0.5), n("C2", 0.5), n("C2", 0.5), n("C2", 0.5), n("C2", 0.5)]),
];
/** トラック i が使うチャンネル（元の音）と、その重ねの音のチャンネル（無ければ -1）。 */
function channelsOf(score: Score, i: number): { main: number; layer: number } {
  const info = scoreToMidiInfo({ ...score, mixRules: 2 });
  const main = info.trackChannels[i];
  const layer = Object.keys(info.layerOf).map(Number).find((l) => info.layerOf[l] === main);
  return { main, layer: layer ?? -1 };
}

describe("ミキサーの決まり: MIDI は、どちらの決まりでも同じ", () => {
  it("mixRules を書かない曲・1 と書いた曲は、直す前のエンジンと同じ MIDI で、重ねの音はつながず、シンセの音量も動かさない", () => {
    // 指紋は、直す前のエンジン（961f4927）で、同じ曲から作った MIDI のもの
    expect(fingerprint(scoreToMidi(song(BAND)))).toBe("32d4b5e2afbf3265");
    expect(fingerprint(scoreToMidi(song(BAND, { drumMix: { snare: { reverb: 0.3 }, hat: { level: 0.8 } } })))).toBe("857c78e5dd301b3a");
    for (const rules of [undefined, 1, 0]) {
      const info = scoreToMidiInfo(song(BAND, rules === undefined ? {} : { mixRules: rules }));
      expect(info.midi).toEqual(scoreToMidi(song(BAND)));
      expect(info.layerOf).toEqual({});
      expect(info.synthGainDb).toEqual({});
    }
  });

  it("mixRules: 2 でも、MIDI は1バイトも変わらない（音量は、鳴らす側がシンセとアンプの入口にかける）", () => {
    expect(fingerprint(scoreToMidi(song(BAND, { mixRules: 2 })))).toBe("32d4b5e2afbf3265");
    expect(fingerprint(scoreToMidi(song(BAND, { mixRules: 2, drumMix: { snare: { reverb: 0.3 }, hat: { level: 0.8 } } })))).toBe("857c78e5dd301b3a");
    const s = song(BAND);
    for (const i of [0, 1, 2, 3, 4]) {
      const { main } = channelsOf(s, i);
      expect(cc0(scoreToMidi(song(BAND, { mixRules: 2 })), main, 91)).toBe(cc0(scoreToMidi(s), main, 91)); // 残響の送りの値も、そのまま
    }
  });

  it("エフェクター・増幅（fx）の中身も、どちらの決まりでも同じ", () => {
    expect(scoreToMidiInfo(song(BAND, { mixRules: 2 })).fx).toEqual(scoreToMidiInfo(song(BAND)).fx);
  });
});

describe("ミキサーの決まり 2: 音量を、シンセの中でもかけるチャンネル（synthGainDb）", () => {
  const s = song(BAND);
  const info = scoreToMidiInfo(song(BAND, { mixRules: 2 }));

  it("音量を書いたパートのチャンネルに、その dB が入る（エフェクターの最後の増幅と同じ値）", () => {
    const want: Record<number, number> = {};
    for (const [i, db] of [[0, 6], [1, -6], [2, 12], [3, -12], [4, -12]] as const) want[info.trackChannels[i]] = db;
    for (const [ch, db] of Object.entries(want)) {
      expect(info.synthGainDb[Number(ch)]).toBe(db);
      expect(info.fx[Number(ch)].at(-1)).toEqual({ type: "boost", gain: db });
    }
  });

  it("重ねの音のチャンネルには、元のチャンネルと同じ dB が入る", () => {
    for (const [i, db] of [[1, -6], [2, 12], [3, -12]] as const) {
      const { layer } = channelsOf(s, i);
      expect(layer).toBeGreaterThanOrEqual(0);
      expect(info.synthGainDb[layer]).toBe(db);
    }
  });

  it("エフェクターだけのパート・何も書いていないパートは、入らない", () => {
    for (const i of [5, 6]) expect(info.synthGainDb[info.trackChannels[i]]).toBeUndefined();
  });

  it("ドラムは、まとめて1つ（チャンネル 10）。音量を書いたドラムのトラックの値が入る", () => {
    expect(info.synthGainDb[9]).toBe(-6);
    const none = scoreToMidiInfo(song([tr("kick", [n("C2", 1)]), tr("snare", [n("C2", 1)])], { mixRules: 2 }));
    expect(none.synthGainDb).toEqual({});
  });

  it("入るのは、ちょうど「音量を書いたチャンネル ＋ その重ねの音 ＋ ドラム」だけ", () => {
    const mains = [0, 1, 2, 3, 4].map((i) => info.trackChannels[i]);
    const want = [...mains, ...Object.keys(info.layerOf).map(Number), 9].sort((a, b) => a - b);
    expect(Object.keys(info.synthGainDb).map(Number).sort((a, b) => a - b)).toEqual(want);
  });

  it("音量は -12〜+18dB に切りつめた値（エフェクターの増幅と同じ）", () => {
    const low = scoreToMidiInfo(song([tr("lead", [n("C5", 4)], { gainDb: -40 })], { mixRules: 2 }));
    expect(low.synthGainDb).toEqual({ 0: -12 });
    expect(low.fx[0]).toEqual([{ type: "boost", gain: -12 }]);
    const high = scoreToMidiInfo(song([tr("lead", [n("C5", 4)], { gainDb: 40 })], { mixRules: 2 }));
    expect(high.synthGainDb).toEqual({ 0: 18 });
    expect(high.fx[0]).toEqual([{ type: "boost", gain: 18 }]);
  });

  it("同じチャンネルのトラックは、エフェクターと同じく「最後に書いたトラック」の音量を使う", () => {
    const two = scoreToMidiInfo(song([tr("lead", [n("C5", 4)], { gainDb: -6, noRestrike: true }), tr("lead", [n("E5", 4)], { gainDb: -12, noRestrike: true })], { mixRules: 2 }));
    expect(two.trackChannels[0]).toBe(two.trackChannels[1]);
    expect(two.fx[0]).toEqual([{ type: "boost", gain: -12 }]);
    expect(two.synthGainDb).toEqual({ 0: -12 });
    // あとのトラックが、エフェクターも音量も書いていなければ、前のトラックの値のまま
    const keep = scoreToMidiInfo(song([tr("lead", [n("C5", 4)], { gainDb: -6, noRestrike: true }), tr("lead", [n("E5", 4)], { noRestrike: true })], { mixRules: 2 }));
    expect(keep.fx[0]).toEqual([{ type: "boost", gain: -6 }]);
    expect(keep.synthGainDb).toEqual({ 0: -6 });
    // あとのトラックがエフェクターだけを書いたときは、増幅が無くなる（エフェクターの決まりと同じ）ので、シンセの音量も動かさない
    const fxOnly = scoreToMidiInfo(song([tr("lead", [n("C5", 4)], { gainDb: -6, noRestrike: true }), tr("lead", [n("E5", 4)], { fx: [{ type: "chorus" }], noRestrike: true })], { mixRules: 2 }));
    expect(fxOnly.fx[0]).toEqual([{ type: "chorus" }]);
    expect(fxOnly.synthGainDb).toEqual({});
  });

  it("どのチャンネルでも、シンセの中の音量と、エフェクターの最後の増幅は、同じ dB（入口でもどす分と打ち消し合って、音量が2回かからない）", () => {
    for (const [ch, db] of Object.entries(info.synthGainDb)) {
      const main = info.layerOf[Number(ch)] ?? Number(ch);
      expect(info.fx[main].at(-1)).toEqual({ type: "boost", gain: db });
    }
  });
});

describe("ミキサーの決まり 2: 重ねの音を、元のチャンネルへつなぐ（layerOf）", () => {
  it("ベース・キーボード・パッドの重ねの音が、元のチャンネルに結びつく。音色番号を書いたパートには、重ねの音が無い", () => {
    const info = scoreToMidiInfo(song(BAND, { mixRules: 2 }));
    const mains = [1, 2, 3].map((i) => info.trackChannels[i]);
    expect(Object.values(info.layerOf).sort()).toEqual([...mains].sort());
    for (const [l, m] of Object.entries(info.layerOf)) {
      expect(Number(l)).not.toBe(m);
      expect(Number(l)).not.toBe(9);
      expect(info.trackChannels).not.toContain(Number(l));
    }
    // 重ねの音の音色: キーボード＝ピアノ(0)、パッド＝弦(48)、ベース＝アコースティックベース(32)
    const progOfLayer = (i: number): number => info.programs[Number(Object.keys(info.layerOf).find((l) => info.layerOf[Number(l)] === info.trackChannels[i]))];
    expect([1, 2, 3].map(progOfLayer)).toEqual([0, 48, 32]);
    const own = scoreToMidiInfo(song([tr("bass", [n("C2", 4)], { program: 34, gainDb: -6 })], { mixRules: 2 }));
    expect(own.layerOf).toEqual({});
  });

  it("チャンネルが足りなくて使い回しになったとき、ほかのパートと共用の重ねのチャンネルは、つながない", () => {
    // 左右の位置がちがうと別のチャンネルになる。キーボード 9本（元 9 ＋ 重ね 9）は、15 チャンネルに入りきらない。
    // 8本めの重ねの音と、9本めの元の音・重ねの音は、同じ音色のチャンネル（1本めのもの）を使い回す
    const many = song(Array.from({ length: 9 }, (_, i) => tr("keys", [n("C4", 4)], { pan: (i - 4) / 5, gainDb: -6, noRestrike: true })), { mixRules: 2 });
    const info = scoreToMidiInfo(many);
    expect(info.trackChannels).toEqual([0, 2, 4, 6, 8, 11, 13, 15, 0]);
    // チャンネル 1（1本めの重ね）は、8本め・9本めの重ねと共用なので、つながない
    expect(info.layerOf).toEqual({ 3: 2, 5: 4, 7: 6, 10: 8, 12: 11, 14: 13 });
    // 共用の重ねのチャンネル 1 は、シンセの音量も動かさない（ほかのパートの音まで変わってしまうため）
    expect(info.synthGainDb[1]).toBeUndefined();
    expect(info.synthGainDb[3]).toBe(-6);
    expect(info.synthGainDb[2]).toBe(-6);
  });

  it("使い回しで、重ねの音が、ほかのパートの元の音のチャンネルに入ったときも、つながない", () => {
    // ピアノ（チャンネル 0）、左右の位置がちがうリード 13本（1〜8・10〜14）、キーボード（15）。キーボードの重ねの音（ピアノの音色）は、
    // 空きが無いので、同じ音色のチャンネル＝ピアノのチャンネル 0 に入る。ピアノの音まで、キーボードの音量を通してはいけない
    const tracks = [
      tr("piano", [n("G4", 4)]),
      ...Array.from({ length: 13 }, (_, i) => tr("lead", [n("C5", 4)], { pan: (i - 6) / 7, noRestrike: true })),
      tr("keys", [n("C4", 4)], { gainDb: -6, noRestrike: true }),
    ];
    const info = scoreToMidiInfo(song(tracks, { mixRules: 2 }));
    expect(info.trackChannels[0]).toBe(0);
    expect(info.trackChannels[14]).toBe(15);
    expect(info.channelKeys[14]).toHaveLength(2); // キーボードは、元の音と重ねの音の2つの通り道を持つ
    expect(info.layerOf).toEqual({});
    expect(info.synthGainDb).toEqual({ 15: -6 }); // キーボードの元の音だけ。ピアノのチャンネル 0 は、動かさない
  });
});

// ── アンプ・エフェクターのつなぎ方（Web Audio の部品の偽物で、つなぎ方だけを見る） ──
class FakeParam { value = 0; }
class FakeNode {
  outputs: FakeNode[] = [];
  [key: string]: unknown;
  constructor(public kind: string) {
    for (const p of ["gain", "frequency", "Q", "delayTime", "threshold", "knee", "ratio", "attack", "release", "pan"]) this[p] = new FakeParam();
  }
  connect(node: FakeNode): FakeNode { this.outputs.push(node); return node; }
  disconnect(): void { this.outputs = []; }
  start(): void {}
  stop(): void {}
}
function fakeCtx(): { ctx: Record<string, unknown> & { destination: FakeNode }; created: FakeNode[] } {
  const created: FakeNode[] = [];
  const make = (kind: string) => (): FakeNode => { const node = new FakeNode(kind); created.push(node); return node; };
  const ctx = {
    sampleRate: 48000,
    currentTime: 0,
    destination: new FakeNode("destination"),
    createGain: make("gain"),
    createBiquadFilter: make("biquad"),
    createWaveShaper: make("waveshaper"),
    createDynamicsCompressor: make("compressor"),
    createStereoPanner: make("panner"),
    createDelay: make("delay"),
    createConvolver: make("convolver"),
    createOscillator: make("oscillator"),
    createBufferSource: make("source"),
    createChannelSplitter: make("splitter"),
    createChannelMerger: make("merger"),
    createBuffer: (channels: number, length: number) => ({ numberOfChannels: channels, length, getChannelData: () => new Float32Array(length) }),
  };
  return { ctx, created };
}
/** from から、つながっている先を全部たどる（枝分かれも）。 */
function reach(from: FakeNode): Set<FakeNode> {
  const seen = new Set<FakeNode>();
  const todo = [from];
  while (todo.length) {
    const cur = todo.pop()!;
    for (const next of cur.outputs) if (!seen.has(next)) { seen.add(next); todo.push(next); }
  }
  return seen;
}
/** from から出口（どこにもつながっていない部品）までの道のうち、target を通らない道があるか。 */
function canBypass(from: FakeNode, target: Set<FakeNode>, exit: FakeNode): boolean {
  const seen = new Set<FakeNode>();
  const todo = [from];
  while (todo.length) {
    const cur = todo.pop()!;
    if (cur === exit) return true;
    for (const next of cur.outputs) if (!seen.has(next) && !target.has(next)) { seen.add(next); todo.push(next); }
  }
  return false;
}

describe("ミキサーの決まり 2: 重ねの音が、元のチャンネルのエフェクターと音量を通る（AmpRack）", () => {
  // チャンネル 0＝キーボード（エレピ、音色 4）、チャンネル 1＝その重ねの音（ピアノ、音色 0）、チャンネル 2＝ほかのパート
  const PROGRAMS = { 0: 4, 1: 0, 2: 73 };
  const BOOST: Record<number, FxSpec[]> = { 0: [{ type: "boost", gain: -6 }] };
  const build = (fx: Record<number, FxSpec[]>, layerOf: Record<number, number> | undefined, dest?: (ctx: { destination: FakeNode }) => FakeNode | ((ch: number) => FakeNode), synthGainDb?: Record<number, number>) => {
    const { ctx, created } = fakeCtx();
    const out = dest ? dest(ctx) : ctx.destination;
    const rack = new AmpRack(ctx as unknown as BaseAudioContext, out as unknown as AudioNode);
    if (layerOf || synthGainDb) rack.configure(PROGRAMS, "rock", 9, {}, {}, {}, fx, { ...(layerOf ? { layerOf } : {}), ...(synthGainDb ? { synthGainDb } : {}) });
    else rack.configure(PROGRAMS, "rock", 9, {}, {}, {}, fx);
    const input = (ch: number): FakeNode => rack.input(ch) as unknown as FakeNode;
    return { ctx, created, rack, input };
  };
  /** 音量（boost）の部品: 作った部品のうち、増幅の値が 10^(-6/20) のもの。 */
  const boosts = (created: FakeNode[]): FakeNode[] => created.filter((node) => node.kind === "gain" && Math.abs((node.gain as FakeParam).value - k(-6)) < 1e-9);

  it("前の決まり（layerOf を渡さない）: 重ねの音は、音量の部品を通らずに出口へ出る", () => {
    const { ctx, created, input } = build(BOOST, undefined);
    const boost = boosts(created);
    expect(boost).toHaveLength(1);
    expect(reach(input(0)).has(boost[0])).toBe(true);
    expect(reach(input(1)).has(boost[0])).toBe(false);
    expect(reach(input(1)).has(ctx.destination)).toBe(true);
  });

  it("新しい決まり: 重ねの音は、元のチャンネルの音量の部品（同じ1つ）を必ず通って、出口へ出る", () => {
    const { ctx, created, input } = build(BOOST, { 1: 0 });
    const boost = boosts(created);
    expect(boost).toHaveLength(1); // 重ねの音のために、もう1つ作ったりしない
    expect(boost[0].outputs).toEqual([ctx.destination]); // 出口へは1回だけつなぐ（2回つなぐと、音が2倍になる）
    for (const ch of [0, 1]) {
      expect(reach(input(ch)).has(boost[0])).toBe(true);
      expect(reach(input(ch)).has(ctx.destination)).toBe(true);
      expect(canBypass(input(ch), new Set(boost), ctx.destination)).toBe(false); // 音量の部品を通らない抜け道が無い
    }
    // ほかのパートは、関係ない
    expect(reach(input(2)).has(boost[0])).toBe(false);
    expect(reach(input(2)).has(ctx.destination)).toBe(true);
  });

  it("アンプのあとのエフェクター（ディレイなど）も、重ねの音が通る", () => {
    const fx: Record<number, FxSpec[]> = { 0: [{ type: "delay", mix: 0.3 }, { type: "boost", gain: -6 }] };
    const a = build(fx, undefined);
    const delayA = a.created.filter((node) => node.kind === "delay");
    expect(delayA.length).toBeGreaterThan(0);
    expect(delayA.every((d) => reach(a.input(0)).has(d))).toBe(true);
    expect(delayA.some((d) => reach(a.input(1)).has(d))).toBe(false);
    const b = build(fx, { 1: 0 });
    const delayB = b.created.filter((node) => node.kind === "delay");
    expect(delayB).toHaveLength(delayA.length); // エフェクターは1組だけ（元の音と重ねの音を足してから通す）
    expect(delayB.every((d) => reach(b.input(1)).has(d))).toBe(true);
    expect(canBypass(b.input(1), new Set(boosts(b.created)), b.ctx.destination)).toBe(false);
    // 作った部品の種類と数は、前の決まりと同じ（つなぎ先が変わるだけ）
    expect(b.created.map((node) => node.kind)).toEqual(a.created.map((node) => node.kind));
  });

  it("アンプの前のエフェクター（pre）は、重ねの音にも、同じものを1つ作って通す", () => {
    const fx: Record<number, FxSpec[]> = { 0: [{ type: "tubescreamer", pre: true }, { type: "boost", gain: -6 }] };
    const a = build(fx, undefined);
    const shapersA = a.created.filter((node) => node.kind === "waveshaper");
    expect(shapersA.length).toBeGreaterThan(0);
    expect(shapersA.some((sh) => reach(a.input(1)).has(sh))).toBe(false);
    const b = build(fx, { 1: 0 });
    const shapersB = b.created.filter((node) => node.kind === "waveshaper");
    expect(shapersB).toHaveLength(shapersA.length * 2);
    const own = (ch: number): FakeNode[] => shapersB.filter((sh) => reach(b.input(ch)).has(sh));
    expect(own(0)).toHaveLength(shapersA.length);
    expect(own(1)).toHaveLength(shapersA.length);
    expect(own(0).some((sh) => own(1).includes(sh))).toBe(false); // 元の音と重ねの音で、別々の部品
  });

  it("元のチャンネルにエフェクターも音量も無いときは、前と同じつなぎ方（出口へ直接）", () => {
    const a = build({}, undefined);
    const b = build({}, { 1: 0 });
    expect(b.created.map((node) => node.kind)).toEqual(a.created.map((node) => node.kind));
    for (const ch of [0, 1, 2]) expect(reach(b.input(ch)).has(b.ctx.destination)).toBe(true);
  });

  it("チャンネルごとに出口がちがうとき（パート別の書き出し）、重ねの音は、元のチャンネルの出口へ出る", () => {
    const outs = Array.from({ length: 16 }, (_, ch) => new FakeNode(`out${ch}`));
    const withFx = build(BOOST, { 1: 0 }, () => (ch: number) => outs[ch]);
    expect(reach(withFx.input(1)).has(outs[0])).toBe(true);
    expect(reach(withFx.input(1)).has(outs[1])).toBe(false);
    const noFx = build({}, { 1: 0 }, () => (ch: number) => outs[ch]);
    expect(reach(noFx.input(1)).has(outs[0])).toBe(true);
    expect(reach(noFx.input(1)).has(outs[1])).toBe(false);
    const oldRule = build(BOOST, undefined, () => (ch: number) => outs[ch]);
    expect(reach(oldRule.input(1)).has(outs[1])).toBe(true);
    expect(reach(oldRule.input(1)).has(outs[0])).toBe(false);
  });

  it("おかしな指定（自分自身・ドラム・重ねの重ね・範囲の外）は、つながずに、今までどおり自分の出口へ出す", () => {
    const fx: Record<number, FxSpec[]> = { 0: [{ type: "boost", gain: -6 }], 2: [{ type: "boost", gain: -6 }], 9: [{ type: "boost", gain: -6 }] };
    for (const layerOf of [{ 1: 1 }, { 1: 9 }, { 1: 0, 0: 2 }, { 1: 99 }, { 1: -1 }] as Record<number, number>[]) {
      const outs = Array.from({ length: 16 }, (_, ch) => new FakeNode(`out${ch}`));
      const { created, input } = build(fx, layerOf, () => (ch: number) => outs[ch]);
      // チャンネル 1 の音は、ほかのチャンネルの音量の部品を通らずに、自分の出口へ出る
      const seen = reach(input(1));
      expect(seen.has(outs[1])).toBe(true);
      expect(boosts(created).some((b) => seen.has(b))).toBe(false);
      for (const node of seen) expect(outs.includes(node) || node.outputs.length > 0).toBe(true); // 行き止まりが無い
      // ほかのチャンネルも、出口へ出る（重ねの重ね { 1: 0, 0: 2 } のチャンネル 0 は、チャンネル 2 の出口へ出る）
      expect(reach(input(2)).has(outs[2])).toBe(true);
      expect(reach(input(9)).has(outs[9])).toBe(true);
      expect(reach(input(0)).has(layerOf[0] === 2 ? outs[2] : outs[0])).toBe(true);
    }
  });

  it("曲を替えたら、前の曲のつなぎ方が残らない", () => {
    const { ctx, created, rack, input } = build(BOOST, { 1: 0 });
    const first = boosts(created)[0];
    rack.configure(PROGRAMS, "rock", 9, {}, {}, {}, BOOST);
    const second = boosts(created).filter((b) => b !== first);
    expect(second).toHaveLength(1);
    expect(first.outputs).toHaveLength(0); // 前の曲の音量の部品は、外してある
    expect(reach(input(1)).has(second[0])).toBe(false);
    expect(reach(input(1)).has(first)).toBe(false);
    expect(reach(input(1)).has(ctx.destination)).toBe(true);
    expect(reach(input(0)).has(second[0])).toBe(true);
  });
});

describe("ミキサーの決まり 2: シンセの中でかけた音量を、アンプの入口でもどす（AmpRack・applySynthGain）", () => {
  const PROGRAMS = { 0: 4, 1: 0, 2: 30 }; // 0＝キーボード、1＝その重ねの音、2＝歪んだギター（アンプで歪ませる）
  const setup = (fx: Record<number, FxSpec[]>, mix: { layerOf?: Record<number, number>; synthGainDb?: Record<number, number> } | undefined) => {
    const { ctx, created } = fakeCtx();
    const rack = new AmpRack(ctx as unknown as BaseAudioContext, ctx.destination as unknown as AudioNode);
    if (mix) rack.configure(PROGRAMS, "rock", 9, {}, {}, {}, fx, mix);
    else rack.configure(PROGRAMS, "rock", 9, {}, {}, {}, fx);
    const input = (ch: number): FakeNode => rack.input(ch) as unknown as FakeNode;
    const gains = (db: number): FakeNode[] => created.filter((node) => node.kind === "gain" && Math.abs((node.gain as FakeParam).value - k(db)) < 1e-9);
    return { ctx, created, rack, input, gains };
  };

  it("音量 -6dB のチャンネル: 入口のすぐあとに +6dB の部品が1つ入り、最後に -6dB の増幅を通る（合わせて 0dB。シンセの中の -6dB だけが残る）", () => {
    const { ctx, input, gains } = setup({ 0: [{ type: "boost", gain: -6 }] }, { synthGainDb: { 0: -6 } });
    const undo = gains(6), boost = gains(-6);
    expect(undo).toHaveLength(1);
    expect(boost).toHaveLength(1);
    expect(input(0).outputs).toEqual([undo[0]]); // 入口の音は、全部、もどす部品へ入る（素通りの道が無い）
    expect(reach(undo[0]).has(boost[0])).toBe(true); // もどす部品が先、増幅があと
    expect(reach(boost[0]).has(undo[0])).toBe(false);
    expect(boost[0].outputs).toEqual([ctx.destination]);
    // 2つの部品の倍率をかけると、ちょうど 1（音量が2回かからない）
    expect((undo[0].gain as FakeParam).value * (boost[0].gain as FakeParam).value).toBeCloseTo(1, 12);
  });

  it("歪ませるアンプのチャンネル: もどす部品は、アンプ（歪み）より前に入る（アンプに入る音の大きさが、前の決まりと同じ）", () => {
    const { input, created, gains } = setup({ 2: [{ type: "boost", gain: -6 }] }, { synthGainDb: { 2: -6 } });
    const undo = gains(6);
    expect(undo).toHaveLength(1);
    expect(input(2).outputs).toEqual([undo[0]]);
    const shapers = created.filter((node) => node.kind === "waveshaper");
    expect(shapers.length).toBeGreaterThan(0);
    expect(shapers.every((sh) => reach(undo[0]).has(sh))).toBe(true);
    expect(shapers.some((sh) => reach(sh).has(undo[0]))).toBe(false);
  });

  it("アンプの前のエフェクター（pre）よりも前に入る", () => {
    const { input, created, gains } = setup({ 0: [{ type: "tubescreamer", pre: true }, { type: "boost", gain: -6 }] }, { synthGainDb: { 0: -6 } });
    const undo = gains(6);
    expect(undo).toHaveLength(1);
    expect(input(0).outputs).toEqual([undo[0]]);
    // このチャンネルの歪みの部品（pre のエフェクターのもの）は、もどす部品のあとにある
    const shapers = created.filter((node) => node.kind === "waveshaper" && reach(input(0)).has(node));
    expect(shapers.length).toBeGreaterThan(0);
    expect(shapers.every((sh) => reach(undo[0]).has(sh))).toBe(true);
    expect(shapers.some((sh) => reach(sh).has(undo[0]))).toBe(false);
  });

  it("重ねの音のチャンネルにも、自分のもどす部品が入り、増幅は、元のチャンネルの1つを一緒に通る", () => {
    const { ctx, input, gains } = setup({ 0: [{ type: "boost", gain: -6 }] }, { layerOf: { 1: 0 }, synthGainDb: { 0: -6, 1: -6 } });
    const undo = gains(6), boost = gains(-6);
    expect(undo).toHaveLength(2);
    expect(boost).toHaveLength(1);
    expect(input(0).outputs).toHaveLength(1);
    expect(input(1).outputs).toHaveLength(1);
    expect(input(0).outputs[0]).not.toBe(input(1).outputs[0]);
    expect(undo).toContain(input(0).outputs[0]);
    expect(undo).toContain(input(1).outputs[0]);
    for (const ch of [0, 1]) expect(canBypass(input(ch), new Set(boost), ctx.destination)).toBe(false);
  });

  it("0dB・書いていないチャンネル・数でない値には、もどす部品を入れない（前の決まりと同じ部品の並び）", () => {
    const plain = setup({ 0: [{ type: "boost", gain: -6 }] }, undefined);
    for (const synthGainDb of [{}, { 0: 0 }, { 0: Number.NaN }, { 1: 0, 2: 0 }] as Record<number, number>[]) {
      const same = setup({ 0: [{ type: "boost", gain: -6 }] }, { synthGainDb });
      expect(same.created.map((node) => node.kind)).toEqual(plain.created.map((node) => node.kind));
      expect(same.created.map((node) => (node.gain as FakeParam).value)).toEqual(plain.created.map((node) => (node.gain as FakeParam).value));
    }
  });

  it("曲を替えたら、前の曲のもどす部品は外れる", () => {
    const { ctx, rack, input, gains } = setup({ 0: [{ type: "boost", gain: -6 }] }, { synthGainDb: { 0: -6 } });
    const undo = gains(6)[0];
    rack.configure(PROGRAMS, "rock", 9, {}, {}, {}, { 0: [{ type: "boost", gain: -6 }] });
    expect(undo.outputs).toHaveLength(0);
    expect(input(0).outputs).not.toContain(undo);
    expect(reach(input(0)).has(ctx.destination)).toBe(true);
    expect(gains(6)).toHaveLength(1); // 新しく作っていない（前の曲の1つだけ）
  });

  it("applySynthGain: 16 チャンネル全部に書く。dB を倍率にして、書いていないチャンネルは 1（前の曲の値を残さない）", () => {
    const calls: [number, string, number][] = [];
    const synth = { midiChannels: Array.from({ length: 16 }, (_, ch) => ({ setSystemParameter: (p: "gain", v: number) => { calls.push([ch, p, v]); } })) };
    applySynthGain(synth, { 0: -6, 3: 12, 9: -12, 5: 0, 7: Number.NaN });
    expect(calls).toHaveLength(16);
    expect(calls.map((c) => c[0])).toEqual(Array.from({ length: 16 }, (_, ch) => ch));
    expect(calls.every((c) => c[1] === "gain")).toBe(true);
    const value = (ch: number): number => calls[ch][2];
    expect(value(0)).toBeCloseTo(k(-6), 12);
    expect(value(3)).toBeCloseTo(k(12), 12);
    expect(value(9)).toBeCloseTo(k(-12), 12);
    for (const ch of [1, 2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15]) expect(value(ch)).toBe(1);
    // 次の曲（音量を書いていない曲）では、全部 1 にもどる
    calls.length = 0;
    applySynthGain(synth, {});
    expect(calls.map((c) => c[2])).toEqual(Array.from({ length: 16 }, () => 1));
  });

  it("applySynthGain: チャンネルが 16 より少ないシンセでも、止まらない", () => {
    const calls: number[] = [];
    applySynthGain({ midiChannels: [{ setSystemParameter: (_p: "gain", v: number) => { calls.push(v); } }] }, { 0: -6, 5: -6 });
    expect(calls).toHaveLength(1);
    expect(calls[0]).toBeCloseTo(k(-6), 12);
  });

  it("曲から出した値をそのまま渡すと、シンセの倍率 × 入口でもどす倍率 が、どのチャンネルでも 1 になる", () => {
    const info = scoreToMidiInfo(song(BAND, { mixRules: 2 }));
    const synthValue = new Map<number, number>();
    applySynthGain({ midiChannels: Array.from({ length: 16 }, (_, ch) => ({ setSystemParameter: (_p: "gain", v: number) => { synthValue.set(ch, v); } })) }, info.synthGainDb);
    const { ctx, created } = fakeCtx();
    const rack = new AmpRack(ctx as unknown as BaseAudioContext, ctx.destination as unknown as AudioNode);
    rack.configure(info.programs, "rock", 9, info.amps, {}, {}, info.fx, { layerOf: info.layerOf, synthGainDb: info.synthGainDb });
    expect(created.length).toBeGreaterThan(0);
    for (let ch = 0; ch < 16; ch++) {
      const first = (rack.input(ch) as unknown as FakeNode).outputs[0];
      const db = info.synthGainDb[ch];
      if (db === undefined) {
        expect(synthValue.get(ch)).toBe(1);
        continue;
      }
      expect((rack.input(ch) as unknown as FakeNode).outputs).toHaveLength(1);
      expect(first.kind).toBe("gain");
      expect(synthValue.get(ch)! * (first.gain as FakeParam).value).toBeCloseTo(1, 12);
    }
  });
});

describe("ミキサーの決まりを入れたら、音が変わるか（mixRulesChange）", () => {
  it("音量もエフェクターも書いていない曲は、入れても変わらない", () => {
    const plain = BAND.map((t) => { const { gainDb: _g, fx: _f, ...rest } = t; return rest as Track; });
    expect(mixRulesChange(song(plain))).toEqual({ sends: 0, layers: 0 });
  });

  it("残響の量が変わる通り道の数（音量を動かしてあるチャンネル）と、エフェクター・音量を新しく通る重ねの音の数を返す", () => {
    const c = mixRulesChange(song(BAND));
    // 残響の量が変わる: リード・キーボード・パッド・ベース・ピアノ（5）＋ 重ねの音 3 ＋ ドラム 1
    expect(c.sends).toBe(9);
    // 重ねの音: キーボード・パッド・ベース
    expect(c.layers).toBe(3);
  });

  it("エフェクターだけのベースは、残響は変わらないが、重ねの音がエフェクターを通るようになる", () => {
    expect(mixRulesChange(song([tr("bass", [n("C2", 4)], { fx: [{ type: "compressor" }] })]))).toEqual({ sends: 0, layers: 1 });
    expect(mixRulesChange(song([tr("lead", [n("C5", 4)], { fx: [{ type: "chorus" }] })]))).toEqual({ sends: 0, layers: 0 });
  });

  it("もう入っている曲（mixRules: 2）でも、入れる前とくらべた数を返す", () => {
    expect(mixRulesChange(song(BAND, { mixRules: 2 }))).toEqual(mixRulesChange(song(BAND)));
  });
});

describe("AIソングの mixRules", () => {
  const base = { title: "決まり", description: "テスト", bpm: 120, beats: 4, chords: "C G Am F", barsPerChord: 1, repeats: 1, autoAccompaniment: false, feel: "rock", tone: "rock" } as const;
  const parts = [{ instrument: "keys", role: "和音", volume: 0.15, gainDb: -6, notes: "C4:16" }];

  it("mixRules: 2 と書くと、曲（Score）に伝わる。書かない・1 は、伝えない（前の決まり）", () => {
    expect(aiSongToScore({ ...base, parts, mixRules: 2 }).score.mixRules).toBe(2);
    expect(aiSongToScore({ ...base, parts }).score.mixRules).toBeUndefined();
    expect(aiSongToScore({ ...base, parts, mixRules: 1 }).score.mixRules).toBeUndefined();
    expect(aiSongToScore({ ...base, parts, mixRules: 2 }).warnings.join("")).not.toContain("mixRules");
  });

  it("実楽器版にしても、決まりは残る", () => {
    const { score } = aiSongToScore({ ...base, parts, mixRules: 2 });
    expect(realEdition(score).mixRules).toBe(2);
    const info = scoreToMidiInfo(realEdition(score));
    expect(Object.keys(info.layerOf).length).toBe(1);
  });
});

describe("曲の終わりの「書いていない音」", () => {
  it("fitToLength: 3連符の端数は、音ではなく休みで埋める", () => {
    // 3連符（0.333333拍）を 192個＝64拍ぶん。小数6けたに丸めてあるので、足すと 63.999936拍にしかならない
    const triplets: NoteEvent[] = Array.from({ length: 192 }, (_, i) => n(i % 3 === 0 ? "C4" : i % 3 === 1 ? "E4" : "G4", 0.333333));
    const out = fitToLength(triplets, 64);
    const total = out.reduce((a, e) => a + e.durationBeats, 0);
    expect(Math.abs(total - 64)).toBeLessThan(1e-5);
    expect(out.slice(0, 192)).toEqual(triplets); // 書いた音は、そのまま
    expect(out).toHaveLength(193);
    expect(out[192].note).toBe(REST); // 端数（0.000064拍）は休み。前は、型のはじめの音（C4）だった
    expect(out[192].durationBeats).toBeLessThan(1 / 480);
  });

  it("fitToLength: 1ティック以上の残りは、今までどおり、型をくり返して埋める（音を切りつめる）", () => {
    const pattern = [n("C4", 1), n("E4", 1), n("G4", 1)];
    const out = fitToLength(pattern, 4.5);
    expect(out.map((e) => [e.note, e.durationBeats])).toEqual([["C4", 1], ["E4", 1], ["G4", 1], ["C4", 1], ["E4", 0.5]]);
    // 残りがちょうど1ティック（1/480拍）のときは、音のまま（1ティックぶんは鳴らせる）
    const tick = fitToLength([n("C4", 1)], 1 + 1 / 480);
    expect(tick[1].note).toBe("C4");
    // 型のその場所が、もともと休みなら、休みのまま
    const rest = fitToLength(Array.from({ length: 30 }, (_, i) => n(i % 3 === 0 ? REST : "C4", 0.333333)), 10);
    expect(rest).toHaveLength(31);
    expect(rest[30].note).toBe(REST);
    // 残りが 0.000001拍より短いときは、何も足さない（今までどおり）
    expect(fitToLength([n("C4", 0.333333), n("C4", 0.333333), n("C4", 0.333333)], 1)).toHaveLength(3);
  });

  it("MIDI: 曲の終わりの時刻か、それより後ろに始まる音は、書かない", () => {
    // 2つめのトラックは、4拍のあとに、0.0001拍の音（計算の端数）が付いている。曲の終わりは 1920 ティック
    const s = song([tr("piano", [n("C4", 4)]), tr("strings", [n("E4", 4), n("G4", 0.0001)])]);
    const { list, end } = midiEvents(scoreToMidi(s));
    expect(end).toBe(4 * PPQ);
    const ons = list.filter((e) => e.kind === 0x90 && e.d2 > 0);
    expect(ons.map((e) => e.d1).sort()).toEqual([60, 64]);
    expect(ons.every((e) => e.tick < 4 * PPQ)).toBe(true);
    // 鳴らした音は、全部止まる
    const offs = list.filter((e) => e.kind === 0x80 || (e.kind === 0x90 && e.d2 === 0));
    expect(offs.map((e) => e.d1).sort()).toEqual([60, 64]);
  });

  it("MIDI: 曲のいちばん終わりにある、1ティックより短い音は、ゆらぎで少し前へずれても、書かない", () => {
    // human（ゆらぎ）があると、音の時刻が数ティック前後にずれる。端数の音は、ずれても書かない
    for (const seedPan of [0, 0.1, 0.2, 0.3, 0.4, 0.5]) {
      const s = song([tr("piano", [n("C4", 8)], { human: 1 }), tr("strings", [n("E4", 7.99994), n("G4", 0.00006)], { human: 1, pan: seedPan })], { human: 1 });
      const ons = midiEvents(scoreToMidi(s)).list.filter((e) => e.kind === 0x90 && e.d2 > 0);
      expect(ons.map((e) => e.d1)).not.toContain(67);
    }
  });

  it("MIDI: 後ろへずらしたパート（push）の最後の短い音が、曲の終わりを越えるときは、書かない（前は、止まらない音になっていた）", () => {
    // push: 0.06拍＝29 ティック後ろへ。最後の 0.05拍（24 ティック）の音は、1896 ＋ 29 ＝ 1925 で、曲の終わり（1920）を越える
    const late = song([tr("piano", [n("C4", 4)]), tr("strings", [n("G4", 3.95), n("B4", 0.05)], { push: 0.06 })]);
    const { list, end } = midiEvents(scoreToMidi(late));
    expect(end).toBe(4 * PPQ);
    const ons = list.filter((e) => e.kind === 0x90 && e.d2 > 0);
    expect(ons.map((e) => e.d1).sort()).toEqual([60, 67]);
    expect(ons.every((e) => e.tick < 4 * PPQ)).toBe(true);
    // ちょうど曲の終わりの時刻（1896 ＋ 24 ＝ 1920）に来る音も、書かない（鳴る時間が無い）
    const atEnd = song([tr("piano", [n("C4", 4)]), tr("strings", [n("G4", 3.95), n("B4", 0.05)], { push: 0.05 })]);
    expect(midiEvents(scoreToMidi(atEnd)).list.filter((e) => e.kind === 0x90 && e.d2 > 0).map((e) => e.d1).sort()).toEqual([60, 67]);
    // 1ティックでも手前（1896 ＋ 23 ＝ 1919）なら、鳴る
    const justBefore = song([tr("piano", [n("C4", 4)]), tr("strings", [n("G4", 3.95), n("B4", 0.05)], { push: 23 / 480 })]);
    expect(midiEvents(scoreToMidi(justBefore)).list.filter((e) => e.kind === 0x90 && e.d2 > 0).map((e) => e.d1).sort()).toEqual([60, 67, 71]);
    // ずらさなければ、最後の音も鳴る
    const onTime = song([tr("piano", [n("C4", 4)]), tr("strings", [n("G4", 3.95), n("B4", 0.05)])]);
    expect(midiEvents(scoreToMidi(onTime)).list.filter((e) => e.kind === 0x90 && e.d2 > 0).map((e) => e.d1).sort()).toEqual([60, 67, 71]);
  });

  it("MIDI: 前へずらしたパート（push がマイナス）でも、曲のいちばん終わりにある、1ティックより短い音は、書かない", () => {
    // push: -0.02拍＝10 ティック前へ。端数の音（0.00006拍）は 1910 ティックに来るが、書いた音ではないので鳴らさない
    const early = song([tr("piano", [n("C4", 4)]), tr("strings", [n("G4", 3.99994), n("B4", 0.00006)], { push: -0.02 })]);
    const ons = midiEvents(scoreToMidi(early)).list.filter((e) => e.kind === 0x90 && e.d2 > 0);
    expect(ons.map((e) => e.d1).sort()).toEqual([60, 67]);
  });

  it("MIDI: 曲の途中にある、1ティックより短い音は、今までどおり書く（直す前のエンジンと同じ MIDI）", () => {
    const mid = song([tr("piano", [n("C4", 4)]), tr("strings", [n("G4", 2), n("B4", 0.0005), n("D5", 1.9995)])]);
    const ons = midiEvents(scoreToMidi(mid)).list.filter((e) => e.kind === 0x90 && e.d2 > 0);
    expect(ons.map((e) => e.d1).sort()).toEqual([60, 67, 71, 74]);
    expect(fingerprint(scoreToMidi(mid))).toBe("e7c1b76723cecbef");
  });

  it("MIDI: ふつうの最後の音は、そのまま（直す前のエンジンと同じ MIDI）", () => {
    // 最後の1拍・最後の 0.25拍・最後の 0.01拍（4.8 ティック）の音。どれも、1ティックより長いので、鳴る
    const s = song([tr("piano", [n("C4", 3), n("E4", 1)]), tr("strings", [n("G4", 3.75), n("B4", 0.25)]), tr("lead", [n(REST, 3.99), n("D5", 0.01)], { noRestrike: true })]);
    const { list } = midiEvents(scoreToMidi(s));
    const on = (pitch: number): number => list.find((e) => e.kind === 0x90 && e.d2 > 0 && e.d1 === pitch)?.tick ?? -1;
    const off = (pitch: number): number => list.find((e) => (e.kind === 0x80 || (e.kind === 0x90 && e.d2 === 0)) && e.d1 === pitch)?.tick ?? -1;
    expect(on(64)).toBe(3 * PPQ);
    expect(on(71)).toBe(3.75 * PPQ);
    expect(on(74)).toBe(Math.round(3.99 * PPQ));
    for (const pitch of [64, 71, 74]) {
      expect(off(pitch)).toBeGreaterThan(on(pitch));
      expect(off(pitch)).toBeLessThanOrEqual(4 * PPQ);
    }
    // 指紋は、直す前のエンジン（961f4927）で、同じ曲から作った MIDI のもの
    expect(fingerprint(scoreToMidi(s))).toBe("6273e0d6f92c6392");
  });

  it("AIソング: 3連符のパートを曲の長さまでくり返しても、曲の終わりに余分な音が出ない", () => {
    const base = { title: "3連符", description: "テスト", bpm: 120, beats: 4, chords: "C G Am F", barsPerChord: 2, repeats: 2, autoAccompaniment: false, feel: "rock", tone: "rock" } as const;
    // 1拍を3つに割った音（:0.333333）を、1小節ぶんだけ書く → 16小節ぶんにくり返される
    const bar = Array.from({ length: 12 }, (_, i) => `${["C4", "E4", "G4"][i % 3]}:0.333333`).join(" ");
    const { score } = aiSongToScore({ ...base, parts: [{ instrument: "piano", role: "和音", volume: 0.15, notes: bar }, { instrument: "strings", role: "のばす音", volume: 0.15, notes: "C4:64" }] });
    const total = Math.max(...score.tracks.map((t) => t.notes.reduce((a, e) => a + e.durationBeats, 0)));
    const endTick = Math.round(total * PPQ);
    expect(endTick).toBe(64 * PPQ);
    const piano = score.tracks[0];
    const sounding = piano.notes.filter((e) => e.note !== REST);
    expect(sounding).toHaveLength(192); // 12 × 16小節。前は 193（終わりに C4 が1つ多かった）
    const { list, end } = midiEvents(scoreToMidi({ ...score, loop: false }));
    expect(end).toBe(endTick);
    const ons = list.filter((e) => e.kind === 0x90 && e.d2 > 0);
    expect(ons.every((e) => e.tick < endTick)).toBe(true);
    // チャンネル・高さごとに、鳴らした数と止めた数が同じ
    const count = new Map<string, number>();
    for (const e of list) {
      if (e.kind === 0x90 && e.d2 > 0) count.set(`${e.ch}:${e.d1}`, (count.get(`${e.ch}:${e.d1}`) ?? 0) + 1);
      else if (e.kind === 0x80 || (e.kind === 0x90 && e.d2 === 0)) count.set(`${e.ch}:${e.d1}`, (count.get(`${e.ch}:${e.d1}`) ?? 0) - 1);
    }
    expect([...count.values()].every((v) => v === 0)).toBe(true);
  });
});
