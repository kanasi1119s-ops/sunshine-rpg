/**
 * 録音音源の各チャンネルに、楽器ごとの「アンプ・キャビネット・ミキサー」をかける。
 * ギター: オーバードライブ（歪みは浅く粘る）／ディストーション（深く歪む）／メタルゾーン（高音域を絞り、低音を締め、中域をえぐって、強く歪ませる）
 * ベース: 重低音を持ち上げ、メタルでは歪みをまぜて、弦の輪郭も出す
 * ドラム: ロックは温かい厚み、メタルは低音の重さと3〜5kHzのアタックを強調
 */

import type { AmpSetting, GenreAmpType } from "./score";
import { AMP_PRESETS, makeDistortionCurve } from "./amp";
import { buildAmpPlugin, type AmpPluginDef } from "./amp-plugins";
import type { NamHost } from "./nam/nam-host";
import { cabApproxSpec, type CabKind, type MicPos } from "./amp-cab";
import { recordedCabImpulse } from "./fx-extra";
import { shapeCurve, type CurveKind } from "./amp-curves";
import { createGate, loadGate } from "./amp-gate";
import { buildFxChain, type FxSpec } from "./fx-chain";
import { buildKeysAmp, KEYS_AMP_TYPES, type KeysAmpType } from "./amp-keys";

export type Tone = "rock" | "metal" | "prs";
/** チャンネルごとの、音づくりの上書き（トラックの`amp`と、左右の位置）。 */
export interface ChannelAmp {
  amp: AmpSetting;
  pan: number;
}
type Role = "plugin" | "genre" | "nam" | "overdrive" | "distortion" | "metal" | "prs" | "clean" | "bass" | "bassMetal" | "drumsRock" | "drumsMetal" | "thru" | GenreAmpType | KeysAmpType;

/** ジャンル別のアンプの種類（`score.ts` の `GenreAmpType` と同じ並び）。 */
export const GENRE_AMP_TYPES: GenreAmpType[] = ["jazz", "blues", "funk", "crunch", "hardrock", "punk", "fuzz", "shoegaze", "lofi", "retro8bit", "radio", "loudmetal", "loudrock", "delicate", "crystal", "lead", "modernHigh", "sparkleClean", "jpopClean", "bassSplit", "bassGrind"];

const STEP_CURVES = new Map<number, Float32Array<ArrayBuffer>>();
/** 波形を階段状にする（ビットを落としたような粗い音）。levels は片側の段数。 */
export function stepCurve(levels: number): Float32Array<ArrayBuffer> {
  let c = STEP_CURVES.get(levels);
  if (!c) {
    c = new Float32Array(4097);
    for (let i = 0; i < c.length; i++) {
      const x = (i / (c.length - 1)) * 2 - 1;
      c[i] = Math.round(x * levels) / levels;
    }
    STEP_CURVES.set(levels, c);
  }
  return c;
}

/**
 * amp.ts のプリセット（type=genre）を、実際に鳴らす種類にする。
 * 同じジャンルの直接の種類（jazz など。実ブラウザで音量をそろえたもの）があれば、そちらで鳴らす。rock だけは amp.ts の組み立てで鳴らす。
 */
function genreToType(amp: AmpSetting): AmpSetting["type"] {
  if (amp.type !== "genre") return amp.type;
  const p = amp.preset ?? "rock";
  if ((GENRE_AMP_TYPES as string[]).includes(p)) return p as GenreAmpType;
  if (p === "clean" || p === "metal") return p;
  return "genre";
}

const CURVES = new Map<string, Float32Array<ArrayBuffer>>();
/** 真空管アンプのように、少し非対称にクリップする波形。drive が大きいほど深く歪む。 */
function curve(drive: number, bias: number): Float32Array<ArrayBuffer> {
  // 深い歪み（drive 8 以上）は曲線の曲がりが急なので、表の点を倍にして精度を上げる（提案7）
  const size = drive >= 8 ? 8192 : 4096;
  const key = `${drive}|${bias}`;
  let c = CURVES.get(key);
  if (!c) {
    c = new Float32Array(size);
    const offset = Math.tanh(drive * bias);
    for (let i = 0; i < c.length; i++) {
      const x = (i / (c.length - 1)) * 2 - 1;
      c[i] = Math.tanh(drive * (x + bias)) - offset;
    }
    CURVES.set(key, c);
  }
  return c;
}

/** 音づくりの追加の段（cab・mic・tight・gate・preLowpass・curve）。ロールの既定と、利用者の指定を合わせたもの。 */
type StageOptions = Pick<AmpSetting, "cab" | "mic" | "tight" | "gate" | "preLowpass" | "curve" | "cabIr">;
/** 新しいロールの既定。既存のロールには足さない（既存曲の聞こえ方を変えない）。 */
const ROLE_DEFAULTS: Partial<Record<Role, StageOptions>> = {
  lead: { cab: "open", preLowpass: 7000, curve: "softsqrt" },
  modernHigh: { cab: "closed", preLowpass: 6500, gate: 60 },
  sparkleClean: { cab: "bright" },
};
/**
 * 歪み系のアンプの後ろに、録音のキャビネットIRを標準で通す（人間の指示 2026-10-15。聞き比べで「bestplugins」が選ばれた）。
 * IR は作曲ソフトだけに登録される（fx-extra.ts の registerCabIr）。登録がないとき（ゲーム本体）は何もしない。
 * 曲のパートの ampCabIr（AmpSetting.cabIr）で別の IR を選ぶか、"none" で外せる。
 */
const DIST_ROLES = new Set<Role>(["overdrive", "distortion", "metal", "prs", "crunch", "hardrock", "punk", "fuzz", "loudmetal", "loudrock", "modernHigh"] as Role[]);
export const DEFAULT_DIST_CAB_IR = "dfc-bestplugins";
/** 追加の段をかけない（かけても意味がない）ロール。 */
const NO_STAGES = new Set<Role>(["bass", "bassMetal", "drumsRock", "drumsMetal", "thru", "nam", "plugin"]);
/** 非対称（bias がこれ以上）の歪みのあとに、直流（DC）を除くハイパスを入れる（提案3）。 */
const DC_BLOCK_BIAS = 0.05;

const GUITAR_PROGRAMS = { overdrive: 29, distortion: 30, clean: 27 };
const BASS_PROGRAMS = new Set([32, 33, 34, 35, 36, 37, 38, 39]);

/** LFO などの音源は、disconnect だけでは鳴りつづけるので止める（止められない部品は何もしない）。 */
function stopSource(node: AudioNode): void {
  const s = node as Partial<AudioScheduledSourceNode>;
  if (typeof s.stop !== "function") return;
  try {
    s.stop();
  } catch {
    // すでに止まっている
  }
}

export class AmpRack {
  private inputs: GainNode[];
  private built: AudioNode[][] = [];
  private nam: NamHost | null = null;
  private models: Record<string, string> = {};
  private plugins: Record<string, AmpPluginDef> = {};
  private generation = 0;
  /** いま組み立てているチャンネルの出口（効果があればその入口、なければ全体の出口）。 */
  private dest: AudioNode;
  /** いま組み立てているロールの、追加の段の指定。 */
  private opt: StageOptions | null = null;
  /** このラックが作った歪みの部品と、その bias（前段ローパス・DC除去を入れる位置を決める）。 */
  private shaperBias = new WeakMap<AudioNode, number>();
  private pending: Promise<unknown>[] = [];
  /** 用意できなかったアンプ（NAM・追加したアンプ）の理由。書き出しでは、黙って元の音で鳴らさず、失敗として止める（2026-10-21）。 */
  failures: string[] = [];

  /** destination にチャンネルごとの出口の関数を渡すと、チャンネルごとに別の出口へつなげる（自動ミックスのパート別の書き出し用）。 */
  private destination: AudioNode;
  private destFor: (ch: number) => AudioNode;

  constructor(private ctx: BaseAudioContext, destination: AudioNode | ((ch: number) => AudioNode)) {
    this.destFor = typeof destination === "function" ? destination : () => destination;
    this.destination = this.destFor(0);
    this.dest = this.destination;
    this.inputs = Array.from({ length: 16 }, () => ctx.createGain());
    this.built = Array.from({ length: 16 }, () => []);
    for (let ch = 0; ch < 16; ch++) {
      this.inputs[ch].connect(this.destFor(ch));
      this.built[ch] = [];
    }
  }

  /** NAM（実際のアンプを学習したモデル）を使えるようにする（作曲ソフトだけ）。 */
  setNam(host: NamHost | null): void {
    this.nam = host;
  }

  /** NAMのアンプの準備（モデルの読み込み）が終わるのを待つ。WAVの書き出し（オフライン）用。 */
  async whenReady(): Promise<void> {
    await Promise.all(this.pending);
  }

  input(channel: number): AudioNode {
    return this.inputs[channel];
  }

  /**
   * 曲が変わるたびに、各チャンネルの楽器（GMの番号）と曲の音色に合わせて、機材をつなぎ直す。
   *
   * mix（新しいミキサーの決まり。midi-export.ts の mix2。書かなければ、前の決まり）:
   *   ・layerOf（重ねの音のチャンネル → 元のチャンネル）: 重ねの音は、自分のアンプを通ったあと、元のチャンネルのエフェクターと音量（fx）へ入る。
   *     アンプの前に置くエフェクター（pre）は、元のチャンネルと同じものを、重ねの音にも1つ作る。
   *   ・synthGainDb（チャンネル → dB）: シンセの中で、そのチャンネルの音量にかけてある分（残響・コーラスにも音量を効かせるため）。
   *     入口で、その分をもどす（1/k 倍）。アンプとエフェクターに入る音は、前の決まりと同じ大きさになり、音量は、今までどおりエフェクターの最後の増幅でかかる。
   */
  configure(programs: Record<number, number>, tone: Tone, drumChannel = 9, amps: Record<number, ChannelAmp> = {}, models: Record<string, string> = {}, plugins: Record<string, AmpPluginDef> = {}, fx: Record<number, FxSpec[]> = {}, mix: { layerOf?: Record<number, number>; synthGainDb?: Record<number, number> } = {}): void {
    const layerOf = mix.layerOf ?? {};
    const synthGainDb = mix.synthGainDb ?? {};
    this.generation++;
    this.models = models;
    this.plugins = plugins;
    this.pending = [];
    this.failures = [];
    for (let ch = 0; ch < 16; ch++) {
      this.inputs[ch].disconnect();
      for (const node of this.built[ch]) {
        node.disconnect();
        stopSource(node);
      }
      this.built[ch] = [];
    }
    // アンプのあとのエフェクター（と音量）は、先に全部のチャンネルぶんを作っておく（重ねの音のチャンネルが、元のチャンネルのものへつなげるように）
    const chains = Array.from({ length: 16 }, (_, ch) => (fx[ch]?.some((s) => !s.pre) ? buildFxChain(this.ctx, fx[ch].filter((s) => !s.pre)) : null));
    for (let ch = 0; ch < 16; ch++) {
      // シンセの中でかけた音量を、入口でもどす（0dB・数でない値は、何もしない）
      const back = Number(synthGainDb[ch]);
      const undo = Number.isFinite(back) && back !== 0 ? this.gain(Math.pow(10, -back / 20)) : null;
      if (undo) this.inputs[ch].connect(undo);
      const input = undo ?? this.inputs[ch];
      // 重ねの音のチャンネルは、元のチャンネルのエフェクター・出口を使う
      // （元のチャンネルが、さらに別のチャンネルの重ねになっている・ドラム・自分自身、のような指定は、つながずに、今までどおり自分の出口へ出す）
      const want = layerOf[ch];
      const main = want !== undefined && want !== ch && want !== drumChannel && ch !== drumChannel && want >= 0 && want < 16 && layerOf[want] === undefined ? want : ch;
      const override = ch === drumChannel ? undefined : amps[ch];
      const role = override && override.amp.type !== "auto" ? this.roleFromType(genreToType(override.amp), ch === drumChannel ? -1 : programs[ch], tone) : this.roleOf(ch === drumChannel ? -1 : programs[ch], tone);
      // fx の pre: true は、アンプの前（ペダルボードの本来の位置）。それ以外はアンプのあと
      const chain = chains[main];
      const preChain = fx[main]?.some((s) => s.pre) ? buildFxChain(this.ctx, fx[main].filter((s) => s.pre)) : null;
      this.destination = this.destFor(main);
      if (chain && main === ch) chain.output.connect(this.destination);
      this.dest = chain ? chain.input : this.destination;
      if (preChain) input.connect(preChain.input);
      const nodes = this.build(role, preChain ? preChain.output : input, override);
      this.dest = this.destination;
      this.built[ch] = [...nodes, ...(undo ? [undo] : []), ...(chain && main === ch ? [chain.input, chain.output, ...chain.nodes] : []), ...(preChain ? [preChain.input, preChain.output, ...preChain.nodes] : [])];
    }
  }

  private roleFromType(type: AmpSetting["type"], program: number | undefined, tone: Tone): Role {
    if (type === "direct") return "thru";
    if (type === "nam") return this.nam ? "nam" : this.roleOf(program, tone);
    if (type === "genre") return "genre";
    if (type === "plugin") return "plugin";
    if (type === "clean" || type === "overdrive" || type === "distortion" || type === "metal" || type === "prs") return type;
    if ((GENRE_AMP_TYPES as string[]).includes(type)) return type as GenreAmpType;
    if ((KEYS_AMP_TYPES as string[]).includes(type)) return type as KeysAmpType;
    return this.roleOf(program, tone);
  }

  private roleOf(program: number | undefined, tone: Tone): Role {
    if (program === -1) return tone !== "rock" ? "drumsMetal" : "drumsRock";
    if (program === undefined) return "thru";
    if (program === GUITAR_PROGRAMS.overdrive) return "overdrive";
    if (program === GUITAR_PROGRAMS.distortion) return tone === "metal" ? "metal" : tone === "prs" ? "prs" : "distortion";
    if (program === GUITAR_PROGRAMS.clean) return "clean";
    if (BASS_PROGRAMS.has(program)) return tone !== "rock" ? "bassMetal" : "bass";
    return "thru";
  }

  private filter(type: BiquadFilterType, freq: number, gain = 0, q = 0.7): BiquadFilterNode {
    const f = this.ctx.createBiquadFilter();
    f.type = type;
    f.frequency.value = freq;
    f.gain.value = gain;
    f.Q.value = q;
    return f;
  }
  /** 歪みの部品。浅い歪み（drive 2 未満）は 2x、深い歪みは 4x のオーバーサンプリング（提案7）。 */
  private shaper(drive: number, bias: number): WaveShaperNode {
    const s = this.ctx.createWaveShaper();
    const kind: CurveKind = this.opt?.curve ?? "tanh";
    s.curve = kind === "tanh" ? curve(drive, bias) : shapeCurve(kind, drive, bias, drive >= 8 ? 8192 : 4096);
    s.oversample = drive < 2 ? "2x" : "4x";
    this.shaperBias.set(s, bias);
    return s;
  }
  /** キャビネット近似のフィルターを作る（提案1・9）。 */
  private cabNodes(kind: CabKind, mic: MicPos): BiquadFilterNode[] {
    return cabApproxSpec(kind, mic).map((f) => this.filter(f.type, f.freq, f.gain, f.q));
  }
  private gain(value: number): GainNode {
    const g = this.ctx.createGain();
    g.gain.value = value;
    return g;
  }

  /** ノードを順番につないで、最後を出口につなぐ。 */
  private chain(input: AudioNode, base: AudioNode[]): AudioNode[] {
    const nodes = this.opt ? this.decorate(base, this.opt) : base;
    let prev: AudioNode = input;
    for (const n of nodes) {
      prev.connect(n);
      prev = n;
    }
    prev.connect(this.dest);
    return nodes;
  }

  /**
   * 追加の段を足す: 入口にノイズゲート（提案4）と tight（提案6）、最初の歪みの前に前段ローパス（提案2）、
   * 非対称の歪みのあとにDC除去（提案3）、出口にキャビネット近似（提案1・9）。何も指定がなければ、DC除去だけ（聞こえない低さ）。
   */
  private decorate(base: AudioNode[], o: StageOptions): AudioNode[] {
    const out: AudioNode[] = [];
    if (o.gate && o.gate > 0) {
      const gateIn = this.gain(1);
      const gateOut = this.gain(1);
      out.push(gateIn, gateOut);
      this.attachGate(gateIn, gateOut, o.gate);
    }
    if (o.tight && o.tight > 0) {
      const t = Math.max(0, Math.min(1, o.tight));
      const boost = this.ctx.createWaveShaper();
      boost.curve = shapeCurve("softsqrt", 1.3, 0, 2048);
      boost.oversample = "2x";
      out.push(this.filter("highpass", 100 + 200 * t, 0, 0.8), this.filter("peaking", 850, 2 + 4 * t, 0.9), boost);
    }
    let preDone = !(o.preLowpass && o.preLowpass > 0);
    for (const n of base) {
      const bias = this.shaperBias.get(n);
      if (bias !== undefined && !preDone) {
        out.push(this.filter("lowpass", o.preLowpass!, 0, 0.7));
        preDone = true;
      }
      out.push(n);
      if (bias !== undefined && bias >= DC_BLOCK_BIAS) out.push(this.filter("highpass", 25, 0, 0.7));
    }
    const cab = o.cab ?? (o.mic ? "closed" : undefined);
    if (cab) out.push(...this.cabNodes(cab, o.mic ?? "center"));
    if (o.cabIr && o.cabIr !== "none") {
      const data = recordedCabImpulse(o.cabIr, this.ctx.sampleRate);
      if (data) {
        const buf = this.ctx.createBuffer(1, data.length, this.ctx.sampleRate);
        buf.getChannelData(0).set(data);
        const conv = this.ctx.createConvolver();
        conv.normalize = false;
        conv.buffer = buf;
        out.push(conv);
      }
    }
    return out;
  }

  /** ノイズゲートを、用意ができたらその場でつなぎ替える（用意できるまでは素通し。曲の再生は止めない）。 */
  private attachGate(gateIn: AudioNode, gateOut: AudioNode, depthDb: number, detectHz?: number): void {
    const ready = loadGate(this.ctx);
    if (!ready) return;
    const generation = this.generation;
    const deep = depthDb >= 40;
    const done = ready.then(() => {
      if (generation !== this.generation) return;
      const node = createGate(this.ctx, { depthDb, thresholdDb: deep ? -48 : -52, hold: deep ? 0.015 : 0.02, release: deep ? 0.08 : 0.12, ...(detectHz ? { detectHz } : {}) });
      gateIn.disconnect();
      gateIn.connect(node);
      node.connect(gateOut);
      this.built[this.built.findIndex((list) => list.includes(gateIn))]?.push(node);
    });
    this.pending.push(done.catch((error: unknown) => console.warn("ノイズゲートを用意できませんでした:", error)));
  }

  /** 鍵盤・シンセ用のロール（amp-keys.ts）。LFO などの音源も、切りはなすときに止める。 */
  private buildKeys(role: KeysAmpType, input: AudioNode, override?: ChannelAmp): AudioNode[] {
    this.opt = null;
    const seg = buildKeysAmp(this.ctx, role, { drive: override?.amp.drive ?? 1, toneDb: override?.amp.tone ?? 0, level: override?.amp.level ?? 1 });
    input.connect(seg.input);
    seg.output.connect(this.dest);
    return seg.nodes;
  }

  private build(role: Role, input: AudioNode, override?: ChannelAmp): AudioNode[] {
    if ((KEYS_AMP_TYPES as string[]).includes(role)) return this.buildKeys(role as KeysAmpType, input, override);
    if (NO_STAGES.has(role)) this.opt = null;
    else {
      const o: StageOptions = { ...ROLE_DEFAULTS[role] };
      const a = override?.amp;
      if (a) for (const k of ["cab", "mic", "tight", "gate", "preLowpass", "curve", "cabIr"] as const) if (a[k] !== undefined) (o as Record<string, unknown>)[k] = a[k];
      if (o.cabIr === undefined && DIST_ROLES.has(role)) o.cabIr = DEFAULT_DIST_CAB_IR;
      this.opt = o;
    }
    const d = override?.amp.drive ?? 1;
    const toneDb = override?.amp.tone ?? 0;
    const level = override?.amp.level ?? 1;
    // 音づくりの上書き（歪みの深さ・高音・出力）がある歪み系のギターは、最後に高音の調整と出力の段を足す
    const tail = (nodes: AudioNode[]): AudioNode[] => (override ? [...nodes, this.filter("highshelf", 3500, toneDb), this.gain(level)] : nodes);
    switch (role) {
      case "nam":
        return this.buildNam(input, override!);
      case "plugin":
        return this.buildPlugin(input, override!);
      case "genre": {
        // ジャンル別アンプ（amp.ts）: 入力の増幅 → 歪み → 低音・中音・高音 → キャビネット（低域・高域カット） → 出力
        const p = AMP_PRESETS[override?.amp.preset ?? "rock"] ?? AMP_PRESETS.rock;
        const shaper = this.ctx.createWaveShaper();
        shaper.curve = makeDistortionCurve(p.shape, p.hardness, p.asymmetry);
        shaper.oversample = "4x";
        // 録音音源の1チャンネルの音は小さめなので、合成音のときより少し強めに入れる
        return this.chain(input, tail([
          this.gain(Math.max(1, p.drive * 1.6) * d), shaper,
          this.filter("lowshelf", 200, p.bassDb), this.filter("peaking", p.midHz, p.midDb, 0.9), this.filter("highshelf", 3000, p.trebleDb),
          this.filter("highpass", p.highpassHz, 0, 0.7), this.filter("lowpass", p.lowpassHz, 0, 0.7), this.gain(p.level * (p.drive > 1.5 ? 0.6 : 0.95)),
        ]));
      }
      case "overdrive":
        // オーバードライブ: ゆるく歪み、弾き方の強弱が音に残る。中域（900Hz付近）が前に出る
        return this.chain(input, tail([this.filter("highpass", 85), this.filter("peaking", 900, 4.5, 0.8), this.gain(3.4 * d), this.shaper(3.4 * d, 0.09), this.filter("peaking", 2400, 2, 1), this.filter("lowpass", 5600, 0, 0.9), this.gain(0.5)]));
      case "distortion":
        // ディストーション: 深く歪み、音が伸びる。低音は少し締める
        return this.chain(input, tail([this.filter("highpass", 110), this.filter("peaking", 1100, 3, 0.9), this.gain(3.6 * d), this.shaper(5 * d, 0.06), this.filter("peaking", 3000, 1, 0.9), this.filter("lowpass", 4200, 0, 0.8), this.gain(0.46)]));
      case "metal":
        // メタルゾーン: 前段で低音をしっかり削って音を「締め」、中域を持ち上げて強く歪ませ（2段）、後段で中域をえぐって、高音の刺さりと重い低音を足す
        return this.chain(input, tail([
          this.filter("highpass", 130, 0, 0.8), this.filter("peaking", 750, 5, 0.8), this.gain(4.6 * d), this.shaper(9.5 * d, 0.06),
          this.filter("lowpass", 5200, 0, 0.7), this.gain(1.9), this.shaper(3.8, 0.04),
          this.filter("peaking", 480, -4, 1), this.filter("peaking", 3400, 3, 1), this.filter("lowshelf", 110, 4), this.filter("lowpass", 4700, 0, 0.8), this.gain(0.34),
        ]));
      case "prs":
        // 粒立ちがよく歌う、なめらかなギター（PRS系のような澄んだ倍音）: 深すぎない歪みで、弾き方の強弱と1弦ずつの輪郭が残る。
        // 中域（1.2kHz）で「歌う」芯を出し、3.8kHzの輝きは足しつつ、6.5kHz付近のジャリつきを抑え、低音は締めすぎず丸く
        return this.chain(input, tail([
          this.filter("highpass", 95, 0, 0.8), this.filter("peaking", 1200, 3, 0.9), this.gain(2.8 * d), this.shaper(4.4 * d, 0.07),
          this.filter("peaking", 220, 1.5, 0.9), this.filter("peaking", 3800, 1.8, 0.9), this.filter("peaking", 6500, -2.5, 1), this.filter("lowpass", 6000, 0, 0.6), this.filter("lowshelf", 120, 1.5),
          this.compressor(-18, 2.2, 0.02, 0.2), this.gain(0.5),
        ]));
      case "clean":
        // 2026-10-11: 琴のような鋭い出だし・倍音が基音より強い「割れた」感じを、1kHz前後と2kHz前後を削って、低めを足して、出だしをコンプで丸めて直した
        return this.chain(input, [this.filter("highpass", 70), this.filter("lowshelf", 300, 8, 0.7), this.filter("peaking", 550, -4, 0.7), this.filter("peaking", 900, -8, 0.7), this.filter("peaking", 1500, -6, 0.8), this.filter("lowpass", 4200, 0, 0.7), this.compressor(-26, 3, 0.012, 0.2), this.gain(1.1)]);
      case "bass":
        return this.chain(input, [this.filter("lowshelf", 80, 4), this.filter("peaking", 750, 2.5, 1), this.gain(1.05)]);
      case "bassMetal":
        // メタルのベース: 重低音（60〜80Hz）を強く持ち上げ、軽く歪ませて弦の輪郭（700Hz〜1.5kHz）を出す
        return this.chain(input, [this.filter("lowshelf", 75, 8.5), this.filter("peaking", 65, 3, 1.1), this.shaper(2.2, 0.04), this.filter("peaking", 900, 3.5, 1), this.filter("peaking", 2200, 2, 1), this.filter("lowpass", 5200), this.gain(0.95)]);
      case "drumsRock":
        // ロックのドラム: 太鼓の胴鳴りと部屋の響きが感じられる、温かく厚い音
        return this.chain(input, [this.filter("lowshelf", 90, 3), this.filter("peaking", 380, -2, 1), this.filter("peaking", 3000, 2.5, 0.9), this.filter("highshelf", 9500, 2), this.compressor(-16, 3, 0.012, 0.14), this.gain(1.1)]);
      case "drumsMetal":
        // メタルのドラム: キックの重さ（60〜80Hz）と、3〜5kHzのアタックの立ち上がりを強く出し、箱鳴りの帯域を削って締める。強くつぶして密度を上げる
        return this.chain(input, [this.filter("lowshelf", 80, 4.5), this.filter("peaking", 320, -4, 1.1), this.filter("peaking", 4200, 5, 1), this.filter("highshelf", 10000, 3), this.compressor(-20, 5, 0.006, 0.1), this.gain(1.2)]);
      // ── ジャンル別（2026-09-30 追加）。特定の機材や製品の音を写したものではなく、ジャンルの一般的な音の性格に合わせた ──
      case "jazz":
        // ジャズ: ほぼ歪ませず、低音を少し足して高音を大きく丸める（太く柔らかい、指で弾いたような音）
        return this.chain(input, tail([this.filter("highpass", 70), this.filter("lowshelf", 200, 3), this.filter("peaking", 800, -2, 0.9), this.shaper(1.3, 0.02), this.filter("highshelf", 3000, -6), this.filter("lowpass", 4500, 0, 0.7), this.gain(0.7)]));
      case "blues":
        // ブルース: 浅い歪みを上下で非対称にして（温かい倍音）、中域（900Hz）を前に出す。弾き方の強弱が残る
        return this.chain(input, tail([this.filter("highpass", 90), this.filter("peaking", 900, 4, 0.8), this.gain(2.4 * d), this.shaper(2.8 * d, 0.12), this.filter("peaking", 2200, 1, 1), this.filter("lowpass", 5200, 0, 0.8), this.gain(0.55)]));
      case "funk":
        // ファンク: 低音を削って高音を明るく、強く圧縮して粒をそろえる（歯切れのよいカッティング向き）
        return this.chain(input, tail([this.filter("highpass", 140), this.filter("lowshelf", 200, -3), this.filter("peaking", 1800, 2, 1), this.filter("highshelf", 3000, 5), this.compressor(-22, 4, 0.003, 0.1), this.gain(1.6 * d), this.shaper(1.6 * d, 0.02), this.filter("lowpass", 7500, 0, 0.8), this.gain(0.7)]));
      case "crunch":
        // クランチ: オーバードライブより少し浅い、ざらっとした歪み。和音の1音1音が聞き分けられる
        return this.chain(input, tail([this.filter("highpass", 100), this.filter("peaking", 1000, 3, 0.9), this.gain(3 * d), this.shaper(3 * d, 0.08), this.filter("peaking", 2500, 2, 1), this.filter("lowpass", 6200, 0, 0.8), this.gain(0.52)]));
      case "hardrock":
        // ハードロック: ディストーションとメタルの間。深く歪ませ、低音と高音（3kHz）を少し足す
        return this.chain(input, tail([this.filter("highpass", 110), this.filter("peaking", 900, 3, 0.9), this.gain(4 * d), this.shaper(6.5 * d, 0.05), this.filter("lowshelf", 110, 3), this.filter("peaking", 3000, 3, 1), this.filter("lowpass", 5000, 0, 0.8), this.gain(0.38)]));
      case "punk":
        // パンク: 対称に角を立てて強く歪ませる。参考録音5曲のギターの1/3オクターブの形（docs/sound/data/guitar-curve-5tracks.json）に合わせてある（100Hz〜5kHzは±2.5dB以内）。高域は5kHzから急に落とす（ピーという高い音を出さない）。2026-10-11
        return this.chain(input, tail([this.filter("highpass", 100), this.filter("peaking", 3000, 14, 0.7), this.gain(2.4 * d), this.shaper(3.2 * d, 0), this.filter("lowshelf", 900, -20), this.filter("peaking", 120, 3, 0.7), this.filter("peaking", 450, -3, 0.7), this.filter("peaking", 3000, 8, 0.7), this.filter("lowpass", 4600, 0, 0.8), this.filter("lowpass", 5400, 0, 0.7), this.filter("lowpass", 6000, 0, 0.7), this.filter("lowpass", 6600, 0, 0.7), this.gain(0.4)]));
      case "fuzz":
        // ファズ: 非常に深く、上下の非対称も大きく歪ませる。低音を太く、中域を少しえぐり、高音は丸める（荒々しく不穏）
        return this.chain(input, tail([this.filter("highpass", 70), this.gain(6 * d), this.shaper(14 * d, 0.2), this.filter("lowshelf", 150, 5), this.filter("peaking", 600, -3, 0.9), this.filter("lowpass", 3800, 0, 0.7), this.gain(0.24)]));
      case "shoegaze":
        // シューゲイザー: 深く歪ませたうえで高音を大きく落とし、圧縮で音の壁のように平らにする（霞んだ音）
        return this.chain(input, tail([this.filter("highpass", 90), this.gain(4.5 * d), this.shaper(8 * d, 0.15), this.filter("peaking", 1400, 1, 0.9), this.filter("highshelf", 3000, -5), this.filter("lowpass", 3600, 0, 0.7), this.compressor(-24, 3, 0.02, 0.3), this.gain(0.8)]));
      case "lofi":
        // ローファイ: 音域を狭め（120Hz〜3.2kHz）、波形を細かい階段にして粗くする（古い録音・眠たげな音）
        return this.chain(input, tail([this.filter("highpass", 120), this.filter("lowpass", 3200, 0, 0.7), this.shaper(1.5, 0), this.stepper(24), this.filter("highshelf", 3000, -8), this.gain(0.7)]));
      case "retro8bit":
        // レトロ8bit: 波形を粗い階段にする（昔のゲーム機のような、ざらついた音）。音域は広いまま
        return this.chain(input, tail([this.filter("highpass", 60), this.stepper(8), this.filter("highshelf", 3000, 2), this.filter("lowpass", 9000, 0, 0.7), this.gain(0.85)]));
      case "radio":
        // ラジオ・電話: 400Hz〜3kHzだけを通し、中域を持ち上げて軽く歪ませる（遠くの・機械ごしの音）
        return this.chain(input, tail([this.filter("highpass", 400, 0, 0.8), this.filter("lowpass", 3000, 0, 0.8), this.filter("peaking", 1500, 6, 1), this.gain(2 * d), this.shaper(3 * d, 0), this.gain(0.55)]));
      // ── ラウド系・繊細系（2026-10-02）。出口は音割れしないよう小さめ。歪みは2段で、段の間で高音を落とし、ざらつきを抑える ──
      case "loudmetal":
        // ラウドメタル: 前段で低音（130Hz未満）を削って刻みを締め、2段で強く歪ませ、後段で中域（600Hz）をえぐって低音（90Hz）と存在感（3kHz）を足す。刺さる高域（5kHz〜）は落とす
        return this.chain(input, tail([
          this.filter("highpass", 130, 0, 0.8), this.filter("peaking", 800, 4, 0.8), this.gain(4.2 * d), this.shaper(8 * d, 0.03),
          this.filter("lowpass", 5000, 0, 0.7), this.gain(1.6), this.shaper(3, 0.02),
          this.filter("peaking", 600, -4.5, 1), this.filter("peaking", 3000, 2.5, 1), this.filter("lowshelf", 90, 3.5), this.filter("lowpass", 4600, 0, 0.8), this.gain(0.3),
        ]));
      case "loudrock":
        // ラウドロック: 中域（1kHz）が厚い太い歪み。上下を少し非対称にして温かみを残し、軽く圧縮して壁のように平らにする
        return this.chain(input, tail([
          this.filter("highpass", 105, 0, 0.8), this.filter("peaking", 1000, 4, 0.8), this.gain(3.6 * d), this.shaper(6 * d, 0.1),
          this.filter("lowshelf", 120, 2.5), this.filter("peaking", 2800, 2, 1), this.filter("lowpass", 5400, 0, 0.8), this.compressor(-20, 2.5, 0.01, 0.15), this.gain(0.36),
        ]));
      case "delicate":
        // 繊細: 歪ませない。強弱をそのまま残し、低音は軽く削り、高音（4kHz〜）をやわらかく丸める。ごく弱い圧縮で小さな音の粒をそろえる
        return this.chain(input, tail([this.filter("highpass", 90, 0, 0.7), this.filter("peaking", 2200, 1, 0.9), this.filter("highshelf", 4000, -2), this.filter("lowpass", 7000, 0, 0.7), this.compressor(-30, 1.6, 0.02, 0.25), this.gain(1.0)]));
      case "crystal":
        // 透明: 歪ませない。2〜4kHz の刺さり（耳に強い帯域）を削り、1kHz 前後のこもりを少し引き、7kHz 以上にごく少し空気感を足す。弱い圧縮で粒をそろえる
        return this.chain(input, tail([this.filter("highpass", 100, 0, 0.7), this.filter("peaking", 350, -5, 0.6), this.filter("peaking", 1000, -1, 0.8), this.filter("peaking", 2800, -3, 0.9), this.filter("highshelf", 7000, 1, 0.7), this.filter("lowpass", 8500, 0, 0.7), this.filter("lowpass", 10500, 0, 0.7), this.compressor(-30, 1.6, 0.02, 0.25), this.gain(1.0)]));
      // ── 2026-10-11 追加（amp-sim-guide.md 提案10）。キャビネット近似・前段ローパス・ゲートは ROLE_DEFAULTS で足される ──
      case "lead":
        // リード: 浅めのなめらかな歪み（x/√(1+x²)）で、0.9〜1.2kHz の厚みと 2.5kHz の抜けで歌わせる。開放的な箱で、高域は急に落とす
        return this.chain(input, tail([this.filter("highpass", 100, 0, 0.8), this.filter("peaking", 1000, 4.5, 0.8), this.gain(2.6 * d), this.shaper(3.6 * d, 0.06), this.filter("peaking", 2500, 1, 1), this.filter("lowshelf", 150, 1.5), this.compressor(-22, 2, 0.012, 0.18), this.gain(0.5)]));
      case "modernHigh":
        // モダン高ゲイン: 160Hz未満を強く削って刻みを締め、ゲートで切れ目を静かにし、2段で深く歪ませ、500Hz をえぐって 3.2kHz と低音を足す。締まった箱
        return this.chain(input, tail([
          this.filter("highpass", 160, 0, 0.8), this.filter("peaking", 800, 4, 0.8), this.gain(4.4 * d), this.shaper(9 * d, 0.03),
          this.filter("lowpass", 5200, 0, 0.7), this.gain(1.8), this.shaper(3.8, 0.02),
          this.filter("peaking", 500, -5, 1), this.filter("peaking", 3200, 3, 1), this.filter("lowshelf", 100, 3.5), this.gain(0.3),
        ]));
      case "sparkleClean":
        // きらびやかなクリーン: 歪ませない。中域のこもり（900Hz・1.6kHz）を少し引き、2.6kHz にわずかな抜け、低めを足し、弱い圧縮で粒をそろえる。高域は明るい箱で6kHz前後から急に落とす
        return this.chain(input, tail([this.filter("highpass", 80, 0, 0.7), this.filter("lowshelf", 250, 2, 0.7), this.filter("peaking", 900, -3, 0.8), this.filter("peaking", 1600, -2, 0.8), this.filter("peaking", 2600, 1, 0.9), this.compressor(-26, 2.5, 0.012, 0.2), this.gain(1.0)]));
      case "bassSplit": {
        // 2026-10-20 ラウドロックのベース（2本に分ける）: 220Hz より下はきれいなまま（低音の芯）、上だけを歪ませて（弦のゴリッとした輪郭）混ぜる。
        //   歪んだギターの壁の中でもベースの音程と輪郭が聞こえ、低音は濁らない。最後に軽く圧縮して粒をそろえる
        this.opt = null;
        const lo1 = this.filter("lowpass", 220, 0, 0.7), lo2 = this.filter("lowpass", 220, 0, 0.7);
        const hi1 = this.filter("highpass", 220, 0, 0.7), hi2 = this.filter("highpass", 220, 0, 0.7);
        const loG = this.gain(1.0);
        const drv = this.gain(3.2 * d);
        const sh = this.shaper(4.5 * d, 0.03);
        const post = [this.filter("peaking", 900, 3, 0.9), this.filter("peaking", 2400, 2, 1), this.filter("lowpass", 4800, 0, 0.7)];
        const hiG = this.gain(0.32);
        const sum = this.gain(1);
        const comp = this.compressor(-20, 3, 0.01, 0.15);
        const out = this.gain(1.1 * level);
        input.connect(lo1); lo1.connect(lo2); lo2.connect(loG); loG.connect(sum);
        input.connect(hi1); hi1.connect(hi2); hi2.connect(drv); drv.connect(sh);
        let prev: AudioNode = sh;
        for (const f of post) { prev.connect(f); prev = f; }
        prev.connect(hiG); hiG.connect(sum);
        sum.connect(comp); comp.connect(out); out.connect(this.dest);
        return [lo1, lo2, loG, hi1, hi2, drv, sh, ...post, hiG, sum, comp, out];
      }
      case "bassGrind": {
        // 2026-10-21 人間「歪ませていいけど、音がこもっていてラウドのベースじゃなかった」: ラウドロックの明るいゴリゴリのベース。
        //   bassSplit（220Hz で分け、上を歪ませて 4.8kHz で切る）はこもっていた。ここでは 160Hz で分け、上を強めに歪ませて 1.2kHz（ゴリッ）と 2.8kHz（弦の金属音）を出し、
        //   9kHz まで残す。さらに歪ませない「弦のアタック」（1.5kHz より上）を薄く足して、指弾きの粒を聞かせる
        this.opt = null;
        const lo1 = this.filter("lowpass", 160, 0, 0.7), lo2 = this.filter("lowpass", 160, 0, 0.7);
        const hi1 = this.filter("highpass", 160, 0, 0.7), hi2 = this.filter("highpass", 160, 0, 0.7);
        const loG = this.gain(1.0);
        const drv = this.gain(4.2 * d);
        const sh = this.shaper(6 * d, 0.04);
        const post = [this.filter("peaking", 500, -2, 0.9), this.filter("peaking", 1200, 4, 0.9), this.filter("peaking", 2800, 3.5, 1), this.filter("lowpass", 9000, 0, 0.7)];
        const hiG = this.gain(0.42);
        const at1 = this.filter("highpass", 1500, 0, 0.7);
        const atG = this.gain(0.35);
        const sum = this.gain(1);
        const comp = this.compressor(-20, 4, 0.006, 0.12);
        const out = this.gain(1.1 * level);
        input.connect(lo1); lo1.connect(lo2); lo2.connect(loG); loG.connect(sum);
        input.connect(hi1); hi1.connect(hi2); hi2.connect(drv); drv.connect(sh);
        let prev: AudioNode = sh;
        for (const f of post) { prev.connect(f); prev = f; }
        prev.connect(hiG); hiG.connect(sum);
        input.connect(at1); at1.connect(atG); atG.connect(sum);
        sum.connect(comp); comp.connect(out); out.connect(this.dest);
        return [lo1, lo2, loG, hi1, hi2, drv, sh, ...post, hiG, at1, atG, sum, comp, out];
      }
      case "jpopClean":
        // J-POPのクリーン（2020年代の刻み・アルペジオ。jpop-clean-guitar-guide.md 提案1）: 歪ませない。100Hz未満を切り、300Hz付近のこもりを1.5dB引き、2kHzに1.5dBの輪郭を足し、
        // 8〜9kHz から落とす（刺さりを出さず、空気感は残す）。圧縮は 3:1／アタック5ms／リリース50ms／約3dB（粒をそろえる。出典9・8）
        return this.chain(input, tail([this.filter("highpass", 100, 0, 0.7), this.filter("peaking", 300, -1.5, 0.8), this.filter("peaking", 2000, 1.5, 0.9), this.filter("lowpass", 9000, 0, 0.7), this.filter("lowpass", 10500, 0, 0.7), this.compressor(-24, 3, 0.005, 0.05), this.gain(1.0)]));
      default:
        return this.chain(input, []);
    }
  }

  private stepper(levels: number): WaveShaperNode {
    const s = this.ctx.createWaveShaper();
    s.curve = stepCurve(levels);
    return s;
  }

  /**
   * NAMのアンプ: 入力 →（モデルを読み込んだワークレット）→ 左右の位置 → 出力。モデルが準備できるまでは、そのまま通す。
   * 準備できたら、その場でつなぎ替える（曲の再生は止めない）。
   */
  private buildNam(input: AudioNode, override: ChannelAmp): AudioNode[] {
    // 2026-10-21: モデルの用意（非同期）が終わったときには this.dest が全体の出口に戻っているので、いまの出口（エフェクトの入口）を控えておく。
    //   控えていなかったため、学習式アンプのパートでは、アンプのあとのエフェクト（EQ・ディレイなど）が素通りになっていた
    const dest = this.dest;
    const dry = this.gain(1);
    const hub = this.gain(1);
    input.connect(dry);
    dry.connect(dest);
    const nodes: AudioNode[] = [dry, hub];
    const modelJson = override.amp.model ? this.models[override.amp.model] : undefined;
    const generation = this.generation;
    if (!this.nam || !modelJson) {
      return nodes;
    }
    const done = this.nam.createAmp(this.ctx, modelJson).then((node) => {
      if (generation !== this.generation) {
        node.disconnect();
        return;
      }
      const panner = this.ctx.createStereoPanner();
      panner.pan.value = Math.max(-1, Math.min(1, override.pan));
      const out = this.gain((override.amp.level ?? 1) * Math.pow(10, 0 / 20));
      const tone = this.filter("highshelf", 3500, override.amp.tone ?? 0);
      // 入力の大きさ（歪みの深さ）と、耳に痛い高音を丸めるキャビネットのかわりのフィルター
      const pre = this.gain(override.amp.drive ?? 1);
      // 付録: 7kHzのローパス1枚をやめて、キャビネット近似（周波数をずらした急なローパス）に（箱の無い「アンプのみ」の録りが多いため）
      // 2026-10-20 ラウドロック: cabIr（録音のキャビネットIR。"a+b" で2つを混ぜる＝2本のマイク）があれば、近似の箱のかわりに録音のIRを通す。
      //   アンプの前には、実機と同じ順に ノイズゲート（gate）→ 低音を締めるブースト（tight）を入れられる
      const irData = override.amp.cabIr && override.amp.cabIr !== "none" ? recordedCabImpulse(override.amp.cabIr, this.ctx.sampleRate) : null;
      let cab: AudioNode[];
      if (irData) {
        const buf = this.ctx.createBuffer(1, irData.length, this.ctx.sampleRate);
        buf.getChannelData(0).set(irData);
        const conv = this.ctx.createConvolver();
        conv.normalize = false;
        conv.buffer = buf;
        // 録音のIRのあとの掃除: 80Hz 未満（箱鳴りのふくらみ）と、9kHz 以上（歪みのジリジリ）を落とす
        cab = [conv, this.filter("highpass", 80, 0, 0.7), this.filter("lowpass", 9000, 0, 0.7)];
      } else cab = this.cabNodes(override.amp.cab ?? "closed", override.amp.mic ?? "center");
      const front: AudioNode[] = [];
      const extra: AudioNode[] = [];
      if (override.amp.gate && override.amp.gate > 0) {
        const gateIn = this.gain(1), gateOut = this.gain(1);
        front.push(gateIn, gateOut);
        gateIn.connect(gateOut);
        this.attachGate(gateIn, gateOut, override.amp.gate, override.amp.gateHz ?? 600);
      }
      if (override.amp.tight && override.amp.tight > 0) {
        // チューブスクリーマー系のブースト: 低音を削り（100〜300Hz のハイパス）、700Hz 前後を持ち上げ、ごく軽くつぶす。歪みの前で低音を締めると、刻みがにじまない
        const t = Math.max(0, Math.min(1, override.amp.tight));
        const boost = this.ctx.createWaveShaper();
        boost.curve = shapeCurve("softsqrt", 1.3, 0, 2048);
        boost.oversample = "2x";
        const hz = override.amp.tightHz && override.amp.tightHz > 0 ? override.amp.tightHz : 100 + 200 * t;
        extra.push(this.filter("highpass", hz, 0, override.amp.tightHz ? 0.55 : 0.8), this.filter("peaking", 750, 2 + 4 * t, 0.9), boost);
      }
      input.connect(pre);
      let head: AudioNode = pre;
      for (const n of [...front.slice(1), ...extra]) {
        // front の gateIn は pre のすぐ後ろ。gateIn→gateOut は attachGate がつなぎ替える
        if (n === front[1]) {
          head.connect(front[0]);
          head = front[1];
          continue;
        }
        head.connect(n);
        head = n;
      }
      head.connect(node);
      node.connect(tone);
      let prev: AudioNode = tone;
      for (const f of cab) {
        prev.connect(f);
        prev = f;
      }
      prev.connect(panner);
      panner.connect(out);
      out.connect(dest);
      // 音が出はじめたら、元の音（ドライ）を切る
      dry.disconnect();
      this.built[this.built.findIndex((list) => list.includes(dry))]?.push(node, pre, ...front, ...extra, tone, ...cab, panner, out);
    });
    this.pending.push(done.catch((error: unknown) => { console.warn("NAMのアンプを用意できませんでした:", error); this.failures.push(`NAMのアンプ: ${String(error)}`); }));
    return nodes;
  }

  /**
   * 追加したアンプ（アンプ定義ファイル）: 用意ができるまでは元の音を通し、できたら、その場でつなぎ替える。
   * 定義が見つからない・読み込めないときは、元の音のまま。
   */
  private buildPlugin(input: AudioNode, override: ChannelAmp): AudioNode[] {
    const dest = this.dest; // buildNam と同じ理由で、いまの出口を控える（2026-10-21）
    const dry = this.gain(1);
    input.connect(dry);
    dry.connect(dest);
    const nodes: AudioNode[] = [dry];
    const def = override.amp.plugin ? this.plugins[override.amp.plugin] : undefined;
    if (!def) return nodes;
    const generation = this.generation;
    const done = buildAmpPlugin(this.ctx, def, { nam: this.nam }).then((chain) => {
      if (generation !== this.generation) {
        for (const n of chain) n.disconnect();
        return;
      }
      const drive = this.gain(override.amp.drive ?? 1);
      const tone = this.filter("highshelf", 3500, override.amp.tone ?? 0);
      const panner = this.ctx.createStereoPanner();
      panner.pan.value = Math.max(-1, Math.min(1, override.pan));
      const out = this.gain(override.amp.level ?? 1);
      input.connect(drive);
      drive.connect(chain[0]);
      chain[chain.length - 1].connect(tone);
      tone.connect(panner);
      panner.connect(out);
      out.connect(dest);
      dry.disconnect();
      this.built[this.built.findIndex((list) => list.includes(dry))]?.push(drive, ...chain, tone, panner, out);
    });
    this.pending.push(done.catch((error: unknown) => { console.warn("追加したアンプを用意できませんでした:", error); this.failures.push(`追加したアンプ: ${String(error)}`); }));
    return nodes;
  }

  private compressor(threshold: number, ratio: number, attack: number, release: number): DynamicsCompressorNode {
    const c = this.ctx.createDynamicsCompressor();
    c.threshold.value = threshold;
    c.knee.value = 6;
    c.ratio.value = ratio;
    c.attack.value = attack;
    c.release.value = release;
    return c;
  }
}

/**
 * シンセ（SpessaSynth）のチャンネルごとの音量（システムの設定の gain。1＝そのまま）を、gainDb（チャンネル → dB）に合わせる。書いていないチャンネルは 1 にもどす。
 * この音量は、シンセの中で、そのチャンネルの音・残響へ送る音・コーラスへ送る音に、同じ倍率でかかる。MIDI のリセットでは変わらないので、曲を替えるたびに呼ぶ。
 * AmpRack.configure の mix.synthGainDb に同じ値を渡して、アンプの入口でもどすこと（新しいミキサーの決まり。midi-export.ts の mix2）。
 */
export function applySynthGain(synth: { midiChannels: readonly { setSystemParameter(parameter: "gain", value: number): void }[] }, gainDb: Record<number, number>): void {
  for (let ch = 0; ch < 16; ch++) {
    const db = Number(gainDb[ch]);
    synth.midiChannels[ch]?.setSystemParameter("gain", Number.isFinite(db) && db !== 0 ? Math.pow(10, db / 20) : 1);
  }
}
