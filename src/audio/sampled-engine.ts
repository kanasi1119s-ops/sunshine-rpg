import { Sequencer, WorkletSynthesizer } from "spessasynth_lib";
import processorUrl from "spessasynth_lib/dist/spessasynth_processor.min.js?url";
import soundfontUrl from "./soundfont/game.sf3?url";
import { AmpRack, applySynthGain } from "./amp-rack";
import type { NamHost } from "./nam/nam-host";
import { scoreToMidiInfo } from "./midi-export";
import type { Score } from "./score";

/**
 * 録音音源（サウンドフォント）でBGMを鳴らす。曲（Score）を標準MIDIに変換し、シーケンサーに渡す。
 * サウンドフォントは FluidR3 Mono GM（MITライセンス）から、ゲームで使う楽器だけを切り出したもの（`tools/soundfont/`、`docs/assets-credits.md`）。
 * 読み込みには少し時間がかかるので、準備ができるまでは、呼び出し側（AudioEngine）が合成音で鳴らす。
 */

/** BGMプレイヤー（1ファイルのHTML）では、外部ファイルを読み込めないので、あらかじめ埋め込んだ素材をここへ入れる。 */
export interface SampledAssets {
  soundfont: ArrayBuffer;
  processorUrl: string;
}
declare global {
  // eslint-disable-next-line no-var
  var __sampledAssets: SampledAssets | undefined;
}

export class SampledBgm {
  private synth: WorkletSynthesizer | null = null;
  private rack: AmpRack | null = null;
  private namHost: NamHost | null = null;
  private seq: Sequencer | null = null;
  private loading: Promise<boolean> | null = null;
  private ready = false;
  private failed = false;
  private pendingOffset = 0;
  private playing = false;
  private buffer: ArrayBuffer | null = null;
  /** 追加の音源（作曲ソフトのベース・ドラムの切りかえ）。main より優先して、同じ楽器（GMの番号）を入れかえる。 */
  private overlays = new Map<string, ArrayBuffer>();
  private ctx: AudioContext | null = null;

  isReady(): boolean {
    return this.ready;
  }
  hasFailed(): boolean {
    return this.failed;
  }
  isPlaying(): boolean {
    return this.playing;
  }

  /** 準備を始める（何度呼んでもよい）。出力は `destination` につなぐ。 */
  load(ctx: AudioContext, destination: AudioNode): Promise<boolean> {
    if (!this.loading) {
      this.loading = this.doLoad(ctx, destination).catch((error) => {
        console.warn("録音音源の準備に失敗しました。合成音で鳴らします:", error);
        this.failed = true;
        return false;
      });
    }
    return this.loading;
  }

  /**
   * 録音音源（サウンドフォント）を入れかえる（作曲ソフトの「録音音源」の切りかえ）。まだ読み込む前なら、次の読み込みで使う音源を変えるだけ。
   * 読み込み済みなら、鳴らすのを止めて、シンセサイザーの音源を差しかえる。
   */
  async swapSoundfont(buf: ArrayBuffer): Promise<void> {
    if (globalThis.__sampledAssets) globalThis.__sampledAssets.soundfont = buf.slice(0);
    if (!this.ready || !this.synth) return;
    this.stop();
    await this.synth.soundBankManager.deleteSoundBank("main");
    await this.synth.soundBankManager.addSoundBank(buf.slice(0), "main");
    await this.synth.isReady;
    this.buffer = buf.slice(0);
  }

  /** 追加の音源（"bass"・"drums"）を、入れる／はずす（null）。鳴らしているときは止めて、次の再生から使う。 */
  setOverlay(slot: string, buf: ArrayBuffer | null): Promise<void> {
    return this.setOverlays([[slot, buf]]);
  }

  /**
   * 追加の音源を、まとめて入れる／はずす。変わった分だけを入れかえる（2026-12-30: 1つ変えるたびに全部を入れ直していたので、
   * 音源が何百種類もある作曲ソフトでは、音を選ぶたびに長く止まっていた）。順番に1つずつ行う（とちゅうで重ならない）。
   */
  setOverlays(changes: [string, ArrayBuffer | null][]): Promise<void> {
    const run = this.overlayQueue.then(async () => {
      const del: string[] = [];
      const add: string[] = [];
      for (const [slot, buf] of changes) {
        if (buf) {
          this.overlays.set(slot, buf.slice(0));
          add.push(slot);
        } else if (this.overlays.delete(slot)) del.push(slot);
      }
      if ((!del.length && !add.length) || !this.ready || !this.synth) return;
      this.stop();
      const mgr = this.synth.soundBankManager;
      const have = new Set(mgr.priorityOrder);
      for (const slot of [...del, ...add]) if (have.has(slot)) await mgr.deleteSoundBank(slot);
      for (const slot of add) await mgr.addSoundBank(this.overlays.get(slot)!.slice(0), slot);
      // 先頭ほど優先（追加の音源が main の楽器を上書きする）
      mgr.priorityOrder = [...this.overlays.keys(), "main"];
      await this.synth.isReady;
    });
    this.overlayQueue = run.catch(() => undefined);
    return run;
  }
  private overlayQueue: Promise<void> = Promise.resolve();

  private async applyOverlays(synth: WorkletSynthesizer): Promise<void> {
    const mgr = synth.soundBankManager;
    for (const id of mgr.priorityOrder) if (id !== "main") await mgr.deleteSoundBank(id);
    for (const [slot, buf] of this.overlays) await mgr.addSoundBank(buf.slice(0), slot);
    // 先頭ほど優先（追加の音源が main の楽器を上書きする）
    mgr.priorityOrder = [...this.overlays.keys(), "main"];
    await synth.isReady;
  }

  /** 効果音用のシンセサイザーにも同じ追加の音源を渡すための、控え。 */
  overlayBuffers(): ArrayBuffer[] {
    return [...this.overlays.values()];
  }

  private async doLoad(ctx: AudioContext, destination: AudioNode): Promise<boolean> {
    const embedded = globalThis.__sampledAssets;
    const workletUrl = embedded ? embedded.processorUrl : processorUrl;
    await ctx.audioWorklet.addModule(workletUrl);
    const buffer = embedded ? embedded.soundfont : await (await fetch(soundfontUrl)).arrayBuffer();
    // addSoundBank は渡したデータを使い切る（転送する）ので、効果音用のシンセサイザーのために、控えを取っておく
    this.buffer = buffer.slice(0);
    this.ctx = ctx;
    const synth = new WorkletSynthesizer(ctx);
    // 各チャンネルの出力を取り出し、楽器ごとのアンプ・ミキサー（AmpRack）を通してから、出口へ。
    // 出力0は、録音音源の残響・コーラスの戻りなので、そのまま出口へつなぐ。
    const rack = new AmpRack(ctx, destination);
    for (let ch = 0; ch < 16; ch++) {
      synth.connectChannel(rack.input(ch), ch);
    }
    (synth as unknown as { worklet: AudioWorkletNode }).worklet.connect(destination, 0);
    this.rack = rack;
    if (this.namHost) {
      rack.setNam(this.namHost);
    }
    await synth.soundBankManager.addSoundBank(buffer, "main");
    await synth.isReady;
    if (this.overlays.size) await this.applyOverlays(synth);
    const seq = new Sequencer(synth);
    // 0=ループしない、Infinity=くり返し続ける（-1 ではくり返さず、1回で止まってしまう）
    seq.loopCount = Infinity;
    seq.eventHandler.addEvent("songChange", "sampled-bgm", () => {
      if (this.pendingOffset > 0) {
        seq.currentTime = this.pendingOffset;
        this.pendingOffset = 0;
      }
      seq.play();
    });
    this.synth = synth;
    this.seq = seq;
    this.ready = true;
    return true;
  }

  /** 効果音用の、もう1つのシンセサイザー（同じ録音音源を使う）。BGMとは別に鳴らすため。 */
  async createExtraSynth(destination: AudioNode): Promise<WorkletSynthesizer | null> {
    if (!this.ready || !this.buffer || !this.ctx) {
      return null;
    }
    const synth = new WorkletSynthesizer(this.ctx);
    synth.connect(destination);
    // 読み込みのたびに元のデータが消費されることがあるので、コピーを渡す
    await synth.soundBankManager.addSoundBank(this.buffer.slice(0), "main");
    await synth.isReady;
    return synth;
  }

  /** NAM（実際のアンプを学習したモデル）を使えるようにする（作曲ソフトだけ）。 */
  setNam(host: NamHost | null): void {
    this.rack?.setNam(host);
    this.namHost = host;
  }

  /** 曲を鳴らす。`offsetSec` の位置から始められる。 */
  play(score: Score, offsetSec = 0): void {
    if (!this.seq) {
      return;
    }
    const { midi, programs, amps, fx, layerOf, synthGainDb } = scoreToMidiInfo(score);
    this.rack?.configure(programs, score.tone ?? "rock", 9, amps, score.namModels ?? {}, score.ampPlugins ?? {}, fx, { layerOf, synthGainDb });
    // 新しいミキサーの決まり（mixRules: 2）: 音量（dB）を、シンセの中のチャンネルの音量にもかける（前の曲の値が残らないように、毎回、全部のチャンネルに書く）
    if (this.synth) applySynthGain(this.synth, synthGainDb);
    this.pendingOffset = offsetSec;
    this.playing = true;
    const binary = midi.buffer.slice(midi.byteOffset, midi.byteOffset + midi.byteLength) as ArrayBuffer;
    this.seq.loadNewSongList([{ binary, fileName: "bgm.mid" }]);
  }

  stop(): void {
    this.playing = false;
    this.pendingOffset = 0;
    if (this.seq) {
      this.seq.pause();
      this.synth?.stopAll(true);
    }
  }

  /** 再生中の曲を、指定位置へ移す。 */
  seek(sec: number): void {
    if (this.seq && this.playing) {
      this.seq.currentTime = sec;
    }
  }

  positionSec(): number {
    return this.seq && this.playing ? this.seq.currentTime : 0;
  }
}

/** 効果音を録音音源で鳴らす。MIDIのイベントを、タイマーで少しずつ送る（効果音は数秒なので、これで十分）。 */
export class SampledSe {
  private synth: WorkletSynthesizer | null = null;
  private starting = false;
  private nextChannel = 0;

  isReady(): boolean {
    return this.synth !== null;
  }

  async load(bgm: SampledBgm, destination: AudioNode): Promise<void> {
    if (this.synth || this.starting) {
      return;
    }
    this.starting = true;
    try {
      this.synth = await bgm.createExtraSynth(destination);
    } catch (error) {
      console.warn("効果音の録音音源の準備に失敗しました。合成音で鳴らします:", error);
    }
  }

  /**
   * 1音を予約する。`delaySec`後に鳴らし、`lengthSec`後に離す。
   * 同じ音源を使う効果音どうしが重なっても楽器が入れ替わらないよう、音の直前に楽器を指定し、使うチャンネルを順番に変える。
   */
  note(program: number, drum: boolean, midiNote: number, velocity: number, delaySec: number, lengthSec: number): void {
    const synth = this.synth;
    if (!synth) {
      return;
    }
    const channel = drum ? 9 : this.pickChannel();
    window.setTimeout(() => {
      if (!drum) {
        synth.programChange(channel, program);
      }
      synth.noteOn(channel, midiNote, velocity);
      window.setTimeout(() => synth.noteOff(channel, midiNote), Math.max(30, lengthSec * 1000));
    }, Math.max(0, delaySec * 1000));
  }

  private pickChannel(): number {
    const channels = [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15];
    const channel = channels[this.nextChannel % channels.length];
    this.nextChannel++;
    return channel;
  }
}
