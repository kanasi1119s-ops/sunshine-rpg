import { investigateCommands, whenAllFound } from "./investigate";
import { SCALE_START_COMMANDS, scaleInspectorCommands } from "./chapter2-scale";
import { say } from "./side-story";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第2章の追加の段階「すり替えられた荷」（roadmap 7-14c、`docs/story/structure.md`）。
 * 荷の通り道を考えたあと、船頭に荷のすり替えの疑いがかかる。3つの手がかりで疑いを晴らすと、桟橋の先へ行ける。
 * 仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter2_swap_started", defeated: "chapter2_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/** 船頭が疑われる場面（ガイドとの会話の終わりに流す）。 */
export const SWAP_START_COMMANDS: EventCommand[] = [
  narrate("そこへ、市場の若い衆が駆けこんできた。"),
  say("市場の若い衆", "大変だ！　番頭さんの荷が、ひと箱まるごと石ころにすり替わってた！"),
  say("市場の若い衆", "荷改めの旦那は、夜に舟を出せるのは渡しの船頭だけだって言ってる。今にも舟を取り上げる勢いだ。"),
  say("ガイド", "あの船頭さんが？　そんなことする人じゃない。……お願い、倉庫の前に、こっちを手伝って。"),
  say("レト", "舟を取り上げられたら、夜の見張りもいなくなる。荷札と舟を調べよう。"),
  narrate("（調べる場所: 市場の西の荷札、桟橋の東の渡し舟。夜の舟の話は桟橋の西の漁師に聞く。調べたら荷改め役に話す）"),
  { type: "setFlag", flag: "chapter2_swap_started", value: true },
];

/** 漁師が見た舟の話（漁師との会話から呼ぶ）。 */
export const FISHER_WITNESS_COMMANDS: EventCommand[] = [
  say("網を直す漁師", "夜の舟かい？　ありゃあ、渡し舟じゃないよ。渡し舟なら、櫂が水をたたく音が二つする。"),
  say("網を直す漁師", "あの舟は、棹で底を突いて進んでた。平たい、浅い舟だ。この町の船頭は、あんな舟は持ってない。"),
  narrate("（夜に見えた舟は、渡し舟ではないらしい）"),
  { type: "setFlag", flag: "chapter2_swap_witness", value: true },
];

export function swapNpcs(): Npc[] {
  return [
    {
      id: "garasuko-inspector",
      tileX: 12,
      tileY: 7,
      color: "#6a6a8a",
      commands: inspectorCommands(),
    },
    {
      id: "garasuko-swap-record",
      tileX: 4,
      tileY: 7,
      color: "#c9b98a",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter2_swap_tag",
        idle: "荷札の束が、くぎに掛けてある。",
        after: "荷札の束は、新しいひもできちんと結び直されている。",
        settled: { flag: "chapter2_swap_solved", text: "すり替えられた箱の荷札が、くぎに掛け直してある。" },
        found: [
          narrate("すり替えられた箱の荷札が残っている。札を結んだひもは、固いこぶ結びだ。"),
          say("ミナ", "舟をつなぐ結び方は、引けばすぐほどけますよね。これは、ほどけないように結んでいます。"),
          narrate("（荷を背負って運ぶ人の結び方らしい）"),
        ],
      }),
    },
    {
      id: "garasuko-swap-ferry",
      tileX: 13,
      tileY: 9,
      color: "#6a5030",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter2_swap_boat",
        idle: "渡し舟が一そう、岸につないである。",
        after: "渡し舟は、今日も客を乗せる支度ができている。",
        settled: { flag: "chapter2_swap_solved", text: "渡し舟が岸で揺れている。船頭の疑いは、もう晴れた。" },
        found: [
          narrate("渡し舟の底は丸く深い。苔と魚のうろこはあるが、光る石のかけらは一つもない。"),
          say("ユーリ", "重い石の箱を積んだなら、舟底に傷が残るはずです。新しい傷は、ありません。"),
          narrate("（この舟は、荷を運んでいない）"),
        ],
      }),
    },
  ];
}

/** 3つの手がかりがそろったら、荷をすり替えた者を考える。まちがえても、レトが正して先へ進める。 */
function inspectorCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    narrate("呼ばれた日雇いの荷運びは、荷札の結び目を見せられると、観念したように肩を落とした。"),
    say("日雇いの荷運び", "……にこにこした旦那に、駄賃をもらったんだ。箱を一つ、石ころの箱と取りかえるだけだって。"),
    say("日雇いの荷運び", "本物は、夜のうちに平たい舟が取りに来た。名前は聞いてねえ。聞くなと言われた。"),
    say("荷改め役", "わしの早合点だった。船頭には、頭を下げねばならんな。"),
    say("ガイド", "……にこにこした旦那、ね。"),
    { type: "setFlag", flag: "chapter2_swap_solved", value: true },
    narrate("船頭の疑いは晴れた。"),
    ...SCALE_START_COMMANDS,
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  const deduce: EventCommand[] = [
    say("荷改め役", "船頭でないと言うなら、誰がすり替えたのだね。"),
    {
      type: "choice",
      text: "荷をすり替えたのは、誰？",
      options: [
        option("渡し舟の船頭", say("レト", "いや、舟底に傷がない。夜の舟も、渡し舟とは別物だった。")),
        option("荷受けの番頭", say("レト", "番頭が自分で取りかえるなら、騒がずに帳面を直せば済む。荷を背負う者の仕事だ。")),
        option("荷を背負って運んだ人", say("ユーリ", "荷札の結び方は、荷を背負う人のものです。舟で取りに来たのは、別の誰かです。")),
      ],
    },
  ];
  return [
    {
      type: "if",
      flag: "chapter2_yugami_defeated",
      equals: true,
      then: [say("荷改め役", "市場の荷改めも、ようやく落ち着いた。")],
      else: [
        {
          type: "if",
          flag: "chapter2_scale_solved",
          equals: true,
          then: [say("荷改め役", "次からは、結び目も分銅も見てから物を言うことにするよ。")],
          else: [
            {
              type: "if",
              flag: "chapter2_swap_solved",
              equals: true,
              then: scaleInspectorCommands(),
              else: [
            {
              type: "if",
              flag: "chapter2_swap_started",
              equals: true,
              then: whenAllFound(
                [
                  { flag: "chapter2_swap_tag", hint: "すり替わった箱の荷札は、市場の西に掛けてある。見てからにしてくれ。" },
                  { flag: "chapter2_swap_boat", hint: "桟橋の東の、船頭の舟を調べもせずに、無実とは言えまい。" },
                  { flag: "chapter2_swap_witness", hint: "夜の舟を見た者はおらんのか。桟橋の西の漁師は、夜も網を気にしておるぞ。" },
                ],
                "荷改め役",
                deduce,
              ),
              else: [say("荷改め役", "市場の荷に間違いがないか、見て回るのが役目でね。")],
            },
              ],
            },
          ],
        },
      ],
    },
  ];
}
