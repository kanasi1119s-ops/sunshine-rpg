import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";
import { MUGIKANO_VILLAGE_LANDMARKS } from "../map/chapter1/mugikano-village";
import { GARASUKO_TOWN_LANDMARKS } from "../map/chapter2/garasuko-town";
import { TETSUKUSARI_TOWN_LANDMARKS } from "../map/chapter3/tetsukusari-town";
import { SANONE_TOWN_LANDMARKS } from "../map/chapter4/sanone-town";
import { KIRI_TOWN_LANDMARKS } from "../map/chapter5/kiri-town";
import { say } from "./side-story";

/**
 * 宿屋での語らい（roadmap 7-12m・n、`docs/story/characters.md` の口調に合わせる）。
 * 章の報告を終え、その場面の仲間が一緒にいるときだけ選べる。聞かなくても本筋は進む。
 * 仲間の加入は断れるので、1つの場面に出る仲間は1人だけにする。仮: セリフは簡易。
 */
interface InnTalk {
  chapter: number;
  /** 章の報告を終えた印。 */
  reported: string;
  /** 語らう仲間が加わっている印。 */
  joined: string;
  /** 語らいに誘うときの問いかけ。 */
  prompt: string;
  talk: EventCommand[];
}

const narrate = (text: string): EventCommand => ({ type: "message", text });

/** 本編のクリア後は、話の中身を変える。 */
const byEnding = (cleared: EventCommand[], before: EventCommand[]): EventCommand => ({
  type: "if",
  flag: "chapter9_cleared",
  equals: true,
  then: cleared,
  else: before,
});

export const INN_TALKS: InnTalk[] = [
  {
    chapter: 1,
    reported: "chapter1_reported_to_elder",
    joined: "chapter1_mina_joined",
    prompt: "ミナが、温かい麦茶をいれている。",
    talk: [
      say("ミナ", "どうぞ。この村の麦でいれたお茶です。香ばしいでしょう？"),
      say("ユーリ", "おいしい。……体の力が抜けますね。"),
      say("ミナ", "よかった。水が止まっていた間は、お茶を飲むのも、みんな遠慮していたんですよ。"),
      say("ミナ", "当たり前に水があるって、すごいことなんですね。なくなるまで、考えたこともありませんでした。"),
      {
        type: "choice",
        text: "ミナに、何を話す？",
        options: [
          {
            label: "村を出るのは、不安ですか？",
            commands: [
              say("ミナ", "……少しだけ。村の外で眠るのも、歩いて二日より遠くへ行くのも、初めてになりますから。"),
              say("ミナ", "でも、待っているだけのほうが、ずっと怖いって思ったんです。"),
            ],
          },
          {
            label: "歪みは、こわくなかったですか？",
            commands: [
              say("ミナ", "こわかったです。足が、言うことを聞かなくなるくらい。"),
              say("ミナ", "……でも、今はまだ、うまく話せません。いつか、聞いてもらえますか？"),
              say("ユーリ", "はい。ミナが話したくなったときに、ちゃんと聞きます。"),
            ],
          },
        ],
      },
      say("ミナ", "明日も早いんですよね。……わたし、寝坊したら、起こしてくださいね。"),
      narrate("麦畑をわたる風の音を聞きながら、ゆっくりと夜がふけていった。"),
    ],
  },
  {
    chapter: 2,
    reported: "chapter2_reported_to_guide",
    joined: "chapter2_guide_joined",
    prompt: "ガイドが、卓の上に硬貨を並べている。",
    talk: [
      say("ガイド", "あ、ちょうどいいとこに。旅の財布、いま数えてるの。数え役は早い者勝ちだからね。"),
      say("ユーリ", "わたしが持つより、安心ですけど……そんなに細かく分けるんですか？"),
      say("ガイド", "こっちは宿代、こっちは薬代。で、この小さい山は「困った人に会ったとき」用。"),
      say("ユーリ", "困った人用、ですか。"),
      say("ガイド", "だって、あんた絶対に首を突っこむでしょ？ 先に分けとかないと、宿代が消えるの。"),
      {
        type: "choice",
        text: "ガイドに、何を話す？",
        options: [
          {
            label: "ありがとう、助かります",
            commands: [say("ガイド", "……そういうの、まっすぐ言うよね。調子くるうなあ。貸しにしとく。")],
          },
          {
            label: "商いは、いつからですか？",
            commands: [
              say("ガイド", "字より先に、おつりの数え方を覚えたよ。親の船の上でね。"),
              say("ガイド", "人を見たら、まず損か得か。……それで、ずっとうまくいってたんだけど。"),
            ],
          },
        ],
      },
      {
        type: "if",
        flag: "chapter4_reported",
        equals: true,
        then: [say("ガイド", "従兄のことで、疑われてもしかたなかったのにさ。一緒に歩いてくれて、ありがと。これは、貸しにしないでおく。")],
        else: [
          say("ガイド", "……ねえ。身内って、自分では選べないよね。"),
          say("ガイド", "ううん、なんでもない！ ほら、数が合わなくなる前に寝た寝た。"),
        ],
      },
      narrate("湖の水が、桟橋を小さく叩く音がする。硬貨を数える声は、しばらく続いていた。"),
    ],
  },
  {
    chapter: 3,
    reported: "chapter3_reported_to_orca",
    joined: "chapter3_orca_joined",
    prompt: "オルカが、ひとりで靴の紐を直している。",
    talk: [
      say("オルカ", "……まだ起きてたのか。"),
      say("ユーリ", "なんだか、目がさえてしまって。オルカさんは、明日の支度ですか？"),
      say("オルカ", "靴と、灯り。寝る前に見る。坑に入る者は、みんなそうする。"),
      say("ユーリ", "毎晩、欠かさずに？"),
      say("オルカ", "一度でも欠かすと、癖にならない。……癖になっていれば、疲れた日でも手が動く。"),
      {
        type: "choice",
        text: "オルカに、何を話す？",
        options: [
          {
            label: "教えてもらえますか？",
            commands: [
              say("オルカ", "紐は、二度結ぶ。灯りは、手で覆ってから点ける。漏れる光が弱ければ、石を替える。"),
              say("ユーリ", "二度結んで、覆って点ける……。覚えました。"),
              say("オルカ", "……飲みこみがいいな。"),
            ],
          },
          {
            label: "組合のみなさんは平気ですか？",
            commands: [
              say("オルカ", "心配ない。私がいないと回らない組合なら、作り方を間違えたことになる。"),
              say("オルカ", "……そう言ったら、事務員に泣かれた。"),
              say("ユーリ", "それは、寂しいからですよ。"),
              say("オルカ", "……そうか。手紙を書く。"),
            ],
          },
        ],
      },
      say("オルカ", "先に寝て。灯りは、私が見ておく。"),
      narrate("鉱山町の鐘が、夜番の交代を知らせた。"),
    ],
  },
  {
    chapter: 4,
    reported: "chapter4_reported",
    joined: "chapter0_reto_joined",
    prompt: "レトが、屋上で夜の市場を眺めている。",
    talk: [
      say("レト", "お、来たな。見ろよ、下。店の灯りが、砂の上の星みたいだろ。"),
      say("ユーリ", "レトさんが、そういうことを言うなんて。"),
      say("レト", "はいはい、今のは忘れてくれる？"),
      say("レト", "……お前、最近、聞き込みがうまくなったな。相手が黙っても、急かさないで待ってる。"),
      {
        type: "choice",
        text: "レトに、何を話す？",
        options: [
          {
            label: "先輩のまねです",
            commands: [
              say("レト", "俺はそんなに気が長くないぞ。……まあ、そう見えてたなら、悪くないか。"),
            ],
          },
          {
            label: "一人で抱えないでください",
            commands: [
              say("レト", "……急にまっすぐ来るなよ。"),
              say("レト", "灯芯都の偉い人が絡むと、どうも頭に血がのぼる。理由は、まあ、そのうちな。"),
              say("ユーリ", "待ちます。急かしません。"),
              say("レト", "……そこでさっきの特技を使うのは、ずるいだろ。"),
            ],
          },
        ],
      },
      say("レト", "次に俺が先走ったら、止めてくれ。頼んだぞ、調査員。"),
      narrate("市場の灯りがひとつずつ消えるまで、二人は屋上にいた。"),
    ],
  },
  {
    chapter: 5,
    reported: "chapter5_reported",
    joined: "chapter1_mina_joined",
    prompt: "ミナが、窓ぎわで霧を見ている。",
    talk: [
      say("ミナ", "ユーリさん。……ここ、どうぞ。霧で何も見えませんけど。"),
      byEnding(
        [
          say("ミナ", "初めてここで窓を見たときは、ユーリさんに、何て声をかけたらいいか分からなかったんですよ。"),
          say("ユーリ", "黙って隣にいてくれましたよね。あれで、ずいぶん助かりました。"),
          say("ミナ", "祖父さまと、ゆっくりお話しできていますか？"),
          say("ユーリ", "はい。二十年分あるので、なかなか終わりません。"),
          say("ミナ", "ふふ。終わらないのは、いいことですね。"),
        ],
        [
          say("ユーリ", "記録に、祖父の名前がありました。ずっと、ただの昔話の人だったのに。"),
          say("ミナ", "……嬉しいのか、怖いのか、分からないですよね。"),
          say("ユーリ", "どうして分かるんですか？"),
          say("ミナ", "わたしも、そういう気持ちを知っているから。分からないままで、いいと思います。"),
          {
            type: "choice",
            text: "ミナに、何と返す？",
            options: [
              {
                label: "本当のことが知りたい",
                commands: [say("ミナ", "はい。では、一緒に知りに行きましょう。知ったあとも、一緒にいます。")],
              },
              {
                label: "少しだけ、怖い",
                commands: [
                  say("ミナ", "怖いって言えるのは、強いことです。わたしは、まだ練習中で……。"),
                  say("ユーリ", "じゃあ、二人で練習しましょう。"),
                ],
              },
            ],
          },
        ],
      ),
      narrate("霧の向こうで、鐘がひとつだけ鳴った。"),
    ],
  },
  {
    chapter: 6,
    reported: "chapter6_reported",
    joined: "chapter6_ayame_joined",
    prompt: "アヤメが、暖炉の前で手をあたためている。",
    talk: [
      say("アヤメ", "……どうぞ。火の前は、ひとりで使うには広すぎます。"),
      say("ユーリ", "寒いのは、平気なのかと思っていました。"),
      say("アヤメ", "平気なふりが、得意なだけです。指の先は、ずっと冷たかった。"),
      {
        type: "choice",
        text: "アヤメに、何を聞く？",
        options: [
          {
            label: "おじいさんは、どんな人ですか？",
            commands: [
              say("アヤメ", "覚えてはいません。まだ、ほんの小さいころのことですから。"),
              say("アヤメ", "祖母が言うには、雪の日でも、庭の木に話しかける人だったそうです。「寒くないか」と。"),
              say("ユーリ", "優しい人だったんですね。"),
              say("アヤメ", "……はい。そう思うことにしています。"),
            ],
          },
          {
            label: "案内の仕事は、好きですか？",
            commands: [
              say("アヤメ", "調べるための、隠れみののつもりでした。"),
              say("アヤメ", "でも、道を聞かれて答えると、ありがとうと言われる。……あれは、悪くありませんでした。"),
            ],
          },
        ],
      },
      byEnding(
        [say("アヤメ", "調べることは、終わりました。これからは、ただ道を案内してみようと思います。今度は、嘘なしで。")],
        [say("アヤメ", "あなた方を「調べる相手」と呼ぶのは、今夜でやめます。")],
      ),
      narrate("薪がはぜた。アヤメは、ほんの少しだけ笑ったように見えた。"),
    ],
  },
  {
    chapter: 7,
    reported: "chapter7_reported",
    joined: "chapter3_orca_joined",
    prompt: "オルカが、窓の外の雲を見下ろしている。",
    talk: [
      say("オルカ", "……地面がない。"),
      say("ユーリ", "もしかして、高いところは苦手ですか？"),
      say("オルカ", "地の下なら、どこに何があるか分かる。ここは、何も支えてくれない。"),
      say("ユーリ", "わたしたちが支えます。……と言っても、落ちそうになったら、引っぱるくらいですけど。"),
      say("オルカ", "……私を引っぱるには、三人はいる。"),
      say("ユーリ", "じゃあ、みんなで引っぱります。"),
      {
        type: "choice",
        text: "オルカに、何を話す？",
        options: [
          {
            label: "下りたら、何をしたいですか？",
            commands: [
              say("オルカ", "固い地面を、歩く。それから、熱い汁物を食う。"),
              say("ユーリ", "いいですね。わたしも付き合います。"),
            ],
          },
          {
            label: "頼りにしています",
            commands: [
              say("オルカ", "……前は、そう言われるのが重かった。"),
              say("オルカ", "今は、そうでもない。持ってくれる者がいると、分かったから。"),
            ],
          },
        ],
      },
      say("オルカ", "寝る。……窓は、閉めてくれ。"),
      narrate("浮嶼の夜は静かで、雲の上の月が大きく見えた。"),
    ],
  },
];

/**
 * 宿屋で話しかけたときの流れ。語らえるときは「語らう／また今度」を選ぶ。
 * それ以外のときは `otherwise`（ふだんのあいさつ）を表示する。
 */
export function innTalkCommands(chapter: number, otherwise: EventCommand[]): EventCommand[] {
  const entry = INN_TALKS.find((t) => t.chapter === chapter);
  if (!entry) {
    return otherwise;
  }
  const offer: EventCommand[] = [
    ...otherwise,
    {
      type: "choice",
      text: entry.prompt,
      options: [
        {
          label: "語らう",
          commands: [...entry.talk, { type: "setFlag", flag: `chapter${chapter}_inn_talk_seen`, value: true }],
        },
        { label: "また今度", commands: [say("宿屋の主人", "いつでも、ゆっくりしていってくださいね。")] },
      ],
    },
  ];
  return [
    {
      type: "if",
      flag: entry.reported,
      equals: true,
      then: [{ type: "if", flag: entry.joined, equals: true, then: offer, else: otherwise }],
      else: otherwise,
    },
  ];
}

/** 第1〜5章の町の宿屋の主人。第6章・第7章は、各章の宿屋の主人が語らいも受け持つ。 */
const INNS: { chapter: number; mapId: string; tile: { tileX: number; tileY: number }; color: string; greeting: string }[] = [
  { chapter: 1, mapId: "mugikano-village", tile: MUGIKANO_VILLAGE_LANDMARKS.inn, color: "#a07a50", greeting: "小さな村の宿だよ。麦のわらを詰めた寝床は、よく眠れるんだ。" },
  { chapter: 2, mapId: "garasuko-town", tile: GARASUKO_TOWN_LANDMARKS.inn, color: "#607a9a", greeting: "いらっしゃい。湖が見える部屋は、早い者勝ちですよ。" },
  { chapter: 3, mapId: "tetsukusari-town", tile: TETSUKUSARI_TOWN_LANDMARKS.inn, color: "#8a5a40", greeting: "夜番あがりの坑夫も泊まる宿さ。熱い汁物なら、いつでも出せるよ。" },
  { chapter: 4, mapId: "sanone-town", tile: SANONE_TOWN_LANDMARKS.inn, color: "#c08a48", greeting: "砂を払って、おあがりなさい。屋上は、夜風が気持ちいいよ。" },
  { chapter: 5, mapId: "kiri-town", tile: KIRI_TOWN_LANDMARKS.inn, color: "#808098", greeting: "巡礼の方も、調査の方も、どうぞ。霧の夜は、外を歩かないのがいちばんです。" },
];

export const INN_NPCS: Record<string, Npc[]> = Object.fromEntries(
  INNS.map((inn) => [
    inn.mapId,
    [
      {
        id: `inn-${inn.chapter}`,
        tileX: inn.tile.tileX,
        tileY: inn.tile.tileY,
        color: inn.color,
        commands: innTalkCommands(inn.chapter, [say("宿屋の主人", inn.greeting)]),
      },
    ],
  ]),
);
