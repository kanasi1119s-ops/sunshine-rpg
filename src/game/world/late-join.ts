import type { EventCommand } from "../event/types";
import { guideCousinHint, minaFriendHint, orcaAccidentHint } from "./companion-hints";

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
  /** 加わった直後に流す、本人の気がかりの話（町に立ったままにしないため。`companion-hints.ts`）。断ったあと町で聞いていれば流さない。 */
  after?: { heardFlag: string; commands: EventCommand[] };
  /** 本人の打ち明け話を聞かないまま来たときに、先に流す話（`heardFlag` が立っていれば流さない）。 */
  unheard?: {
    heardFlag: string;
    lines: { speaker: string; text: string }[];
    /** 一度も話しかけていないとき（`metFlag` が立っていないとき）に、打ち明け話より先に名乗る。 */
    intro?: { metFlag: string; line: { speaker: string; text: string } };
  };
}

export const LATE_JOINS: LateJoin[] = [
  {
    name: "ミナ",
    joinedFlag: "chapter1_mina_joined",
    defeatedFlag: "chapter1_yugami_defeated",
    fromTown: "garasuko-town",
    after: { heardFlag: "chapter1_mina_friend_hint_seen", commands: minaFriendHint(null, "……いえ、なんでもないです！　それより、先を急ぎましょう。") },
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
    after: { heardFlag: "chapter2_guide_cousin_hint_seen", commands: guideCousinHint("なあ、硝子湖にいた怪しい男、名前くらいは知ってるんだろ？") },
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
    after: { heardFlag: "chapter3_orca_hint_seen", commands: orcaAccidentHint("鉱山を出るとき、坑道の入口をずっと見ていましたね。") },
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
      { speaker: "アヤメ", text: "じっと待ってはいられなくて、追ってきました。" },
      { speaker: "アヤメ", text: "調べている相手が、動き始めたようです。どうか、ご一緒させてください。" },
      { speaker: "ユーリ", text: "分かりました。一緒に確かめましょう。" },
    ],
    // 番所へ報告したあと、アヤメに話しかけずに次の章へ進める。祖父の話を聞かないまま仲間になると、後の章の会話がつながらない。
    unheard: {
      heardFlag: "chapter6_ayame_confessed",
      intro: { metFlag: "chapter6_ayame_met", line: { speaker: "アヤメ", text: "霜原で案内人をしていた、アヤメです。" } },
      lines: [
        { speaker: "アヤメ", text: "その前に、打ち明けさせてください。ただの案内人、というのは嘘です。" },
        { speaker: "アヤメ", text: "わたしの祖父は、「静まりの年」に職を追われ、姿を消した三人のうちの一人です。" },
        { speaker: "ユーリ", text: "それなら、うちの祖父も、同じ三人の一人です。……目的は、同じですね。" },
      ],
    },
  },
];

/** 打ち明け話を聞かないまま来たときの話（聞いていれば空）。 */
function unheardLines(j: LateJoin, flags: Record<string, boolean | undefined>): LateJoin["lines"] {
  if (!j.unheard || flags[j.unheard.heardFlag]) {
    return [];
  }
  const { intro, lines } = j.unheard;
  return intro && !flags[intro.metFlag] ? [intro.line, ...lines] : lines;
}

/** `mapId` に着いたときに流す、追いついてくる仲間の場面（いなければ空）。 */
export function lateJoinCommands(mapId: string, flags: Record<string, boolean | undefined>): EventCommand[] {
  const town = CHAPTER_TOWNS.indexOf(mapId);
  if (town < 0) {
    return [];
  }
  return LATE_JOINS.filter(
    (j) => !flags[j.joinedFlag] && flags[j.defeatedFlag] && town >= CHAPTER_TOWNS.indexOf(j.fromTown),
  ).flatMap((j): EventCommand[] => [
    ...[...unheardLines(j, flags), ...j.lines].map(
      (line): EventCommand => ({ type: "message", speaker: line.speaker, text: line.text }),
    ),
    ...(j.unheard ? [{ type: "setFlag", flag: j.unheard.heardFlag, value: true } as EventCommand] : []),
    { type: "message", text: `${j.name}が仲間に加わった！` },
    { type: "setFlag", flag: j.joinedFlag, value: true },
    ...(j.after && !flags[j.after.heardFlag] ? j.after.commands : []),
    // 断っていた印は消す（仲間なら、ミナの幼なじみ捜しは本筋になる）
    ...(j.joinedFlag === "chapter1_mina_joined" ? [{ type: "setFlag", flag: "chapter1_mina_declined", value: false } as EventCommand] : []),
  ]);
}
