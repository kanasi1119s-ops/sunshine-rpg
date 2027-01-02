import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import { KNIFE_START_COMMANDS } from "./chapter5-knife";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第5章の追加の段階「鳴らないはずの鐘」（roadmap 7-14g、`docs/story/structure.md`）。
 * 何を調べるか決めたあと、舌を外してあるはずの聖堂の鐘が夜中に鳴り、町の人が家にこもる。3つの手がかりで正体を見抜くと、記録の間へ入れる。
 * 碑文が書き換えられた夜（C-010）の前ぶれ。新しい黒幕や固有の設定は足さない。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter5_bell_started", defeated: "chapter5_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/** 鐘の騒ぎを知らされる場面（司祭の問いの終わりに流す）。 */
export const BELL_START_COMMANDS: EventCommand[] = [
  narrate("そこへ、ひとりの巡礼者が青い顔で聖堂に駆けこんできた。"),
  say("若い巡礼者", "ゆうべも鐘が鳴りました！　予言のとおりだと言って、みんな日が暮れると戸を閉めきっています。"),
  say("司祭", "それは、おかしい。聖堂の大鐘は、ひびが入ってから舌を外してあります。鳴るはずがないのです。"),
  say("司祭", "記録の間へ行く前に、この音の正体を確かめてもらえませんか。"),
  say("レト", "人が外に出なくなる音か。誰が得をするのか、考えながら調べよう。"),
  narrate("（調べる場所: 聖堂の西の覚え書き、広場の南の石柱、南東の鐘つき。調べたら司祭に話す）"),
  { type: "setFlag", flag: "chapter5_bell_started", value: true },
];

/** 鐘つきが聞いた、夜の音の話（鐘つきとの会話から呼ぶ）。 */
export const RINGER_WITNESS_COMMANDS: EventCommand[] = [
  say("鐘つき", "夜の鐘かい。あれは大鐘の声じゃない。軽くて、かん高くて、下の方から聞こえた。"),
  say("鐘つき", "それに、鐘が鳴りやむころ、長い箱を二人でかついだ影が、北の岩壁へ上っていったんだ。"),
  narrate("（人が戸を閉めたあとで、何かが記録の間へ運びこまれている）"),
  { type: "setFlag", flag: "chapter5_bell_witness", value: true },
];

export function bellNpcs(): Npc[] {
  return [
    {
      id: "kiri-belfry-record",
      tileX: 4,
      tileY: 7,
      color: "#c9b98a",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter5_bell_tower",
        idle: "鐘楼の手入れの覚え書きが、聖堂の壁に下げてある。",
        after: "覚え書きに、今日の日付で「大鐘、異常なし」と書き足されている。",
        settled: { flag: "chapter5_bell_solved", text: "鐘楼の覚え書きは、調べたときのまま下げてある。" },
        found: [
          narrate("覚え書きには「大鐘の舌は、外して倉にしまう」とある。鐘楼を見上げると、舌のない鐘に、くもの巣がかかったままだ。"),
          say("ミナ", "くもの巣が、破れていません。この鐘は、ゆうべ揺れていないんです。"),
          narrate("（鳴ったのは、聖堂の大鐘ではない）"),
        ],
      }),
    },
    {
      id: "kiri-chime-trace",
      tileX: 12,
      tileY: 12,
      color: "#7a7060",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter5_bell_plate",
        idle: "石柱のかげに、ひもの切れ端が落ちている。",
        after: "石柱のかげは、きれいに掃かれている。",
        settled: { flag: "chapter5_bell_solved", text: "ひもの切れ端が落ちていた石柱だ。今は、ほかに気になるものはない。" },
        found: [
          narrate("石柱の裏に、薄い鉄の板と木づちが隠してあった。たたくと、かん高い音が崖にこだまする。"),
          say("ユーリ", "この町の崖は、音が何度も返ってきます。小さな板でも、どこで鳴ったか分からなくなります。"),
          narrate("（誰かが、鐘の音に似せて鳴らしていた）"),
        ],
      }),
    },
  ];
}

/** 3つの手がかりがそろったら、鐘の音の目的を考える。まちがえても、仲間が正して先へ進める。 */
export function bellDeduceCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("司祭", "人の目を閉じさせるための音……。予言の一節と鐘の音で、町は夜を手放していたのですね。"),
    say("ミナ", "怖いときほど、外を見なくなりますから。……わたしも、覚えがあります。"),
    say("司祭", "今夜からは私が灯りを持って、大通りに立ちましょう。記録の間を、どうかお願いします。"),
    { type: "setFlag", flag: "chapter5_bell_solved", value: true },
    narrate("鐘の正体が町に知らされた。"),
    ...KNIFE_START_COMMANDS,
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  return [
    say("司祭", "鳴らないはずの鐘を鳴らした者は、何をしたかったのでしょう。"),
    {
      type: "choice",
      text: "夜の鐘の目的は？",
      options: [
        option("予言を本物に見せるだけ", say("レト", "それもあるだろう。だが、鳴りやむころに箱が運ばれている。人を遠ざけたい用があったんだ。")),
        option("人を遠ざけて、物を運ぶ", say("ユーリ", "みんなが戸を閉めれば、夜に記録の間へ物を出し入れしても、誰も見ません。")),
        option("迷った巡礼者を導く", say("レト", "導くなら、隠れて鳴らす必要はないな。箱を運ぶ影を、人に見られたくなかったんだ。")),
      ],
    },
  ];
}

export function bellReadyCommands(): EventCommand[] {
  return whenAllFound(
    [
      { flag: "chapter5_bell_tower", hint: "まずは、聖堂の西の鐘楼の覚え書きを見てください。" },
      { flag: "chapter5_bell_plate", hint: "音は広場の南のほうから返ってきた、と言う人がいます。石柱のあたりをご覧ください。" },
      { flag: "chapter5_bell_witness", hint: "南東の鐘つきは、夜の町に起きています。何か聞いているはずです。" },
    ],
    "司祭",
    bellDeduceCommands(),
  );
}
