import {
  createGarasukoTownData,
  GARASUKO_TOWN_LANDMARKS,
} from "../map/chapter2/garasuko-town";
import {
  createGarasukoWarehouseData,
  GARASUKO_WAREHOUSE_LANDMARKS,
} from "../map/chapter2/garasuko-warehouse";
import { createGarasukoCellarData, GARASUKO_CELLAR_LANDMARKS } from "../map/chapter2/garasuko-cellar";
import { investigateCommands, whenAllFound } from "./investigate";
import { FISHER_WITNESS_COMMANDS, SWAP_START_COMMANDS, swapNpcs } from "./chapter2-swap";
import type { TileMapData } from "../map/types";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第2章（硝子湖）の世界。`docs/story/structure.md`「第2章（硝子湖）」・
 * `docs/story/mystery.md`（ドルンの初登場）・`docs/story/clue-ledger.md`
 * （伏線 C-003・C-004・C-005）を反映。
 */
export const CHAPTER2_MAPS: Record<string, TileMapData> = {
  "garasuko-town": createGarasukoTownData(),
  "garasuko-warehouse": createGarasukoWarehouseData(),
  "garasuko-cellar": createGarasukoCellarData(),
};

/**
 * 硝子湖へ到着したとき、一度だけ流す短い場面つなぎ（`chapter2_intro_seen` フラグで管理）。
 */
export const CHAPTER2_OPENING_COMMANDS: EventCommand[] = [
  { type: "message", text: "――湖上の交易都市、硝子湖。" },
  {
    type: "message",
    text: "麦香野での一件をカセンへ報告した帰り、灯り石の密輸が絡む事件の噂を耳にしたユーリたちは、硝子湖に立ち寄ることにした。",
  },
  {
    type: "message",
    text: "湖に張り出した桟橋の先に、使われなくなったはずの倉庫がある。最近、そこに人の出入りがあるらしい。",
  },
  { type: "setFlag", flag: "chapter2_intro_seen", value: true },
];

/** 倉庫へ行く前に、町の3か所で話を聞く（roadmap 7-12c）。 */
const GATHER = { quest: "chapter2_quest_accepted", defeated: "chapter2_yugami_defeated" };

export const CHAPTER2_NPCS: Record<string, Npc[]> = {
  "garasuko-town": [
    {
      id: "garasuko-guide",
      tileX: GARASUKO_TOWN_LANDMARKS.guide.tileX,
      tileY: GARASUKO_TOWN_LANDMARKS.guide.tileY,
      color: "#5a9ac9",
      spriteName: "ガイド",
      commands: guideCommands(),
    },
    ...gatherNpcs(),
    ...swapNpcs(),
  ],
  "garasuko-warehouse": [
    {
      id: "garasuko-crate-pile",
      tileX: GARASUKO_WAREHOUSE_LANDMARKS.cratePile.tileX,
      tileY: GARASUKO_WAREHOUSE_LANDMARKS.cratePile.tileY,
      color: "#8a6a3f",
      commands: cratePileCommands(),
    },
  ],
  "garasuko-cellar": [
    {
      id: "garasuko-cellar-ledger",
      tileX: GARASUKO_CELLAR_LANDMARKS.labels.tileX,
      tileY: GARASUKO_CELLAR_LANDMARKS.labels.tileY,
      color: "#8a7a5a",
      commands: [
        { type: "message", text: "水にぬれた帳面がある。荷の数と日付が、細かい字で書きつけてある。" },
        { type: "message", text: "届け先の欄だけ、どのページも、ていねいに切り取られています。", speaker: "ミナ" },
        { type: "message", text: "誰に送ったのかだけは、残したくないらしいな。", speaker: "レト" },
      ],
    },
    {
      id: "garasuko-cellar-ferry",
      tileX: GARASUKO_CELLAR_LANDMARKS.boat.tileX,
      tileY: GARASUKO_CELLAR_LANDMARKS.boat.tileY,
      color: "#6a5030",
      commands: [
        { type: "message", text: "底の平たい小舟がつないである。舟底には、灯り石のかけらが散らばっている。" },
        { type: "message", text: "夜のうちに湖を渡って、この水路から倉庫へ運びこんでいたんだ。", speaker: "ユーリ" },
      ],
    },
    {
      id: "garasuko-cellar-chest",
      tileX: GARASUKO_CELLAR_LANDMARKS.chest.tileX,
      tileY: GARASUKO_CELLAR_LANDMARKS.chest.tileY,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter2_cellar_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の手箱だ。" }],
          else: [
            { type: "message", text: "荷置き場のすみに、手箱が残されている。中には、灯貨の包みが入っていた。" },
            { type: "message", text: "120灯貨を手に入れた。" },
            { type: "giveGold", amount: 120 },
            { type: "setFlag", flag: "chapter2_cellar_chest_opened", value: true },
          ],
        },
      ],
    },
    {
      id: "garasuko-dorun",
      tileX: GARASUKO_CELLAR_LANDMARKS.dorun.tileX,
      tileY: GARASUKO_CELLAR_LANDMARKS.dorun.tileY,
      color: "#5a3a6a",
      spriteName: "ドルン",
      commands: dorunCommands(),
    },
  ],
};

function gatherNpcs(): Npc[] {
  const at = (key: "merchant" | "ferryman" | "fisher") => GARASUKO_TOWN_LANDMARKS[key];
  return [
    {
      id: "garasuko-merchant",
      ...at("merchant"),
      color: "#a88a5a",
      commands: investigateCommands({
        ...GATHER,
        flag: "chapter2_ask_merchant",
        speaker: "荷受けの番頭",
        idle: "市場の荷は、ぜんぶうちの帳面を通るんだ。",
        after: "帳面の数が合うようになったよ。胸のつかえが取れた。",
        found: [
          { type: "message", text: "変な話でね。市場を通る灯り石は、ふだんと変わらない数なんだ。", speaker: "荷受けの番頭" },
          { type: "message", text: "なのに、町には灯り石があふれてるって噂だ。表を通らない荷があるとしか思えないよ。", speaker: "荷受けの番頭" },
          { type: "message", text: "（帳面にのらない荷がある）" },
        ],
      }),
    },
    {
      id: "garasuko-ferryman",
      ...at("ferryman"),
      color: "#5a7a8a",
      commands: investigateCommands({
        ...GATHER,
        flag: "chapter2_ask_ferry",
        speaker: "渡し舟の船頭",
        idle: "夜の湖には出ないことにしてる。冷えるからな。",
        after: "夜の舟も見かけなくなった。湖は静かなのがいちばんだ。",
        found: [
          { type: "message", text: "灯りを消した舟が、夜中に桟橋の下へ入っていくのを、何度か見たよ。", speaker: "渡し舟の船頭" },
          { type: "message", text: "倉庫の戸口からじゃない。下のほうへ、すうっと消えるんだ。", speaker: "渡し舟の船頭" },
          { type: "message", text: "（夜の舟は、倉庫の下へ向かっている）" },
        ],
      }),
    },
    {
      id: "garasuko-fisher",
      ...at("fisher"),
      color: "#7a8a6a",
      commands: fisherCommands(investigateCommands({
        ...GATHER,
        flag: "chapter2_ask_fisher",
        speaker: "網を直す漁師",
        idle: "網は、破れる前に直しておくのがこつさ。",
        after: "網に変なものが掛からなくなったよ。魚もそのうち戻るだろう。",
        found: [
          { type: "message", text: "このあいだ、網が桟橋の下で何かに引っかかってね。引き上げたら、光る石のかけらだった。", speaker: "網を直す漁師" },
          { type: "message", text: "あのあたりの水の下には、昔の水路があるって、じいさんが言ってたな。", speaker: "網を直す漁師" },
          { type: "message", text: "（桟橋の下に、古い水路があるらしい）" },
        ],
      })),
    },
  ];
}

/** 船頭が疑われている間だけ、漁師は夜の舟の話をする。 */
function fisherCommands(usual: EventCommand[]): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter2_swap_solved",
      equals: true,
      then: usual,
      else: [
        {
          type: "if",
          flag: "chapter2_yugami_defeated",
          equals: true,
          then: usual,
          else: [{ type: "if", flag: "chapter2_swap_started", equals: true, then: FISHER_WITNESS_COMMANDS, else: usual }],
        },
      ],
    },
  ];
}

/** 3か所で話を聞いたあと、荷の通り道を考える。まちがえても、レトが正して先へ進める。 */
function narrowRouteCommands(): EventCommand[] {
  const remind: EventCommand = { type: "message", text: "桟橋の先の倉庫だよ。舟の通り道に気をつけてね。", speaker: "ガイド" };
  const narrowed: EventCommand[] = [{ type: "setFlag", flag: "chapter2_route_narrowed", value: true }, ...SWAP_START_COMMANDS];
  const afterNarrowed: EventCommand[] = [
    {
      type: "if",
      flag: "chapter2_swap_solved",
      equals: true,
      then: [remind],
      else: [
        {
          type: "if",
          flag: "chapter2_swap_started",
          equals: true,
          then: [{ type: "message", text: "まず船頭さんの疑いを晴らして。荷札と舟を調べて、荷改めの旦那に話すの。", speaker: "ガイド" }],
          else: SWAP_START_COMMANDS,
        },
      ],
    },
  ];
  const option = (label: string, text: string, speaker: string) => ({
    label,
    commands: [{ type: "message" as const, text, speaker }, ...narrowed],
  });
  const deduce: EventCommand[] = [
    { type: "message", text: "町で話を聞いてきたんだね。で、荷はどこを通ってると思う？", speaker: "ガイド" },
    {
      type: "choice",
      text: "灯り石は、どこを通って倉庫へ運ばれている？",
      options: [
        option("市場の表通り", "いや、市場の帳面の数は変わっていない。表は通っていないな。舟だろう。", "レト"),
        option("山の街道", "街道なら、町の人の目につく。夜の舟の話があっただろう。湖の上だ。", "レト"),
        option("夜の湖の舟", "灯りを消した舟が、桟橋の下の古い水路から運びこんでいる。そう思います。", "ユーリ"),
      ],
    },
  ];
  return [
    {
      type: "if",
      flag: "chapter2_route_narrowed",
      equals: true,
      then: afterNarrowed,
      else: whenAllFound(
        [
          { flag: "chapter2_ask_merchant", hint: "市場の西の番頭さんには会った？ 帳面のことなら、あの人だよ。" },
          { flag: "chapter2_ask_ferry", hint: "桟橋のそばの船頭さんにも聞いてみて。夜の湖をよく知ってるから。" },
          { flag: "chapter2_ask_fisher", hint: "桟橋の西の岸で網を直してる漁師さんも、何か見てるかも。" },
        ],
        "ガイド",
        deduce,
      ),
    },
  ];
}

function guideCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter2_yugami_defeated",
      equals: true,
      then: [
        {
          type: "if",
          flag: "chapter2_reported_to_guide",
          equals: true,
          then: [
            {
              type: "if",
              flag: "chapter2_guide_cousin_hint_seen",
              equals: true,
              then: [
                {
                  type: "message",
                  text: "次はどっちへ行く？ 案内なら任せてよ。",
                  speaker: "ガイド",
                },
              ],
              else: [
                { type: "message", text: "……なあ、さっきの男、名前くらいは知ってるんだろ？", speaker: "レト" },
                {
                  type: "message",
                  text: "え？ いや、あんな怪しい奴、知り合うわけないでしょ。……知らないよ、本当に。",
                  speaker: "ガイド",
                },
                {
                  type: "message",
                  text: "（少し早口だった。……気のせい、でしょうか）",
                  speaker: "ミナ",
                },
                { type: "setFlag", flag: "chapter2_guide_cousin_hint_seen", value: true },
              ],
            },
          ],
          else: [
            { type: "message", text: "……あの怪しい男には、まんまと逃げられたね。悔しいなあ。", speaker: "ガイド" },
            {
              type: "message",
              text: "でも、倉庫の灯り石は片付いた。これで湖の商売も、少しは落ち着くはず。ありがとう、助かったよ。",
              speaker: "ガイド",
            },
            {
              type: "message",
              text: "あたしも、家業のためにずっとこの件を追ってたの。……正直、一人じゃここまで来られなかった。",
              speaker: "ガイド",
            },
            {
              type: "choice",
              text: "ガイドの申し出にどう答える？",
              options: [
                {
                  label: "一緒に来てほしい",
                  commands: [
                    {
                      type: "message",
                      text: "話が早いな。損はさせないよ、これから先は仲間として付き合うから。",
                      speaker: "ガイド",
                    },
                    { type: "setFlag", flag: "chapter2_guide_joined", value: true },
                  ],
                },
                {
                  label: "商会の仕事を優先してほしい",
                  commands: [
                    {
                      type: "message",
                      text: "……そうか。まあ、気が変わったらいつでも声をかけて。桟橋のあたりにいるから。",
                      speaker: "ガイド",
                    },
                  ],
                },
              ],
            },
            { type: "setFlag", flag: "chapter2_reported_to_guide", value: true },
          ],
        },
      ],
      else: [
        {
          type: "if",
          flag: "chapter2_quest_accepted",
          equals: true,
          then: narrowRouteCommands(),
          else: [
            { type: "message", text: "見ない顔だね。旅の調査員か何か？", speaker: "ガイド" },
            {
              type: "message",
              text: "実は、湖の向こう、桟橋の先の倉庫で妙な動きがあってね。灯り石が絡んでるらしいって噂を聞いて、放っておけなくて。",
              speaker: "ガイド",
            },
            {
              type: "message",
              text: "うちは代々、この湖で交易をやってる家でね。おかしな噂が立つのは商売の邪魔なのよ。",
              speaker: "ガイド",
            },
            {
              type: "choice",
              text: "一緒に倉庫を調べますか？",
              options: [
                {
                  label: "調べます",
                  commands: [
                    { type: "setFlag", flag: "chapter2_quest_accepted", value: true },
                    { type: "message", text: "わかりました。調べてみます。", speaker: "ユーリ" },
                    {
                      type: "message",
                      text: "いきなり倉庫に行っても、しっぽはつかめないよ。番頭さんと船頭さん、それに網の漁師さんに話を聞いてきて。",
                      speaker: "ガイド",
                    },
                    {
                      type: "message",
                      text: "頼んだよ。あたしは町の用があるから、ここで待ってるね。",
                      speaker: "ガイド",
                    },
                  ],
                },
                {
                  label: "少し考えます",
                  commands: [
                    {
                      type: "message",
                      text: "急がなくてもいいけど、あんまり長引くと湖の人たちが困るの。頼むよ。",
                      speaker: "ガイド",
                    },
                  ],
                },
              ],
            },
          ],
        },
      ],
    },
  ];
}

function cratePileCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter2_crates_found",
      equals: true,
      then: [{ type: "message", text: "片付けられた木箱の跡が残っている。" }],
      else: [
        { type: "message", text: "木箱の山だ。中をのぞくと、灯り石がぎっしりと詰め込まれている。" },
        { type: "message", text: "……こんな量、とても普通の交易品とは思えません。", speaker: "ユーリ" },
        { type: "setFlag", flag: "chapter2_crates_found", value: true },
      ],
    },
  ];
}

function dorunCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter2_yugami_defeated",
      equals: true,
      then: [{ type: "message", text: "地下はすっかり静かになった。積まれた灯り石も、もう暴れ出す気配はない。" }],
      else: [
        { type: "message", text: "闇の中から、静かな声がした。「……客とは珍しい」" },
        { type: "message", text: "姿を見せたのは、人当たりのよさそうな、それでいてどこか底の読めない男だった。" },
        {
          type: "message",
          text: "驚かせましたね。私はただの仲介人ですよ。この荷物の面倒を見ているだけの、ね。",
          speaker: "ドルン",
        },
        { type: "setFlag", flag: "chapter2_clue_c003_found", value: true },
        { type: "message", text: "灯り石をこんなに集めて、一体何をするつもりだ？", speaker: "レト" },
        {
          type: "message",
          text: "さあ、どうでしょう。……っと、そろそろお暇します。荷物の始末は、こいつに任せましょう。",
          speaker: "ドルン",
        },
        { type: "message", text: "男がそばの木箱に軽く触れると、積まれた灯り石が唸りを上げて歪み始めた！" },
        {
          type: "message",
          text: "あいにく、灯芯都からの依頼でね。……邪魔はさせませんよ。",
          speaker: "ドルン",
        },
        { type: "setFlag", flag: "chapter2_clue_c004_found", value: true },
        { type: "message", text: "男はそう言い残し、闇の中へ姿を消した。" },
        { type: "startBattle", battleId: "garasuko-yugami" },
      ],
    },
  ];
}
