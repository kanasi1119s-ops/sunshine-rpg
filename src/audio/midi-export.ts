import type { FxSpec } from "./fx-chain";
import { timeSignatureOf } from "./time-signature";
import { GM_DEFAULT_BY_WAVE, GM_DRUM_NOTE, GM_LAYER, GM_PROGRAM, METAL_LEAD, SYNTH_LEAD, SYNTH_PAD } from "./gm-map";
import { noteNameToMidi } from "./note";
import { grooveOffsetBeats, humanize, REST, velocityScale, type AmpSetting, type Instrument, type Score, type Track } from "./score";
import { pushBeatsOf, swingOf, trackHumanMult, triangular } from "./groove-feel";
import { makeTempoClock } from "./tempo-map";

/**
 * 曲（Score）を、録音音源（サウンドフォント）で鳴らすための標準MIDIファイル（SMF）に変換する。
 * 楽器はGMの番号に置き換え、ドラムはチャンネル10、左右の位置（pan）・残響・強さも引き継ぐ。
 */

const PPQ = 480;
/** 本物のシンバルの効果音（patch cymbalFx）の GM 番号と、音名（12音の位置）→ 鍵盤（tools/soundfont/build-cymbal-fx.mjs の並び）。 */
const CYMBAL_FX_PROGRAM = 127;
const REV_LENS = [0.25, 0.35, 0.5, 0.7, 1, 1.4, 2, 2.8, 4];
const SWELL_LENS = [...REV_LENS, 5.6, 8];
const CYMBAL_FX_FAMILY: { key: number; lens?: number[] }[] = [
  { key: 36, lens: REV_LENS }, { key: 36, lens: REV_LENS }, // C・C#＝逆再生クラッシュ
  { key: 48, lens: REV_LENS }, { key: 48, lens: REV_LENS }, // D・D#＝逆再生チャイナ
  { key: 60, lens: SWELL_LENS }, // E＝スウェル（ロールのクレッシェンド）
  { key: 72 }, { key: 73 }, { key: 74 }, { key: 75 }, // F＝クラッシュ1の一打・F#＝クラッシュ2・G＝チャイナ1・G#＝チャイナ2
  { key: 76 }, { key: 76 }, // A・A#＝サスペンデッドシンバルのふちの強打
  { key: 77 }, // B＝ロールのディミヌエンド（約21秒）
];
const DRUM_CHANNEL = 9;
/** ピッチベンドの幅（半音）。チャンネルごとに RPN で設定する。±12半音を 0〜16383 に割りあてる。 */
const BEND_RANGE = 12;
/** ベンドの「戻し」（ピッチ 0 へ）のうち、余韻のあとまで遅らせたもの。次の音が来たら前倒しする */
const pendingBendReset = new WeakMap<object, { tick: number }>();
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
export function bendCurve(n: { bend?: number; scoop?: number; fall?: number; slide?: number; bendT?: number; scoopT?: number; fallAt?: number }, durTicks: number): ((rel: number) => number) | null {
  const bend = clampSemi(n.bend ?? 0);
  const scoop = clampSemi(n.scoop ?? 0);
  const fall = clampSemi(n.fall ?? 0);
  const slide = clampSemi(n.slide ?? 0);
  if (!bend && !scoop && !fall && !slide) return null;
  // 形のパラメータ（bendT＝上がる拍数、scoopT＝しゃくりの拍数、fallAt＝戻し始める位置の割合）。省略は今までの値
  const scoopEnd = Math.max(1, n.scoopT ? Math.min(durTicks, n.scoopT * PPQ) : Math.min(durTicks * 0.4, PPQ * 0.3));
  const bendEnd = Math.max(1, n.bendT ? Math.min(durTicks, n.bendT * PPQ) : Math.min(durTicks * 0.35, PPQ * 0.5));
  const fallStart = durTicks * (n.fallAt ?? 0.7);
  // スライド: 音の 15% から 75% の間で、行き先の音程までなめらかに動く
  const slideStart = durTicks * 0.15;
  const slideLen = Math.max(1, durTicks * 0.6);
  return (rel) => {
    const sc = scoop && rel < scoopEnd ? -scoop * (1 - smooth(rel / scoopEnd)) : 0;
    const bd = bend ? bend * smooth(rel / bendEnd) : 0;
    const fl = fall && rel > fallStart ? -fall * smooth((rel - fallStart) / Math.max(1, durTicks - fallStart)) : 0;
    const sl = slide ? slide * smooth((rel - slideStart) / slideLen) : 0;
    return sc + bd + fl + sl;
  };
}

/** グライド（アームの揺れ）: 2 つの正弦波（速さ比 1 : 1.7）を足した、ゆっくり不規則な ±depth セントの揺れ。phase は音ごとに変える。 */
export function glideCurve(spec: { depth?: number; rate?: number }, durTicks: number, relSec: (rel: number) => number, phase = 0): (rel: number) => number {
  const rate = Math.max(0.05, Math.min(1, spec.rate ?? 0.2));
  const depth = Math.max(20, Math.min(150, spec.depth ?? 100)) / 100;
  return (rel) => {
    const t = relSec(rel);
    const fade = smooth(t / 0.4) * smooth((durTicks - rel) / 90);
    return depth * fade * (0.62 * Math.sin(2 * Math.PI * rate * t + phase) + 0.38 * Math.sin(2 * Math.PI * rate * 1.7 * t + phase * 2.3 + 1));
  };
}

/** ビブラートの自前生成（ピッチベンドの正弦波）。rate＝Hz、depth＝セント、delay＝揺れ始めるまでの tick。relSec は音の頭からの経過秒。 */
export function vibratoCurve(spec: { rate?: number; depth?: number; delay?: number }, durTicks: number, relSec: (rel: number) => number, minDelayTicks = 0): (rel: number) => number {
  const rate = Math.max(3, Math.min(8, spec.rate ?? 5.5));
  const depth = Math.max(8, Math.min(60, spec.depth ?? 30)) / 100;
  const delayTicks = Math.max(minDelayTicks, Math.round((spec.delay ?? 0.4) * PPQ));
  const delaySec = relSec(delayTicks);
  return (rel) => {
    if (rel < delayTicks) return 0;
    const t = relSec(rel) - delaySec;
    const fadeIn = smooth(t / 0.25);
    const fadeOut = smooth((durTicks - rel) / 60);
    // 機械的な正弦波に聞こえないよう、速さを±8%・深さを±15%、ゆっくり揺らす（人の指のむら）
    const w = 0.37 * 2 * Math.PI;
    const phase = 2 * Math.PI * rate * (t + (0.08 / w) * (1 - Math.cos(w * t)));
    const wob = 1 + 0.15 * Math.sin(0.53 * 2 * Math.PI * t + 1);
    return depth * wob * fadeIn * fadeOut * Math.sin(phase);
  };
}

interface Ev {
  tick: number;
  /** 同じ時刻の順序（ノートオフ→その他→ノートオン）。 */
  order: number;
  bytes: number[];
  /** 自動のエコーの音の合図（鳴らす合図にも、止める合図にも付ける）。 */
  echo?: boolean;
  /** エコーを鳴らす合図に付ける、そのエコーを止める合図（settleEchoOffs が、鳴らした順に組にして読む）。 */
  echoOff?: Ev;
}

/**
 * エコーの音が、弾いた音（元の音）のじゃまをしないようにする（2026-12-23。人間に確かめてから直した）。
 * 動かした「エコーを止める合図」の数を返す（later: あとへ待たせた数・earlier: 手前へ寄せた数）。
 *
 * エコーは、元の音と同じチャンネル・同じ高さで鳴らす。シンセ（SpessaSynth）は、同じ高さの音がいくつも鳴っているとき、
 * 止める合図（ノートオフ）が来るたびに、「先に鳴らした音」から順に1つずつ止める。合図に「どの音を止めるか」の名前は付いていない。
 * だから、エコーを止める合図が来ると、先に鳴っている元の音のほうが止まり、小さいエコーの音だけが残っていた
 * （1つめのエコーを止める合図は 1.75拍に来るので、1.75拍より長い音は、必ずそこで止まっていた。4拍のリードが、途中から 11〜20dB 小さい）。
 * 短い音でも、同じ高さを、前の音のエコーが鳴っているうちにもう一度弾くと、止める合図の相手が1つずつずれて、
 * 弾いた音が書いた長さより長く鳴ったり（前の音のエコーが先に止まる）、早く切れたり（エコーを止める合図に止められる）していた。
 *
 * 直し方: シンセと同じ順番（先に鳴らした音から止める）で合図を読んで、エコーを止める合図の時刻だけを動かす。
 *   1. エコーを止める合図は、元の音を止めない。いちばん古い音が元の音のときは、その元の音が止まるまで待たせる
 *      （のばしている元の音は、書いた長さまで鳴る。エコーの音は、元の音と一緒に止まる）。
 *   2. 元の音を止める合図が来たとき、その元の音より先に鳴っているエコーの音が残っていたら、そのエコーを止める合図を、同じ時刻へ寄せる
 *      （元の音は、書いた時刻に止まる。前の音のエコーは、そこで止まる）。
 * こうすると、元の音は、エコーなし（noRestrike）で書いたときと、まったく同じ時刻に止まる。
 *
 * 変えないこと: 鳴らす合図（元の音もエコーも。時刻・強さ）。元の音を止める合図。エコーを止める合図の数。
 * エコーどうしのずれ（古いエコーが、新しいエコーの合図で止まる）は、元の音に関わらないので、そのまま。
 * 動かす合図が1つもない曲は、1バイトも変わらない。曲に echoCut: true を書くと、ここを通らない（2026-12-23 より前の鳴り方）。
 * list は、1つのチャンネルのイベントの置き場。時刻を書きかえるだけで、並べ替えはしない（あとで、まとめて並べ替える）。
 */
function settleEchoOffs(list: Ev[]): { later: number; earlier: number } {
  const byPitch = new Map<number, Ev[]>();
  for (const e of list) {
    const kind = e.bytes[0] & 0xf0;
    if (kind !== 0x90 && kind !== 0x80) continue;
    const evs = byPitch.get(e.bytes[1]);
    if (evs) evs.push(e);
    else byPitch.set(e.bytes[1], [e]);
  }
  let later = 0, earlier = 0;
  for (const all of byPitch.values()) {
    if (!all.some((e) => e.echo)) continue;
    // 時刻の順（同じ時刻は、止める → 鳴らす。あとの並べ替えと同じ決まり。sort は安定なので、同じ時刻・同じ種類は、書いた順のまま）。
    // エコーを止める合図は、ここでは読まない（鳴らす合図に付いている組の相手を、下の pool に入れて読む）
    const evs = all.filter((e) => !(e.echo && (e.bytes[0] & 0xf0) === 0x80)).sort((a, b) => a.tick - b.tick || a.order - b.order);
    /** 鳴らした音（鳴らした順）。true はエコーの音、false は元の音。head より前は、もう止まった音。 */
    const voices: boolean[] = [];
    let head = 0;
    /** まだ使っていない「エコーを止める合図」（もとの時刻の順）。数は、鳴っているエコーの音の数と同じ。 */
    const pool: Ev[] = [];
    /** いちばん早い「エコーを止める合図」を、時刻 t に使って、いちばん古い音（エコーの音）を止める。 */
    const use = (t: number): void => {
      const e = pool.shift()!;
      if (e.tick < t) later++;
      else if (e.tick > t) earlier++;
      e.tick = t;
      head++;
    };
    const headIsEcho = (): boolean => head < voices.length && voices[head];
    let i = 0;
    for (;;) {
      // 次に読む時刻: 鳴らす合図・元の音を止める合図の時刻か、いちばん古い音がエコーのときは、いちばん早い「エコーを止める合図」の時刻。
      // いちばん古い音が元の音のあいだは、エコーを止める合図は使えない（元の音を止める合図が来るまで待つ）
      const t = Math.min(i < evs.length ? evs[i].tick : Infinity, pool.length > 0 && headIsEcho() ? pool[0].tick : Infinity);
      if (t === Infinity) break;
      let j = i;
      while (j < evs.length && evs[j].tick === t) j++;
      // ① 元の音を止める合図: いちばん古い「元の音」を止める。その前に鳴っているエコーの音は、合図を寄せて、ここで先に止める
      for (let k = i; k < j; k++) {
        if ((evs[k].bytes[0] & 0xf0) !== 0x80) continue;
        let m = head;
        while (m < voices.length && voices[m]) m++;
        if (m >= voices.length) {
          // 鳴っている元の音が無い（ふつうは起きない）。シンセと同じに、いちばん古い音が止まるものとして数える
          if (head < voices.length) head++;
          continue;
        }
        while (head < m && pool.length > 0) use(t);
        head++;
      }
      // ② 時刻の来た「エコーを止める合図」: いちばん古い音がエコーの音なら、止める。元の音なら、使わずに待つ
      while (pool.length > 0 && pool[0].tick <= t && headIsEcho()) use(t);
      // ③ 鳴らす合図
      for (let k = i; k < j; k++) {
        const e = evs[k];
        if ((e.bytes[0] & 0xf0) !== 0x90) continue;
        voices.push(!!e.echo);
        if (e.echo && e.echoOff) {
          let at = pool.length;
          while (at > 0 && pool[at - 1].tick > e.echoOff.tick) at--;
          pool.splice(at, 0, e.echoOff);
        }
      }
      i = j;
    }
  }
  return { later, earlier };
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
function velocityOf(volume: number, boost: number, trackVolume = volume, wide = false): number {
  // 音量の大きいパートは 34 + 音量×430 が 127 を超え、弱い音も 127 に張りついて強弱が消えていた。
  // 127 に収まる分を「そのパートの最大の強さ」とし、音ごとの強さの比（volume / trackVolume）をその上にかける
  if (!(trackVolume > 0)) return Math.max(18, Math.min(127, Math.round((34 + volume * 430) * boost)));
  const ratio = volume / trackVolume;
  if (wide) {
    // 強弱を広げる版: 下駄を小さく（34→8）、比を少し強調して、弱い音をはっきり弱くする
    const top = Math.min(127 / boost, 34 + trackVolume * 430);
    return Math.max(10, Math.min(127, Math.round((8 + (top - 8) * Math.pow(ratio, 1.25)) * boost)));
  }
  const full = Math.min(127 / boost - 34, trackVolume * 430);
  return Math.max(18, Math.min(127, Math.round((34 + full * ratio) * boost)));
}

// 楽器ごとの強さの補正（録音音源は楽器によって元の大きさが違うため）
const BOOST: Partial<Record<Instrument, number>> = { brass: 0.95, slap: 1.0, strings: 1.05, pad: 1.0, guitar: 1.0, crunch: 0.95, distGuitar: 0.9, leadGuitar: 0.95, lead: 0.9, bass: 1.05, sub808: 1.0, keys: 1.0, piano: 1.05, harpsichord: 1.05, bell: 1.0, kick: 1.0, snare: 1.0, hihat: 0.9, crash: 0.95 };
/**
 * トラックの音量（Track.volume）が「頭打ち」になる値（2026-12-23。作曲ソフトの「弾く強さ」のつまみが、効く範囲を示すために使う）。
 * volume は音の大きさではなく弾く強さ（ベロシティ）になり、34 + volume×430 が 127 に届くと、それより上は何も変わらない。
 * 楽器ごとの補正（BOOST）で少し違う（ベース・ピアノ 約0.20、ふつう 約0.22、リード・ハイハット 約0.25）。
 */
export function volumeCeiling(inst: Instrument | undefined): number {
  const boost = inst ? BOOST[inst] ?? 1 : 1;
  return (127 / boost - 34) / 430;
}
// 残響の量（MIDIのCC91）
const REVERB: Partial<Record<Instrument, number>> = { pad: 70, choir: 80, strings: 55, bell: 70, chime: 60, echoGuitar: 60, bird: 40, wind: 60, stream: 40, rain: 40, lead: 40, leadGuitar: 40, piano: 40, keys: 35, guitar: 35 };
// コーラス（音を広げる揺らぎ）の量（MIDIのCC93）
const CHORUS: Partial<Record<Instrument, number>> = { strings: 30, pad: 35, choir: 30, keys: 22, guitar: 0, echoGuitar: 20, crunch: 12, distGuitar: 8, bell: 12, harpsichord: 10 };
/** 歪ませないアンプ（これらのときは、元の音色をそのまま使う）。 */
const CLEAN_AMP_TYPES = new Set<string>(["clean", "jazz", "funk", "lofi", "retro8bit", "radio", "delicate", "crystal", "sparkleClean", "jpopClean"]);
// ギター類の自動の揺れ（2026-10-16、人間の指示「削除すんじゃなくて使わなければいいだけ」）: 10/15 に全曲から外したのを戻す。
// 曲が guitarWobble: false のときだけ、リードギターのふくらみ・ギター類の音程のずれ・リードギターの自動ビブラートを付けない（「ゴムが伸びたような音」がいやな曲）
const SWELL_INSTRUMENTS = new Set<Instrument>(["lead", "leadGuitar", "pad", "strings", "choir", "brass"]);
const DETUNE_INSTRUMENTS = new Set<Instrument>(["lead", "leadGuitar", "guitar", "echoGuitar", "strings", "pad", "brass"]);
const GUITAR_WOBBLE = new Set<Instrument>(["leadGuitar", "guitar", "echoGuitar"]);
/** この曲で、この楽器に自動の揺れを付けるか。 */
function wobbleOk(score: Score, inst: Instrument | undefined): boolean {
  return !(score.guitarWobble === false && inst !== undefined && GUITAR_WOBBLE.has(inst));
}
const ECHO_INSTRUMENTS = new Set<Instrument>(["lead", "leadGuitar", "cowbell", "bell", "keys"]);

function channelKey(track: Track, program: number): string {
  // 残響・コーラス・明るさ・キックへの凹みが違うパートは、別のチャンネルに分ける
  const mix = [track.reverb, track.chorus, track.bright, track.duck].some((v) => v !== undefined) ? `|${track.reverb ?? ""},${track.chorus ?? ""},${track.bright ?? ""},${track.duck ?? ""}` : "";
  // 音程のずれ・立ち上がり・余韻が違うパートも、別のチャンネルに分ける
  const tone = [track.detune, track.attack, track.release].some((v) => v) ? `|t${track.detune ?? 0},${track.attack ?? ""},${track.release ?? ""}` : "";
  const stem = track.stemKey ? `|stem:${track.stemKey}` : "";
  return `${program}|${(track.pan ?? 0).toFixed(2)}|${track.instrument ?? track.waveform}${mix}${tone}${stem}`;
}
const clamp127 = (v: number): number => Math.max(0, Math.min(127, Math.round(v)));
/** ドラムの太鼓の種類 → GMのキー */
const DRUM_GROUP_KEYS = { kick: [35, 36], snare: [37, 38, 39, 40], hat: [42, 44, 46], tom: [41, 43, 45, 47, 48, 50], crash: [49, 51, 52, 53, 55, 57, 59] } as const;

// 半開きのハイハット（NoteEvent.half）を鳴らす鍵盤。作曲ソフトがドラム音源を選ぶときに決める（95 の録音がある音源は 95、ほかはオープンの 46）
let hihatHalfKey = 46;
export function setHihatHalfKey(key: number): void {
  hihatHalfKey = key;
}
export function scoreToMidi(score: Score): Uint8Array {
  return scoreToMidiInfo(score).midi;
}

/** MIDIと、チャンネルごとの楽器（GMの番号）。機材（アンプ・ドラムの仕上げ）を選ぶために使う。 */
export function scoreToMidiInfo(score: Score, opts?: { only?: Set<number> }): { midi: Uint8Array; programs: Record<number, number>; amps: Record<number, { amp: AmpSetting; pan: number }>; fx: Record<number, FxSpec[]>; stemChannels: Record<string, number[]>; trackChannels: number[]; channelKeys: string[][]; /** 動かした「エコーを止める合図」の数（settleEchoOffs）。echoOffsHeld は、元の音が止まるまで待たせた数。echoOffsPulled は、元の音が止まる時刻へ寄せた数。 */ echoOffsHeld: number; echoOffsPulled: number; /** 重ねの音のチャンネル → 元のチャンネル（新しいミキサーの決まり mixRules: 2 の曲だけ。重ねの音を、元のチャンネルのエフェクターと音量に通すために使う）。 */ layerOf: Record<number, number>; /** チャンネルごとの音量（dB）のうち、シンセの中でかける分（mixRules: 2 の曲だけ。0dB のチャンネルは入らない。重ねの音のチャンネルには、元のチャンネルと同じ値が入る）。鳴らす側（offline-render.ts・sampled-engine.ts）が、シンセのチャンネルの音量に k 倍をかけ、アンプの入口（AmpRack）で 1/k 倍にもどす。 */ synthGainDb: Record<number, number> } {
  /** トラックごとの、チャンネルの見分け（楽器・左右・残響など。同じ見分けのトラックは1つのチャンネルを共有する）。channelGroups が使う */
  const keysOf = new Map<number, string[]>();
  let curTrack = -1;
  const fx: Record<number, FxSpec[]> = {};
  /**
   * 新しいミキサーの決まり（Score.mixRules が 2 以上。2026-12-24）:
   *   ・音量（gainDb）が、シンセの中の残響・コーラスにも効く（音量を下げると、残響も同じだけ下がる）。
   *     残響とコーラスは、シンセの中で混ぜて、アンプ・エフェクター・音量（エフェクターの最後の増幅）を通らずに出てくる。だから、音量を k 倍にするチャンネルは、
   *     シンセの中のチャンネルの音量も k 倍にして（残響・コーラスへ送る音も k 倍になる）、アンプの入口で 1/k 倍にもどす（アンプとエフェクターに入る音は、前と同じ大きさ）。
   *     MIDI は変えない（synthGainDb で、鳴らす側に伝える）。
   *   ・ベース・キーボード・パッドの「重ねの音」が、元のチャンネルのエフェクターと音量を通る（layerOf で、鳴らす側に伝える）。
   * 書いていない曲（前に作った曲）は、前の決まりのまま（音が変わらない）。
   */
  const mix2 = (score.mixRules ?? 1) >= 2;
  /** チャンネルごとの音量（dB）。fx と同じく、そのチャンネルで fx か gainDb を書いた最後のトラックの値。 */
  const chanGainDb = new Map<number, number>();
  /** 重ねの音のチャンネル → 元のチャンネル（mix2 のときだけ）。トラックを全部見たあとに決める。 */
  const layerOf: Record<number, number> = {};
  /** [重ねの音のチャンネル, 元のチャンネル] の組と、元の音（重ねではない音）が使っているチャンネル。 */
  const layerPairs: [number, number][] = [];
  const mainChans = new Set<number>();
  /** チャンネルごとの音量（dB）のうち、シンセの中でかける分（mix2 のときだけ）。 */
  const synthGainDb: Record<number, number> = {};
  /** stemKey ごとの MIDI チャンネル（自動ミックスの解析用。stemKey のあるトラックだけ） */
  const stemChannels: Record<string, number[]> = {};
  /** トラックごとの MIDI チャンネル（同じチャンネルを共有するパートの見分けに使う） */
  const trackChannelOf = new Map<Track, number>();
  const programs: Record<number, number> = {};
  const amps: Record<number, { amp: AmpSetting; pan: number }> = {};
  const tracksBytes: number[][] = [];
  // 指揮者トラック（テンポと曲の長さ）
  const totalBeats = Math.max(...score.tracks.map((t) => t.notes.reduce((s, n) => s + n.durationBeats, 0)));
  const endTick = Math.round(totalBeats * PPQ);
  const clock = makeTempoClock(score.tempoBpm, score.tempoMap);
  const tempoBytes = (bpm: number): number[] => {
    const usec = Math.round(60_000_000 / bpm);
    return [0xff, 0x51, 0x03, (usec >> 16) & 255, (usec >> 8) & 255, usec & 255];
  };
  const conductor: number[] = [0, ...tempoBytes(clock.segs[0].bpm)];
  // 拍子（例: 7/8 → 分子7・分母は2の3乗）
  const sig = timeSignatureOf(score);
  conductor.push(0, 0xff, 0x58, 0x04, sig.num, Math.round(Math.log2(sig.den)), 24, 8);
  // ループの始まりと終わり（曲の頭から最後の拍まで、ぴったりくり返す）
  const marker = (text: string): number[] => [0xff, 0x06, text.length, ...[...text].map((c) => c.charCodeAt(0))];
  conductor.push(0, ...marker("loopstart"));
  // テンポマップ: 途中のテンポの変わり目（tempoMap が無い曲は何も足さない）
  let prevTempoTick = 0;
  for (const seg of clock.segs.slice(1)) {
    const at = Math.round(seg.beat * PPQ);
    if (at <= 0 || at >= endTick) continue;
    conductor.push(...vlq(at - prevTempoTick), ...tempoBytes(seg.bpm));
    prevTempoTick = at;
  }
  conductor.push(...vlq(endTick - prevTempoTick), ...marker("loopend"));
  conductor.push(0, 0xff, 0x2f, 0x00);
  tracksBytes.push(conductor);

  const channelOf = new Map<string, number>();
  let nextChannel = 0;
  const allocate = (key: string): number => {
    if (curTrack >= 0) keysOf.set(curTrack, [...(keysOf.get(curTrack) ?? []), key]);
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
  /** 自動のエコーの音を入れたチャンネルの、イベントの置き場（settleEchoOffs が読む）。 */
  const echoLists = new Set<Ev[]>();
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

  const H = Math.max(0, Math.min(1, Number(score.human) || 0));
  /** 同じ入力なら同じ結果になる 0〜1 の疑似乱数（人間らしさのばらつき用）。 */
  const rnd = (a: number): number => { const x = Math.sin(a * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); };
  /** タイミング・強さのずれの元になる 0.93〜1.07 の値。humanDist が "triangle" なら三角分布（2つの一様な値の平均）。 */
  const hz = (x: number): number => (score.humanDist === "triangle" ? triangular(humanize(x), humanize(x + 17.3)) : humanize(x));
  // キックが鳴る位置（サイドチェイン風の音量の凹みと、lockToKick に使う）
  const kickTicks: number[] = [];
  const kickBeats: number[] = [];
  for (const t of score.tracks) {
    if (t.instrument !== "kick") continue;
    let b = 0;
    const sw = swingOf(score, t);
    const pushB = pushBeatsOf(t, score.tempoBpm);
    for (const n of t.notes) {
      if (n.note !== REST) {
        kickTicks.push(Math.max(0, Math.round((b + grooveOffsetBeats(sw.swing, pushB, b, sw.swing16)) * PPQ)));
        kickBeats.push(b);
      }
      b += n.durationBeats;
    }
  }
  kickBeats.sort((a, b) => a - b);
  // lockToKick: キックと同じ種・同じ幅でずらすための、キックの音の「タイミングのずれ」（ティック）
  const kickTrack = score.tracks.find((t) => t.instrument === "kick");
  const DRUM_SEED = (DRUM_CHANNEL + 1) * 7.31;
  const kickJitterAt = (kb: number): number => {
    if (!kickTrack || kb <= 0) return 0;
    const hm = trackHumanMult(score, kickTrack);
    if (hm === 0) return 0;
    const Ht = H * hm * (kickTrack.humanTiming ?? 1);
    return Math.round((hz(clock.beatToSec(kb) + 3.7 + DRUM_SEED) - 1) * (score.edition === "real" ? 1.6 : 1) * 45 * (1 + 2.5 * Ht));
  };
  const nearestKickBeat = (beat: number): number | null => {
    let lo = 0, hi = kickBeats.length - 1, best: number | null = null;
    while (lo <= hi) {
      const mid = (lo + hi) >> 1;
      if (kickBeats[mid] <= beat + 1e-9) { best = kickBeats[mid]; lo = mid + 1; } else hi = mid - 1;
    }
    return best !== null && beat - best <= 0.25 + 1e-9 ? best : null;
  };
  kickTicks.sort((a, b) => a - b);
  const uniqueKicks = kickTicks.filter((t, i) => i === 0 || t - kickTicks[i - 1] > 10);
  for (const [ti, track] of score.tracks.entries()) {
    // 2026-12-04: チャンネルが 15 をこえる曲は、トラックを組に分けて組ごとに MIDI を作る（channelGroups）。only にない組のトラックは飛ばす
    if (opts?.only && !opts.only.has(ti)) continue;
    curTrack = ti;
    const inst = track.instrument;
    const drumNote = inst ? GM_DRUM_NOTE[inst] : undefined;
    const isDrum = drumNote !== undefined;
    // パート別の human（Track.human／Score.humanRoles。指定が無ければ 1 で、今までと同じ）
    const hm = trackHumanMult(score, track);
    const quant = hm === 0;
    const Hp = H * hm;
    const Ht = Hp * (track.humanTiming ?? 1);
    const Hv = Hp * (track.humanVelocity ?? 1);
    const trackSwing = swingOf(score, track);
    const trackPush = pushBeatsOf(track, score.tempoBpm);
    const lockKick = !isDrum && (track.lockToKick ?? (score.lockToKick === true && (inst === "bass")));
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
        if (!list.some((e) => e.bytes[0] === 0xc9)) list.push({ tick: 0, order: 0, bytes: [0xc9, score.drumKit ?? 0] });
        // 太鼓ごとのミックス（ドラムNRPN: 26=音量、28=左右、29=残響。データ120が標準の音量、64が中央）
        if (score.drumMix && !list.some((e) => e.bytes[0] === 0xb9 && e.bytes[1] === 99 && e.bytes[2] !== 24)) {
          for (const [group, cfg] of Object.entries(score.drumMix) as [keyof typeof DRUM_GROUP_KEYS, { level?: number; pan?: number; reverb?: number; spread?: number; tune?: number }][]) {
            for (const key of DRUM_GROUP_KEYS[group] ?? []) {
              const put = (msb: number, data: number): void => { for (const [cc, v] of [[99, msb], [98, key], [6, clamp127(data)]] as const) list.push({ tick: 0, order: 0, bytes: [0xb9, cc, v] }); };
              if (cfg.level !== undefined) put(26, 120 * Math.max(0, Math.min(1.05, cfg.level)));
              if (cfg.pan !== undefined) put(28, Math.max(1, 64 + Math.max(-1, Math.min(1, cfg.pan)) * 63));
              // タムの広がり: 高いタムを左、低いフロアを右へ振り分ける（聴き手から見て。ドラマー視点のセット配置）
              if (group === "tom" && cfg.spread !== undefined) {
                const order = [50, 48, 47, 45, 43, 41];
                const at = order.indexOf(key);
                const pos = at < 0 ? 0 : (at / (order.length - 1)) * 2 - 1;
                put(28, Math.max(1, 64 + Math.max(-1, Math.min(1, (cfg.pan ?? 0) + pos * Math.min(1, cfg.spread))) * 63));
              }
              if (cfg.tune !== undefined) put(24, 64 + Math.max(-6, Math.min(6, cfg.tune)) * 2);
              if (cfg.reverb !== undefined) put(29, cfg.reverb * 127);
            }
          }
          for (const [cc, v] of [[99, 127], [98, 127]] as const) list.push({ tick: 0, order: 0, bytes: [0xb9, cc, v] });
        }
        // スネアの音程調整（ドラムNRPN 24: データ64が元のまま、1あたり50セント）
        if (score.snareTune && score.drumMix?.snare?.tune === undefined) {
          const data = Math.max(0, Math.min(127, Math.round(64 + score.snareTune * 2)));
          for (const key of [38, 40]) for (const [cc, v] of [[99, 24], [98, key], [6, data]] as const) list.push({ tick: 0, order: 0, bytes: [0xb9, cc, v] });
          for (const [cc, v] of [[99, 127], [98, 127]] as const) list.push({ tick: 0, order: 0, bytes: [0xb9, cc, v] });
        }
      } else if (!list.some((e) => e.bytes[0] === (0xc0 | channel))) {
        const pan = Math.round(64 + (track.pan ?? 0) * 63);
        // 128 以上の番号は「バンク×128＋番号」（2026-10-25。GM の 0〜127 が足りなくなったので、追加の音源はバンク 1 以上にも置く）
        if (prog >= 128) list.push({ tick: 0, order: -1, bytes: [0xb0 | channel, 0, Math.min(127, prog >> 7)] });
        list.push({ tick: 0, order: 0, bytes: [0xc0 | channel, prog & 127] });
        list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 7, Math.round(118 * gainBoost)] });
        list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 10, Math.max(0, Math.min(127, pan))] });
        list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 91, track.reverb !== undefined ? clamp127(track.reverb * 127) : inst ? REVERB[inst] ?? 30 : 30] });
        list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 93, track.chorus !== undefined ? clamp127(track.chorus * 127) : inst ? CHORUS[inst] ?? 0 : 0] });
        // 明るさ（CC74。64が標準。下げると高域が丸くなる）
        if (track.bright) list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 74, clamp127(64 + Math.max(-1, Math.min(0.5, track.bright)) * 48)] });
        // ピッチベンドの幅を ±12半音に（RPN 0）。ベンド・しゃくり・フォールの深さに使う
        for (const [cc, v] of [[101, 0], [100, 0], [6, BEND_RANGE], [38, 0], [101, 127], [100, 127]] as const) list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, cc, v] });
        // 音程のずれ（RPN 1 ＝チャンネルのファインチューン。セント単位、±100セントを 0〜16383 に）
        if (track.detune) {
          const v = Math.max(0, Math.min(0x3fff, Math.round(0x2000 + (Math.max(-50, Math.min(50, track.detune)) / 100) * 0x2000)));
          for (const [cc, d] of [[101, 0], [100, 1], [6, (v >> 7) & 0x7f], [38, v & 0x7f], [101, 127], [100, 127]] as const) list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, cc, d] });
        }
        // 立ち上がり（CC73）と余韻（CC72）。64 が音源のまま
        if (track.attack !== undefined) list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 73, clamp127(Math.max(0, Math.min(1, track.attack)) * 127)] });
        if (track.release !== undefined) list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 72, clamp127(Math.max(0, Math.min(1, track.release)) * 127)] });
        // 主旋律の楽器には、揺らぎ（ビブラート）を少し。guitarWobble: false の曲のリードギターには付けない（「ゴムが伸びたような音」。banned-sounds 17）
        if ((inst === "leadGuitar" && wobbleOk(score, inst)) || inst === "lead" || inst === "brass") list.push({ tick: 0, order: 0, bytes: [0xb0 | channel, 1, score.tone === "prs" ? 40 : 26] });
      }
      return { channel, list };
    };
    const main = setupChannel(program, channelKey(track, program), 1);
    const channel = main.channel;
    trackChannelOf.set(track, channel);
    const stemList = track.stemKey ? (stemChannels[track.stemKey] ??= []) : null;
    if (stemList && !stemList.includes(channel)) stemList.push(channel);
    // ばらつきの種は、チャンネルごと。同じチャンネルに重ねた声部（ギターのストロークの各弦など）は、同じようにずれて、和音がそろったままになる
    const trackSeed = (channel + 1) * 7.31;
    if (channel !== DRUM_CHANNEL) programs[channel] = program;
    if (track.fx?.length || track.gainDb) {
      fx[channel] = [...(track.fx ?? []), ...(track.gainDb ? [{ type: "boost" as const, gain: Math.max(-12, Math.min(18, track.gainDb)) }] : [])];
      chanGainDb.set(channel, track.gainDb ? Math.max(-12, Math.min(18, track.gainDb)) : 0);
    }
    if (channel !== DRUM_CHANNEL && track.amp) amps[channel] = { amp: track.amp, pan: track.pan ?? 0 };
    const list = main.list;
    const layerSpec = inst && track.program === undefined ? GM_LAYER[inst] : undefined;
    const layer = layerSpec ? setupChannel(layerSpec.program, `${channelKey(track, layerSpec.program)}|layer`, 1) : null;
    if (layer && layer.channel !== DRUM_CHANNEL) programs[layer.channel] = layerSpec!.program;
    mainChans.add(channel);
    if (layer && layer.channel !== DRUM_CHANNEL && channel !== DRUM_CHANNEL) layerPairs.push([layer.channel, channel]);
    if (layer && stemList && !stemList.includes(layer.channel)) stemList.push(layer.channel);
    // ピアノ系は、およそ1小節ごとにペダルを踏み替えて、音をつなげる
    if ((inst === "piano" || inst === "keys") && track.pedal) {
      // ペダルの指定がある: chord／bar は踏み替える拍（changes）で、none は踏まない
      if (track.pedal.mode !== "none") {
        const points = [0, ...track.pedal.changes.map((b) => Math.round(b * PPQ))].filter((t, i, a2) => t < endTick && (i === 0 || t > a2[i - 1]));
        for (const at of points) {
          for (const c of layer ? [channel, layer.channel] : [channel]) {
            const l = c === channel ? list : layer!.list;
            if (at > 0) l.push({ tick: at - 6, order: 1, bytes: [0xb0 | c, 64, 0] });
            l.push({ tick: at, order: 1, bytes: [0xb0 | c, 64, 127] });
          }
        }
      }
    } else if (inst === "piano" || inst === "keys") {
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
    // キックに合わせた音量の凹み（duck）。キックの頭で凹み、約0.45拍かけて戻る（CC7。音量は値の2乗に比例するので平方根で）
    if (track.duck && track.duck > 0 && !isDrum && channel !== DRUM_CHANNEL) {
      const base = Math.round(118);
      const depth = Math.max(0, Math.min(0.95, track.duck));
      const REL = Math.round(PPQ * 0.45);
      const gainAt = (t: number): number => 1 - depth * (1 - t / REL) ** 2;
      uniqueKicks.forEach((kt, i) => {
        const nextKick = uniqueKicks[i + 1] ?? Infinity;
        for (const frac of [0, 0.2, 0.4, 0.6, 0.8, 1]) {
          const at = kt + Math.round(REL * frac);
          if (at >= nextKick - 4 && frac > 0) break;
          list.push({ tick: at, order: 1, bytes: [0xb0 | channel, 7, clamp127(base * Math.sqrt(gainAt(REL * frac)))] });
        }
      });
    }
    const boost = inst ? BOOST[inst] ?? 1 : 1;
    // シンバルは、たたいたら次にたたくまで（最長 8 拍）鳴り続ける。すぐに止めない（人間の指摘 2026-10-14）
    // ドラム全般も同じ: 半分で切らず、次に同じ音をたたくまで（シンバル最長 8 拍、ほかの太鼓は最長 2 拍）鳴らす。閉じたハイハットだけ従来どおり短い
    const cymbalStarts: number[] = [];
    // 2026-10-21 人間「シンバル系なりとか少し伸ばして」: 次に「同じシンバル」をたたくまで鳴らす（クラッシュのあとにライドを刻んでも、クラッシュは止めない）
    const cymbalNotes: string[] = [];
    if (isDrum && inst !== "hihat") { let bb = 0; for (const q of track.notes) { if (q.note !== REST) { cymbalStarts.push(bb); cymbalNotes.push(inst === "crash" ? (["B3", "A3", "C3", "C#2", "G#2", "DB2", "AB2"].includes(q.note.toUpperCase()) ? q.note.toUpperCase() : (q.note[0] ?? "C").toUpperCase()) : "x"); } bb += q.durationBeats; } }
    let cymbalIdx = 0;
    let beat = 0;
    for (const n of track.notes) {
      const startBeat = beat;
      beat += n.durationBeats;
      if (n.note === REST) continue;
      const secStart = clock.beatToSec(startBeat);
      // 手で弾いたような、ごくわずかなタイミングのずれ（鍵盤・ギター・ベース）
      // 実楽器版は、人が演奏するように、タイミングのずれを大きめに
      const human = score.edition === "real" ? 1.6 : 1;
      // slap・sub808・パッドなど、ふだんはずらさない楽器も、Track.human を 0 より大きく書けばずれる
      const optIn = track.human !== undefined && track.human > 0;
      const looseness = quant ? 0 : human * (inst && ["keys", "piano", "guitar", "echoGuitar", "bass", "harpsichord", "strings", "lead", "leadGuitar", "brass", "crunch", "distGuitar"].includes(inst) ? 70 : inst && ["kick", "snare", "hihat", "tom", "crash"].includes(inst) ? 45 : optIn ? 70 : 0);
      const kb = lockKick && startBeat > 0 && !quant ? nearestKickBeat(startBeat) : null;
      const jitter = kb !== null ? kickJitterAt(kb) : looseness > 0 && startBeat > 0 ? Math.round((hz(secStart + 3.7 + trackSeed) - 1) * looseness * (1 + (drumNote !== undefined ? 2.5 : 4) * Ht)) : 0;
      const grooveTicks = Math.round(grooveOffsetBeats(trackSwing.swing, trackPush, startBeat, trackSwing.swing16) * PPQ);
      // バンド全体の、ゆるやかな走り・溜め（全パート同じだけずれるので、アンサンブルはそろったまま）
      const drift = H > 0 && !quant ? Math.round(H * (12 * Math.sin((startBeat * 2 * Math.PI) / 17.3) + 8 * Math.sin((startBeat * 2 * Math.PI) / 41 + 1.3))) : 0;
      const tick = Math.max(0, Math.round(startBeat * PPQ) + jitter + grooveTicks + drift);
      // 曲の終わりの時刻か、それより後ろに始まる音は、書かない（2026-12-24）。鳴る時間が無く、止める合図（曲の終わりまでに切りつめる）が
      // 鳴らす合図より先に並んで、止まらない音になっていた。
      // 曲のいちばん終わりにある、1ティックより短い音も、書かない。計算の端数でできた「書いていない音」（ai-song.ts の fitToLength が、
      // 曲の長さに足りない端数を、型のはじめの音で埋めていた）で、保存してあるプロジェクトには、まだ入っている
      if (tick >= endTick || (n.durationBeats < 1 / PPQ && Math.round((startBeat + n.durationBeats) * PPQ) >= endTick)) continue;
      let vol = track.volume * velocityScale(n.velocity) * (inst && !quant ? 1 + (hz(secStart + trackSeed * 0.37) - 1) * (1 + 3 * Hv) : 1);
      let drumKey = drumNote;
      // タム: 音名でタムの高さを選ぶ（C4 高い → A2 低いフロア）。C2（既定）は今までどおり 47
      if (inst === "tom" && n.note !== "C2") {
        const mp = noteNameToMidi(n.note);
        const TOMS: [number, number][] = [[45, 41], [48, 43], [52, 45], [55, 47], [57, 48], [60, 50]];
        drumKey = TOMS.reduce((best, t) => (Math.abs(t[0] - mp) < Math.abs(best[0] - mp) ? t : best), TOMS[3])[1];
      }
      let lenScale = drumNote !== undefined ? 0.5 : 0.97;
      if (inst === "hihat") {
        // 表拍は強く、裏拍は弱く。16分の細かい音はさらに弱く。ときどき開いたハイハット
        const frac = startBeat - Math.floor(startBeat);
        vol *= frac === 0 ? 1.15 : Math.abs(frac - 0.5) < 1e-6 ? 0.85 : 0.62;
        if (n.half) {
          // 半開きのハイハット（2026-10-22）: 半開きの録音（95）。音の長さは 0.5拍以上（次のクローズ・ペダルで止まる）
          drumKey = hihatHalfKey;
          lenScale = 1;
          vol *= frac === 0 ? 1 : 1.3;
        } else if (n.open) {
          // 指定されたオープンハイハット: 開いて長く、拍の位置の弱さに関係なく、はっきり鳴らす
          drumKey = 46;
          lenScale = 1;
          vol *= frac === 0 ? 1 : frac === 0.5 ? 1.55 : 2;
        } else if (Math.abs(frac - 0.75) < 1e-6 && humanize(secStart + 1.3) < 0.95) {
          drumKey = 46;
          lenScale = 1;
        }
      } else if (inst === "snare") {
        if (!quant) vol *= 1 + (humanize(secStart + 9.1) - 1) * 1.5;
      } else if (inst === "crash") {
        lenScale = 3;
        // 音名で種類を選ぶ: C2（既定）クラッシュ／D2 ライド／E2 ライド2／F2 ライドのカップ／G2 クラッシュ2／A2 スプラッシュ／B2 チャイナ
        const CYM: Record<string, number> = { D: 51, E: 59, F: 53, G: 57, A: 55, B: 52 };
        if (n.note !== "C2") drumKey = CYM[n.note[0]?.toUpperCase() ?? ""] ?? drumKey;
        // 2026-10-22 2枚目のシンバルと止め打ち（GM に無いので空きキー 90〜94。CrocellKit＝--drums crocell だけが鳴らす。docs/sound/drum-keys-crocell.md）
        //   B3 チャイナ2／A3 スプラッシュ2／C3 クラッシュ3／C#2 クラッシュ1の止め打ち／G#2 クラッシュ2の止め打ち
        const CYM_EXTRA: Record<string, number> = { B3: 90, A3: 91, C3: 92, "C#2": 93, "G#2": 94, DB2: 93, AB2: 94 };
        const extra = CYM_EXTRA[n.note.toUpperCase()];
        if (extra !== undefined) drumKey = extra;
      }
      // 曲の頭の2拍は強く（聴き手をつかむ、最初の一撃）
      const strike = score.opening && startBeat < 2 ? 1.22 : 1;
      // 特別曲用（prs）の刻みギターは、強すぎないよう控えめに
      const rhythmSoft = score.tone === "prs" && (inst === "distGuitar" || inst === "crunch") ? 0.78 : 1;
      const velocity = Math.min(127, Math.round(velocityOf(vol, boost, track.volume, score.dynamicRange === "wide") * strike * rhythmSoft));
      // 音の長さのばらつき（人の弾き方）: 短い音は、少し短く切れたり、つながったり
      if (Hp > 0 && drumNote === undefined && n.gate === undefined && n.durationBeats <= 1) lenScale *= 1 - 0.14 * Hp * rnd(startBeat * 3.1 + trackSeed);
      let cymbalLen: number | undefined;
      if (isDrum && inst !== "hihat") { const ci = cymbalStarts.indexOf(startBeat, cymbalIdx); if (ci >= 0) cymbalIdx = ci; let nj = cymbalIdx + 1; while (nj < cymbalStarts.length && cymbalNotes[nj] !== cymbalNotes[cymbalIdx]) nj++; const nxt = cymbalStarts[nj]; const cap = inst === "crash" ? 8 : 2; cymbalLen = Math.round(Math.min(cap, nxt !== undefined ? Math.max(inst === "crash" ? 0.5 : 0.1, nxt - startBeat) : cap) * PPQ); }
      const len = cymbalLen ?? Math.max(20, Math.round(((n.open || n.half) && inst === "hihat" ? Math.max(n.durationBeats, 0.5) : n.durationBeats) * PPQ * lenScale * (drumNote === undefined ? n.gate ?? 1 : 1)));
      const push = (pitch: number, at: number, vel: number, length: number, target: { channel: number; list: Ev[] } = { channel, list }, echo = false): void => {
        const p = Math.max(0, Math.min(127, pitch));
        const off = Math.min(at + length, endTick);
        if (echo) {
          // エコーの音には印を付け、鳴らす合図に、止める合図を組にしておく（あとで settleEchoOffs が、止める合図の時刻だけを動かす）
          const offEv: Ev = { tick: off, order: 0, bytes: [0x80 | target.channel, p, 0], echo: true };
          target.list.push({ tick: at, order: 2, bytes: [0x90 | target.channel, p, vel], echo: true, echoOff: offEv });
          target.list.push(offEv);
          echoLists.add(target.list);
        } else {
          target.list.push({ tick: at, order: 2, bytes: [0x90 | target.channel, p, vel] });
          target.list.push({ tick: off, order: 0, bytes: [0x80 | target.channel, p, 0] });
        }
      };
      if (drumKey !== undefined) {
        push(drumKey, tick, velocity, len);
        // 厚みとパンチ: キックは別のバスドラムを重ね、スネアはポップ・ロック系のセットで手拍子を薄く重ねる
        if (inst === "kick") push(35, tick, Math.round(velocity * 0.55), len);
        if (inst === "snare" && [8, 16, 24, 25].includes(score.drumKit ?? 0)) push(score.tone === "metal" || score.tone === "prs" ? 40 : 39, tick, Math.round(velocity * (score.tone === "metal" || score.tone === "prs" ? 0.55 : 0.32)), len);
        continue;
      }
      // 2026-10-22 本物のシンバルの効果音（patch cymbalFx＝GM 127。fx-cymbal-real.sf3）: 逆再生・スウェルは、音符の「終わり」に山（打った瞬間）が来るよう、
      //   音符の長さ（秒）にいちばん近い録音の長さを選び、その長さぶん手前から鳴らす。一打（F〜B）は書いた所から鳴らす
      if (program === CYMBAL_FX_PROGRAM) {
        const pc = ((noteNameToMidi(n.note) % 12) + 12) % 12;
        const fam = CYMBAL_FX_FAMILY[pc];
        if (fam.lens) {
          const endSec = clock.beatToSec(startBeat + n.durationBeats);
          const want = Math.max(0.05, endSec - secStart);
          let idx = 0;
          fam.lens.forEach((L, i) => { if (Math.abs(Math.log(L / want)) < Math.abs(Math.log(fam.lens![idx] / want))) idx = i; });
          const endTick = Math.round((startBeat + n.durationBeats) * PPQ) + grooveTicks + drift;
          const startTick = Math.max(0, Math.round(clock.secToBeat(endSec - fam.lens[idx]) * PPQ) + grooveTicks + drift);
          push(fam.key + idx, startTick, velocity, Math.max(10, endTick - startTick + 4));
        } else {
          push(fam.key, tick, velocity, Math.max(len, Math.round(PPQ * 2)));
        }
        continue;
      }
      const pitch = noteNameToMidi(n.note);
      // ベンド・しゃくり・フォール: 音符に指定があれば、その深さで。なければ、ギターの長い音は下から音程を持ち上げて入る
      const durTicks = Math.max(1, Math.round(n.durationBeats * PPQ));
      const explicitBend = n.bend || n.scoop || n.fall || n.slide;
      const autoScoop = (track.autoScoop ?? score.autoScoop !== false) && !explicitBend && (inst === "leadGuitar" || inst === "guitar") && n.durationBeats >= 1 && startBeat > 0;
      const baseCurve = autoScoop ? (rel: number): number => (rel < 16 ? -1 : rel < 34 ? -0.5 : 0) : durTicks >= 60 ? bendCurve(n, durTicks) : null;
      // ビブラートの自前生成: パートの vibrato 指定がある音、または ~~~（vibrato > 1）の音。ベンドした音は、上がりきってから揺らす（ベンドビブラート）
      const wantVib = !!n.vibrato && n.durationBeats >= 0.4 && durTicks >= 120 && (track.vibratoSpec !== undefined || n.vibrato > 1);
      const bendRise = n.bend ? Math.max(1, n.bendT ? Math.min(durTicks, n.bendT * PPQ) : Math.min(durTicks * 0.35, PPQ * 0.5)) : 0;
      const vibCurve = wantVib ? vibratoCurve(track.vibratoSpec ?? {}, durTicks, (rel) => clock.beatToSec(startBeat + rel / PPQ) - secStart, Math.round(bendRise)) : null;
      const gliding = track.glide !== undefined && n.durationBeats >= 1 && durTicks >= PPQ && !explicitBend;
      const glide = gliding ? glideCurve(track.glide ?? {}, durTicks, (rel) => clock.beatToSec(startBeat + rel / PPQ) - secStart, rnd(startBeat * 1.7 + trackSeed) * 6.28) : null;
      const curve = vibCurve || glide ? (rel: number): number => (baseCurve ? baseCurve(rel) : 0) + (vibCurve ? vibCurve(rel) : 0) + (glide ? glide(rel) : 0) : baseCurve;
      const bendTargets = layer && layer.channel !== DRUM_CHANNEL ? [main, layer] : [main];
      for (const t of bendTargets) { const pend = pendingBendReset.get(t); if (pend && pend.tick > tick - 4) pend.tick = Math.max(0, tick - 4); }
      if (curve) {
        for (const t of bendTargets) {
          const setBend = (at: number, semi: number): void => {
            const v = bendValue(semi);
            t.list.push({ tick: Math.max(0, at), order: 1, bytes: [0xe0 | t.channel, v & 0x7f, (v >> 7) & 0x7f] });
          };
          if (autoScoop && !vibCurve && !glide) {
            setBend(tick - 3, -1);
            setBend(tick + 16, -0.5);
            setBend(tick + 34, 0);
          } else {
            // なめらかに動くよう、およそ12tickごとに値を送る。音の終わりで元に戻す
            // 次の音が始まる前にたまっている「戻し」を、その音の頭の手前へ前倒しする
            const pend = pendingBendReset.get(t);
            if (pend && pend.tick > tick - 4) pend.tick = Math.max(0, tick - 4);
            setBend(tick - 3, curve(0));
            for (let rel = 12; rel < durTicks - 6; rel += 12) setBend(tick + rel, curve(rel));
            if (explicitBend && !vibCurve && !glide) {
              // ベンド・スライド・フォールの音は、音が切れたあとも余韻が鳴る。すぐ 0 へ戻すと余韻のピッチが急に落ちて「ゴムが戻る音」になるので、
              // 余韻が消えるころ（最大2拍あと）まで戻しを遅らせる。次の音が来たら、その手前へ前倒しされる
              const ev = { tick: tick + durTicks + PPQ * 2, order: 1, bytes: [0xe0 | t.channel, bendValue(0) & 0x7f, (bendValue(0) >> 7) & 0x7f] };
              t.list.push(ev);
              pendingBendReset.set(t, ev);
            } else {
              setBend(tick + durTicks - 5, 0);
            }
          }
        }
      }
      // ビブラート: 音が出て少したってから揺れ始め、音の終わりで元の深さに戻す（モジュレーション CC1）
      if (n.vibrato && !vibCurve && n.durationBeats >= 0.4 && (inst === undefined || GM_DRUM_NOTE[inst] === undefined)) {
        const depth = Math.max(0, Math.min(1, n.vibrato));
        const base = (inst === "leadGuitar" && wobbleOk(score, inst)) || inst === "lead" || inst === "brass" ? (score.tone === "prs" ? 40 : 26) : 0;
        const peak = Math.max(base, Math.round(depth * 127));
        const delay = Math.round(Math.min(durTicks * 0.3, PPQ * 0.4));
        for (const t of bendTargets) {
          t.list.push({ tick: tick + delay, order: 1, bytes: [0xb0 | t.channel, 1, Math.round(base + (peak - base) * 0.4)] });
          t.list.push({ tick: tick + delay + Math.round(PPQ * 0.15), order: 1, bytes: [0xb0 | t.channel, 1, peak] });
          t.list.push({ tick: tick + durTicks - 5, order: 1, bytes: [0xb0 | t.channel, 1, base] });
        }
      }
      // ボリューム奏法（< > ）: 音量（CC11）を、音の長さをかけて立ち上げる／減らす。デクレッシェンドは、音のあとに 127 へ戻す
      if (n.swell && channel !== DRUM_CHANNEL && durTicks >= 120) {
        for (const t of bendTargets) {
          const cc = (at: number, v: number): void => { t.list.push({ tick: Math.min(endTick, Math.max(0, at)), order: 1, bytes: [0xb0 | t.channel, 11, clamp127(v)] }); };
          const steps = 8;
          const rise = n.swellT ? Math.min(durTicks * 0.9, n.swellT * PPQ) : durTicks * 0.9;
          for (let k = 0; k <= steps; k++) {
            const x = smooth(k / steps);
            cc(tick + Math.round((rise * k) / steps) - (k === 0 ? 2 : 0), n.swell > 0 ? 24 + 103 * x : 127 - 87 * x);
          }
          cc(tick + durTicks + (n.swell > 0 ? -2 : 24), 127);
        }
      }
      // 長い音の音量の山（CC11）: 立ち上がって、中ほどで最大、終わりへ少し引く。リード・パッド・弦・ブラス・合唱
      if (Hp > 0 && !n.swell && !score.pump && inst && SWELL_INSTRUMENTS.has(inst) && wobbleOk(score, inst) && durTicks >= PPQ * 2) { // 1拍の音まで山をつけると、4分音符のメロディが1音ずつ「ポンポン」と脈打つので、2拍以上の音だけ
        for (const t of bendTargets) {
          const cc = (at: number, v: number): void => { t.list.push({ tick: at, order: 1, bytes: [0xb0 | t.channel, 11, Math.max(40, Math.min(127, v))] }); };
          cc(tick, 127 - Math.round(38 * Hp));
          cc(tick + Math.round(durTicks * 0.35), 127);
          cc(tick + Math.round(durTicks * 0.8), 127 - Math.round(16 * Hp));
          cc(tick + durTicks - 2, 127);
        }
      }
      // 音程のごくわずかなずれ（±8セント）: リード・ギター・弦。ベンドの指定がない音だけ
      if (Hp > 0 && !curve && inst && DETUNE_INSTRUMENTS.has(inst) && wobbleOk(score, inst) && durTicks >= 60) {
        const semi = (rnd(startBeat * 5.7 + trackSeed * 1.3) - 0.5) * 2 * 0.08 * Hp * (track.humanPitch ?? 1);
        for (const t of bendTargets) {
          const v = bendValue(semi);
          t.list.push({ tick: Math.max(0, tick - 3), order: 1, bytes: [0xe0 | t.channel, v & 0x7f, (v >> 7) & 0x7f] });
          const v0 = bendValue(0);
          t.list.push({ tick: tick + durTicks - 5, order: 1, bytes: [0xe0 | t.channel, v0 & 0x7f, (v0 >> 7) & 0x7f] });
        }
      }
      push(pitch, tick, velocity, len);
      if (layer && layerSpec) push(pitch, tick, Math.max(14, Math.round(velocity * layerSpec.gain)), len, layer);
      if ((inst === "crunch" || inst === "distGuitar") && !track.noPower) push(pitch + 7, tick, velocity, len); // パワーコードの5度
      // 2026-10-21: 歪ませる前の録音（DI）で鳴らす曲・パートでは、上のオクターブを 0.3 に（0.45 だとパワーコードがザラついて割れたように聞こえる。人間の指摘）
      const diPart = !!score.diGuitar || (track.program !== undefined && [112, 113, 114, 31, 23].includes(track.program));
      if (inst === "distGuitar" && score.tone !== "prs" && !track.noPower) push(pitch + 12, tick, Math.round(velocity * (diPart ? 0.3 : 0.45)), len);
      // 重低音: メタルのベースには、1オクターブ下の音を重ねる
      if (score.tone !== "rock" && score.tone !== undefined && (inst === "bass" || inst === "slap") && pitch - 12 >= 23) push(pitch - 12, tick, Math.round(velocity * 0.6), len);
      // 重さ: ディストーションギターには、1オクターブ下の音を薄く重ねる
      // 2026-10-20: 歪ませる前の録音（diGuitar）でアンプに通す曲では、1オクターブ下を重ねない（本物のギターに無い低さで、歪みに通すと、うなり・揺れのような濁りになる。人間「常にしゃくりみたいなビブラートみたいな何かを感じる」）
      if ((inst === "distGuitar" || inst === "crunch") && !score.diGuitar && pitch - 12 >= 28) push(pitch - 12, tick, Math.round(velocity * (score.tone === "prs" ? 0.25 : 0.45)), len);
      // 主旋律のエコー（付点8分・付点4分）。テンポに合わせて、少しずつ小さく
      if (inst && ECHO_INSTRUMENTS.has(inst) && !track.noRestrike && n.durationBeats >= 0.4) {
        for (const [beats, gain] of [[0.75, 0.42], [1.5, 0.22]] as const) {
          const at = tick + Math.round(beats * PPQ);
          if (at < endTick) push(pitch, at, Math.max(14, Math.round(velocity * gain)), Math.min(len, PPQ), undefined, true);
        }
      }
      if (inst === "echoGuitar") {
        for (const [beats, gain] of [[1, 0.5], [2, 0.25], [3, 0.12]] as const) {
          const at = tick + Math.round(beats * PPQ);
          if (at < endTick) push(pitch, at, Math.max(14, Math.round(velocity * gain)), Math.min(len, PPQ), undefined, true);
        }
      }
    }
  }

  // エコーの音が、弾いた音（元の音）のじゃまをしないようにする（上の settleEchoOffs）。
  // 曲に echoCut: true を書くと、2026-12-23 より前の鳴り方（エコーを止める合図を動かさない）にもどる。前に作った曲を、前と同じ音で書き出すため
  let echoOffsHeld = 0, echoOffsPulled = 0;
  if (!score.echoCut) for (const list of echoLists) { const moved = settleEchoOffs(list); echoOffsHeld += moved.later; echoOffsPulled += moved.earlier; }

  // 曲の頭の一撃: クラッシュとバスドラムを最大の強さで、同時に鳴らす（ループのたびに、聴き手をつかむ）
  if (score.opening) {
    const list = midiTrackFor(DRUM_CHANNEL);
    if (!list.some((e) => e.bytes[0] === 0xc9)) list.push({ tick: 0, order: 0, bytes: [0xc9, score.drumKit ?? 0] });
    for (const [note, vel, len] of [[49, 127, PPQ * 3], [36, 127, 200], [35, 110, 200], [38, 96, 200]] as const) {
      list.push({ tick: 0, order: 2, bytes: [0x99, note, vel] });
      list.push({ tick: Math.min(len, endTick), order: 0, bytes: [0x89, note, 0] });
    }
  }

  if (mix2) {
    // 重ねの音のチャンネルを、元のチャンネルにつなぐ。チャンネルが 16 を超えて使い回しになり、重ねの音のチャンネルが、ほかのパートの元の音や、
    // 別のパートの重ねの音と共用になっているときは、つながない（ほかのパートの音まで、このパートのエフェクターと音量を通ってしまうため）
    const owners = new Map<number, Set<number>>();
    for (const [l, m] of layerPairs) owners.set(l, (owners.get(l) ?? new Set<number>()).add(m));
    for (const [l, set] of owners) if (set.size === 1 && !mainChans.has(l)) layerOf[l] = [...set][0];
    // 音量（dB）を、シンセの中でもかけるチャンネル: 音量を書いたチャンネルと、その重ねの音のチャンネル（ドラムも同じ）
    for (const [ch, db] of chanGainDb) {
      if (!db) continue;
      synthGainDb[ch] = db;
      for (const l of Object.keys(layerOf).map(Number)) if (layerOf[l] === ch) synthGainDb[l] = db;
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
  // 2026-11-17: 1つのトラックが長いと（4分半の曲で、歌をなぞるパートが12万バイトをこえた）、...t で広げる所で「Maximum call stack size exceeded」になる。1つずつ足す
  for (const t of tracksBytes) {
    out.push(0x4d, 0x54, 0x72, 0x6b, ...u32(t.length));
    for (let i = 0; i < t.length; i++) out.push(t[i]);
  }
  return { midi: Uint8Array.from(out), programs, amps, fx, stemChannels, trackChannels: score.tracks.map((t) => trackChannelOf.get(t) ?? -1), channelKeys: score.tracks.map((_, i) => keysOf.get(i) ?? []), echoOffsHeld, echoOffsPulled, layerOf, synthGainDb };
}

/**
 * MIDI のチャンネル（ドラム以外 15）に入りきらない曲を、トラックの組に分ける（2026-12-04 人間「ソフトのチャンネル数増やしたら？」）。
 * 入りきる曲は null（今までどおり1つの MIDI）。入りきらない曲は、組ごとのトラック番号の並び（ドラムは最初の組）。
 * 書き出しは組ごとにシンセサイザーとアンプの棚を作り、同じ仕上げ（bus）に重ねて鳴らす（src/audio/offline-render.ts）。
 * キックに合わせた凹み（duck）やキックとベースのそろえは、組に分けても曲全体のキックを見て決まる（scoreToMidiInfo の only）。
 */
export function channelGroups(score: Score, limit = 15): number[][] | null {
  const info = scoreToMidiInfo(score);
  const all = new Set(info.channelKeys.flat());
  if (all.size <= limit) return null;
  const groups: { keys: Set<string>; idx: number[] }[] = [{ keys: new Set(), idx: [] }];
  info.channelKeys.forEach((keys, i) => {
    if (!keys.length) { groups[0].idx.push(i); return; }                 // ドラム（チャンネル 10）は最初の組
    let g = groups.find((x) => new Set([...x.keys, ...keys]).size <= limit);
    if (!g) { g = { keys: new Set(), idx: [] }; groups.push(g); }
    keys.forEach((k) => g!.keys.add(k)); g.idx.push(i);
  });
  return groups.map((g) => g.idx);
}
