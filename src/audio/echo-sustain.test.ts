import { describe, expect, it } from "vitest";
import { aiSongToScore } from "./ai-song";
import "./archive-songs";
import { allEntries, getTrackEdition } from "./catalog";
import { channelGroups, scoreToMidi, scoreToMidiInfo } from "./midi-export";
import type { NoteEvent, Score, Track } from "./score";
import "./user-songs";

/**
 * 自動のエコー（リード・リードギター・キーボード・ベル・カウベル・エコーギター）の音が、弾いた音（元の音）のじゃまをしないこと（2026-12-23）。
 *
 * エコーは、元の音と同じチャンネル・同じ高さで鳴らす。シンセ（SpessaSynth）は、同じ高さの音がいくつも鳴っているとき、止める合図（ノートオフ）が
 * 来るたびに「先に鳴らした音」から順に1つずつ止める。だから、エコーを止める合図が、先に鳴っている元の音のほうを止めていた
 * （1.75拍より長い音は、必ず 1.75拍で止まっていた）。短い音も、前の音のエコーが鳴っているうちに同じ高さを弾くと、
 * 書いた長さより長く鳴ったり、早く切れたりしていた。
 * 直し方: エコーを止める合図の時刻だけを動かして、元の音が、エコーなしで書いたときと、まったく同じ時刻に止まるようにする。
 *   ・エコーを止める合図は、元の音を止めない（いちばん古い音が元の音のあいだは、待たせる）。
 *   ・元の音を止める合図が来たとき、その音より先に鳴っているエコーの音は、合図を寄せて、そこで止める。
 * 変えていないこと: 鳴らす合図（時刻・強さ）。元の音を止める合図。エコーを止める合図の数。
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
/**
 * 「元の音は、エコーなしで書いたときと、まったく同じ時刻に止まる」「音が出しっぱなしにならない」を確かめる。ちがう所の説明を返す（無ければ空）。
 * エコーなしの鳴り方は、全部のパートに noRestrike を書いて作る（リード・リードギター・キーボード・ベル・カウベルのエコーが消える）。
 * エコーギターは noRestrike でもエコーが鳴るので、エコーギターのチャンネルは、同じもの同士をくらべることになる（別のテストで、時刻を1つずつ確かめる）。
 */
function mainNotesDiffer(score: Score, opts?: { only: Set<number> }, count?: { mains: number }): string[] {
  const bad: string[] = [];
  const info = scoreToMidiInfo(score, opts);
  const plain = scoreToMidiInfo({ ...score, tracks: score.tracks.map((t) => ({ ...t, noRestrike: true })) }, opts);
  const pv = voicesByKey(plain.midi);
  for (const [k, voices] of voicesByKey(info.midi)) {
    const plains = pv.get(k) ?? [];
    let pi = 0;
    for (const v of voices) {
      if (v.off < v.on) bad.push(`${k}: ${v.on} に鳴らした音が、止まらない`);
      const p = plains[pi];
      // 元の音は、エコーなしの MIDI にある「鳴らす合図」と、時刻・強さが同じもの（前から順に合わせる）。合わない音は、エコーの音
      if (!p || p.on !== v.on || p.vel !== v.vel) continue;
      pi++;
      if (count) count.mains++;
      if (v.off !== p.off) bad.push(`${k}: ${v.on} に鳴らした元の音が、エコーなしの ${p.off} ではなく ${v.off} で止まる`);
    }
    if (pi !== plains.length) bad.push(`${k}: エコーなしの音 ${plains.length} 個のうち、${pi} 個しか見つからない`);
  }
  return bad;
}
/** 直す前（echoCut: true）の MIDI とくらべて、ちがうのが「止める合図の時刻」だけか。鳴らす合図・ほかの合図は、時刻も中身も同じで、止める合図の数も同じ。 */
function onlyOffTimesDiffer(score: Score): boolean {
  const a = midiEvents(scoreToMidi(score)), b = midiEvents(scoreToMidi({ ...score, echoCut: true }));
  const others = (evs: MidiEv[]): string[] => evs.filter((e) => e.kind !== 0x80).map((e) => `${e.tick}|${e.ch}|${e.kind}|${e.d1}|${e.d2}`);
  const offs = (evs: MidiEv[]): string[] => evs.filter((e) => e.kind === 0x80).map((e) => `${e.ch}|${e.d1}`).sort();
  const oa = others(a), ob = others(b), fa = offs(a), fb = offs(b);
  return oa.length === ob.length && oa.every((v, i) => v === ob[i]) && fa.length === fb.length && fa.every((v, i) => v === fb[i]);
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
  it("同じ高さの元の音どうしが重なる所は、エコーなしで書いたときと同じ（先に鳴らした元の音から止まる）", () => {
    // 3本のリード（同じ通り道）。1本め: はじめに8分音符のド（エコーが付く。2つめのエコーは 1.5拍〜、止める合図は 953）。
    // 2本め: 1.6拍めから、同じドを4拍のばす。3本め: 2つめのエコーが止まるのと同じ時刻（953）に終わる、短いド。
    // エコーなしで書くと、3本めの音を止める合図（953）は、先に鳴らした2本めの長い音を止め、3本めの音は、2本めの音を止める合図まで鳴る
    // （同じチャンネルで同じ高さが重なる所の、もとからの鳴り方）。エコーが付いても、元の音は、これと同じに鳴る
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
    expect(keyEvents(s, C5).spans).toEqual([
      [0, short],                            // 1本めのド
      [beats(0.75), beats(0.75) + short],    // 1つめのエコー
      [beats(1.5), cOff],                    // 2つめのエコー: 自分の長さで止まる
      [longOn, cOff],                        // 2本めの長い音: 3本めの音を止める合図で止まる（エコーなしでも同じ）
      [cOn, longOff],                        // 3本めの短い音: 2本めの音を止める合図まで鳴る（エコーなしでも同じ）
    ]);
    // エコーなしで書いたとき（1本めにも noRestrike）の、元の音3つ
    const plain = keyEvents(song({ ...a, noRestrike: true }, b, c), C5).spans;
    expect(plain).toEqual([[0, short], [longOn, cOff], [cOn, longOff]]);
    // 動かす合図は無い（直す前と同じ MIDI）
    expect([info.echoOffsHeld, info.echoOffsPulled]).toEqual([0, 0]);
    expect(sha(s)).toBe(sha({ ...s, echoCut: true }));
    expect(mainNotesDiffer(s)).toEqual([]);
  });
});

describe("短い音も、書いた長さで止まる（エコーなしで書いたときと同じ）", () => {
  it("前の音のエコーが鳴っているうちに、同じ高さの短い音を弾く: 短い音は、書いた長さで止まる（前は、エコーを止める合図が来るまで鳴りつづけた）", () => {
    // ド（1拍）→ 半拍休み → ド（16分音符）。16分のドを弾く時刻（1.5拍）に、前のドの2つめのエコーも鳴りはじめる。
    // 直す前は、16分のドを止める合図が、先に鳴っている「前のドの2つめのエコー」を止めてしまい、16分のドは、そのエコーを止める合図（2.47拍）まで鳴っていた
    const s = song(tr("lead", [n("C5", 1), n("R", 0.5), n("C5", 0.25), n("R", 6.25)]));
    const len1 = Math.round(PPQ * 0.97), len16 = Math.round(0.25 * PPQ * 0.97), bOn = beats(1.5);
    const { spans, offs } = keyEvents(s, C5);
    expect(spans).toEqual([
      [0, len1],                           // 前のド
      [beats(0.75), beats(0.75) + len1],   // 前のドの1つめのエコー: 自分の長さで止まる
      [beats(1.5), bOn + len16],           // 前のドの2つめのエコー: 16分のドと一緒に止まる（直す前も、ここで止まっていた）
      [bOn, bOn + len16],                  // 16分のド: 書いた長さで止まる
    ]);
    // エコーを止める合図1つ（2.47拍）を、16分のドが止まる時刻へ寄せた
    expect(offs).toEqual([len1, beats(0.75) + len1, bOn + len16, bOn + len16]);
    const info = scoreToMidiInfo(s);
    expect([info.echoOffsHeld, info.echoOffsPulled]).toEqual([0, 1]);
    expect(mainNotesDiffer(s)).toEqual([]);
    expect(onlyOffTimesDiffer(s)).toBe(true);
    // 直す前: 16分のドが、2つめのエコーを止める合図（1.5拍＋1拍ぶんの長さ）まで鳴っていた
    expect(keyEvents({ ...s, echoCut: true }, C5).spans).toEqual([[0, len1], [beats(0.75), beats(0.75) + len1], [beats(1.5), bOn + len16], [bOn, beats(1.5) + len1]]);
  });
  it("先に鳴っているエコーが2つあれば、合図を2つとも寄せる", () => {
    // ド（1拍）のエコーが2つとも鳴りはじめたあと（1.52拍）に、同じドを32分音符で弾く。直す前は、32分のドが、2つめのエコーを止める合図（2.47拍）まで鳴っていた
    const s = song(tr("lead", [n("C5", 1), n("R", 250 / 480), n("C5", 0.125), n("R", 6)]));
    const len1 = Math.round(PPQ * 0.97), bOn = 730, bOff = bOn + Math.round(0.125 * PPQ * 0.97);
    expect(keyEvents(s, C5).spans).toEqual([[0, len1], [beats(0.75), bOff], [beats(1.5), bOff], [bOn, bOff]]);
    const info = scoreToMidiInfo(s);
    expect([info.echoOffsHeld, info.echoOffsPulled]).toEqual([0, 2]);
    expect(mainNotesDiffer(s)).toEqual([]);
    expect(keyEvents({ ...s, echoCut: true }, C5).spans).toEqual([[0, len1], [beats(0.75), bOff], [beats(1.5), beats(0.75) + len1], [bOn, beats(1.5) + len1]]);
  });
  it("寄せるのは、いちばん早い合図。あとから鳴るエコーは、自分の長さで鳴る", () => {
    // ド（1拍）の1つめのエコーが鳴っているうち（1.46拍）に、同じドを16分音符で弾く。そのあと（1.5拍）に、2つめのエコーが鳴りはじめる。
    // 16分のドが止まる時刻（1.7拍）には、1つめのエコー・16分のド・2つめのエコーが鳴っている。寄せる合図は1つ（1つめのエコーぶん）で、
    // いちばん早い合図（1.72拍）を使う。2つめのエコーは、16分のドよりあとに鳴らした音なので、自分の合図（2.47拍）で止まる
    const s = song(tr("lead", [n("C5", 1), n("R", 220 / 480), n("C5", 0.25), n("R", 6)]));
    const len1 = Math.round(PPQ * 0.97), bOn = 700, bOff = bOn + Math.round(0.25 * PPQ * 0.97);
    const { spans, offs } = keyEvents(s, C5);
    expect(spans).toEqual([[0, len1], [beats(0.75), bOff], [bOn, bOff], [beats(1.5), beats(1.5) + len1]]);
    expect(offs).toEqual([len1, bOff, bOff, beats(1.5) + len1]);
    const info = scoreToMidiInfo(s);
    expect([info.echoOffsHeld, info.echoOffsPulled]).toEqual([0, 1]);
    expect(mainNotesDiffer(s)).toEqual([]);
    // 直す前: 16分のドが、1つめのエコーを止める合図（1.72拍）まで鳴っていた
    expect(keyEvents({ ...s, echoCut: true }, C5).spans[2]).toEqual([bOn, beats(0.75) + len1]);
  });
  it("同じ時刻に「元の音を止める合図」と「新しいエコーを鳴らす合図」が来る: 止める合図を先に読む（新しいエコーの合図を、寄せるのに使わない）", () => {
    // ド（1拍）→ ド（8分）→ ド（短い音）。短いドが止まる時刻（900）ちょうどに、8分のドの1つめのエコーが鳴りはじめる。
    // 900 で寄せる合図は、先に鳴っている「1拍のドの2つめのエコー」のぶん（1186 → 900）。
    // いま鳴りはじめるエコーを止める合図（1133）は、まだ使えない合図なので、そのまま（そのエコーは、自分の長さで鳴る）
    const s = song(tr("lead", [n("C5", 1), n("R", 60 / 480), n("C5", 0.5), n("R", 20 / 480), n("C5", 0.215), n("R", 6)]));
    const len1 = Math.round(PPQ * 0.97), short = Math.round(0.5 * PPQ * 0.97);
    const xOn = 540, xOff = xOn + short, bOn = 800, bOff = bOn + Math.round(0.215 * PPQ * 0.97);
    expect(bOff).toBe(xOn + beats(0.75)); // 短いドの終わり＝8分のドの1つめのエコーの鳴りはじめ（900）
    expect(keyEvents(s, C5).spans).toEqual([
      [0, len1],                                       // 1拍のド
      [beats(0.75), xOff],                             // その1つめのエコー: 8分のドと一緒に止まる
      [xOn, xOff],                                     // 8分のド: 書いた長さ
      [beats(1.5), bOff],                              // 1拍のドの2つめのエコー: 短いドと一緒に止まる
      [bOn, bOff],                                     // 短いド: 書いた長さ
      [xOn + beats(0.75), xOn + beats(0.75) + short],  // 8分のドの1つめのエコー: 自分の長さ
      [xOn + beats(1.5), xOn + beats(1.5) + short],    // 8分のドの2つめのエコー: 自分の長さ
    ]);
    const info = scoreToMidiInfo(s);
    expect([info.echoOffsHeld, info.echoOffsPulled]).toEqual([0, 2]);
    expect(mainNotesDiffer(s)).toEqual([]);
  });
  it("エコーどうしのずれ（古いエコーが、新しいエコーを止める合図で止まる）は、元の音に関わらないので、今までのまま", () => {
    // ド（1拍）→ ド（8分）。1拍のドの2つめのエコー（1.5拍〜。止める合図は 2.47拍）より、8分のドの1つめのエコー（1.79拍〜）を止める合図（2.28拍）のほうが早い。
    // シンセは先に鳴らした音から止めるので、2.28拍の合図で、古いほう（1拍のドの2つめのエコー）が止まり、2.47拍の合図で、新しいほうが止まる。直す前と同じ
    const s = song(tr("lead", [n("C5", 1), n("R", 20 / 480), n("C5", 0.5), n("R", 6)]));
    const len1 = Math.round(PPQ * 0.97), short = Math.round(0.5 * PPQ * 0.97), xOn = 500, xOff = xOn + short;
    const { spans } = keyEvents(s, C5);
    expect(spans).toEqual([
      [0, len1],                                         // 1拍のド
      [beats(0.75), xOff],                               // その1つめのエコー: 8分のドと一緒に止まる（合図を寄せる）
      [xOn, xOff],                                       // 8分のド: 書いた長さ
      [beats(1.5), xOn + beats(0.75) + short],           // 1拍のドの2つめのエコー: 新しいエコーを止める合図（2.28拍）で止まる
      [xOn + beats(0.75), beats(1.5) + len1],            // 8分のドの1つめのエコー: 古いエコーを止める合図（2.47拍）で止まる
      [xOn + beats(1.5), xOn + beats(1.5) + short],      // 8分のドの2つめのエコー: 自分の長さ
    ]);
    const info = scoreToMidiInfo(s);
    expect([info.echoOffsHeld, info.echoOffsPulled]).toEqual([0, 1]);
    expect(mainNotesDiffer(s)).toEqual([]);
    // エコーの音2つ（4つめ・5つめ）の止まる時刻は、直す前と同じ
    const old = keyEvents({ ...s, echoCut: true }, C5).spans;
    expect([spans[3], spans[4]]).toEqual([old[3], old[4]]);
  });
  it("前の音のエコーを止める合図が、あとから弾いた音を止めない（1.5拍の音が、書いた長さまで鳴る）", () => {
    // ド（8分）→ 0.75拍休み → ド（1.5拍）。前のドの2つめのエコー（1.5拍〜）を止める合図（1.99拍）が、先に鳴っている「あとのド」を止めていた
    const s = song(tr("lead", [n("C5", 0.5), n("R", 0.75), n("C5", 1.5), n("R", 5.25)]));
    const short = Math.round(0.5 * PPQ * 0.97), bOn = beats(1.25), bOff = bOn + Math.round(1.5 * PPQ * 0.97);
    const { spans } = keyEvents(s, C5);
    expect(spans).toEqual([
      [0, short],                                  // 前のド
      [beats(0.75), beats(0.75) + short],          // 前のドの1つめのエコー
      [bOn, bOff],                                 // あとのド: 書いた長さ（1.5拍）まで鳴る
      [beats(1.5), bOff],                          // 前のドの2つめのエコー: あとのドと一緒に止まる（直す前も、ここで止まっていた）
      [bOn + beats(0.75), bOn + beats(1.75)],      // あとのドのエコー: 自分の長さ（1拍）で止まる
      [bOn + beats(1.5), bOn + beats(2.5)],
    ]);
    const info = scoreToMidiInfo(s);
    expect([info.echoOffsHeld, info.echoOffsPulled]).toEqual([1, 0]);
    expect(mainNotesDiffer(s)).toEqual([]);
    expect(onlyOffTimesDiffer(s)).toBe(true);
    // 直す前: あとのドが、前のドの2つめのエコーを止める合図で止まっていた
    expect(keyEvents({ ...s, echoCut: true }, C5).spans[2]).toEqual([bOn, beats(1.5) + short]);
  });
  it("エコーギターの 1.75拍の音も、前の音のエコーを止める合図で止まらない", () => {
    // エコーギターのド（1.75拍）を2回。1回めのドの2つめのエコー（2拍〜）を止める合図（3拍）が、2回めのド（1.75拍〜）を止めていた
    const s = song(tr("echoGuitar", [n("C4", 1.75), n("C4", 1.75), n("R", 0.5)]));
    const len = Math.round(1.75 * PPQ * 0.97), on2 = beats(1.75), end = beats(4);
    const C4 = 60;
    expect(keyEvents(s, C4).spans).toEqual([
      [0, len],                            // 1回めのド
      [beats(1), beats(2)],                // 1回めのドの、1つめのエコー（1拍〜2拍）
      [on2, on2 + len],                    // 2回めのド: 書いた長さまで鳴る
      [beats(2), on2 + len],               // 1回めのドの、2つめのエコー: 2回めのドと一緒に止まる（直す前も、ここで止まっていた）
      [on2 + beats(1), on2 + beats(2)],    // 2回めのドの、1つめのエコー
      [beats(3), end],                     // 1回めのドの、3つめのエコー（曲の終わりまで）
      [on2 + beats(2), end],               // 2回めのドの、2つめのエコー（曲の終わりまで）
    ]);
    const info = scoreToMidiInfo(s);
    expect([info.echoOffsHeld, info.echoOffsPulled]).toEqual([1, 0]);
    expect(onlyOffTimesDiffer(s)).toBe(true);
    expect(noStuckNotes(s)).toBe(true);
    // 直す前: 2回めのドが、3拍で止まっていた
    expect(keyEvents({ ...s, echoCut: true }, C4).spans[2]).toEqual([on2, beats(3)]);
  });
  it("同じ通り道の別のトラックが、長い音の最中に、同じ高さの短い音を弾く: のびている音が、エコーを止める合図で止まらない", () => {
    // 2本のリード（同じチャンネル）。2本めが、ドを4拍のばす。1本めが、その最中（1拍め）に、同じドを8分音符で弾く（エコーが付く）。
    // シンセは先に鳴らした音から止めるので、8分のドを止める合図は、2本めの音を止め、8分のドのほうが、2本めの音を止める合図（4拍）まで鳴る
    // （エコーなしでも同じ。聞こえる音は、ドが4拍まで続く）。直す前は、その「続いている音」を、エコーを止める合図が 2.2拍で止めていた
    const a = tr("lead", [n("R", 1), n("C5", 0.5), n("R", 6.5)]);
    const b = tr("lead", [n("C5", 4), n("R", 4)], { noRestrike: true });
    const s = song(a, b);
    const short = Math.round(0.5 * PPQ * 0.97), end4 = Math.round(4 * PPQ * 0.97);
    const { spans, offs } = keyEvents(s, C5);
    expect(spans).toEqual([
      [0, beats(1) + short],        // 2本めのド: 8分のドを止める合図で止まる（エコーなしでも同じ）
      [beats(1), end4],             // 8分のド: 4拍まで鳴る（エコーなしでも同じ）
      [beats(1.75), end4],          // エコーの音は、それと一緒に止まる
      [beats(2.5), end4],
    ]);
    expect(offs).toEqual([beats(1) + short, end4, end4, end4]);
    const info = scoreToMidiInfo(s);
    expect([info.echoOffsHeld, info.echoOffsPulled]).toEqual([2, 0]);
    expect(mainNotesDiffer(s)).toEqual([]);
    expect(noStuckNotes(s)).toBe(true);
    // 直す前: 続いている音が、1つめのエコーを止める合図（1.75拍＋8分の長さ）で止まっていた
    expect(keyEvents({ ...s, echoCut: true }, C5).spans[1]).toEqual([beats(1), beats(1.75) + short]);
  });
  it("でたらめに作った曲（同じ高さのくり返し・長さいろいろ・ゆらぎあり・同じ通り道の2本）でも、元の音は、エコーなしと同じ時刻に止まる", () => {
    // 決まった種から作る、でたらめな数（毎回同じ曲になる）
    let seed = 20261223;
    const rnd = (): number => { seed = (Math.imul(seed, 1103515245) + 12345) >>> 0; return seed / 0x100000000; };
    const pick = <T,>(arr: readonly T[]): T => arr[Math.floor(rnd() * arr.length)];
    let moved = 0, songs = 0;
    const count = { mains: 0 };
    for (const inst of ["lead", "leadGuitar", "keys", "bell"] as const) for (let k = 0; k < 10; k++) {
      const line = (len: number): NoteEvent[] => {
        const notes: NoteEvent[] = [];
        let total = 0;
        while (total < len) {
          const d = Math.min(len - total, pick([0.25, 0.25, 0.5, 0.5, 0.75, 1, 1, 1.5, 2, 3, 4.5] as const));
          notes.push(n(rnd() < 0.2 ? "R" : pick(["C5", "C5", "D5", "E5"] as const), d));
          total += d;
        }
        return notes;
      };
      // 1本めはエコーあり・ゆらぎあり。2本めは同じ通り道で、エコーあり／なしを混ぜる
      const a: Track = { waveform: "sawtooth", instrument: inst, volume: 0.15, human: 0.8, notes: line(32) };
      const b: Track = { waveform: "sawtooth", instrument: inst, volume: 0.15, human: 0.8, notes: line(32), ...(k % 2 ? { noRestrike: true } : {}) };
      const s: Score = { tempoBpm: pick([96, 120, 174] as const), loop: false, tracks: k % 3 === 0 ? [a] : [a, b] };
      const info = scoreToMidiInfo(s);
      if (s.tracks.length === 2) expect(info.trackChannels[0]).toBe(info.trackChannels[1]);
      expect(mainNotesDiffer(s, undefined, count), `${inst} ${k}`).toEqual([]);
      expect(onlyOffTimesDiffer(s), `${inst} ${k}`).toBe(true);
      // 直す前の MIDI と同じなのは、動かした合図が1つも無いときだけ
      expect(sha(s) === sha({ ...s, echoCut: true }), `${inst} ${k}`).toBe(info.echoOffsHeld + info.echoOffsPulled === 0);
      if (info.echoOffsHeld + info.echoOffsPulled > 0) moved++;
      songs++;
    }
    // ちゃんと「動かす合図のある曲」で確かめている
    expect(songs).toBe(40);
    expect(moved).toBeGreaterThan(30);
    expect(count.mains).toBeGreaterThan(1500);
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
    ["同じ高さの8分音符を続けて弾くリードギター（止める合図が、鳴らした順に来るので、動かす合図が無い）", song(tr("leadGuitar", Array.from({ length: 16 }, () => n("E5", 0.5)))), "7cc71b873d9b7f48"],
    ["同じ高さの4分音符・1.5拍・1.75拍を続けて弾くリード（同じく、動かす合図が無い）", song(tr("lead", [n("C5", 1), n("C5", 1), n("C5", 1), n("E5", 1.5), n("E5", 1.5), n("C5", 1.75)])), "e9747a1a97f2e7d9"],
  ];
  for (const [name, score, hash] of cases) {
    it(name, () => {
      expect(sha(score)).toBe(hash);
      const info = scoreToMidiInfo(score);
      expect([info.echoOffsHeld, info.echoOffsPulled]).toEqual([0, 0]);
      expect(mainNotesDiffer(score)).toEqual([]);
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
  it("元の音は、どれも、エコーなしで書いたときと同じ時刻に止まる。音が出しっぱなしにならない", () => {
    let songs = 0, changed = 0;
    const count = { mains: 0 };
    const bad: string[] = [];
    for (const e of allEntries()) {
      let sc: Score;
      try { sc = getTrackEdition(e.id, "real"); } catch { continue; }
      songs++;
      let moved = 0;
      // チャンネルが 15 をこえる曲は、書き出すときと同じように、組ごとの MIDI で見る
      for (const g of channelGroups(sc) ?? [null]) {
        const opts = g ? { only: new Set(g) } : undefined;
        const info = scoreToMidiInfo(sc, opts);
        moved += info.echoOffsHeld + info.echoOffsPulled;
        for (const msg of mainNotesDiffer(sc, opts, count)) if (bad.length < 10) bad.push(`${e.id} ${msg}`);
      }
      if (moved > 0) changed++;
    }
    expect(bad).toEqual([]);
    // 曲の一覧が読めていること（2026-12-23 は、120曲のうち 107曲に、動かす合図があった。元の音は 33万個）
    expect(songs).toBeGreaterThan(100);
    expect(changed).toBeGreaterThan(50);
    expect(count.mains).toBeGreaterThan(200000);
  }, 120000);
});
