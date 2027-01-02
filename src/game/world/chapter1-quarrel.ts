import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第1章の追加の段階「夜の灯り」（roadmap 7-14b、`docs/story/structure.md`）。
 * 原因をしぼったあと、畑の主が水車番を疑って言い争いになる。3つの手がかりを集めて疑いを晴らすと、北の道が通れる。
 * 仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter1_quarrel_started", defeated: "chapter1_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/** 言い争いが始まる場面（村長との会話の終わりに流す）。 */
export const QUARREL_START_COMMANDS: EventCommand[] = [
  narrate("そのとき、東のほうから、大きな声が聞こえてきた。"),
  say("畑の主", "ゆうべも、せきのそばで灯りが揺れていた！　水車番が、こっそり水を回しているに決まっとる！"),
  say("水車番", "なにを言う！　回す水が、どこにあるというんだ！"),
  say("村長", "……このままでは、村が割れてしまう。水源へ行く前に、この言い争いを収めてくれんか。"),
  say("レト", "疑いを晴らすには、言葉より物だな。せきのまわりと水車番を当たろう。"),
  narrate("（調べる場所: 橋の南東のせきのそば、橋の南西の水路の杭。水車番の言い分も聞く。調べたら畑の主に話す）"),
  { type: "setFlag", flag: "chapter1_quarrel_started", value: true },
];

/** 水車番の言い分（水車番との会話から呼ぶ）。 */
export const MILLER_ALIBI_COMMANDS: EventCommand[] = [
  say("水車番", "夜のせきだと？　わしは腰を痛めておってな。日が沈んだら、起き上がるのもひと苦労だ。"),
  say("水車番", "それに、わしの灯りは古い油の灯だ。赤っぽく光る。あいつの言う灯りは、何色だったんだ？"),
  narrate("（水車番は、夜には外へ出ていないらしい）"),
  { type: "setFlag", flag: "chapter1_quarrel_mill", value: true },
];

export function quarrelNpcs(): Npc[] {
  return [
    {
      id: "mugikano-farmer",
      tileX: 13,
      tileY: 7,
      color: "#9a8450",
      commands: farmerCommands(),
    },
    {
      id: "mugikano-quarrel-trace",
      tileX: 18,
      tileY: 11,
      color: "#7a6a4a",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter1_quarrel_trace",
        idle: "せきのそばの土は、やわらかく湿っている。",
        after: "水が戻って、せきのそばの土は、すっかり流されている。",
        settled: { flag: "chapter1_quarrel_settled", text: "せきのそばには、ミナの小さな足あとが残っている。" },
        found: [
          narrate("せきのそばに、足あとがいくつも残っている。"),
          say("レト", "小さいな。大人の男の足じゃない。それに、せき板のほうへは向かっていない。"),
          narrate("（足あとは、水路の下手にある杭のほうへ続いている）"),
        ],
      }),
    },
    {
      id: "mugikano-gauge-record",
      tileX: 9,
      tileY: 10,
      color: "#8a6a40",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter1_quarrel_gauge",
        idle: "水路に、古い杭が立っている。",
        after: "杭は、戻った水の中に立っている。いちばん上の刻みまで、水が来ている。",
        settled: { flag: "chapter1_quarrel_settled", text: "杭の刻み目は、ミナが毎晩つけた水の記録だ。" },
        found: [
          narrate("杭に、細い刻み目と日付が並んでいる。誰かが毎晩、水の深さを記録していたらしい。"),
          say("ユーリ", "水が減りはじめたのは、北で音がした晩からですね。そのあと、少しずつ下がっています。"),
          narrate("（せきを誰かがいじったのなら、こんなふうに少しずつは減らない）"),
        ],
      }),
    },
  ];
}

/** 3つの手がかりがそろったら、夜の灯りの持ち主を考える。まちがえても、レトが正して先へ進める。 */
function farmerCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("ミナ", "……待ってください。夜の灯りは、わたしです。"),
    say("ミナ", "毎晩、水の深さを杭に刻んでいました。いつから減ったのか分かれば、原因が分かるかもしれないと思って。"),
    say("ミナ", "黙っていて、ごめんなさい。村長さんに、危ないことはするなと言われていたから……。"),
    say("畑の主", "……子どもが夜ごと水を案じておったのに、わしは人を疑ってばかりいた。"),
    say("畑の主", "水車番、すまなんだ。わしの畑が枯れそうで、気が立っておった。"),
    say("水車番", "お互いさまだ。水が戻ったら、まず、うちで粉をひいていけ。"),
    { type: "setFlag", flag: "chapter1_quarrel_settled", value: true },
    narrate("言い争いは収まった。北の水源へ向かおう。"),
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  const deduce: EventCommand[] = [
    say("畑の主", "なんだ。水車番の肩を持つ気か？　なら、あの灯りは誰のものだと言うんだ。"),
    {
      type: "choice",
      text: "夜のせきで揺れていた灯りは、誰のもの？",
      options: [
        option("水車番のもの", say("レト", "いや、腰を痛めて出歩けないんだ。足あとも小さかった。大人じゃない。")),
        option("よその村の者のもの", say("レト", "水を盗むなら、せきへ向かうはずだ。足あとは杭へ向かっていた。")),
        option("水の深さを測る人のもの", say("ユーリ", "盗むためではなく、調べるための灯りです。小さな足あとの持ち主が、杭に刻んでいました。")),
      ],
    },
  ];
  return [
    {
      type: "if",
      flag: "chapter1_quarrel_settled",
      equals: true,
      then: [say("畑の主", "人を疑う前に、まず足もとを見る。いい薬になったよ。")],
      else: [
        {
          type: "if",
          flag: "chapter1_yugami_defeated",
          equals: true,
          then: [say("畑の主", "水が戻った。これで今年も、麦がとれそうだ。")],
          else: [
            {
              type: "if",
              flag: "chapter1_quarrel_started",
              equals: true,
              then: whenAllFound(
                [
                  { flag: "chapter1_quarrel_trace", hint: "橋の南東のせきのそばを見もせんで、何が分かる！" },
                  { flag: "chapter1_quarrel_gauge", hint: "橋の南西の水路の杭に、妙な傷がついとった。あれも、あいつの仕業じゃないのか？" },
                  { flag: "chapter1_quarrel_mill", hint: "水車番の言い分も聞かずに、かばうのか。まず北西にいる本人に聞いてこい。" },
                ],
                "畑の主",
                deduce,
              ),
              else: [say("畑の主", "麦の穂が出る前に水が止まるとは。気が気じゃないよ。")],
            },
          ],
        },
      ],
    },
  ];
}
