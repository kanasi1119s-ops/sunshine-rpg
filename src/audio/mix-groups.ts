/**
 * ミキサーの「音量（dB）」のつまみが動かすまとまり（音の通り道）。
 *
 * 2026-12-23: 作曲ソフトの画面につまみを入れて、書き出した音で確かめたら、トラックの volume は「弾く強さ」
 * （MIDI のベロシティ）で、0.2〜0.25 で頭打ちになり、0 でも音が消えないと分かった。本当に音の大きさを変えるのは
 * gainDb（アンプとエフェクターのあとの増幅。-12〜+18dB）で、こちらは MIDI のチャンネルごとに1つしか持てない。
 *
 * エンジンの決まり（src/audio/midi-export.ts）:
 *   ・楽器・左右の位置・残響などが同じトラックは、1つのチャンネルを共有する。ドラム（太鼓・シンバル）は、全部で1つ。
 *   ・チャンネルのエフェクターと増幅は、そのチャンネルのトラックのうち、fx か gainDb を書いた「最後の」トラックのものだけが使われる。
 * この決まりに合わせて、まとまりを作り、いま実際に使われる値を読み、まとまり全体に効くように書く。
 */
import { channelGroups, scoreToMidiInfo } from "./midi-export";
import type { Score, Track } from "./score";

/** ドラムの MIDI チャンネル（0 から数えて 9）。 */
const DRUM_CHANNEL = 9;
/** エンジンが受けつける増幅の範囲（dB）。 */
export const GAIN_DB_MIN = -12;
export const GAIN_DB_MAX = 18;

/** 同じ通り道（MIDI チャンネル）を使うトラックのまとまり。 */
export interface MixGroup {
  /** トラックの番号（0 から。曲の並びの順）。 */
  tracks: number[];
  /** ドラム（太鼓・シンバルは、全部で1つの通り道）。 */
  drum: boolean;
}

/**
 * トラックを、通り道ごとにまとめる。並びは、まとまりの最初のトラックの順。
 * count＝はじめの何トラックを見るか（版（実楽器版など）が後ろに足したトラックを除くため）。
 */
export function mixGroupsOf(score: Score, count = score.tracks.length): MixGroup[] {
  const info = scoreToMidiInfo(score);
  const byId = new Map<string, MixGroup>();
  for (let i = 0; i < Math.min(count, score.tracks.length); i++) {
    const drum = info.trackChannels[i] === DRUM_CHANNEL;
    // チャンネルが 15 をこえる曲は、番号が使い回されるので、番号ではなく見分け（楽器・左右・残響…）でまとめる
    const id = drum ? "drum" : info.channelKeys[i]?.[0] ?? `track:${i}`;
    const g = byId.get(id);
    if (g) g.tracks.push(i);
    else byId.set(id, { tracks: [i], drum });
  }
  return [...byId.values()];
}

const clampDb = (db: number): number => Math.max(GAIN_DB_MIN, Math.min(GAIN_DB_MAX, db));

/** このまとまりに、エンジンが実際に使う増幅（dB）。何も書いていなければ 0。 */
export function groupGainDb(tracks: readonly Track[], group: MixGroup): number {
  for (let k = group.tracks.length - 1; k >= 0; k--) {
    const t = tracks[group.tracks[k]];
    if (t && (t.fx?.length || t.gainDb)) return clampDb(t.gainDb ?? 0);
  }
  return 0;
}

/**
 * まとまりの増幅（dB）を書く。0 は「そのまま」で、値を消す。
 *
 * 書く相手: エフェクターを持つトラックの全部と、最初のエフェクター持ちより前にあるトラックの全部（エフェクター持ちがいなければ、全部）。
 *   ・1つではなく何本にも書くのは、ミュートやソロでトラックが減っても、残ったトラックが同じ増幅を持つようにするため。
 *   ・エフェクター持ちより後ろの、エフェクターのないトラックには書かない（値を消す）。書くと、そのトラックが「最後の書き手」になって、
 *     前のトラックのエフェクターが外れてしまうため。
 */
export function setGroupGainDb(tracks: Track[], group: MixGroup, db: number): void {
  const members = group.tracks.map((i) => tracks[i]).filter((t): t is Track => !!t);
  const firstFx = members.findIndex((t) => t.fx?.length);
  const value = clampDb(db);
  members.forEach((t, k) => {
    const target = firstFx < 0 || k < firstFx || !!t.fx?.length;
    if (value !== 0 && target) t.gainDb = value;
    else delete t.gainDb;
  });
}

/** トラック番号の並びを、短い文字にする（1 から数える）。続き番号は「5〜7」、とびとびは「2・4」。 */
export function trackNumbersLabel(indices: readonly number[]): string {
  const nums = [...indices].map((i) => i + 1).sort((a, b) => a - b);
  const parts: string[] = [];
  for (let i = 0; i < nums.length; ) {
    let j = i;
    while (j + 1 < nums.length && nums[j + 1] === nums[j] + 1) j++;
    parts.push(j - i >= 2 ? `${nums[i]}〜${nums[j]}` : nums.slice(i, j + 1).join("・"));
    i = j + 1;
  }
  return parts.join("・");
}

/**
 * ミキサーの新しい決まり（Score.mixRules: 2。2026-12-24）を入れたら、いまの音が変わる所の数。入れる前（前の決まり）とくらべる。
 *   sends＝残響・コーラスの量が変わる通り道の数（音量を動かしてあるパートと、その重ねの音。ドラムは、まとめて 1）。
 *   layers＝新しく、元のパートのエフェクター・音量を通るようになる「重ねの音」の数（元のパートにエフェクターも音量も無ければ、数えない）。
 * どちらも 0 なら、入れても、いまの音は変わらない（これから音量を動かしたときの効き方だけが変わる）。
 * score には、鳴らす曲（版（実楽器版など）をかけたあとの曲）を渡す。
 */
export function mixRulesChange(score: Score): { sends: number; layers: number } {
  const next: Score = { ...score, mixRules: 2 };
  // チャンネルが 15 をこえる曲は、書き出しと同じく、組ごとに数える
  const groups = channelGroups(next);
  let sends = 0, layers = 0;
  for (const only of groups ? groups.map((g) => new Set(g)) : [undefined]) {
    const info = scoreToMidiInfo(next, only ? { only } : undefined);
    sends += Object.keys(info.synthGainDb).length;
    layers += Object.values(info.layerOf).filter((main) => info.fx[main]?.length).length;
  }
  return { sends, layers };
}
