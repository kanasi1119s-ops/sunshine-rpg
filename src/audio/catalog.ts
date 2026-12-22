import type { Score } from "./score";
import { midiToName } from "./compose";
import { noteNameToMidi } from "./note";
import { composeFinale, FINALES } from "./finale";
import { ps2Edition } from "./ps2-edition";
import { BGM_TRIM_DB } from "./bgm-trim";
import { realEdition } from "./real-edition";
import { composeSong, LONG_TARGET_SEC, type SongSpec, type Style } from "./songwriter";
import { STYLE_TRACKS } from "./style-tracks";

/**
 * ゲームで使うBGM52曲の一覧。場面（`scene`）ごとに1曲ずつ割り当てている。
 * 「作曲エンジン」（songwriter.ts）で作る曲は、設計図（調・速さ・曲調・乱数の種）から毎回同じ曲ができる。
 * 手で書いた7曲（style-tracks.ts）もここに含める。曲を差し替えるときは、この表の設計図（seedなど）を変える。
 */

export interface CatalogEntry {
  id: string;
  title: string;
  /** どの場面で鳴らすか。 */
  scene: string;
  /** 曲調の説明。 */
  styleLabel: string;
  /** 一覧のグループ（章など）。 */
  group: string;
  spec?: SongSpec;
  handmade?: Score;
  /** 3〜4分の特別な曲（ラスボス・裏ボスなど）の設計図のID。 */
  finale?: string;
}

export const STYLE_LABEL: Record<Style, string> = {
  rock: "ロック", metal: "メタル", classic: "クラシック", space: "空間系", cafe: "キーボード（カフェ）", discord: "不協和音", mystery: "不思議",
  epic: "オーケストラ風", folk: "フォーク（アコースティック）", baroque: "バロック協奏曲風", nature: "自然音楽", phonk: "フォンク", samba: "サンバ", jazz: "ジャズ", rnb: "R&B", electro: "エレクトリック",
  hardcore: "ハードコア", deathmetal: "デスメタル", progmetal: "プログレッシブメタル（7拍子）", jpop: "J-POP",
  dancerock: "ダンス×ロック（壮大）", cleandance: "きれいなダンス（現代的）",
};

function song(group: string, id: string, title: string, scene: string, style: Style, tonic: string, minor: boolean, bpm: number, seed: number, extra: Partial<SongSpec> = {}): CatalogEntry {
  return {
    id, title, scene, group, styleLabel: STYLE_LABEL[style],
    spec: { id, title, scene, style, tonic, minor, bpm, seed, targetSec: LONG_TARGET_SEC, ...(style === "progmetal" ? { beats: 7 as const } : {}), ...extra },
  };
}
function hand(group: string, id: string, scene: string, handId: string): CatalogEntry {
  const t = STYLE_TRACKS.find((x) => x.id === handId)!;
  return { id, title: t.title, scene, group, styleLabel: t.style, handmade: t.score };
}

function finaleEntry(group: string, id: string, styleLabel: string): CatalogEntry {
  const f = FINALES.find((x) => x.id === id)!;
  return { id, title: f.title, scene: f.scene, group, styleLabel, finale: id };
}

export const CATALOG: CatalogEntry[] = [
  // 序章 灯里
  song("序章 灯里", "title", "灯りの約束", "タイトル画面", "jpop", "C", false, 132, 101),
  song("序章 灯里", "town-touri", "灯里の朝", "灯里の町・灯里支部", "folk", "G", false, 96, 102),
  song("序章 灯里", "outskirts", "町外れの風", "町外れ（歪みの発生地点）", "nature", "D", true, 70, 103),
  song("序章 灯里", "battle", "戦いの合図", "通常戦闘", "hardcore", "E", true, 184, 104),
  song("序章 灯里", "boss-touri", "灯里の歪みとの決戦", "ボス戦「灯里の歪み」", "rock", "A", true, 172, 105, { drive: true }),
  // 第1章 麦香野
  song("第1章 麦香野", "town-mugikano", "麦香野の風車", "麦香野の村", "folk", "F", false, 104, 106),
  song("第1章 麦香野", "water-source", "涸れゆく水源", "水源（採掘跡）", "nature", "A", true, 64, 107),
  song("第1章 麦香野", "boss-mugikano", "水涸れの歪み", "ボス戦「水涸れの歪み」", "electro", "D", true, 176, 108, { drive: true }),
  // 第2章 硝子湖
  song("第2章 硝子湖", "town-garasuko", "硝子湖の港", "硝子湖の町", "jazz", "Bb", false, 112, 109),
  song("第2章 硝子湖", "warehouse", "夜の倉庫", "密輸倉庫", "rnb", "E", true, 84, 110),
  song("第2章 硝子湖", "boss-garasuko", "積荷の歪み", "ボス戦「積荷の歪み」", "progmetal", "E", true, 152, 111, { drive: true }),
  // 第3章 鉄鏈鉱山
  song("第3章 鉄鏈鉱山", "town-tetsu", "鉄鏈の町", "鉄鏈鉱山の町", "rock", "D", false, 116, 112),
  song("第3章 鉄鏈鉱山", "mine", "坑道の奥", "坑内", "electro", "C", true, 100, 113),
  song("第3章 鉄鏈鉱山", "boss-tetsu", "実験の歪み", "ボス戦「実験の歪み」", "deathmetal", "C", true, 214, 114, { drive: true }),
  // 第4章 砂音
  song("第4章 砂音", "town-sanone", "砂音の市場", "砂音の町", "samba", "G", false, 118, 115),
  song("第4章 砂音", "camp", "隊商の野営地", "隊商の野営地", "nature", "D", true, 76, 116),
  song("第4章 砂音", "boss-sanone", "砂嵐の歪み", "ボス戦「砂嵐の歪み」", "metal", "D", true, 186, 117, { drive: true }),
  // 第5章 霧断崖
  song("第5章 霧断崖", "town-kiri", "霧断崖の鐘", "霧断崖の町", "classic", "B", true, 84, 118),
  song("第5章 霧断崖", "archive", "記録の間", "記録の間", "mystery", "A", true, 88, 119),
  song("第5章 霧断崖", "boss-kiri", "予言の歪み", "ボス戦「予言の歪み」", "progmetal", "A", true, 148, 120, { drive: true }),
  // 第6章 霜原
  song("第6章 霜原", "town-shimo", "霜原の灯", "霜原の町", "space", "F#", true, 66, 121),
  song("第6章 霜原", "facility", "戦跡の施設", "戦跡の施設", "electro", "B", true, 108, 122),
  song("第6章 霜原", "boss-shimo", "試作機の歪み", "ボス戦「試作機の歪み」", "epic", "G", true, 176, 123, { drive: true }),
  // 手で書いた7曲
  hand("共通・フィールド", "field", "フィールド（町の外の道）", "rock-road"),
  hand("共通・戦闘", "elite", "強敵との戦闘", "metal-roar"),
  finaleEntry("共通・戦闘", "poly-1", "ポリメトリック（重量級のプログレッシブ）・特別曲"),
  finaleEntry("共通・戦闘", "prog-1", "プログレッシブ（変拍子・ユニゾン・鍵盤ソロ）・特別曲"),
  hand("共通・町", "castle", "城・王宮・議場", "classic-palace"),
  hand("共通・ダンジョン", "ruins", "遺跡・星空の場面", "space-corridor"),
  hand("共通・町", "inn", "宿屋・食堂・酒場", "keys-cafe"),
  hand("共通・イベント", "unease", "不穏なイベント・歪みの気配", "discord-whisper"),
  hand("共通・ダンジョン", "puzzle", "謎解きの迷宮", "mystery-clockwork"),
  // 第7章 浮嶼 / 第8章 灯芯都 / 終章
  song("第7章 浮嶼", "town-ukishima", "浮嶼の空", "浮嶼の町", "nature", "C", false, 78, 131),
  song("第7章 浮嶼", "ruins-ukishima", "浮嶼の遺構", "浮嶼の遺構", "mystery", "F#", true, 92, 132),
  song("第7章 浮嶼", "boss-ukishima", "浮嶼の主", "ボス戦（第7章）", "epic", "E", true, 180, 133, { drive: true }),
  song("第8章 灯芯都", "town-toushin", "灯芯都の光", "灯芯都の町", "electro", "A", false, 124, 134),
  song("第8章 灯芯都", "hall-gikai", "合議会堂", "合議会堂", "classic", "C", true, 84, 135, { beats: 3 }),
  song("第8章 灯芯都", "boss-toushin", "灯芯都の番人", "ボス戦（第8章）", "progmetal", "D", true, 160, 136, { drive: true }),
  finaleEntry("終章 虚灯宮", "boss-final", "メタル×プログレッシブ（7拍子・転調）・速い・特別曲"),
  finaleEntry("終章 虚灯宮", "boss-final-2", "ロマン派×ドゥーム・遅い（絶望）・特別曲"),
  finaleEntry("クリア後", "secret-boss", "虚無×ロマン派・遅い（絶望）・特別曲"),
  finaleEntry("クリア後", "secret-boss-2", "デスメタル×プログレッシブ・速い・特別曲"),
  finaleEntry("クリア後", "eight-gods", "プログレッシブメタル（8柱で転調）・速い・特別曲"),
  finaleEntry("クリア後", "eight-gods-2", "ロマン派×ドゥーム・遅い（絶望）・特別曲"),
  finaleEntry("イベント", "fate", "オーケストラ×メタル・短調から長調の勝利へ・特別曲"),
  song("終章 虚灯宮", "kyoto-road", "虚灯宮への道", "虚灯宮（前半）", "space", "D", true, 70, 137),
  song("クリア後", "kyoto-deep", "虚灯宮・深部", "虚灯宮・深部", "mystery", "Bb", true, 84, 141),
  song("イベント", "opening", "旅立ちの朝", "オープニング（旅立ち）", "baroque", "G", false, 132, 142),
  song("イベント", "sad", "別れの雨", "悲しい場面・別れ", "classic", "A", true, 60, 143),
  song("イベント", "deduction", "真相にたどりつく", "推理パート・真相の場面", "jazz", "D", true, 100, 144),
  song("イベント", "memory", "追憶の灯", "回想・思い出の場面", "folk", "A", false, 72, 145),
  song("イベント", "ending", "灯りのゆくえ", "エンディング", "jpop", "F", false, 120, 146),
  song("イベント", "staff-roll", "旅の終わりに", "スタッフロール", "classic", "G", false, 90, 147),
  song("イベント", "vehicle", "風をつかまえて", "乗り物（帆走車・船）で移動", "rock", "A", false, 138, 148),
  song("イベント", "bond", "仲間のちから", "仲間との絆・決意の場面", "jpop", "E", false, 146, 149),
  song("イベント", "chase", "追われる夜", "追跡・逃走イベント", "phonk", "A", true, 140, 151),
  song("第8章 灯芯都", "alley-toushin", "灯芯都の裏通り", "灯芯都の路地・裏取引の場面", "phonk", "D", true, 132, 152),
];

/** 作曲ソフトで作って登録した曲（user-songs.ts が読み込み時に入れる）。 */
export const EXTRA_ENTRIES: CatalogEntry[] = [];
/** 組み込みの曲＋登録した曲。 */
export function allEntries(): CatalogEntry[] {
  return [...CATALOG, ...EXTRA_ENTRIES];
}

/** 左右の測定で真ん中に寄っていた曲（相関0.88超。工程表S-2）。伴奏の楽器を左右に大きく開く。 */
export const WIDE_PAN_IDS: ReadonlySet<string> = new Set([
  "title", "town-touri", "town-mugikano", "town-sanone", "memory", "unease", "deduction", "bond", "ending",
]);
const ACCOMPANIMENT = new Set(["piano", "keys", "guitar", "echoGuitar", "strings", "pad", "choir", "harpsichord", "bell", "chime"]);
const WIDE_PAN = 0.9;

/** 伴奏のパートを、左右に交互に置く。打楽器・低音・主旋律用のリードはそのまま。 */
export function widenAccompaniment(score: Score): Score {
  let n = 0;
  return { ...score, tracks: score.tracks.map((t) => (t.instrument && ACCOMPANIMENT.has(t.instrument) ? { ...t, pan: n++ % 2 === 0 ? -WIDE_PAN : WIDE_PAN } : t)) };
}

/**
 * 左右が広がりすぎていた静かな曲（相関0.4未満。工程表S-2b）。左右の位置を中央へ寄せる倍率（小さいほど狭い）。
 */
export const NARROW_PAN: Readonly<Record<string, number>> = {
  "hall-gikai": 0.4, "kyoto-road": 0.4, opening: 0.4, ruins: 0.4, sad: 0.4, "staff-roll": 0.4, "town-kiri": 0.4, "town-shimo": 0.4,
};

/**
 * 自然の音（風・水・雨・鳥）の録音や左右に大きく開いた伴奏で、左右が広がりすぎる曲（相関0.4未満。工程表S-2c）。
 * 左右の位置を寄せても変わらないので、出口で広げる倍率を下げる。
 */
export const WIDEN_OVERRIDE: Readonly<Record<string, number>> = {
  camp: 1.15, field: 1.3, outskirts: 1.15, "water-source": 1.1,
};

/** 全パートの左右の位置を、倍率で中央へ寄せる。 */
export function narrowPan(score: Score, factor: number): Score {
  return { ...score, tracks: score.tracks.map((t) => (t.pan ? { ...t, pan: t.pan * factor } : t)) };
}

/**
 * 起伏が小さかった曲（LRA 2.3未満。工程表S-5b）。曲の中ほど8小節を「引く区間」にする。
 */
export const DIP_IDS: ReadonlySet<string> = new Set([
  "battle", "boss-mugikano", "boss-sanone", "boss-tetsu", "deduction", "facility", "kyoto-deep", "mine", "ruins",
  "ruins-ukishima", "town-garasuko", "town-sanone", "town-toushin",
]);
const DIP_MUTED = new Set(["kick", "snare", "hihat", "crash", "tom", "taiko", "distGuitar", "crunch"]);
export const DIP_BARS = 8;
export const DIP_GAIN = 0.6;

/**
 * 曲の中ほど `DIP_BARS` 小節は、打楽器と歪んだ刻みを休ませ、残りを弱く鳴らす。区間のあとは元に戻る。
 * 旋律・和音・長さは変えない。区間に入ってから始まる音だけを扱う。
 */
export function addDip(score: Score): Score {
  const bar = score.timeSig ? (score.timeSig.num * 4) / score.timeSig.den : 4;
  const total = Math.max(0, ...score.tracks.map((t) => t.notes.reduce((a, n) => a + n.durationBeats, 0)));
  const from = Math.floor(total / bar / 2) * bar;
  const to = from + DIP_BARS * bar;
  return {
    ...score,
    tracks: score.tracks.map((t) => {
      let pos = 0;
      const notes = t.notes.map((n) => {
        const inside = pos >= from - 1e-6 && pos < to - 1e-6;
        pos += n.durationBeats;
        if (!inside || n.note === "R") return n;
        if (t.instrument && DIP_MUTED.has(t.instrument)) return { ...n, note: "R" };
        return { ...n, velocity: (n.velocity ?? 1) * DIP_GAIN };
      });
      return { ...t, notes };
    }),
  };
}

/**
 * 超低音（60Hz未満）がほとんど無かった町・イベントの曲（工程表S-3）。いちばん低い和音のパートを、1オクターブ下の低い音で支える。
 */
export const LOW_ROOT_IDS: ReadonlySet<string> = new Set(["sad", "town-kiri", "town-shimo"]);
export const LOW_ROOT_VOLUME = 0.1;
/** これより低い音は、ほとんどの再生機器で出ないので、下げずに使う（E1）。 */
const LOWEST_MIDI = 28;

/** いちばん低い音域のパート（平均の高さが最も低い、和音・弦のパート）の音を、1オクターブ下でなぞるパートを足す。旋律・和音・長さは変えない。 */
export function addLowRoot(score: Score): Score {
  const pitched = score.tracks
    .filter((t) => t.instrument === "strings" || t.instrument === "pad")
    .map((t) => {
      const midi = t.notes.filter((n) => n.note !== "R").map((n) => noteNameToMidi(n.note));
      return { t, mean: midi.reduce((a, m) => a + m, 0) / Math.max(1, midi.length), count: midi.length };
    })
    .filter((x) => x.count > 0)
    .sort((a, b) => a.mean - b.mean);
  const base = pitched[0]?.t;
  if (!base) return score;
  const notes = base.notes.map((n) => {
    if (n.note === "R") return { ...n };
    const midi = noteNameToMidi(n.note);
    return { ...n, note: midi - 12 >= LOWEST_MIDI ? midiToName(midi - 12) : n.note };
  });
  return { ...score, tracks: [...score.tracks, { instrument: "sub808", waveform: "sine", volume: LOW_ROOT_VOLUME, notes }] };
}

/** 鍵盤の高音を丸める、しっとりした曲（工程表S-3。測定で音の重心が高かった2曲）。 */
export const SOFT_KEYS_IDS: ReadonlySet<string> = new Set(["sad", "town-kiri"]);

const cache = new Map<string, Score>();
/** 曲のデータを取り出す（初めて使うときに作って、以後は使い回す）。 */
export function getTrack(id: string): Score {
  let score = cache.get(id);
  if (!score) {
    const entry = allEntries().find((e) => e.id === id);
    if (!entry) throw new Error(`曲がありません: ${id}`);
    score = entry.handmade ?? (entry.finale ? composeFinale(FINALES.find((f) => f.id === entry.finale)!) : composeSong(entry.spec!));
    if (WIDE_PAN_IDS.has(id)) score = widenAccompaniment(score);
    if (DIP_IDS.has(id)) score = addDip(score);
    if (LOW_ROOT_IDS.has(id)) score = addLowRoot(score);
    if (NARROW_PAN[id] !== undefined) score = narrowPan(score, NARROW_PAN[id]);
    if (SOFT_KEYS_IDS.has(id)) score = { ...score, softKeys: true };
    if (WIDEN_OVERRIDE[id] !== undefined) score = { ...score, widen: WIDEN_OVERRIDE[id] };
    // 曲ごとの音量補正（曲どうしの音量差をそろえる）。元の曲データは書き換えない
    const trim = BGM_TRIM_DB[id];
    if (trim) score = { ...score, trimDb: trim };
    cache.set(id, score);
  }
  return score;
}

export type Edition = "modern" | "ps2" | "real";
/** 曲を、指定した版で取り出す。ps2版は、同じ曲をPS2世代のサウンド（オーケストラの重ね・ホール残響）で、real版は、実際のバンド・オーケストラ・楽器の音色で作り直したもの。 */
export function getTrackEdition(id: string, edition: Edition): Score {
  if (edition === "modern") {
    return getTrack(id);
  }
  const key = `${id}|${edition}`;
  let score = cache.get(key);
  if (!score) {
    score = edition === "real" ? realEdition(getTrack(id)) : ps2Edition(getTrack(id));
    cache.set(key, score);
  }
  return score;
}
