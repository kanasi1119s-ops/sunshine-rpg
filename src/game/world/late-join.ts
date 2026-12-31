import type { EventCommand } from "../event/types";

/**
 * 誘いを断った（または返事をしないまま先へ進んだ）仲間が、あとから追いついて加わる（roadmap 7-20ao）。
 * 敵の強さも、後の章の会話も、仲間がそろっている前提で作ってあるため。断れるのは、次の章の町に着くまで。
 * 章のボスを倒したあと、次の章より先の町に着いたときに加わる。
 */

/** 章の町（第2章から順）。 */
const CHAPTER_TOWNS = [
  "garasuko-town",
  "tetsukusari-town",
  "sanone-town",
  "kiri-town",
  "shimohara-town",
  "fushima-town",
  "toushin-town",
  "kyotoukyu-court",
];

interface LateJoin {
  name: string;
  joinedFlag: string;
  /** この章のボスを倒していること（誘いがある前に加わらないように）。 */
  defeatedFlag: string;
  /** 追いついてくる、最初の町。 */
  fromTown: string;
  lines: { speaker: string; text: string }[];
}

export const LATE_JOINS: LateJoin[] = [
  {
    name: "ミナ",
    joinedFlag: "chapter1_mina_joined",
    defeatedFlag: "chapter1_yugami_defeated",
    fromTown: "garasuko-town",
    lines: [
      { speaker: "ミナ", text: "待ってください……！　やっぱり、村で待っているだけはできませんでした。" },
      { speaker: "ミナ", text: "村長さんにも、ちゃんとお話ししてきました。ご一緒させてください。" },
      { speaker: "ユーリ", text: "……分かりました。一緒に行きましょう。" },
    ],
  },
  {
    name: "ガイド",
    joinedFlag: "chapter2_guide_joined",
    defeatedFlag: "chapter2_yugami_defeated",
    fromTown: "tetsukusari-town",
    lines: [
      { speaker: "ガイド", text: "やっと見つけた。商会の仕事は、片づけてきたよ。" },
      { speaker: "ガイド", text: "同じ件を追うなら、一緒のほうが早いでしょ。今日からよろしく。" },
      { speaker: "ユーリ", text: "心強いです。よろしくお願いします。" },
    ],
  },
  {
    name: "オルカ",
    joinedFlag: "chapter3_orca_joined",
    defeatedFlag: "chapter3_yugami_defeated",
    fromTown: "sanone-town",
    lines: [
      { speaker: "オルカ", text: "……追いついた。町のことは、組合の仲間に任せてきた。" },
      { speaker: "オルカ", text: "この件は、最後まで見届ける。私も行く。" },
      { speaker: "ユーリ", text: "ありがとうございます。頼りにしています。" },
    ],
  },
  {
    name: "アヤメ",
    joinedFlag: "chapter6_ayame_joined",
    defeatedFlag: "chapter6_yugami_defeated",
    fromTown: "fushima-town",
    lines: [
      { speaker: "アヤメ", text: "お返事を待つつもりでしたが、急いでお伝えしたくて、追ってきました。" },
      { speaker: "アヤメ", text: "調べている相手が、動き始めたようです。どうか、ご一緒させてください。" },
      { speaker: "ユーリ", text: "分かりました。一緒に確かめましょう。" },
    ],
  },
];

/** `mapId` に着いたときに流す、追いついてくる仲間の場面（いなければ空）。 */
export function lateJoinCommands(mapId: string, flags: Record<string, boolean | undefined>): EventCommand[] {
  const town = CHAPTER_TOWNS.indexOf(mapId);
  if (town < 0) {
    return [];
  }
  return LATE_JOINS.filter(
    (j) => !flags[j.joinedFlag] && flags[j.defeatedFlag] && town >= CHAPTER_TOWNS.indexOf(j.fromTown),
  ).flatMap((j): EventCommand[] => [
    ...j.lines.map((line): EventCommand => ({ type: "message", speaker: line.speaker, text: line.text })),
    { type: "message", text: `${j.name}が仲間に加わった！` },
    { type: "setFlag", flag: j.joinedFlag, value: true },
    // 断っていた印は消す（仲間なら、ミナの幼なじみ捜しは本筋になる）
    ...(j.joinedFlag === "chapter1_mina_joined" ? [{ type: "setFlag", flag: "chapter1_mina_declined", value: false } as EventCommand] : []),
  ]);
}
