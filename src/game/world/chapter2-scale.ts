import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第2章の追加の段階「合わない大秤」（roadmap 7-12af、`docs/story/structure.md`）。
 * 荷のすり替えが片づいたあと、市場の大秤が合わず商いが止まる。3つの手がかりで分銅の細工を見つける。
 * 中をくり抜いた分銅は、にこやかな男が荷の重さをごまかすためのもの（C-003の前ぶれ）。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter2_scale_started", defeated: "chapter2_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });
const setFlag = (flag: string): EventCommand => ({ type: "setFlag", flag, value: true });

/** 大秤の騒ぎが始まる場面。 */
export const SCALE_START_COMMANDS: EventCommand[] = [
  narrate("そのとき、市場の大秤のほうから、言い争う声が聞こえてきた。"),
  say("市場の若い衆", "きのうと同じ干し魚が、きょうは重いって出るんだ！　大秤がおかしい！"),
  say("荷改め役", "秤が信用できんでは、市場は開けん。すまんが、おまえさんたちの目も貸してくれ。"),
  say("ガイド", "大秤と、分銅の箱と、番頭さんの帳面。順に見てみよう。"),
  narrate("（調べる場所: 市場の真ん中の大秤、西の屋台のわきの分銅の箱、市場の東の帳面。調べたら荷改め役に話す）"),
  setFlag("chapter2_scale_started"),
];

export function scaleNpcs(): Npc[] {
  const clue = (flag: string, idle: string, after: string, settledText: string, found: EventCommand[]): EventCommand[] =>
    investigateCommands({ ...STAGE, flag, idle, after, found, settled: { flag: "chapter2_scale_solved", text: settledText } });
  return [
    {
      id: "garasuko-scale-beam",
      tileX: 11,
      tileY: 5,
      color: "#8a7a5a",
      objectKind: "machine",
      look: "object",
      commands: clue("chapter2_scale_beam", "市場の大秤だ。", "大秤は、まっすぐにつり合っている。", "大秤は、こわれていなかった。", [
        narrate("皿を空にすると、大秤はぴたりと水平になる。さおも、つり糸も、曲がっていない。"),
        say("ユーリ", "秤そのものは、こわれていないようです。"),
      ]),
    },
    {
      id: "garasuko-scale-weights",
      tileX: 8,
      tileY: 4,
      color: "#6a6a6a",
      objectKind: "crate",
      look: "object",
      commands: clue("chapter2_scale_weights", "分銅の箱が置いてある。", "新しい分銅が、そろって並んでいる。", "くり抜かれた分銅が、箱の中に分けてある。", [
        narrate("一番大きい分銅だけ、底のさびの色が違う。指ではじくと、うつろな音がした。"),
        say("レト", "中がくり抜いてあるな。見た目は十貫でも、実際はずっと軽いぞ。"),
      ]),
    },
    {
      id: "garasuko-scale-ledger",
      tileX: 18,
      tileY: 6,
      color: "#c9b98a",
      objectKind: "books",
      look: "object",
      commands: clue("chapter2_scale_ledger", "番頭の帳面が、ひもでつるしてある。", "帳面の重さの欄は、書き直されている。", "帳面の書き込みは、調べたとおりだ。", [
        narrate("帳面の欄外に書き込みがある。「にこにこした客が、分銅の箱を貸せと言った。翌日から重さが合わない」"),
        say("ミナ", "その日の前の荷は、ぴったり合っています。変わったのは、その日からですね。"),
      ]),
    },
  ];
}

/** 荷改め役との会話。始まっていなければ騒ぎを起こし、手がかりがそろえば考える。まちがえても、仲間が正して進める。 */
export function scaleInspectorCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("荷改め役", "……分銅を割ってみよう。おお、中はからっぽではないか！"),
    say("荷改め役", "軽い分銅で量れば、荷は実際より重く出る。重いはずの箱を軽い中身と取りかえても、帳面の上では気づけんわけだ。"),
    say("ガイド", "にこにこした旦那、また出てきたね。……この町の荷に、ずいぶんくわしい。"),
    say("荷改め役", "分銅は作り直させる。市場は開けるぞ。桟橋の先のことは、頼んだ。"),
    setFlag("chapter2_scale_solved"),
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  const deduce: EventCommand[] = [
    say("荷改め役", "それで、重さが合わんのは何のせいだね。"),
    {
      type: "choice",
      text: "大秤の重さが合わないのは、なぜ？",
      options: [
        option("大秤がこわれている", say("ユーリ", "いいえ、皿を空にすれば水平でした。秤は正しく動いています。")),
        option("干し魚が湿気で重くなった", say("ミナ", "帳面では、乾いた荷まで重く出ています。湿気のせいではなさそうです。")),
        option("分銅が細工されている", say("レト", "ああ。うつろな音の分銅があった。あれで量れば、何でも重く出る。")),
      ],
    },
  ];
  return [
    {
      type: "if",
      flag: "chapter2_scale_started",
      equals: true,
      then: whenAllFound(
        [
          { flag: "chapter2_scale_beam", hint: "まずは大秤を見てくれ。市場の真ん中に立っておる。" },
          { flag: "chapter2_scale_weights", hint: "分銅の箱は、西の屋台のわきだ。見てきてくれ。" },
          { flag: "chapter2_scale_ledger", hint: "番頭の帳面は、市場の東につるしてある。いつから合わんのか、確かめてくれ。" },
        ],
        "荷改め役",
        deduce,
      ),
      else: SCALE_START_COMMANDS,
    },
  ];
}
