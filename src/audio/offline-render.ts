import { BasicMIDI } from "spessasynth_core";
import { WorkletSynthesizer } from "spessasynth_lib";
import { AmpRack, applySynthGain } from "./amp-rack";
import { configureAudioRack, decodeClip, scheduleAudioTracks } from "./audio-clips";
import { channelGroups, scoreToMidiInfo } from "./midi-export";
import type { NamHost } from "./nam/nam-host";
import { getScoreDurationSec, type Score } from "./score";
import { createBgmBus, createHallImpulse } from "./voices";

export interface OfflineRenderOptions {
  /** サウンドフォント（.sf3）の中身。 */
  soundfont: ArrayBuffer;
  /** spessasynth のワークレットのURL。 */
  processorUrl: string;
  /** 版（高音の丸め・ホール残響の量）。曲そのものの編成は、呼び出し側で版に合わせておく。 */
  edition: "modern" | "ps2" | "real";
  nam?: NamHost | null;
  /** 追加の音源（ベース・ドラムなど。main の同じ楽器を入れかえる）。前にあるほど優先。 */
  overlays?: ArrayBuffer[];
  /** 曲の終わりのあとに残す余韻（秒）。 */
  tailSec?: number;
  sampleRate?: number;
  /**
   * パート別の書き出し（自動ミックスの解析用）: ここに書いた MIDI チャンネルの出口（アンプ・エフェクターのあと、全体の仕上げ段の前）を別々に取り出す。
   * 戻りの AudioBuffer は [0,1]=いつもの全体の音、[2+2i, 3+2i]=stemChannels[i] のチャンネルの音（左右）。最大 15 チャンネル。
   */
  stemChannels?: number[];
}

/**
 * 曲を、実時間より速く音にする（WAVの書き出し用）。
 * ゲームと同じつなぎ方（録音音源 → 楽器ごとのアンプ → 仕上げ → 版の段）を、OfflineAudioContext の上に組み立てて描き出す。
 */
export async function renderScoreOffline(score: Score, options: OfflineRenderOptions): Promise<AudioBuffer> {
  const sampleRate = options.sampleRate ?? 44100;
  // 録音した音が曲より長ければ、その終わりまで描き出す
  const spb = 60 / score.tempoBpm;
  const clipEnd = Math.max(0, ...(score.audioTracks ?? []).flatMap((t) => t.clips.map((c) => c.startBeat * spb + c.seconds)));
  const seconds = Math.max(getScoreDurationSec(score), clipEnd) + (options.tailSec ?? 2.5);
  const taps = options.stemChannels ?? [];
  if (taps.length > 15) throw new Error("パート別の書き出しは 15 チャンネルまでです");
  // 2026-12-04: チャンネルが 15 をこえる曲は、トラックを組に分けて、組ごとのシンセサイザーで鳴らす（仕上げは1つ）
  const groups = channelGroups(score);
  if (groups && taps.length) throw new Error("パート別の書き出しは 15 チャンネルまでです（チャンネルが多い曲は、まとめた書き出しだけ）");
  const outChannels = 2 + 2 * taps.length;
  const ctx = new OfflineAudioContext(outChannels, Math.ceil(seconds * sampleRate), sampleRate);
  await ctx.audioWorklet.addModule(options.processorUrl);

  // 版の段（AudioEngine と同じ値）: 高音を丸める低域通過フィルターと、ホール残響
  const out = ctx.createGain();
  out.gain.value = 0.8;
  // 出口: 通常は左右 2 チャンネル。パート別のときは、全体の音を最初の 2 チャンネルに、各パートを続く 2 チャンネルずつに並べる
  const merger = taps.length ? ctx.createChannelMerger(outChannels) : null;
  if (merger) {
    const split = ctx.createChannelSplitter(2);
    out.connect(split);
    split.connect(merger, 0, 0);
    split.connect(merger, 1, 1);
    merger.connect(ctx.destination);
  } else {
    out.connect(ctx.destination);
  }
  const lp = ctx.createBiquadFilter();
  lp.type = "lowpass";
  lp.frequency.value = options.edition === "ps2" ? 15500 : options.edition === "real" ? 19000 : 22000;
  lp.Q.value = 0.6;
  lp.connect(out);
  const hallLevel = options.edition === "ps2" ? 0.34 : options.edition === "real" ? 0.15 : 0;
  if (hallLevel > 0) {
    const hall = ctx.createConvolver();
    hall.buffer = createHallImpulse(ctx);
    const send = ctx.createGain();
    send.gain.value = hallLevel;
    lp.connect(send);
    send.connect(hall);
    hall.connect(out);
  }
  const bus = createBgmBus(ctx, lp, 0.1);

  // アンプ（NAMのモデルの読み込みを含む）を先に用意してから、シンセサイザーを作って描き出しを始める
  const { midi, programs, amps, fx, layerOf, synthGainDb } = scoreToMidiInfo(score, groups ? { only: new Set(groups[0]) } : undefined);
  // パート別のとき、取り出すチャンネルは「全体の bus」と「そのパートの出口」の両方へ送る（全体の音は普段どおりに残る）
  const tapOf = new Map<number, GainNode>();
  taps.forEach((c, i) => {
    const fan = ctx.createGain();
    fan.connect(bus);
    const split = ctx.createChannelSplitter(2);
    fan.connect(split);
    split.connect(merger!, 0, 2 + 2 * i);
    split.connect(merger!, 1, 3 + 2 * i);
    tapOf.set(c, fan);
  });
  const rack = new AmpRack(ctx, taps.length ? (ch: number) => tapOf.get(ch) ?? bus : bus);
  rack.setNam(options.nam ?? null);
  rack.configure(programs, score.tone ?? "rock", 9, amps, score.namModels ?? {}, score.ampPlugins ?? {}, fx, { layerOf, synthGainDb });
  await rack.whenReady();
  // 2026-10-21: アンプ（NAM など）を用意できなかったときは、黙って元の音で書き出さず、失敗として止める（書き直せばたいてい通る）
  if (rack.failures.length) throw new Error(`アンプを用意できなかったので書き出しを止めました: ${rack.failures.join(" / ")}`);
  // 録音トラック（実際の楽器・声）: 別のアンプラックを通して、曲の頭から予約する
  if (score.audioTracks?.length) {
    const audioRack = new AmpRack(ctx, bus);
    audioRack.setNam(options.nam ?? null);
    configureAudioRack(audioRack, score);
    await audioRack.whenReady();
    for (const t of score.audioTracks) for (const c of t.clips) await decodeClip(ctx, c);
    await scheduleAudioTracks(ctx, score, audioRack, 0, 0);
  }

  const startSynth = async (r: AmpRack, m: Uint8Array, gainDb: Record<number, number>): Promise<void> => {
    const synth = new WorkletSynthesizer(ctx);
    for (let ch = 0; ch < 16; ch++) {
      synth.connectChannel(r.input(ch), ch);
    }
    // 新しいミキサーの決まり（mixRules: 2）: 音量（dB）を、シンセの中のチャンネルの音量にもかける（残響・コーラスへ送る音も、同じだけ変わる）。
    // アンプの入口（AmpRack の synthGainDb）で、同じ分をもどしてある
    applySynthGain(synth, gainDb);
    (synth as unknown as { worklet: AudioWorkletNode }).worklet.connect(bus, 0);
    const binary = m.buffer.slice(m.byteOffset, m.byteOffset + m.byteLength) as ArrayBuffer;
    await synth.startOfflineRender({
      midiSequence: BasicMIDI.fromArrayBuffer(binary, "song.mid"),
      loopCount: 0,
      // 2026-12-07: 最初の音までの無音を飛ばさない（spessasynth の既定は飛ばす）。チャンネルが多くて組に分けた曲で、
      // 最初の音が遅い組（例: 8小節めから入るバンド）だけが前へずれて、曲の中で楽器の時間が合わなくなっていた
      sequencerOptions: { skipToFirstNoteOn: false },
      soundBankList: [...(options.overlays ?? []).map((b) => ({ bankOffset: 0, soundBankBuffer: b.slice(0) })), { bankOffset: 0, soundBankBuffer: options.soundfont.slice(0) }],
    });
  };
  await startSynth(rack, midi, synthGainDb);
  // 2つめ以降の組: それぞれ自分のアンプの棚とシンセサイザーを持ち、同じ bus（同じ仕上げ・残響）へ重ねる
  for (const g of groups?.slice(1) ?? []) {
    const gi = scoreToMidiInfo(score, { only: new Set(g) });
    const r = new AmpRack(ctx, bus);
    r.setNam(options.nam ?? null);
    r.configure(gi.programs, score.tone ?? "rock", 9, gi.amps, score.namModels ?? {}, score.ampPlugins ?? {}, gi.fx, { layerOf: gi.layerOf, synthGainDb: gi.synthGainDb });
    await r.whenReady();
    if (r.failures.length) throw new Error(`アンプを用意できなかったので書き出しを止めました: ${r.failures.join(" / ")}`);
    await startSynth(r, gi.midi, gi.synthGainDb);
  }
  return ctx.startRendering();
}

/** 音の大きさの山（ピーク）を、target（0〜1）にそろえる。小さすぎるときだけ持ち上げ、大きすぎるときは下げる。 */
export function normalizePeak(channels: Float32Array[], target = 0.89): void {
  let peak = 0;
  for (const c of channels) for (let i = 0; i < c.length; i++) peak = Math.max(peak, Math.abs(c[i]));
  if (peak < 1e-6) return;
  const g = target / peak;
  for (const c of channels) for (let i = 0; i < c.length; i++) c[i] *= g;
}
