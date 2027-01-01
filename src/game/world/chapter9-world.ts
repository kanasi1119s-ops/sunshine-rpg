import {
  createKyotoukyuCorridorData,
  createKyotoukyuCourtData,
  createKyotoukyuSanctumData,
  KYOTOUKYU_CORRIDOR_LANDMARKS,
  KYOTOUKYU_COURT_LANDMARKS,
  KYOTOUKYU_SANCTUM_LANDMARKS,
} from "../map/chapter9/kyotoukyu-maps";
import { createKyotoukyuSleepData, KYOTOUKYU_SLEEP_LANDMARKS } from "../map/chapter9/kyotoukyu-sleep";
import { createKyotoukyuUnderData } from "../map/chapter9/kyotoukyu-under";
import type { TileMapData } from "../map/types";
import { oilKeeperCommands, oilNpcs } from "./chapter9-oil";
import { say } from "./side-story";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 終章（虚灯宮）の世界。`docs/story/structure.md`「終章（虚灯宮）」・`docs/story/mystery.md`を反映。
 * 壁画で「灯の環」と「静めの仕組み」の由来を知る（真相の完全解明）→ 眠りの間で、眠らされた二人の名を呼ぶ（roadmap 7-12l）→ エドレアの最後の計画 → 最終決戦
 * → 祖父ソウイチの救出（C-017の回収）→ エンディング → 「まだ何かが眠っている」（C-020、裏ボスへの入口）。
 * ボスは `src/game/battle/chapter9-enemies.ts`。仮: 守り手・壁画の文章は簡易、地形は単色タイル。
 */
export const CHAPTER9_MAPS: Record<string, TileMapData> = {
  "kyotoukyu-court": createKyotoukyuCourtData(),
  "kyotoukyu-corridor": createKyotoukyuCorridorData(),
  "kyotoukyu-sanctum": createKyotoukyuSanctumData(),
  "kyotoukyu-sleep": createKyotoukyuSleepData(),
  "kyotoukyu-under": createKyotoukyuUnderData(),
};

/** 虚灯宮へ着いたとき、一度だけ流す場面つなぎ（`chapter9_intro_seen` フラグで管理）。 */
export const CHAPTER9_OPENING_COMMANDS: EventCommand[] = [
  { type: "message", text: "――神話伝承の最果て、虚灯宮。" },
  {
    type: "message",
    text: "雲のさらに上、光の床が果てしなく続いている。水平線の彼方では、黒い雲が渦を巻いていた。",
  },
  { type: "message", text: "おじいちゃん……きっと、この奥にいる。", speaker: "ユーリ" },
  { type: "message", text: "行こう、ユーリ。ここまで来たんだ。みんなで、最後まで。", speaker: "レト" },
  { type: "setFlag", flag: "chapter9_intro_seen", value: true },
];

export const CHAPTER9_NPCS: Record<string, Npc[]> = {
  "kyotoukyu-court": [
    {
      id: "kyotoukyu-keeper",
      tileX: KYOTOUKYU_COURT_LANDMARKS.keeper.tileX,
      tileY: KYOTOUKYU_COURT_LANDMARKS.keeper.tileY,
      color: "#c8d8e8",
      commands: oilKeeperCommands([
        { type: "message", text: "呼び灯は、ともっています。北の扉は、もう開いていますよ。", speaker: "灯守り" },
        {
          type: "message",
          text: "奥の回廊の壁には、この宮のいわれが刻まれています。読んでから進んでも、遅くはありませんよ。",
          speaker: "灯守り",
        },
      ]),
    },
  ],
  "kyotoukyu-under": oilNpcs(),
  "kyotoukyu-corridor": [
    {
      id: "kyotoukyu-mural-left",
      tileX: KYOTOUKYU_CORRIDOR_LANDMARKS.muralLeft.tileX,
      tileY: KYOTOUKYU_CORRIDOR_LANDMARKS.muralLeft.tileY,
      color: "#7a5a8a",
      commands: [
        { type: "message", text: "左の壁に、光の柱が空から降り、砕け散る絵が刻まれている。" },
        {
          type: "message",
          text: "灯の環は、人々の争いを見て、自らを砕いた。……そう読める。砕けた力は山や海になり、一部は「歪み」として地に残ったんだ。",
          speaker: "レト",
        },
        { type: "message", text: "灯り石は、その歪みを呼び覚ましてしまう欠片なのですね。だから、人の手で歪みを起こすこともできてしまう……。", speaker: "アヤメ" },
        { type: "setFlag", flag: "chapter9_mural_left", value: true },
      ],
    },
    {
      id: "kyotoukyu-mural-right",
      tileX: KYOTOUKYU_CORRIDOR_LANDMARKS.muralRight.tileX,
      tileY: KYOTOUKYU_CORRIDOR_LANDMARKS.muralRight.tileY,
      color: "#7a5a8a",
      commands: [
        { type: "message", text: "右の壁には、眠る人々と、それを見守る宮の絵が刻まれている。" },
        {
          type: "message",
          text: "「静めの間」……争いを起こす者の記憶を、眠りの中に封じる、古い仕組みがあったらしい。",
          speaker: "ガイド",
        },
        {
          type: "message",
          text: "二十年前の「静まりの年」に、要人たちが記憶を失って消えたのは、これのせいか。エドレアは、合議会の古い封印の記録から、この仕組みを知ったわけか。",
          speaker: "オルカ",
        },
        { type: "setFlag", flag: "chapter9_mural_right", value: true },
        {
          type: "if",
          flag: "chapter9_mural_left",
          equals: true,
          then: [
            { type: "message", text: "灯の環の由来と、静めの仕組み。二つがそろって、エドレアのやったことのすべてが、一本の線につながった。" },
            { type: "setFlag", flag: "chapter9_truth_known", value: true },
          ],
        },
      ],
    },
  ],
  "kyotoukyu-sleep": [
    {
      id: "kyotoukyu-sleep-record",
      tileX: KYOTOUKYU_SLEEP_LANDMARKS.roster.tileX,
      tileY: KYOTOUKYU_SLEEP_LANDMARKS.roster.tileY,
      color: "#b8a878",
      commands: [
        { type: "message", text: "石の台に、古い名簿が開いたまま置かれている。「静めの間に預かる者」。" },
        { type: "message", text: "「ハクロウ。議場では、いつも薄紫の襟巻きをしていた。孫の話ばかりする」", speaker: "アヤメ" },
        { type: "message", text: "「ミツバ。水路の係を長く務めた。袖に、いつも小さな木の定規を入れている」", speaker: "オルカ" },
        { type: "message", text: "三人目の行には、「ソウイチ。奥の間へ」とだけ書かれている。", speaker: "ユーリ" },
      ],
    },
    {
      id: "kyotoukyu-sleep-lore-west",
      tileX: KYOTOUKYU_SLEEP_LANDMARKS.westBed.tileX,
      tileY: KYOTOUKYU_SLEEP_LANDMARKS.westBed.tileY,
      color: "#b8a8c8",
      // 眠る人の寝台。二人が帰ったあとは、空の寝台になる。
      objectKind: "sleeper",
      presence: { until: "chapter9_cleared", trace: "bed" },
      commands: sleeperCommands("chapter9_name_mitsuba", "寝台で、白い髪の女性が眠っている。枕元には、すり減った小さな木の定規。", "ミツバ", "ハクロウ", true, [
        { type: "message", text: "名を呼ぶと、眠る人の指が、定規をそっとなぞった。" },
        { type: "message", text: "「……水は、低いほうへ……みなに、分けて……」", speaker: "ミツバ" },
        { type: "message", text: "眠っていても、仕事の続きをしてるんだな。二十年、ずっと。", speaker: "オルカ" },
      ]),
    },
    {
      id: "kyotoukyu-sleep-lore-east",
      tileX: KYOTOUKYU_SLEEP_LANDMARKS.eastBed.tileX,
      tileY: KYOTOUKYU_SLEEP_LANDMARKS.eastBed.tileY,
      color: "#b8a8c8",
      // 眠る人の寝台。二人が帰ったあとは、空の寝台になる。
      objectKind: "sleeper",
      presence: { until: "chapter9_cleared", trace: "bed" },
      commands: sleeperCommands("chapter9_name_hakurou", "寝台で、年老いた男性が眠っている。首には、色のあせた薄紫の襟巻き。", "ハクロウ", "ミツバ", false, [
        { type: "message", text: "アヤメは、すぐには声が出なかった。" },
        { type: "message", text: "……おじいさま。アヤメです。あなたが抱いてくれた赤ん坊は、こんなに大きくなりました。", speaker: "アヤメ" },
        { type: "message", text: "「……アヤ、メ……花の、季節に……生まれた子……」", speaker: "ハクロウ" },
        { type: "message", text: "アヤメは寝台のそばに膝をつき、しばらく顔を上げなかった。" },
        { type: "message", text: "行きましょう。この人を眠らせた仕組みを、止めに。", speaker: "アヤメ" },
      ]),
    },
    {
      id: "kyotoukyu-sleep-chest",
      tileX: KYOTOUKYU_SLEEP_LANDMARKS.chest.tileX,
      tileY: KYOTOUKYU_SLEEP_LANDMARKS.chest.tileY,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter9_sleep_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の箱だ。" }],
          else: [
            { type: "message", text: "灯守りが置いた箱に、札がある。「ここまで来た旅人へ。道中の役に立てなさい」。" },
            { type: "message", text: "600灯貨を手に入れた。" },
            { type: "giveGold", amount: 600 },
            { type: "setFlag", flag: "chapter9_sleep_chest_opened", value: true },
          ],
        },
      ],
    },
  ],
  "kyotoukyu-sanctum": [
    {
      id: "kyotoukyu-grandfather",
      tileX: KYOTOUKYU_SANCTUM_LANDMARKS.grandfather.tileX,
      tileY: KYOTOUKYU_SANCTUM_LANDMARKS.grandfather.tileY,
      color: "#b8a8c8",
      spriteName: "ソウイチ",
      // 助け出したあとは灯里へ帰るので、奥の間には空の寝台が残る。
      presence: { until: "chapter9_cleared", trace: "bed" },
      commands: grandfatherCommands(),
    },
    {
      id: "kyotoukyu-deep-stairs",
      tileX: 15,
      tileY: 3,
      color: "#a8d4e8",
      commands: [
        {
          type: "if",
          flag: "side_s028_done",
          equals: true,
          then: [
            say(undefined, "祭壇の裏の階段が、深部へ続いている。冷たい光が、下から昇ってくる。"),
            { type: "choice", text: "虚灯宮・深部へ降りますか？", options: [
              { label: "降りる", commands: [{ type: "warp", mapId: "deep-1", tileX: 10, tileY: 11 }] },
              { label: "やめておく", commands: [] },
            ] },
          ],
          else: [say(undefined, "祭壇の裏の床は、ただの石だ。今は、何も起きない。")],
        },
      ],
    },
    {
      id: "kyotoukyu-edrea",
      tileX: KYOTOUKYU_SANCTUM_LANDMARKS.edrea.tileX,
      tileY: KYOTOUKYU_SANCTUM_LANDMARKS.edrea.tileY,
      color: "#3a4a7a",
      spriteName: "エドレア",
      // クリア後は、裁きを受けに灯芯都へ向かっている。
      hiddenAfterFlag: "chapter9_cleared",
      commands: edreaCommands(),
    },
    {
      // エドレアが負けを認めると、扉の陰から現れて隣に立つ。
      id: "kyotoukyu-dorun",
      ...KYOTOUKYU_SANCTUM_LANDMARKS.dorun,
      color: "#5a3a6a",
      spriteName: "ドルン",
      hiddenUntilFlag: "chapter9_edrea_surrendered",
      hiddenAfterFlag: "chapter9_cleared",
      commands: [say("ドルン", "あの方の命じたことを、運んだのは私です。……裁きの場には、私も並びます。")],
    },
  ],
};

/** 眠る人の寝台。名簿と持ち物を手がかりに名を呼ぶ。まちがえても、仲間が気づいて呼び直す。 */
function sleeperCommands(flag: string, sight: string, name: string, other: string, rightFirst: boolean, after: EventCommand[]): EventCommand[] {
  const call: EventCommand[] = [
    { type: "setFlag", flag, value: true },
    ...after,
    ...["chapter9_name_mitsuba", "chapter9_name_hakurou"].reduceRight<EventCommand[]>(
      (then, need) => [{ type: "if", flag: need, equals: true, then }],
      [
        { type: "setFlag", flag: "chapter9_names_called", value: true },
        { type: "message", text: "二人の名が、宮に響いた。北の扉を閉ざしていた光が、ほどけるように消えていく。" },
      ],
    ),
  ];
  const right: EventCommand[] = [{ type: "message", text: `${name}さん。……聞こえますか。`, speaker: "ユーリ" }, ...call];
  const wrong: EventCommand[] = [
    { type: "message", text: `${other}さん……。`, speaker: "ユーリ" },
    { type: "message", text: `眠る人は、動きません。……待ってください。持ち物を見てください。この人は${name}さんです。`, speaker: "ミナ" },
    ...right,
  ];
  return [
    {
      type: "if",
      flag: "chapter9_cleared",
      equals: true,
      then: [{ type: "message", text: "寝台は空だ。二人は目を覚まし、灯芯都へ帰っていった。" }],
      else: [
        {
          type: "if",
          flag,
          equals: true,
          then: [{ type: "message", text: `${name}さんは、おだやかな顔で眠っている。` }],
          else: [
            { type: "message", text: sight },
            {
              type: "choice",
              text: "どの名で呼びかける？",
              options: [
                ...(rightFirst
                  ? [{ label: name, commands: right }, { label: other, commands: wrong }]
                  : [{ label: other, commands: wrong }, { label: name, commands: right }]),
                { label: "名簿を確かめてから", commands: [] },
              ],
            },
          ],
        },
      ],
    },
  ];
}

function edreaCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter9_yugami_defeated",
      equals: true,
      then: [
        {
          type: "if",
          flag: "chapter9_edrea_surrendered",
          equals: true,
          then: [{ type: "message", text: "わたしは、合議会の裁きを受けます。……祖父君を、お連れください。", speaker: "エドレア" }],
          else: [
            { type: "message", text: "光が静まった。エドレアは膝をつき、手にしていた灯り石の杖を床に落とした。" },
            {
              type: "message",
              text: "……負けました。二十年、信じてきた「平和」が、こんな結末を迎えるとは。",
              speaker: "エドレア",
            },
            {
              type: "message",
              text: "人を眠らせて作った静けさは、平和じゃない。眠りから覚めたとき、その人の時間は、二十年前で止まってるんだ。",
              speaker: "ユーリ",
            },
            { type: "message", text: "……ええ。それを、わたしは見ないふりをしてきた。", speaker: "エドレア" },
            { type: "message", text: "ドルンが、扉の陰から静かに現れ、エドレアの前に立った。「いっしょに、償おう」と、短く言った。" },
            { type: "setFlag", flag: "chapter9_edrea_surrendered", value: true },
          ],
        },
      ],
      else: [
        {
          type: "if",
          flag: "chapter9_edrea_told",
          equals: true,
          then: [
            { type: "message", text: "もう一度、お相手しましょう。宮の力は、まだわたしの手の中にあります。", speaker: "エドレア" },
            { type: "startBattle", battleId: "kyotoukyu-yugami" },
          ],
          else: [
            { type: "message", text: "来ましたね。……灯守りの言葉を聞き、壁画も読んだのでしょう。ならば、隠しごとは要りませんね。", speaker: "エドレア" },
            {
              type: "message",
              text: "わたしは、この宮の「静めの間」を、大陸全体に開こうとしています。争いを望む者の記憶を、すべて眠りの中へ。もう二度と、大乱期は来ない。",
              speaker: "エドレア",
            },
            { type: "message", text: "そんなの、みんなを二十年前のおじいちゃんと同じ目にあわせるってことじゃないか！", speaker: "ユーリ" },
            { type: "message", text: "わたしの平和を、止められるものなら止めてごらんなさい。", speaker: "エドレア" },
            { type: "setFlag", flag: "chapter9_edrea_told", value: true },
            { type: "message", text: "エドレアが杖をかかげると、虚灯宮の光が渦を巻き、その身にまとわりついた！" },
            { type: "startBattle", battleId: "kyotoukyu-yugami" },
          ],
        },
      ],
    },
  ];
}

function grandfatherCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter9_cleared",
      equals: true,
      then: [
        { type: "message", text: "空の寝台だ。おじいちゃんは、ひと足先に灯里へ帰っている。" },
      ],
      else: [
        {
          type: "if",
          flag: "chapter9_edrea_surrendered",
          equals: true,
          then: [
            { type: "message", text: "寝台の上で、老人が静かに眠っている。ユーリの腕輪と同じ、灯り石の腕輪が、その手首に光っていた。" },
            { type: "message", text: "おじいちゃん。……ユーリだよ。迎えに来たよ。", speaker: "ユーリ" },
            { type: "message", text: "エドレアが杖に手を触れると、腕輪の光が静かに解けていった。老人のまぶたが、ゆっくりと開く。" },
            { type: "message", text: "……ユーリ、か。ずいぶん、背が伸びたな。長い夢を、見ていた気がする。", speaker: "ソウイチ" },
            { type: "setFlag", flag: "chapter9_grandfather_rescued", value: true },
            { type: "message", text: "灯守りが駆けてきて告げた。眠りの間の二人も、ゆっくりと目を開けはじめたという。アヤメの肩が、小さくふるえた。" },
            { type: "message", text: "ユーリは、言葉にならないまま、祖父の胸に飛びこんだ。レトもミナも、そっと目をそらして笑った。" },
            {
              type: "message",
              text: "……あの日、わしは証拠を集めておった。エドレアが「争いのため」と言いながら、自分の手で争いの種をまいておることを、告発するために。",
              speaker: "ソウイチ",
            },
            { type: "message", text: "歪みは、この先もまだ、各地に残っています。みんなで、少しずつ鎮めていきましょう。", speaker: "アヤメ" },
            { type: "message", text: "こうして、灯りの相談所の旅は、ひとつの終わりを迎えた。灯芯都の合議会は、エドレアとドルンを、公正な場で裁くことになる。" },
            { type: "message", text: "――だが、帰り支度をするユーリの耳に、祖父の小さなつぶやきが届いた。" },
            {
              type: "message",
              text: "……まだ、何かが眠っておる。この宮の、もっと深いところに。あれは、二十年前の事件よりも、ずっと古いものじゃ。",
              speaker: "ソウイチ",
            },
            { type: "message", text: "★ メインストーリーをクリアしました！（虚灯宮の奥に、クリア後の道が開いた）" },
            { type: "setFlag", flag: "chapter9_cleared", value: true },
            { type: "setFlag", flag: "chapter9_secret_open", value: true },
            { type: "staffRoll" },
          ],
          else: [
            { type: "message", text: "寝台の上で、老人が静かに眠っている。手首には、ユーリの腕輪とそっくりな灯り石の腕輪。" },
            { type: "message", text: "おじいちゃん……！ 起きて、ねえ、おじいちゃん！", speaker: "ユーリ" },
            { type: "message", text: "呼びかけても、目を覚まさない。腕輪の光が、眠りを封じているようだ。まず、この宮の主と話をつけなければ。" },
          ],
        },
      ],
    },
  ];
}
