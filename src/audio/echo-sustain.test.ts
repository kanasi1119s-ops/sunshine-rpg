import { describe, expect, it } from "vitest";
import { aiSongToScore } from "./ai-song";
import "./archive-songs";
import { allEntries, getTrackEdition } from "./catalog";
import { channelGroups, scoreToMidi, scoreToMidiInfo } from "./midi-export";
import type { NoteEvent, Score, Track } from "./score";
import "./user-songs";

/**
 * 自動のエコー（リード・リードギター・キーボード・ベル・カウベル・エコーギター）が、のばしている音を止めないこと（2026-12-23）。
 *
 * エコーは、元の音と同じチャンネル・同じ高さで鳴らす。シンセ（SpessaSynth）は、同じ高さの音がいくつも鳴っているとき、止める合図（ノートオフ）が
 * 来るたびに「先に鳴らした音」から順に1つずつ止める。だから、エコーを止める合図が来ると、先に鳴っている元の音のほうが止まっていた。
 * 1つめのエコーは 0.75拍あとに鳴って 1.75拍で止まるので、1.75拍より長い音は、必ず 1.75拍で消えていた。
 * 直し方: エコーを止める合図が「のばしている元の音（1.75拍より長い音）」を止めてしまうときは、その合図を、元の音の終わりまで待たせる。
 * 変えていないこと: エコーを鳴らす合図・強さ・時刻。元の音を止める合図。1.75拍以下の音だけの所。
 *
 * ここでは、シンセと同じ順番（先に鳴らした音から止める）で MIDI を読み、音が1つずつ、いつからいつまで鳴るかを確かめる。
 */

const PPQ = 480;
const beats = (n: number): number => Math.round(n * PPQ);

interface MidiEv { tick: number; ch: number; kind: number; d1: number; d2: number }
function midiEvents(bytes: Uint8Array): MidiEv[] {
  const out: MidiEv[] = [];
  const dv = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  let pos = 14;
  for (let t = 0; t < dv.getUint16(10); t++) {
    const len = dv.getUint32(pos + 4);
    let p = pos + 8;
    const end = p + len;
    let tick = 0;
    while (p < end) {
      let delta = 0, b: number;
      do { b = bytes[p++]; delta = (delta << 7) | (b & 0x7f); } while (b & 0x80);
      tick += delta;
      if (bytes[p] === 0xff) { p += 3 + bytes[p + 2]; continue; }
      const status = bytes[p++];
      const kind = status & 0xf0;
      if (kind === 0xc0) { p++; continue; }
      out.push({ tick, ch: status & 0x0f, kind, d1: bytes[p], d2: bytes[p + 1] });
      p += 2;
    }
    pos = end;
  }
  return out;
}

const C5 = 72, E5 = 76;
const n = (note: string, durationBeats: number): NoteEvent => ({ note, durationBeats });
/** human: 0 で、タイミングと長さのゆらぎを止める（時刻をぴったり確かめるため）。 */
const tr = (instrument: Track["instrument"], notes: NoteEvent[], extra: Partial<Track> = {}): Track => ({ waveform: "sawtooth", instrument, volume: 0.15, human: 0, notes, ...extra });
const song = (...tracks: Track[]): Score => ({ tempoBpm: 120, loop: false, tracks });
/** MIDI の全バイトの指紋（FNV-1a を2通りの種で。合わせて 64 ビット）。 */
function fingerprint(bytes: Uint8Array): string {
  let a = 0x811c9dc5, b = 0x01000193 ^ bytes.length;
  for (let i = 0; i < bytes.length; i++) {
    a = Math.imul(a ^ bytes[i], 0x01000193) >>> 0;
    b = Math.imul(b ^ bytes[i] ^ (i & 0xff), 0x85ebca6b) >>> 0;
  }
  return a.toString(16).padStart(8, "0") + b.toString(16).padStart(8, "0");
}
const sha = (score: Score): string => fingerprint(scoreToMidi(score));

/** 鳴った音1つ: いつ鳴らして（on）、いつ止まったか（off。止まらなければ -1）、強さ（vel）。 */
interface Voice { on: number; off: number; vel: number }
/**
 * シンセ（SpessaSynth）と同じ読み方で、あるチャンネル・ある高さの音が、いつからいつまで鳴るかを出す。
 * 止める合図が来るたびに、まだ止まっていない音のうち「いちばん先に鳴らした音」を1つ止める（鳴っている音がなければ、何もしない）。
 */
function voicesOf(bytes: Uint8Array, ch: number, pitch: number): Voice[] {
  const voices: Voice[] = [];
  let oldest = 0;
  for (const e of midiEvents(bytes)) {
    if (e.ch !== ch || e.d1 !== pitch) continue;
    if (e.kind === 0x90 && e.d2 > 0) voices.push({ on: e.tick, off: -1, vel: e.d2 });
    else if ((e.kind === 0x80 || e.kind === 0x90) && oldest < voices.length) voices[oldest++].off = e.tick;
  }
  return voices;
}
/** 1本めのトラックのチャンネルで、ある高さの音が、いつからいつまで鳴るか（[鳴らす, 止まる] の並び）と、止める合図の時刻。 */
function keyEvents(score: Score, pitch: number): { spans: [number, number][]; vels: number[]; offs: number[] } {
  const info = scoreToMidiInfo(score);
  const ch = info.trackChannels[0];
  const voices = voicesOf(info.midi, ch, pitch);
  const offs = midiEvents(info.midi).filter((e) => e.ch === ch && e.d1 === pitch && (e.kind === 0x80 || (e.kind === 0x90 && e.d2 === 0))).map((e) => e.tick);
  return { spans: voices.map((v) => [v.on, v.off]), vels: voices.map((v) => v.vel), offs };
}
/** 音が出しっぱなしにならない: どのチャンネル・どの高さも、鳴らした音が全部、あとで止まる。 */
function noStuckNotes(score: Score): boolean {
  const bytes = scoreToMidi(score);
  const keys = new Set(midiEvents(bytes).filter((e) => e.kind === 0x90 && e.d2 > 0).map((e) => `${e.ch}:${e.d1}`));
  for (const k of keys) {
    const [ch, pitch] = k.split(":").map(Number);
    if (voicesOf(bytes, ch, pitch).some((v) => v.off < v.on)) return false;
  }
  return true;
}

describe("自動のエコーが、のばしている音を止めない", () => {
  const END4 = Math.round(4 * PPQ * 0.97); // 4拍の音の終わり（長さは 0.97 倍）
  it("4拍のリード: 元の音が、書いた長さ（4拍）まで鳴る。エコーの音は、今までどおり 0.75拍・1.5拍で鳴り、元の音と一緒に止まる", () => {
    const s = song(tr("lead", [n("C5", 4), n("R", 4)]));
    const { spans, vels } = keyEvents(s, C5);
    expect(spans).toEqual([[0, END4], [beats(0.75), END4], [beats(1.5), END4]]);
    // エコーの強さは、元の 0.42 倍・0.22 倍のまま
    expect(vels[1]).toBe(Math.max(14, Math.round(vels[0] * 0.42)));
    expect(vels[2]).toBe(Math.max(14, Math.round(vels[0] * 0.22)));
    expect(noStuckNotes(s)).toBe(true);
    expect(scoreToMidiInfo(s).echoOffsHeld).toBe(2);
    // 直す前（echoCut: true）は、元の音が 1.75拍で止まり、エコーの音だけが残っていた
    expect(keyEvents({ ...s, echoCut: true }, C5).spans).toEqual([[0, beats(1.75)], [beats(0.75), beats(2.5)], [beats(1.5), END4]]);
  });
  it("リードギター・キーボード・ベル・カウベルも同じ（4拍の元の音が、4拍まで鳴る）", () => {
    for (const inst of ["leadGuitar", "keys", "bell", "cowbell"] as const) {
      const s = song(tr(inst, [n("C5", 4), n("R", 4)]));
      const { spans } = keyEvents(s, C5);
      expect(spans, inst).toEqual([[0, END4], [beats(0.75), END4], [beats(1.5), END4]]);
      expect(noStuckNotes(s), inst).toBe(true);
      expect(keyEvents({ ...s, echoCut: true }, C5).spans[0], inst).toEqual([0, beats(1.75)]);
    }
  });
  it("エコーギター（1拍・2拍・3拍あとのエコー）も、4拍の音を2拍で止めない", () => {
    const s = song(tr("echoGuitar", [n("C5", 4), n("R", 4)]));
    const { spans } = keyEvents(s, C5);
    // 3つめのエコー（3拍〜4拍）は、元の音が終わったあとに、自分の合図で止まる
    expect(spans).toEqual([[0, END4], [beats(1), END4], [beats(2), END4], [beats(3), beats(4)]]);
    expect(noStuckNotes(s)).toBe(true);
    expect(keyEvents({ ...s, echoCut: true }, C5).spans[0]).toEqual([0, beats(2)]);
  });
  it("2.2拍の音（1.75拍より長く、2.5拍より短い）: 1.75拍の合図だけを待たせる。2つめのエコーは、自分の合図（2.5拍）で止まる", () => {
    const s = song(tr("lead", [n("C5", 2.2), n("R", 4)]));
    const end = Math.round(2.2 * PPQ * 0.97);
    expect(keyEvents(s, C5).spans).toEqual([[0, end], [beats(0.75), end], [beats(1.5), beats(2.5)]]);
    expect(scoreToMidiInfo(s).echoOffsHeld).toBe(1);
  });
  it("前に弾いた同じ高さの短い音のエコーも、あとの長い音を止めない", () => {
    // ド（半拍）→ 半拍休み → ド（4拍）。前のドの2つめのエコー（1.5拍〜）を止める合図（1.98拍）が、あとのドを止めていた
    const s = song(tr("lead", [n("C5", 0.5), n("R", 0.5), n("C5", 4), n("R", 4)]));
    const short = Math.round(0.5 * PPQ * 0.97), longOn = beats(1), longOff = beats(1) + END4;
    const { spans } = keyEvents(s, C5);
    expect(spans).toEqual([
      [0, short],                                  // 前のド
      [beats(0.75), beats(0.75) + short],          // 前のドの1つめのエコー: あとのドより先に鳴っているので、自分の合図で止まる（今までどおり）
      [longOn, longOff],                           // あとのド: 書いた長さまで鳴る
      [beats(1.5), longOff],                       // 前のドの2つめのエコー: あとのドと一緒に止まる
      [longOn + beats(0.75), longOff],             // あとのドのエコー
      [longOn + beats(1.5), longOff],
    ]);
    expect(scoreToMidiInfo(s).echoOffsHeld).toBe(3);
    expect(noStuckNotes(s)).toBe(true);
    // 直す前は、あとのドが、前のドの2つめのエコーの合図（1.5拍＋半拍）で止まっていた
    expect(keyEvents({ ...s, echoCut: true }, C5).spans[2]).toEqual([longOn, beats(1.5) + short]);
  });
  it("同じ通り道の別のトラックが、同じ高さをのばしているときも、止めない", () => {
    // 2本のリード（同じ楽器・同じ左右＝同じチャンネル）。1本めは、はじめに8分音符のド。2本めは、1拍めから同じドを4拍のばす
    const a = tr("lead", [n("C5", 0.5), n("R", 7.5)]);
    const b = tr("lead", [n("R", 1), n("C5", 4), n("R", 3)], { noRestrike: true });
    const s = song(a, b);
    const info = scoreToMidiInfo(s);
    expect(info.trackChannels[0]).toBe(info.trackChannels[1]);
    const short = Math.round(0.5 * PPQ * 0.97), longOn = beats(1), longOff = beats(1) + END4;
    expect(keyEvents(s, C5).spans).toEqual([[0, short], [beats(0.75), beats(0.75) + short], [longOn, longOff], [beats(1.5), longOff]]);
    expect(info.echoOffsHeld).toBe(1);
    expect(noStuckNotes(s)).toBe(true);
  });
  it("同じ高さの長い音が2つ重なる（同じ通り道の2本のリード）: 先の音の終わりで、あとの音まで止めない", () => {
    // 1本めは、ドを4拍。2本めは、半拍おくれて同じドを6拍。どちらもエコーが付く。
    // 先の音（1本め）が終わる時刻に、待たせていたエコーの合図が4つ集まる。ここで数えるのは「元の音を止める合図」が先。
    // 残ったいちばん古い音が、まだのばしている2本めの音なので、エコーの合図は、2本めの音の終わりまで、もう一度待たせる
    const a = tr("lead", [n("C5", 4), n("R", 4)]);
    const b = tr("lead", [n("R", 0.5), n("C5", 6), n("R", 1.5)]);
    const s = song(a, b);
    const info = scoreToMidiInfo(s);
    expect(info.trackChannels[0]).toBe(info.trackChannels[1]);
    const end2 = beats(0.5) + Math.round(6 * PPQ * 0.97);
    expect(keyEvents(s, C5).spans).toEqual([
      [0, END4],                 // 1本めのド: 4拍まで
      [beats(0.5), end2],        // 2本めのド: 6拍まで（先の音の終わりでは、止まらない）
      [beats(0.75), end2],       // エコーの音は、2本めのドと一緒に止まる
      [beats(1.25), end2],
      [beats(1.5), end2],
      [beats(2), end2],
    ]);
    expect(info.echoOffsHeld).toBe(4);
    expect(noStuckNotes(s)).toBe(true);
    // 直す前は、1本めが 1.75拍、2本めが（鳴らしてから）1.75拍で止まっていた
    const old = keyEvents({ ...s, echoCut: true }, C5).spans;
    expect(old[0]).toEqual([0, beats(1.75)]);
    expect(old[1]).toEqual([beats(0.5), beats(2.25)]);
  });
  it("同じ時刻に、元の音を止める合図と、エコーを止める合図が重なる: 元の音の合図を先に数えて、のばしている音を止めない", () => {
    // 3本のリード（同じ通り道）。1本め: はじめに8分音符のド（エコーが付く。2つめのエコーは 1.5拍〜、止める合図は 953）。
    // 2本め: 1.6拍めから、同じドを4拍のばす。3本め: 2つめのエコーが止まるのと同じ時刻（953）に終わる、短いド。
    // 953 に来る合図は2つ（3本めの音を止める合図・エコーを止める合図）。鳴っている音は、古い順に「2つめのエコー・2本めの長い音・3本めの短い音」。
    // 元の音の合図を先に数えると、いちばん古い「2つめのエコー」が止まり、エコーの合図は、長い音の終わりまで待つ。長い音は、書いた長さまで鳴る
    const a = tr("lead", [n("C5", 0.5), n("R", 7.5)]);
    const b = tr("lead", [n("R", 1.6), n("C5", 4), n("R", 2.4)], { noRestrike: true });
    const c = tr("lead", [n("R", 1.74375), n("C5", 0.25), n("R", 6.00625)], { noRestrike: true });
    const s = song(a, b, c);
    const info = scoreToMidiInfo(s);
    expect(info.trackChannels[1]).toBe(info.trackChannels[0]);
    expect(info.trackChannels[2]).toBe(info.trackChannels[0]);
    const short = Math.round(0.5 * PPQ * 0.97), longOn = beats(1.6), longOff = beats(1.6) + END4;
    const cOn = beats(1.74375), cOff = cOn + Math.round(0.25 * PPQ * 0.97);
    expect(cOff).toBe(beats(1.5) + short); // 3本めの音の終わりと、2つめのエコーを止める合図が、同じ時刻
    const { spans, offs } = keyEvents(s, C5);
    expect(spans).toEqual([
      [0, short],                            // 1本めのド
      [beats(0.75), beats(0.75) + short],    // 1つめのエコー
      [beats(1.5), cOff],                    // 2つめのエコー: 自分の長さで止まる
      [longOn, longOff],                     // 2本めの長い音: 書いた長さまで鳴る
      [cOn, longOff],                        // 3本めの短い音: 長い音の終わりに止まる（同じ高さが重なる所は、エコーがなくても、先に鳴らした音から止まる）
    ]);
    // 動いたのは、エコーを止める合図1つだけ
    expect(offs).toEqual([short, beats(0.75) + short, cOff, longOff, longOff]);
    expect(info.echoOffsHeld).toBe(1);
    expect(noStuckNotes(s)).toBe(true);
  });
});

describe("待たせるのは「エコーを止める合図」だけ", () => {
  it("元の音を止める合図は、動かさない（同じ通り道の別のトラックが、長い音の最中に同じ高さの短い音を弾く曲は、直す前と同じ MIDI）", () => {
    // 2本のリード（同じチャンネル）。2本めが、ドを4拍のばす。1本めが、その最中（1拍め）に、同じドを8分音符で弾く。
    // シンセは先に鳴らした音から止めるので、1本めの短い音の終わりで、2本めの長い音が止まる。これはエコーのせいではないので、今までのまま
    const a = tr("lead", [n("R", 1), n("C5", 0.5), n("R", 6.5)]);
    const b = tr("lead", [n("C5", 4), n("R", 4)], { noRestrike: true });
    const s = song(a, b);
    const { offs } = keyEvents(s, C5);
    const short = Math.round(0.5 * PPQ * 0.97);
    expect(offs).toEqual([beats(1) + short, beats(1.75) + short, beats(2.5) + short, Math.round(4 * PPQ * 0.97)]);
    expect(scoreToMidiInfo(s).echoOffsHeld).toBe(0);
    expect(sha(s)).toBe(sha({ ...s, echoCut: true }));
    expect(noStuckNotes(s)).toBe(true);
  });
});

describe("変えていない所（直す前の MIDI と、1バイトも変わらない）", () => {
  // 下の値は、直す前のエンジン（2026-12-23 の 48ede52c）で出した MIDI の指紋。
  const pitches = ["C5", "E5", "G5", "B5", "D5", "F5", "A5", "C6"];
  const cases: [string, Score, string][] = [
    ["8分音符のリード（高さが全部ちがう）", song(tr("lead", pitches.map((p) => n(p, 0.5)))), "babb23a79d6636f0"],
    ["4分音符のリード（高さが全部ちがう）", song(tr("lead", pitches.map((p) => n(p, 1)))), "d37960ee9bfabe33"],
    ["1.5拍のキーボードと、8分のベル", song(tr("keys", ["C4", "E4", "G4", "B4"].map((p) => n(p, 1.5))), tr("bell", ["C6", "D6", "E6", "G6", "A6", "B6"].map((p) => n(p, 0.5)), { pan: 0.3 })), "c3df5bf9f76f3a9d"],
    ["noRestrike のリードの長い音", song(tr("lead", [n("C5", 4), n("E5", 4)], { noRestrike: true })), "6382a4ab3ca83f63"],
    ["エコーのない楽器の長い音（ストリングス・ベース・クリーンギター）", song(tr("strings", [n("C4", 4), n("C4", 4)]), tr("bass", [n("C2", 2), n("C2", 2), n("C2", 4)]), tr("guitar", [n("E3", 3), n("E3", 5)])), "f4d137bb55da0781"],
    ["ゆらぎ（human）ありの、短いリードとドラム", song({ waveform: "sawtooth", instrument: "lead", volume: 0.15, notes: pitches.map((p) => n(p, 0.5)) }, { waveform: "square", instrument: "kick", volume: 0.3, notes: [n("C2", 1), n("C2", 1), n("C2", 1), n("C2", 1)] }), "2feea963ba8e1566"],
    ["同じ高さの8分音符を続けて弾くリードギター（前の音のエコーに、途中で止められる。今までのまま）", song(tr("leadGuitar", Array.from({ length: 16 }, () => n("E5", 0.5)))), "7cc71b873d9b7f48"],
    ["同じ高さの4分音符を続けて弾くリード（今までのまま）", song(tr("lead", [n("C5", 1), n("C5", 1), n("C5", 1), n("E5", 1.5), n("E5", 1.5), n("C5", 1.75)])), "e9747a1a97f2e7d9"],
    ["1.75拍ちょうどの音と、エコーギターの1.75拍の音（今までのまま）", song(tr("lead", [n("C5", 1.75), n("C5", 1.75), n("D5", 0.5)]), tr("echoGuitar", [n("C4", 1.75), n("C4", 1.75), n("R", 0.5)], { pan: -0.3 })), "95e3c471a5ba5bb2"],
  ];
  for (const [name, score, hash] of cases) {
    it(name, () => {
      expect(sha(score)).toBe(hash);
      expect(scoreToMidiInfo(score).echoOffsHeld).toBe(0);
    });
  }
  it("同じ高さの4分音符を続けて弾く: どの音も、書いた長さで鳴る（止める合図が、鳴らした順に来るので、もともと止められていない）", () => {
    const s = song(tr("lead", [n("C5", 1), n("C5", 1), n("E5", 1), n("R", 1)]));
    const len = Math.round(PPQ * 0.97);
    const { spans } = keyEvents(s, C5);
    // 1つめの音・そのエコー（0.75拍）・2つめの音・1つめの2つめのエコー（1.5拍）・2つめのエコー2つ。どれも、自分の長さで止まる
    expect(spans).toEqual([[0, len], [beats(0.75), beats(0.75) + len], [beats(1), beats(1) + len], [beats(1.5), beats(1.5) + len], [beats(1.75), beats(1.75) + len], [beats(2.5), beats(2.5) + len]]);
    expect(scoreToMidiInfo(s).echoOffsHeld).toBe(0);
    expect(E5).toBe(76);
  });
});

describe("echoCut: true（前の鳴り方にもどす）", () => {
  // 下の値は、直す前のエンジン（2026-12-23 の 48ede52c）で出した MIDI の指紋。
  const long1 = (): Score => song(tr("lead", [n("C5", 4), n("R", 4)]));
  const long2 = (): Score => song(tr("leadGuitar", [n("C5", 0.5), n("R", 0.5), n("C5", 4), n("E5", 2.2), n("R", 1)]), tr("keys", [n("C4", 4), n("C4", 4)], { pan: 0.2 }), tr("echoGuitar", [n("G3", 4), n("G3", 4)], { pan: -0.2 }));
  it("書くと、直す前の MIDI と1バイトも変わらない（エコーが、長い音を 1.75拍で止める）", () => {
    expect(sha({ ...long1(), echoCut: true })).toBe("3427b1dcf664d183");
    expect(sha({ ...long2(), echoCut: true })).toBe("dedac34664beda1f");
    expect(scoreToMidiInfo({ ...long2(), echoCut: true }).echoOffsHeld).toBe(0);
    const { offs } = keyEvents({ ...long1(), echoCut: true }, C5);
    expect(offs).toEqual([beats(1.75), beats(2.5), Math.round(4 * PPQ * 0.97)]);
  });
  it("書かなければ（ふつう）、長い音は止まらない。同じ曲でも MIDI が変わる", () => {
    expect(sha(long1())).not.toBe("3427b1dcf664d183");
    expect(sha(long2())).not.toBe("dedac34664beda1f");
    expect(scoreToMidiInfo(long2()).echoOffsHeld).toBeGreaterThan(0);
    // false と書いても、書かないのと同じ
    expect(sha({ ...long1(), echoCut: false })).toBe(sha(long1()));
  });
  it("AIソングの echoCut: true が、曲（Score）に伝わる", () => {
    const base = { title: "エコーのテスト", description: "テスト", bpm: 120, beats: 4, chords: "C G Am F", barsPerChord: 1, repeats: 1, autoAccompaniment: false, feel: "rock", tone: "rock", parts: [{ instrument: "lead", role: "メロディ", volume: 0.2, pan: 0, amp: "auto", notes: "C5:4 E5:4 G5:8" }] };
    const cut = aiSongToScore({ ...base, echoCut: true }), plain = aiSongToScore(base);
    expect(cut.warnings).toEqual(plain.warnings);
    expect(cut.score.echoCut).toBe(true);
    expect("echoCut" in plain.score).toBe(false);
    expect("echoCut" in aiSongToScore({ ...base, echoCut: false }).score).toBe(false);
    // 曲にすると: 書いた曲は、エコーが長い音を止める（止める合図を待たせない）。書かない曲は、待たせる
    expect(scoreToMidiInfo(cut.score).echoOffsHeld).toBe(0);
    expect(scoreToMidiInfo(plain.score).echoOffsHeld).toBeGreaterThan(0);
  });
});

describe("ゲームの曲の一覧の、全部の曲で", () => {
  /** チャンネル・高さごとに、鳴った音（シンセと同じ読み方）。ドラムはのぞく。 */
  function voicesByKey(bytes: Uint8Array): Map<string, Voice[]> {
    const m = new Map<string, { voices: Voice[]; oldest: number }>();
    for (const e of midiEvents(bytes)) {
      if (e.ch === 9 || (e.kind !== 0x90 && e.kind !== 0x80)) continue;
      const k = `${e.ch}:${e.d1}`;
      let st = m.get(k);
      if (!st) m.set(k, (st = { voices: [], oldest: 0 }));
      if (e.kind === 0x90 && e.d2 > 0) st.voices.push({ on: e.tick, off: -1, vel: e.d2 });
      else if (st.oldest < st.voices.length) st.voices[st.oldest++].off = e.tick;
    }
    return new Map([...m].map(([k, st]) => [k, st.voices]));
  }
  it("エコーが付く楽器の長い音（1.75拍より長い音）は、エコーなしで書いたときより早く止まらない。音が出しっぱなしにならない", () => {
    const ECHO = new Set(["lead", "leadGuitar", "keys", "bell", "cowbell"]);
    const LONG = Math.round(1.75 * PPQ);
    let songs = 0, changed = 0, longNotes = 0;
    const bad: string[] = [];
    for (const e of allEntries()) {
      let sc: Score;
      try { sc = getTrackEdition(e.id, "real"); } catch { continue; }
      songs++;
      let held = 0;
      // チャンネルが 15 をこえる曲は、書き出すときと同じように、組ごとの MIDI で見る
      for (const g of channelGroups(sc) ?? [null]) {
        const opts = g ? { only: new Set(g) } : undefined;
        const info = scoreToMidiInfo(sc, opts);
        held += info.echoOffsHeld;
        // エコーなしで書いたときの鳴り方（全部のパートに noRestrike）。エコーギターは noRestrike でもエコーが鳴るので、ここでは見ない
        const plain = scoreToMidiInfo({ ...sc, tracks: sc.tracks.map((t) => ({ ...t, noRestrike: true })) }, opts);
        const instOf = new Map<number, string>();
        sc.tracks.forEach((t, i) => { if (plain.trackChannels[i] >= 0 && t.instrument) instOf.set(plain.trackChannels[i], t.instrument); });
        const pv = voicesByKey(plain.midi);
        for (const [k, voices] of voicesByKey(info.midi)) {
          if (voices.some((v) => v.off < v.on)) bad.push(`${e.id} ${k}: 出しっぱなし`);
          if (!ECHO.has(instOf.get(Number(k.split(":")[0])) ?? "")) continue;
          const plains = pv.get(k) ?? [];
          let pi = 0;
          for (const v of voices) {
            const p = plains[pi];
            // 元の音は、エコーなしの MIDI にある「鳴らす合図」と、時刻・強さが同じもの（前から順に合わせる）
            if (!p || p.on !== v.on || p.vel !== v.vel) continue;
            pi++;
            if (p.off - p.on <= LONG) continue;
            longNotes++;
            if (v.off < p.off) bad.push(`${e.id} ${k}: ${v.on} に鳴らした長い音が、${p.off} ではなく ${v.off} で止まる`);
          }
        }
      }
      if (held > 0) changed++;
    }
    expect(bad.slice(0, 10)).toEqual([]);
    // 曲の一覧が読めていること（2026-12-23 は、120曲のうち 106曲に、待たせる合図があった。長い音は 5,114個）
    expect(songs).toBeGreaterThan(100);
    expect(changed).toBeGreaterThan(50);
    expect(longNotes).toBeGreaterThan(3000);
  }, 120000);
});
