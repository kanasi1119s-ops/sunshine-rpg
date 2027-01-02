import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第8章の追加の段階「証人の取り下げ」（roadmap 7-14j、`docs/story/structure.md`）。
 * 証言を引き受けると、もう一人の証人が取り下げを出したと知らされる。3つの手がかりで圧力を見抜くと、旧通りへ進める。
 * 合議会への圧力（C-016）をにおわせる。差し向けた者の名は、審問まで断定しない。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter8_witness_started", defeated: "chapter8_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/** 取り下げを知らされる場面（議事官の依頼の終わりに流す）。 */
export const WITNESS_START_COMMANDS: EventCommand[] = [
  narrate("そこへ、書記の見習いが一枚の紙を持って走ってきた。"),
  say("書記の見習い", "議事官さま、荷運びの証人から「取り下げ」が届きました！　今日は証言しない、と。"),
  say("議事官", "灯芯都へ運ばれた荷を見た、ただ一人の町の人です。……本当に本人の気持ちなのか、審問の前に調べてもらえませんか。"),
  say("ガイド", "急に気が変わる時は、たいてい誰かが来たあとよ。調べましょう。"),
  narrate("（調べる場所: 合議会堂の扉の西の掲示板、町の南東の道。ゆうべの出入りは扉の衛兵に聞く。調べたら議事官に話す）"),
  { type: "setFlag", flag: "chapter8_witness_started", value: true },
];

/** 衛兵が見た夜の使いの話（衛兵との会話から呼ぶ）。 */
export const GUARD_WITNESS_COMMANDS: EventCommand[] = [
  say("衛兵", "ゆうべ遅く、合議会の紋の封を持った使いが、荷運びの長屋のほうへ行きました。"),
  say("衛兵", "帰りに、こうつぶやいていました。「これで家の者の仕事は守られる」と。……守る、という言い方が気になりましてね。"),
  narrate("（取り下げの前の晩に、使いが来ている）"),
  { type: "setFlag", flag: "chapter8_witness_guard", value: true },
];

export function witnessNpcs(): Npc[] {
  return [
    {
      id: "toushin-withdrawal",
      tileX: 8,
      tileY: 2,
      color: "#d8d0b8",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter8_witness_letter",
        idle: "合議会の掲示板に、審問の知らせがはってある。",
        after: "掲示板の取り下げ状には、赤い線が引かれている。",
        settled: { flag: "chapter8_witness_solved", text: "審問の知らせが、掲示板にはったままになっている。" },
        found: [
          narrate("掲示された取り下げ状は、整った役所の言い回しで書かれている。下の名前だけが、ふるえた太い字だ。"),
          say("アヤメ", "本文と名前は、書いた手が違います。本文は、書き慣れた人のものですね。"),
          narrate("（本人は、名前を書いただけらしい）"),
        ],
      }),
    },
    {
      id: "toushin-seal-scrap",
      tileX: 20,
      tileY: 14,
      color: "#a84a4a",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter8_witness_seal",
        idle: "石畳のすみに、紙くずが吹き寄せられている。",
        after: "紙くずは、もう掃き清められている。",
        settled: { flag: "chapter8_witness_solved", text: "紙くずが吹き寄せられていた石畳だ。手がかりは、もう拾ってある。" },
        found: [
          narrate("紙くずの中に、割れた封ろうと、下書きが一枚あった。取り下げ状と同じ文で、日付はおととい。名前の欄は空いている。"),
          say("レト", "証人が取り下げを決める前に、文だけ先にできあがってる。"),
          narrate("（誰かが、名前を書かせるために用意した）"),
        ],
      }),
    },
  ];
}

/** 3つの手がかりがそろったら、取り下げの正体を考える。まちがえても、仲間が正して先へ進める。 */
function deduceCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("議事官", "用意された文に、家族の暮らしを盾に名を書かせた。……この取り下げは、受けつけるわけにいきません。"),
    say("オルカ", "証人を責めないでやってくれ。家の者を守ろうとしただけだ。"),
    say("議事官", "もちろんです。名を伏せた書面で、証言を出してもらえるよう取りはからいます。合議会の中に、圧力をかける者がいることも記録します。"),
    { type: "setFlag", flag: "chapter8_witness_solved", value: true },
    narrate("証人の声は守られた。北の青い扉から、旧通りへ向かおう。"),
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  return [
    say("議事官", "この取り下げを、どう見ますか。"),
    {
      type: "choice",
      text: "証人の取り下げは？",
      options: [
        option("証言がうそだった", say("ミナ", "うそを引っこめるだけなら、使いが前もって下書きを用意する必要はありません。")),
        option("本人が考え直した", say("レト", "下書きの日付は、おとといだった。本人が考える前に、答えが決まってる。")),
        option("脅されて名を書いた", say("ユーリ", "できあがった文を持ってこられて、家族の仕事を盾に、名前だけ書かされたんだと思います。")),
      ],
    },
  ];
}

export function witnessReadyCommands(): EventCommand[] {
  return whenAllFound(
    [
      { flag: "chapter8_witness_letter", hint: "取り下げ状は、合議会堂の扉の西の掲示板にはり出してあります。" },
      { flag: "chapter8_witness_seal", hint: "使いが通った南東の道に、何か落ちていないでしょうか。" },
      { flag: "chapter8_witness_guard", hint: "合議会堂の扉の番をしている衛兵なら、ゆうべの出入りを知っているはずです。" },
    ],
    "議事官",
    deduceCommands(),
  );
}
