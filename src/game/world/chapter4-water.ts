import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import { JINGLE_START_COMMANDS } from "./chapter4-jingle";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第4章の追加の段階「にせの水札」（roadmap 7-14f、`docs/story/structure.md`）。
 * 荷の入れ替わる場所を考えたあと、オアシスの水札ににせ物が混じり、水売りが疑われる。3つの手がかりで疑いを晴らすと、野営地へ行ける。
 * にせの組合印（伏線 C-005）の前ぶれ。ガイドの潔白の証明は、章の最後の報告で行う。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter4_water_started", defeated: "chapter4_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/** にせの水札が見つかったと知らされる場面（組合長の問いの終わりに流す）。 */
export const WATER_START_COMMANDS: EventCommand[] = [
  narrate("そのとき、天幕の外が騒がしくなった。オアシスの水番が、札の束を握って立っている。"),
  say("水番", "組合長！　水札が配った数より多い！　にせ札で、夜のうちに水を持っていかれてる！"),
  say("水番", "水に一番くわしいのは水売りだ。あいつの商いを止めてくれ。"),
  say("組合長", "水の争いは、隊商を本当に割ってしまう。……野営地の前に、これを確かめてくれないか。"),
  say("ガイド", "水札って、屋号を書くのよね。どの隊の名前になっているのか、見せて。"),
  narrate("（調べる場所: オアシスの東の水札の箱、町の南西の砂、オアシスの西のラクダ番。調べたらオアシスの水番に話す）"),
  { type: "setFlag", flag: "chapter4_water_started", value: true },
];

/** ラクダ番が見た、夜の水袋の話（ラクダ番との会話から呼ぶ）。 */
export const CAMEL_WITNESS_COMMANDS: EventCommand[] = [
  say("ラクダ番", "夜の水かい。水売りなら天びん棒でかつぐ。ゆうべのは、荷車に水袋を山ほど積んでたよ。"),
  say("ラクダ番", "向かったのは南の野営地だ。帳面にない荷を運ぶラクダにも、水は要るからな。"),
  narrate("（水をたくさん必要とする、帳面にない隊がある）"),
  { type: "setFlag", flag: "chapter4_water_witness", value: true },
];

export function waterNpcs(): Npc[] {
  return [
    {
      id: "sanone-water-keeper",
      tileX: 12,
      tileY: 8,
      color: "#5a6a8a",
      commands: keeperCommands(),
    },
    {
      id: "sanone-water-record",
      tileX: 15,
      tileY: 8,
      color: "#c9b98a",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter4_water_tags",
        idle: "水札を入れる箱だ。木の札がぎっしり入っている。",
        after: "水札の箱には、新しい印を押した札がそろえて並んでいる。",
        settled: { flag: "chapter4_water_solved", text: "水札の箱は、調べたときのまま置いてある。" },
        found: [
          narrate("にせの水札には、ガイドの従兄の屋号が書かれている。押された組合の印は、ふちが少し歪んでいた。"),
          say("ガイド", "……従兄の屋号。でも、あの人の字じゃない。屋号なんて、看板を見れば誰でも書けるもの。"),
          say("ミナ", "印の歪み方が、どの札も同じです。一つの型で、まとめて作ったんですね。"),
        ],
      }),
    },
    {
      id: "sanone-water-trace",
      tileX: 5,
      tileY: 12,
      color: "#8a6a3a",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter4_water_chips",
        idle: "砂の上に、細かな木くずが落ちている。",
        after: "木くずは、風に運ばれてなくなっていた。",
        settled: { flag: "chapter4_water_solved", text: "木の札を削ったくずが、まだ少し砂に混じっている。" },
        found: [
          narrate("木くずと一緒に、彫りそこねた印の型が埋もれていた。組合の印を、紙に写して彫ったものらしい。"),
          say("ユーリ", "水売りの店は町の南東です。こんな町はずれで、こっそり彫る必要はありません。"),
          narrate("（にせ札は、隠れて作られている）"),
        ],
      }),
    },
  ];
}

/** 3つの手がかりがそろったら、にせ札を作った者を考える。まちがえても、仲間が正して先へ進める。 */
function keeperCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("水番", "……わしは、顔の見える相手を疑っちまった。水売りには、あとで詫びを入れるよ。"),
    say("ガイド", "屋号を使ったのも同じ相手ね。疑いがうちの身内に向くように。……腹が立つわ。"),
    say("組合長", "印の型まで作る相手か。帳面の印も、確かめたほうがよさそうだな。"),
    { type: "setFlag", flag: "chapter4_water_solved", value: true },
    narrate("水売りの疑いは晴れた。"),
    ...JINGLE_START_COMMANDS,
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  const deduce: EventCommand[] = [
    say("水番", "水売りでないと言うなら、にせ札は誰が作ったんだね。"),
    {
      type: "choice",
      text: "にせの水札を作ったのは、誰？",
      options: [
        option("町の水売り", say("レト", "水売りは自分で水をくめる。札を偽る必要がない。")),
        option("屋号を書かれた隊商", say("ガイド", "自分の名前を書いたにせ札を使う人はいないわ。名前を借りた誰かよ。")),
        option("帳面にない荷を運ぶ者", say("ユーリ", "隠した荷を運ぶラクダにも水が要ります。正直に札をもらえないから、作ったんです。")),
      ],
    },
  ];
  return [
    {
      type: "if",
      flag: "chapter4_water_solved",
      equals: true,
      then: [say("水番", "水は町の命だ。札の数は、毎晩数え直すことにしたよ。")],
      else: [
        {
          type: "if",
          flag: "chapter4_yugami_defeated",
          equals: true,
          then: [say("水番", "このごろは、札の数がちゃんと合うよ。")],
          else: [
            {
              type: "if",
              flag: "chapter4_water_started",
              equals: true,
              then: whenAllFound(
                [
                  { flag: "chapter4_water_tags", hint: "札の箱は、オアシスの東に置いてある。まず、にせ札を見てくれ。" },
                  { flag: "chapter4_water_chips", hint: "町の南西の砂に、木くずが散っていたぞ。何かを彫った跡かもしれん。" },
                  { flag: "chapter4_water_witness", hint: "夜の水を見た者はおらんか。オアシスの西のラクダ番は、夜もラクダのそばにいる。" },
                ],
                "水番",
                deduce,
              ),
              else: [say("水番", "オアシスの水は、札と引きかえに分けるのが町の決まりだ。")],
            },
          ],
        },
      ],
    },
  ];
}
