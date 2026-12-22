import { timeSignatureOf } from "./time-signature";
import { GM_DEFAULT_BY_WAVE, GM_DRUM_NOTE, GM_LAYER, GM_PROGRAM, METAL_LEAD, SYNTH_LEAD, SYNTH_PAD } from "./gm-map";
import { noteNameToMidi } from "./note";
import type { AmpSpread } from "./amp-rack";
import { grooveOffsetBeats, humanize, REST, type AmpSetting, type Instrument, type Score, type Track } from "./score";

/**
 * 曲（Score）を、録音音源（サウンドフォント）で鳴らすための標準MIDIファイル（SMF）に変換する。
 * 楽器はGMの番号に置き換え、ドラムはチャンネル10、左右の位置（pan）・残響・強さも引き継ぐ。
 */

const PPQ = 480;
const DRUM_CHANNEL = 9;
/** ピッチベンドの幅（半音）。チャンネルごとに RPN で設定する。±12半音を 0〜16383 に割りあてる。 */
const BEND_RANGE = 12;
const bendValue = (semitones: number): number => Math.max(0, Math.min(0x3fff, Math.round(0x2000 + (semitones / BEND_RANGE) * 0x2000)));
const clampSemi = (x: number): number => Math.max(-BEND_RANGE, Math.min(BEND_RANGE, x));
const smooth = (x: number): number => {
  const t = Math.max(0, Math.min(1, x));
  return t * t * (3 - 2 * t);
};

/**
 * 1つの音の、ピッチベンドの動き（相対時刻[tick] → 半音数）。
 * しゃくり・ベンド・フォールを重ねたもの。何も指定がなければ null。
 */
export function bendCurve(n: { bend?: number; scoop?: number; fall?: number }, durTicks: number): ((rel: number) => number) | null {
  const bend = clampSemi(n.bend ?? 0);
  const scoop = clampSemi(n.scoop ?? 0);
  const fall = clampSemi(n.fall ?? 0);
  if (!bend && !scoop && !fall) return null;
  const scoopEnd = Math.max(1, Math.min(durTicks * 0.4, PPQ * 0.3));
  const bendEnd = Math.max(1, Math.min(durTicks * 0.35, PPQ * 0.5));
  const fallStart = durTicks * 0.7;
  return (rel) => {
    const sc = scoop && rel < scoopEnd ? -scoop * (1 - smooth(rel / scoopEnd)) : 0;
    const bd = bend ? bend * smooth(rel / bendEnd) : 0;
    const fl = fall && rel > fallStart ? -fall * smooth((rel - fallStart) / Math.max(1, durTicks - fallStart)) : 0;
    return sc + bd + fl;
  };
}

interface Ev {
  tick: number;
  /** 同じ時刻の順序（ノートオフ→その他→ノートオン）。 */
  order: number;
  bytes: number[];
}

function vlq(n: number): number[] {
  const out = [n & 0x7f];
  n >>= 7;
  while (n > 0) {
    out.unshift((n & 0x7f) | 0x80);
    n >>= 7;
  }
  return out;
}
const u32 = (n: number): number[] => [(n >>> 24) & 255, (n >>> 16) & 255, (n >>> 8) & 255, n & 255];
const u16 = (n: number): number[] => [(n >>> 8) & 255, n & 255];

/** 音の強さ（0〜127）。トラックの音量0〜0.3ほどを、MIDIの強さへ。 */
function velocityOf(volume: number, boost: number): number {
  return Math.max(18, Math.min(127, Math.round((34 + volume * 430) * boost)));
}

// 楽器ごとの強さの補正（録音音源は楽器によって元の大きさが違うため）
const BOOST: Partial<Record<Instrument, number>> = { brass: 0.95, slap: 1.0, strings: 1.05, pad: 1.0, guitar: 1.0, crunch: 0.95, distGuitar: 0.9, leadGuitar: 0.95, lead: 0.9, bass: 1.05, sub808: 1.0, keys: 1.0, piano: 1.05, harpsichord: 1.05, bell: 1.0, kick: 1.0, snare: 1.0, hihat: 0.9, crash: 0.95 };
// 残響の量（MIDIのCC91）
// 低音と打楽器は少なめにして、下の濁りを抑える（S-4。指定の無い楽器は30。ドラムは1チャンネルなので、どれも同じ値にする）
const REVERB: Partial<Record<Instrument, number>> = { bass: 8, slap: 12, sub808: 0, kick: 18, snare: 18, hihat: 18, tom: 18, crash: 18, pad: 70, choir: 80, strings: 55, bell: 70, chime: 60, echoGuitar: 60, bird: 40, wind: 60, stream: 40, rain: 40, lead: 40, leadGuitar: 40, piano: 40, keys: 35, guitar: 35 };
// コーラス（音を広げる揺らぎ）の量（MIDIのCC93）
const CHORUS: Partial<Record<Instrument, number>> = { strings: 30, pad: 35, choir: 30, keys: 22, guitar: 20, echoGuitar: 20, crunch: 12, distGuitar: 8, bell: 12, harpsichord: 10 };
/** 歪ませないアンプ（これらのときは、元の音色をそのまま使う）。 */
const CLEAN_AMP_TYPES = new Set<string>(["clean", "jazz", "funk", "lofi", "retro8bit", "radio", "delicate"]);
const ECHO_INSTRUMENTS = new Set<Instrument>(["lead", "leadGuitar", "cowbell", "bell", "keys"]);

function channelKey(track: Track, program: number): string {
  return `${program}|${(track.pan ?? 0).toFixed(2)}|${track.instrument ?? track.waveform}`;
}

/** 刻みのギターを置く左右の位置と、もう片側の位置。 */
const RHYTHM_PAN = 0.85;
/** 片側を遅らせる秒数（2人で弾いたように聞こえる、ごく短いずれ）。 */
const RHYTHM_DELAY_SEC = 0.018;

/**
 * 刻みの歪みギターの、アンプのあとの左右の置き方を決める。1本だけのときは、左右の2本に分ける（片側を少し遅らせる）。
 * 2本以上のときは、もとの左右の側へ置き、右側を少し遅らせる。
 */
export function spreadRhythmGuitars(channels: ReadonlyMap<number, number>): Record<number, AmpSpread> {
  const out: Record<number, AmpSpread> = {};
  const list = [...channels.entries()];
  const hasBothSides = list.some(([, pan]) => pan < 0) && list.some(([, pan]) => pan > 0);
  for (const [channel, pan] of list) {
    if (!hasBothSides) {
      const side = pan > 0 ? 1 : -1;
      out[channel] = [{ pan: side * RHYTHM_PAN, delaySec: 0, gain: 0.75 }, { pan: -side * RHYTHM_PAN, delaySec: RHYTHM_DELAY_SEC, gain: 0.75 }];
    } else {
      const side = pan > 0 ? 1 : pan < 0 ? -1 : 0;
      out[channel] = [{ pan: side * RHYTHM_PAN, delaySec: side > 0 ? RHYTHM_DELAY_SEC : 0, gain: 1 }];
    }
  }
  return out;
}

export function scoreToMidi(score: Score): Uint8Array {
  return scoreToMidiInfo(score).midi;
}

/** MIDIと、チャンネルごとの楽器（GMの番号）。機材（アンプ・ドラムの仕上げ）を選ぶために使う。 */
export function scoreToMidiInfo(score: Score): { midi: Uint8Array; programs: Record<number, number>; amps: Record<number, { amp: AmpSetting; pan: number }>; spreads: Record<number, AmpSpread> } {
  const programs: Record<number, number> = {};
  const amps: Record<number, { amp: AmpSetting; pan: number }> = {};
  const tracksBytes: number[][] = [];
  // 指揮者トラック（テンポと曲の長さ）
  const totalBeats = Math.max(...score.tracks.map((t) => t.notes.reduce((s, n) => s + n.durationBeats, 0)));
  const endTick = Math.round(totalBeats * PPQ);
  const usecPerBeat = Math.round(60_000_000 / score.tempoBpm);
  const conductor: number[] = [0, 0xff, 0x51, 0x03, (usecPerBeat >> 16) & 255, (usecPerBeat >> 8) & 255, usecPerBeat & 255];
  // 拍子（例: 7/8 → 分子7・分母は2の3乗）
  const sig = timeSignatureOf(score);
  conductor.push(0, 0xff, 0x58, 0x04, sig.num, Math.round(Math.log2(sig.den)), 24, 8);
  // ループの始まりと終わり（曲の頭から最後の拍まで、ぴったりくり返す）
  const marker = (text: string): number[] => [0xff, 0x06, text.length, ...[...text].map((c) => c.charCodeAt(0))];
  conductor.push(0, ...marker("loopstart"));
  conductor.push(...vlq(endTick), ...marker("loopend"));
  conductor.push(0, 0xff, 0x2f, 0x00);
  tracksBytes.push(conductor);

  const channelOf = new Map<string, number>();
  let nextChannel = 0;
  const allocate = (key: string): number => {
    let ch = channelOf.get(key);
    if (ch === undefined) {
      if (nextChannel === DRUM_CHANNEL) nextChannel++;
      if (nextChannel > 15) {
        // チャンネルが足りないときは、同じ楽器（GMの番号）のチャンネルを使い回す（別の楽器と混ざらないように）
        const program = key.split("|")[0];
        const same = [...channelOf.entries()].find(([k]) => k.split("|")[0] === program);
        ch = same ? same[1] : 15;
      } else {
        ch = nextChannel;
        nextChannel++;
      }
      channelOf.set(key, ch);
    }
    return ch;
  };

  const events: Ev[][] = [];
  const setup = new Map<number, Ev[]>();
  const midiTrackFor = (channel: number): Ev[] => {
    let list = setup.get(channel);
    if (!list) {
      list = [];
      setup.set(channel, list);
      events.push(list);
    }
    return list;
  };

  const rhythmChannels = new Map<number, number>();

  for (const track of score.tracks) {
    const inst = track.instrument;
    const drumNote = inst ? GM_DRUM_NOTE[inst] : undefined;
    const isDrum = drumNote !== undefined;
    let program = track.program ?? (inst ? GM_PROGRAM[inst] ?? GM_DEFAULT_BY_WAVE[track.waveform] : GM_DEFAULT_BY_WAVE[track.waveform]);
    // リードとパッド: 電子音楽では電子的な音色、メタル調ではオーバードライブのギター、それ以外は生楽器に近い音色
    if (inst === "lead" && track.program === undefined) program = score.synth ? SYNTH_LEAD : score.tone === "metal" || score.tone === "prs" ? METAL_LEAD : program;
    if (inst === "pad" && score.synth && track.program === undefined) program = SYNTH_PAD;
    // 歪みの二重がけを避ける: 歪ませるアンプを指定したギターは、録音がすでに歪んだ音色（オーバードライブ29・ディストーション30）ではなく、
    // クリーン（27）を元にして、歪みはアンプだけでかける
    if (track.amp && (program === 29 || program === 30) && track.program === undefined && !CLEAN_AMP_TYPES.has(track.amp.type)) program = 27;
    const setupChannel = (prog: number, key: string, gainBoost: number): { channel: number; list: Ev[] } => {
      const channel = isDrum ? DRUM_CHANNEL : allocate(key);
      const list = midiTrackFor(channel);
      if (channel === DRUM_CHANNEL) {
        if (!list.some((e) => e.bytes[0] === 0xc9)) {
          list.push({ tick: 0, order: 0, bytes: [0xc9, score.drumKit ?? 0] });
          // 打楽器の残響は控えめにする（指定しないと、音源の初期値になる）
          list.push({ tick: 0, order: 0, bytes: [0xb0 | DRUM_CHANNEL, 91, inst ? REVERB[inst] ?? 18 : 18] });
        }
      } else if (!list.some((e) => e.bytes[0] === (0xc0 | channel))) {
        const pan = Math.round(64 + (track.pan ?? 0) * 63);
        list.push({ tick: 0, order: 0, bytes: [0xc0 | channel, prog] });
        list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 7, Math.round(118 * gainBoost)] });
        list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 10, Math.max(0, Math.min(127, pan))] });
        list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 91, inst ? REVERB[inst] ?? 30 : 30] });
        list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 93, inst ? CHORUS[inst] ?? 0 : 0] });
        // ピッチベンドの幅を ±12半音に（RPN 0）。ベンド・しゃくり・フォールの深さに使う
        for (const [cc, v] of [[101, 0], [100, 0], [6, BEND_RANGE], [38, 0], [101, 127], [100, 127]] as const) list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, cc, v] });
        // 主旋律の楽器には、揺らぎ（ビブラート）を少し
        if (inst === "leadGuitar" || inst === "lead" || inst === "brass") list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 1, score.tone === "prs" ? 40 : 26] });
      }
      return { channel, list };
    };
    const main = setupChannel(program, channelKey(track, program), 1);
    const channel = main.channel;
    if (channel !== DRUM_CHANNEL) programs[channel] = program;
    if (channel !== DRUM_CHANNEL && track.amp) amps[channel] = { amp: track.amp, pan: track.pan ?? 0 };
    const list = main.list;
    // 刻みの歪みギター: 左右に振ってから歪ませると、左右の差がつぶれて真ん中に寄る。音源では中央で鳴らし、アンプのあとで左右に置く
    if (channel !== DRUM_CHANNEL && (inst === "distGuitar" || inst === "crunch") && (program === 29 || program === 30) && !track.amp && track.notes.some((n) => n.note !== REST)) {
      rhythmChannels.set(channel, track.pan ?? 0);
      for (const e of list) if (e.bytes[0] === (0xb0 | channel) && e.bytes[1] === 10) e.bytes[2] = 64;
    }
    const layerSpec = inst && track.program === undefined ? GM_LAYER[inst] : undefined;
    const layer = layerSpec ? setupChannel(layerSpec.program, `${channelKey(track, layerSpec.program)}|layer`, 1) : null;
    if (layer && layer.channel !== DRUM_CHANNEL) programs[layer.channel] = layerSpec!.program;
    // ピアノ系は、およそ1小節ごとにペダルを踏み替えて、音をつなげる
    if (inst === "piano" || inst === "keys") {
      const totalTicks = endTick;
      for (let at = 0; at < totalTicks; at += PPQ * 4) {
        for (const c of layer ? [channel, layer.channel] : [channel]) {
          const l = c === channel ? list : layer!.list;
          if (at > 0) l.push({ tick: at - 6, order: 1, bytes: [0xb0 | c, 64, 0] });
          l.push({ tick: at, order: 1, bytes: [0xb0 | c, 64, 127] });
        }
      }
    }
    // キックに合わせた音量の凹み（電子音楽風のポンプ感）。1拍ごとに、頭で凹んで、次の拍に向かって戻る
    if (score.pump && (inst === "pad" || inst === "choir" || inst === "strings")) {
      for (let at = 0; at < endTick; at += PPQ) {
        list.push({ tick: at, order: 1, bytes: [0xb0 | channel, 11, 62] });
        list.push({ tick: at + Math.round(PPQ * 0.3), order: 1, bytes: [0xb0 | channel, 11, 100] });
        list.push({ tick: at + Math.round(PPQ * 0.65), order: 1, bytes: [0xb0 | channel, 11, 127] });
      }
    }
    const boost = inst ? BOOST[inst] ?? 1 : 1;
    let beat = 0;
    for (const n of track.notes) {
      const startBeat = beat;
      beat += n.durationBeats;
      if (n.note === REST) continue;
      const secStart = (startBeat * 60) / score.tempoBpm;
      // 手で弾いたような、ごくわずかなタイミングのずれ（鍵盤・ギター・ベース）
      // 実楽器版は、人が演奏するように、タイミングのずれを大きめに
      const human = score.edition === "real" ? 1.6 : 1;
      const looseness = human * (inst && ["keys", "piano", "guitar", "echoGuitar", "bass", "harpsichord", "strings", "lead", "leadGuitar", "brass", "crunch", "distGuitar"].includes(inst) ? 70 : inst && ["kick", "snare", "hihat", "tom", "crash"].includes(inst) ? 45 : 0);
      const jitter = looseness > 0 && startBeat > 0 ? Math.round((humanize(secStart + 3.7) - 1) * looseness) : 0;
      const grooveTicks = Math.round(grooveOffsetBeats(score.swing, track.push, startBeat) * PPQ);
      const tick = Math.max(0, Math.round(startBeat * PPQ) + jitter + grooveTicks);
      let vol = track.volume * (n.velocity ?? 1) * (inst ? humanize(secStart) : 1);
      let drumKey = drumNote;
      let lenScale = drumNote !== undefined ? 0.5 : 0.97;
      if (inst === "hihat") {
        // 表拍は強く、裏拍は弱く。16分の細かい音はさらに弱く。ときどき開いたハイハット
        const frac = startBeat - Math.floor(startBeat);
        vol *= frac === 0 ? 1.15 : Math.abs(frac - 0.5) < 1e-6 ? 0.85 : 0.62;
        if (Math.abs(frac - 0.75) < 1e-6 && humanize(secStart + 1.3) < 0.95) {
          drumKey = 46;
          lenScale = 1;
        }
      } else if (inst === "snare") {
        vol *= 1 + (humanize(secStart + 9.1) - 1) * 1.5;
      } else if (inst === "crash") {
        lenScale = 3;
      }
      // 曲の頭の2拍は強く（聴き手をつかむ、最初の一撃）
      const strike = score.opening && startBeat < 2 ? 1.22 : 1;
      // 特別曲用（prs）の刻みギターは、強すぎないよう控えめに
      const rhythmSoft = score.tone === "prs" && (inst === "distGuitar" || inst === "crunch") ? 0.78 : 1;
      const velocity = Math.min(127, Math.round(velocityOf(vol, boost) * strike * rhythmSoft));
      const len = Math.max(20, Math.round(n.durationBeats * PPQ * lenScale * (drumNote === undefined ? n.gate ?? 1 : 1)));
      const push = (pitch: number, at: number, vel: number, length: number, target: { channel: number; list: Ev[] } = { channel, list }): void => {
        const p = Math.max(0, Math.min(127, pitch));
        target.list.push({ tick: at, order: 2, bytes: [0x90 | target.channel, p, vel] });
        target.list.push({ tick: Math.min(at + length, endTick), order: 0, bytes: [0x80 | target.channel, p, 0] });
      };
      if (drumKey !== undefined) {
        push(drumKey, tick, velocity, len);
        // 厚みとパンチ: キックは別のバスドラムを重ね、スネアはポップ・ロック系のセットで手拍子を薄く重ねる
        if (inst === "kick") push(35, tick, Math.round(velocity * 0.55), len);
        if (inst === "snare" && [8, 16, 24, 25].includes(score.drumKit ?? 0)) push(score.tone === "metal" || score.tone === "prs" ? 40 : 39, tick, Math.round(velocity * (score.tone === "metal" || score.tone === "prs" ? 0.55 : 0.32)), len);
        continue;
      }
      const pitch = noteNameToMidi(n.note);
      // ベンド・しゃくり・フォール: 音符に指定があれば、その深さで。なければ、ギターの長い音は下から音程を持ち上げて入る
      const durTicks = Math.max(1, Math.round(n.durationBeats * PPQ));
      const explicitBend = n.bend || n.scoop || n.fall;
      const autoScoop = !explicitBend && (inst === "leadGuitar" || inst === "guitar") && n.durationBeats >= 1 && startBeat > 0;
      const curve = autoScoop ? (rel: number): number => (rel < 16 ? -1 : rel < 34 ? -0.5 : 0) : durTicks >= 60 ? bendCurve(n, durTicks) : null;
      const bendTargets = layer && layer.channel !== DRUM_CHANNEL ? [main, layer] : [main];
      if (curve) {
        for (const t of bendTargets) {
          const setBend = (at: number, semi: number): void => {
            const v = bendValue(semi);
            t.list.push({ tick: Math.max(0, at), order: 1, bytes: [0xe0 | t.channel, v & 0x7f, (v >> 7) & 0x7f] });
          };
          if (autoScoop) {
            setBend(tick - 3, -1);
            setBend(tick + 16, -0.5);
            setBend(tick + 34, 0);
          } else {
            // なめらかに動くよう、およそ12tickごとに値を送る。音の終わりで元に戻す
            setBend(tick - 3, curve(0));
            for (let rel = 12; rel < durTicks - 6; rel += 12) setBend(tick + rel, curve(rel));
            setBend(tick + durTicks - 5, 0);
          }
        }
      }
      // ビブラート: 音が出て少したってから揺れ始め、音の終わりで元の深さに戻す（モジュレーション CC1）
      if (n.vibrato && n.durationBeats >= 0.4 && (inst === undefined || GM_DRUM_NOTE[inst] === undefined)) {
        const depth = Math.max(0, Math.min(1, n.vibrato));
        const base = inst === "leadGuitar" || inst === "lead" || inst === "brass" ? (score.tone === "prs" ? 40 : 26) : 0;
        const peak = Math.max(base, Math.round(depth * 127));
        const delay = Math.round(Math.min(durTicks * 0.3, PPQ * 0.4));
        for (const t of bendTargets) {
          t.list.push({ tick: tick + delay, order: 1, bytes: [0xb0 | t.channel, 1, Math.round(base + (peak - base) * 0.4)] });
          t.list.push({ tick: tick + delay + Math.round(PPQ * 0.15), order: 1, bytes: [0xb0 | t.channel, 1, peak] });
          t.list.push({ tick: tick + durTicks - 5, order: 1, bytes: [0xb0 | t.channel, 1, base] });
        }
      }
      push(pitch, tick, velocity, len);
      if (layer && layerSpec) push(pitch, tick, Math.max(14, Math.round(velocity * layerSpec.gain)), len, layer);
      if (inst === "crunch" || inst === "distGuitar") push(pitch + 7, tick, velocity, len); // パワーコードの5度
      if (inst === "distGuitar" && score.tone !== "prs") push(pitch + 12, tick, Math.round(velocity * 0.45), len);
      // 重低音: メタルのベースには、1オクターブ下の音を重ねる
      if (score.tone !== "rock" && score.tone !== undefined && (inst === "bass" || inst === "slap") && pitch - 12 >= 23) push(pitch - 12, tick, Math.round(velocity * 0.6), len);
      // 重さ: ディストーションギターには、1オクターブ下の音を薄く重ねる
      if ((inst === "distGuitar" || inst === "crunch") && pitch - 12 >= 28) push(pitch - 12, tick, Math.round(velocity * (score.tone === "prs" ? 0.25 : 0.45)), len);
      // 主旋律のエコー（付点8分・付点4分）。テンポに合わせて、少しずつ小さく
      if (inst && ECHO_INSTRUMENTS.has(inst) && n.durationBeats >= 0.4) {
        for (const [beats, gain] of [[0.75, 0.42], [1.5, 0.22]] as const) {
          const at = tick + Math.round(beats * PPQ);
          if (at < endTick) push(pitch, at, Math.max(14, Math.round(velocity * gain)), Math.min(len, PPQ));
        }
      }
      if (inst === "echoGuitar") {
        for (const [beats, gain] of [[1, 0.5], [2, 0.25], [3, 0.12]] as const) {
          const at = tick + Math.round(beats * PPQ);
          if (at < endTick) push(pitch, at, Math.max(14, Math.round(velocity * gain)), Math.min(len, PPQ));
        }
      }
    }
  }

  // 曲の頭の一撃: クラッシュとバスドラムを最大の強さで、同時に鳴らす（ループのたびに、聴き手をつかむ）
  if (score.opening) {
    const list = midiTrackFor(DRUM_CHANNEL);
    if (!list.some((e) => e.bytes[0] === 0xc9)) {
      list.push({ tick: 0, order: 0, bytes: [0xc9, score.drumKit ?? 0] });
      // 打楽器の残響は控えめにする（指定しないと、音源の初期値になる）
      list.push({ tick: 0, order: 0, bytes: [0xb0 | DRUM_CHANNEL, 91, 18] });
    }
    for (const [note, vel, len] of [[49, 127, PPQ * 3], [36, 127, 200], [35, 110, 200], [38, 96, 200]] as const) {
      list.push({ tick: 0, order: 2, bytes: [0x99, note, vel] });
      list.push({ tick: Math.min(len, endTick), order: 0, bytes: [0x89, note, 0] });
    }
  }

  for (const list of events) {
    list.sort((a, b) => a.tick - b.tick || a.order - b.order);
    const bytes: number[] = [];
    let prev = 0;
    for (const e of list) {
      bytes.push(...vlq(e.tick - prev), ...e.bytes);
      prev = e.tick;
    }
    bytes.push(...vlq(Math.max(0, endTick - prev)), 0xff, 0x2f, 0x00);
    tracksBytes.push(bytes);
  }

  const out: number[] = [0x4d, 0x54, 0x68, 0x64, ...u32(6), ...u16(1), ...u16(tracksBytes.length), ...u16(PPQ)];
  for (const t of tracksBytes) out.push(0x4d, 0x54, 0x72, 0x6b, ...u32(t.length), ...t);
  return { midi: Uint8Array.from(out), programs, amps, spreads: spreadRhythmGuitars(rhythmChannels) };
}
