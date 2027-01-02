import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import { GUIDE_LAMP_START_COMMANDS } from "./chapter6-lamps";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第6章の追加の段階「片道の足あと」（roadmap 7-14h、`docs/story/structure.md`）。
 * 依頼を受けると、北の戦跡へ向かったまま戻らない足あとが見つかる。3つの手がかりで帰り道を見抜くと、戦跡へ出られる。
 * アヤメがひとりで下調べをしていたこと（C-012）をにおわせる。名は言わせず、加入の場面まで断定しない。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter6_steps_started", defeated: "chapter6_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/**
 * アヤメに一度も話しかけていないときだけ、先に名乗る（roadmap 7-20au）。
 * 番所の依頼はアヤメに会わなくても進むので、名前が出る場面の前に置く。
 */
export function ayameSelfIntro(text: string): EventCommand {
  return {
    type: "if",
    flag: "chapter6_ayame_met",
    equals: true,
    then: [],
    else: [say("アヤメ", text), { type: "setFlag", flag: "chapter6_ayame_met", value: true }],
  };
}

/** 片道の足あとを知らされる場面（番所の依頼の終わりに流す）。 */
export const FOOTPRINT_START_COMMANDS: EventCommand[] = [
  narrate("そこへ、若い見張りが雪を払いながら戻ってきた。"),
  say("若い見張り", "守りさま！　北の柵へ向かう足あとがあります。行きだけで、帰りがありません！"),
  say("番所の守り", "誰かが雪の中で倒れているかもしれない。戦跡へ入る前に、誰の足あとで、どこへ行ったのか調べてください。"),
  say("オルカ", "迷った人がいるなら急ごう。だが、あわてて足あとを踏み荒らすなよ。"),
  narrate("（調べる場所: 北の柵の手前、西の街道ぎわ、宿屋の主人。調べたら番所の守りに話す）"),
  { type: "setFlag", flag: "chapter6_steps_started", value: true },
];

/** 宿屋の主人が聞いた、夜の裏口の話（主人との会話から呼ぶ）。 */
export const INNKEEPER_WITNESS_COMMANDS: EventCommand[] = [
  say("宿屋の主人", "ゆうべは、お客さんも町の人も、みんな朝までそろっていましたよ。ただ……夜中に、裏口の戸が鳴りました。"),
  say("宿屋の主人", "出ていった音ではなく、帰ってきた音です。床に、とけた雪が少し残っていました。"),
  narrate("（足あとの主は、もう町へ戻っている）"),
  { type: "setFlag", flag: "chapter6_steps_witness", value: true },
];

export function footprintNpcs(): Npc[] {
  return [
    {
      id: "shimohara-oneway-trace",
      tileX: 13,
      tileY: 3,
      color: "#9aa8b8",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter6_steps_north",
        idle: "雪の上に、柵のほうへ向かう足あとがある。",
        after: "北へ向かう足あとは、もう雪にうまっている。",
        settled: { flag: "chapter6_steps_solved", text: "北の柵へ向かう足あとが、うっすら残っている。" },
        found: [
          narrate("小さめの靴の跡が、同じ歩幅でまっすぐ柵まで続いている。帰りの跡は、どこにもない。"),
          say("ガイド", "走っても、ふらついてもいない。迷った人の歩き方じゃないわ。"),
          narrate("（行き先を決めて、落ち着いて歩いた人がいる）"),
        ],
      }),
    },
    {
      id: "shimohara-swept-trace",
      tileX: 3,
      tileY: 9,
      color: "#c8d4e0",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter6_steps_swept",
        idle: "西の街道ぎわの雪が、妙に平らになっている。",
        after: "西の街道の雪は、荷ぞりの跡でもう分からない。",
        settled: { flag: "chapter6_steps_solved", text: "雪をならした跡が、うっすら残っている。" },
        found: [
          narrate("松の枝で雪をならした跡が、西の街道から町の中まで続いている。端に、消し残した小さな靴の跡が一つあった。"),
          say("ミナ", "柵のところの足あとと、同じ大きさです。帰り道だけ、消してあります。"),
          narrate("（戻ったことを、知られたくなかったらしい）"),
        ],
      }),
    },
  ];
}

/** 3つの手がかりがそろったら、足あとの主が何をしたかを考える。まちがえても、仲間が正して先へ進める。 */
function deduceCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("番所の守り", "倒れている人はいないのですね。……ひとりで戦跡を見に行き、黙って戻った人がいる、と。"),
    narrate("通りがかった薄紫の髪の人が、足を止めずに言った。"),
    ayameSelfIntro("失礼、通りがかりに聞こえました。霜原の案内人、アヤメです。"),
    say("アヤメ", "雪は、放っておいても跡を消します。……心配するほどのことでは、ありませんよ。"),
    say("レト", "（倒れた人はいない、と知っているような言い方だ）"),
    { type: "setFlag", flag: "chapter6_steps_solved", value: true },
    narrate("捜索の心配はなくなった。"),
    ...GUIDE_LAMP_START_COMMANDS,
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  return [
    say("番所の守り", "帰りのない足あと。あの主は、どうなったのでしょう。"),
    {
      type: "choice",
      text: "片道の足あとの主は？",
      options: [
        option("戦跡で倒れている", say("レト", "裏口の戸は、帰ってきた音だった。西の街道の雪もならしてある。もう戻っているよ。")),
        option("光に連れ去られた", say("ガイド", "連れ去られた人は、帰り道を枝でならしたりしないわ。")),
        option("帰り道を消して戻った", say("ユーリ", "西へ回って、跡を消しながら帰ったんです。誰にも知られずに、下調べをしたかったんだと思います。")),
      ],
    },
  ];
}

export function footprintReadyCommands(): EventCommand[] {
  return whenAllFound(
    [
      { flag: "chapter6_steps_north", hint: "北の柵の手前の足あとを、まず見てください。" },
      { flag: "chapter6_steps_swept", hint: "西の街道ぎわの雪が、妙に平らだと聞きました。" },
      { flag: "chapter6_steps_witness", hint: "町の人が夜に出入りしたか、北東の宿屋の主人なら分かるかもしれません。" },
    ],
    "番所の守り",
    deduceCommands(),
  );
}
