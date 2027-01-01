import {
  createMugikanoVillageData,
  MUGIKANO_VILLAGE_LANDMARKS,
} from "../map/chapter1/mugikano-village";
import {
  createMugikanoWaterSourceData,
  MUGIKANO_WATER_SOURCE_LANDMARKS,
} from "../map/chapter1/mugikano-water-source";
import { createMugikanoPitData, MUGIKANO_PIT_LANDMARKS } from "../map/chapter1/mugikano-pit";
import { createMugikanoDepthsData, MUGIKANO_DEPTHS_LANDMARKS } from "../map/chapter1/mugikano-depths";
import { createMugikanoBrookData, MUGIKANO_BROOK_LANDMARKS } from "../map/chapter1/mugikano-brook";
import { orderedSwitchCommands } from "./investigate";
import { MILLER_ALIBI_COMMANDS, QUARREL_START_COMMANDS, quarrelNpcs } from "./chapter1-quarrel";
import type { TileMapData } from "../map/types";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第1章（麦香野）の世界。`docs/story/structure.md`「第1章（麦香野）」・
 * `docs/story/mystery.md`（真相）・`docs/story/clue-ledger.md`（伏線 C-002）を反映。
 */
export const CHAPTER1_MAPS: Record<string, TileMapData> = {
  "mugikano-village": createMugikanoVillageData(),
  "mugikano-water-source": createMugikanoWaterSourceData(),
  "mugikano-pit": createMugikanoPitData(),
  "mugikano-depths": createMugikanoDepthsData(),
  "mugikano-brook": createMugikanoBrookData(),
};

/**
 * 麦香野へ到着したとき、一度だけ流す短い場面つなぎ（`chapter1_intro_seen` フラグで管理）。
 */
export const CHAPTER1_OPENING_COMMANDS: EventCommand[] = [
  { type: "message", text: "――数日後、麦香野。" },
  {
    type: "message",
    text: "灯里での一件を灯芯都へ報告したカセンの指示で、ユーリとレトは次の依頼地・麦香野へ向かった。",
  },
  {
    type: "message",
    text: "村に着くなり、慌ただしい様子の村人たちに出迎えられる。水路の水が、突然涸れてしまったのだという。",
  },
  { type: "setFlag", flag: "chapter1_intro_seen", value: true },
];

export const CHAPTER1_NPCS: Record<string, Npc[]> = {
  "mugikano-village": [
    {
      id: "mugikano-elder",
      tileX: MUGIKANO_VILLAGE_LANDMARKS.elder.tileX,
      tileY: MUGIKANO_VILLAGE_LANDMARKS.elder.tileY,
      color: "#8a7a4a",
      commands: elderCommands(),
    },
    {
      id: "mugikano-mina",
      tileX: MUGIKANO_VILLAGE_LANDMARKS.mina.tileX,
      tileY: MUGIKANO_VILLAGE_LANDMARKS.mina.tileY,
      color: "#5a9ac9",
      spriteName: "ミナ",
      // 仲間になって、町での話（表情の曇り）を聞き終えたら、村には立たない。
      hiddenAfterAllFlags: ["chapter1_mina_joined", "chapter1_mina_friend_hint_seen"],
      commands: minaCommands(),
    },
    {
      id: "mugikano-miller",
      tileX: MUGIKANO_VILLAGE_LANDMARKS.miller.tileX,
      tileY: MUGIKANO_VILLAGE_LANDMARKS.miller.tileY,
      color: "#a88a6a",
      commands: millerCommands(askCommands("chapter1_ask_mill", "水車番", "水車が止まって、粉がひけんのだよ。", "水車がまた回りだした。今日から、たっぷり粉がひけるぞ。", [
        { type: "message", text: "水車はどこも壊れておらん。歯車も羽根も、この前手入れしたばかりだ。", speaker: "水車番" },
        { type: "message", text: "ある朝、上手から来る水が、ぱったり細くなった。そういう止まり方だったよ。", speaker: "水車番" },
        { type: "message", text: "（水車の故障ではない。水そのものが、届いていないようだ）" },
      ])),
    },
    {
      id: "mugikano-sluice-crate",
      tileX: MUGIKANO_VILLAGE_LANDMARKS.sluice.tileX,
      tileY: MUGIKANO_VILLAGE_LANDMARKS.sluice.tileY,
      color: "#8a6a40",
      commands: askCommands("chapter1_ask_sluice", undefined, "水路の水を分ける、木のせき板がある。", "水路の水が、せき板をくぐって勢いよく流れている。", [
        { type: "message", text: "せき板は開いたままで、泥や枝がつまった跡もない。" },
        { type: "message", text: "誰かが水を横取りしたようには見えないな。村の人どうしで疑いあう理由は、なさそうだ。", speaker: "レト" },
      ]),
    },
    {
      id: "mugikano-well-woman",
      tileX: MUGIKANO_VILLAGE_LANDMARKS.wellWoman.tileX,
      tileY: MUGIKANO_VILLAGE_LANDMARKS.wellWoman.tileY,
      color: "#9a8aa0",
      commands: askCommands("chapter1_ask_well", "井戸端のおばあさん", "この井戸は、村でいちばん古いんだよ。", "井戸の水かさも戻ったよ。冷たくて、おいしい水さ。", [
        { type: "message", text: "水が止まる前の晩にね、北のほうで、どん、と低い音がしたんだよ。", speaker: "井戸端のおばあさん" },
        {
          type: "message",
          text: "ちょうど若い衆が、水路を北へ掘り足していたころさ。何か、掘り当てたんじゃないかねえ。",
          speaker: "井戸端のおばあさん",
        },
        { type: "message", text: "（北の水源で、何かが起きた晩があるらしい）" },
      ]),
    },
    ...quarrelNpcs(),
  ],
  "mugikano-water-source": [
    {
      id: "mugikano-excavation-mark",
      tileX: MUGIKANO_WATER_SOURCE_LANDMARKS.excavationMark.tileX,
      tileY: MUGIKANO_WATER_SOURCE_LANDMARKS.excavationMark.tileY,
      color: "#8a7a5a",
      commands: excavationMarkCommands(),
    },
  ],
  "mugikano-pit": [
    {
      id: "mugikano-pit-record",
      tileX: MUGIKANO_PIT_LANDMARKS.timber.tileX,
      tileY: MUGIKANO_PIT_LANDMARKS.timber.tileY,
      color: "#7a5a3a",
      commands: [
        { type: "message", text: "古い坑木が立っている。表面には、掘った日を数えたらしい刻み目が並んでいる。" },
        { type: "message", text: "村の誰も知らない坑だ。ずいぶん昔に掘られて、そのまま埋められていたらしい。", speaker: "レト" },
      ],
    },
    {
      id: "mugikano-pit-scorch",
      tileX: MUGIKANO_PIT_LANDMARKS.collapse.tileX,
      tileY: MUGIKANO_PIT_LANDMARKS.collapse.tileY,
      color: "#6a5a4a",
      commands: [
        { type: "message", text: "土が崩れた跡がある。水の筋が、この坑の中へ流れこんでいる。" },
        { type: "message", text: "水路を掘り足したときに、この坑につながってしまった……。だから村まで水が来ないんだ。", speaker: "ユーリ" },
        { type: "message", text: "ただの水もれなら、土でふさげば済む。だが、奥から嫌な気配がするな。", speaker: "レト" },
      ],
    },
    {
      id: "mugikano-pit-chest",
      tileX: MUGIKANO_PIT_LANDMARKS.chest.tileX,
      tileY: MUGIKANO_PIT_LANDMARKS.chest.tileY,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter1_pit_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の道具箱だ。" }],
          else: [
            { type: "message", text: "置き忘れられた道具箱がある。中には、古い灯貨の包みが入っていた。" },
            { type: "message", text: "80灯貨を手に入れた。" },
            { type: "giveGold", amount: 80 },
            { type: "setFlag", flag: "chapter1_pit_chest_opened", value: true },
          ],
        },
      ],
    },
  ],
  "mugikano-depths": depthsNpcs(),
  "mugikano-brook": [
    {
      id: "mugikano-brook-chest",
      ...MUGIKANO_BROOK_LANDMARKS.chest,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter1_brook_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の箱だ。" }],
          else: [
            { type: "message", text: "橋の番が使っていたらしい箱がある。中には、灯貨の包みが残っていた。" },
            { type: "message", text: "60灯貨を手に入れた。" },
            { type: "giveGold", amount: 60 },
            { type: "setFlag", flag: "chapter1_brook_chest_opened", value: true },
          ],
        },
      ],
    },
  ],
};

/**
 * 坑の底の掘り場（roadmap 7-12o）。水を抜く栓を「中の島 → 西 → 東」の順に抜くと、湧き口に近づける。
 * 仮: セリフと絵は簡易。
 */
function depthsNpcs(): Npc[] {
  const plug = (id: string, at: { tileX: number; tileY: number }, flag: string, before: string[], name: string, after: EventCommand[]): Npc => ({
    id,
    ...at,
    color: "#8a6a40",
    commands: [
      {
        type: "if",
        flag: "chapter1_yugami_defeated",
        equals: true,
        then: [{ type: "message", text: `${name}は抜かれたままだ。水は静かに村のほうへ流れている。` }],
        else: orderedSwitchCommands({
          flag,
          before,
          resetFlags: ["chapter1_plug_low", "chapter1_plug_west"],
          done: `${name}は、もう抜いてある。`,
          success: [{ type: "message", text: `${name}を抜いた。足もとで、ごぼりと水の動く音がした。` }, ...after],
          failure: "どこかで水が逆に流れこむ音がして、抜いた栓が水の力で押し戻された。順番がちがうようだ。",
        }),
      },
    ],
  });
  const { carving, lowPlug, westPlug, eastPlug, yugami } = MUGIKANO_DEPTHS_LANDMARKS;
  return [
    {
      id: "mugikano-depths-record",
      ...carving,
      color: "#7a6a5a",
      commands: [
        { type: "message", text: "岩の壁に、古い文字が刻まれている。「水を抜くときは、いちばん低い所から。次は日の沈むほう、しまいに日の昇るほう」" },
        { type: "message", text: "いちばん低いのは、水に囲まれた中の島ですね。そのあと西、最後に東です。", speaker: "ユーリ" },
        { type: "message", text: "ここは灯り石の掘り場だったんだな。採掘跡の下に、こんな深い場所があったとは。", speaker: "レト" },
      ],
    },
    plug("mugikano-depths-machine-low", lowPlug, "chapter1_plug_low", [], "中の島の栓", []),
    plug("mugikano-depths-machine-west", westPlug, "chapter1_plug_west", ["chapter1_plug_low"], "西の栓", []),
    plug("mugikano-depths-machine-east", eastPlug, "chapter1_drain_open", ["chapter1_plug_low", "chapter1_plug_west"], "東の栓", [
      { type: "message", text: "奥の湧き口をふさいでいた水が、みるみる引いていく。" },
    ]),
    { id: "mugikano-yugami", ...yugami, color: "#8a4fd6", commands: mugikanoYugamiCommands() },
  ];
}

/** 言い争いの間だけ、水車番は夜の言い分を話す。 */
function millerCommands(usual: EventCommand[]): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter1_quarrel_settled",
      equals: true,
      then: usual,
      else: [
        {
          type: "if",
          flag: "chapter1_yugami_defeated",
          equals: true,
          then: usual,
          else: [{ type: "if", flag: "chapter1_quarrel_started", equals: true, then: MILLER_ALIBI_COMMANDS, else: usual }],
        },
      ],
    },
  ];
}

/** 依頼を受けたあと、村の中を調べる場所。調べ終えた印に `flag` を立てる。 */
function askCommands(flag: string, speaker: string | undefined, idle: string, after: string, found: EventCommand[]): EventCommand[] {
  const idleLine: EventCommand = { type: "message", text: idle, speaker };
  return [
    {
      type: "if",
      flag: "chapter1_yugami_defeated",
      equals: true,
      then: [{ type: "message", text: after, speaker }],
      else: [
        {
          type: "if",
          flag: "chapter1_quest_accepted",
          equals: true,
          then: [...found, { type: "setFlag", flag, value: true }],
          else: [idleLine],
        },
      ],
    },
  ];
}

/** 村の3か所を調べ終えていれば、水が止まった原因を考える。まちがえても、レトが正して先へ進める。 */
function narrowCauseCommands(): EventCommand[] {
  const narrowed: EventCommand[] = [
    { type: "setFlag", flag: "chapter1_cause_narrowed", value: true },
    ...QUARREL_START_COMMANDS,
  ];
  const afterNarrowed: EventCommand[] = [
    {
      type: "if",
      flag: "chapter1_quarrel_settled",
      equals: true,
      then: [{ type: "message", text: "北の水源、頼んだよ。危ないと思ったら、決して無理はしないでおくれ。", speaker: "村長" }],
      else: [
        {
          type: "if",
          flag: "chapter1_quarrel_started",
          equals: true,
          then: [{ type: "message", text: "畑の主と水車番の言い争いを、収めてやってくれんか。せきのまわりを調べるといい。", speaker: "村長" }],
          else: QUARREL_START_COMMANDS,
        },
      ],
    },
  ];
  const deduce: EventCommand[] = [
    { type: "message", text: "村の中を調べてくれたそうだね。何か分かったかい？", speaker: "村長" },
    {
      type: "choice",
      text: "水が止まった原因は、どこにありそう？",
      options: [
        {
          label: "村の中のせき",
          commands: [
            { type: "message", text: "いや、せき板は開いていた。止まっているのは、もっと上手だ。北の水源だな。", speaker: "レト" },
            ...narrowed,
          ],
        },
        {
          label: "水車の故障",
          commands: [
            { type: "message", text: "水車は壊れていなかった。水が届いていないんだ。調べるのは、北の水源だな。", speaker: "レト" },
            ...narrowed,
          ],
        },
        {
          label: "北の水源",
          commands: [
            { type: "message", text: "水車もせきも無事でした。前の晩に北で音がしたそうです。水源を見てきます。", speaker: "ユーリ" },
            ...narrowed,
          ],
        },
      ],
    },
  ];
  const notYet = (place: string): EventCommand[] => [
    { type: "message", text: `まだ${place}を見ていないだろう。村の中を調べてから、水源へ向かっておくれ。`, speaker: "村長" },
  ];
  const ifAsked = (flag: string, then: EventCommand[], place: string): EventCommand[] => [
    { type: "if", flag, equals: true, then, else: notYet(place) },
  ];
  return [
    {
      type: "if",
      flag: "chapter1_cause_narrowed",
      equals: true,
      then: afterNarrowed,
      else: ifAsked(
        "chapter1_ask_mill",
        ifAsked("chapter1_ask_sluice", ifAsked("chapter1_ask_well", deduce, "西の井戸端"), "東の水路のせき"),
        "水車番のところ",
      ),
    },
  ];
}

function elderCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter1_yugami_defeated",
      equals: true,
      then: [
        {
          type: "if",
          flag: "chapter1_reported_to_elder",
          equals: true,
          then: [
            {
              type: "message",
              text: "水路の水も戻って、村もようやく落ち着いたよ。ありがとうな、ふたりとも。",
              speaker: "村長",
            },
          ],
          else: [
            {
              type: "if",
              flag: "chapter1_excavation_found",
              equals: true,
              then: [
                { type: "message", text: "戻ったか。水源はどうだった？", speaker: "村長" },
                {
                  type: "message",
                  text: "しずめてきました。それと、水源の奥に、古い採掘の跡のようなものがありました。",
                  speaker: "ユーリ",
                },
                { type: "message", text: "……採掘跡？", speaker: "村長" },
                {
                  type: "message",
                  text: "灯里の町外れで見た焼け跡と、似た感じがするんです。あそこも、歪みが起きた場所でした。",
                  speaker: "ユーリ",
                },
                {
                  type: "message",
                  text: "歪みが出る場所には、決まって古い灯り石の採掘跡がある……そういうことか？",
                  speaker: "レト",
                },
                {
                  type: "message",
                  text: "偶然、では片付けられなさそうだな。カセンさんにも報告しておいた方がいい。",
                  speaker: "レト",
                },
                { type: "setFlag", flag: "chapter1_clue_c002_found", value: true },
                {
                  type: "message",
                  text: "とにかく、水路の水が戻ってくれて助かったよ。本当にありがとう。",
                  speaker: "村長",
                },
                { type: "setFlag", flag: "chapter1_reported_to_elder", value: true },
              ],
              else: [
                { type: "message", text: "戻ったか。水源はどうだった？", speaker: "村長" },
                {
                  type: "message",
                  text: "しずめてきましたが……もう一度、水源の奥をよく見てみようと思います。",
                  speaker: "ユーリ",
                },
              ],
            },
          ],
        },
      ],
      else: [
        {
          type: "if",
          flag: "chapter1_quest_accepted",
          equals: true,
          then: narrowCauseCommands(),
          else: [
            { type: "message", text: "灯りの相談所の人たちかい。よく来てくれた……！", speaker: "村長" },
            {
              type: "message",
              text: "数日前から、村の水路の水が急に涸れてしまってな。水車小屋の水も止まって、みんな気が立っているんだ。",
              speaker: "村長",
            },
            {
              type: "message",
              text: "このままだと、田畑を持つ家と水車小屋の間で、いさかいになりかねない。",
              speaker: "村長",
            },
            { type: "message", text: "水源の様子を見てきてほしい。北の道を行った先だ。", speaker: "村長" },
            { type: "message", text: "ただ、何が起きたのか、わしらにも見当がつかん。まず村の中で話を聞いてくれんか。", speaker: "村長" },
            {
              type: "choice",
              text: "依頼を受けますか？",
              options: [
                {
                  label: "受けます",
                  commands: [
                    { type: "setFlag", flag: "chapter1_quest_accepted", value: true },
                    { type: "message", text: "わかりました。まず、村の中を調べます。", speaker: "ユーリ" },
                    { type: "message", text: "水車番と、東の水路のせき、それに井戸端のおばあさんを当たるといい。", speaker: "村長" },
                    {
                      type: "message",
                      text: "頼む。……ああ、それと、ミナという村の子が心配して自分で見に行きたがっていてな。危ないから止めてはいるんだが……",
                      speaker: "村長",
                    },
                    { type: "message", text: "念のため、あの子にも声をかけてやってくれないか。", speaker: "村長" },
                  ],
                },
                {
                  label: "少し考えます",
                  commands: [
                    {
                      type: "message",
                      text: "そうか……。でも、あまり長くは待てそうにないんだ。頼むよ。",
                      speaker: "村長",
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

function minaCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter1_mina_joined",
      equals: true,
      then: [
        {
          type: "if",
          flag: "chapter1_mina_friend_hint_seen",
          equals: true,
          then: [
            {
              type: "message",
              text: "次はどこに行きましょうか。わたしも、できる限りお手伝いします。",
              speaker: "ミナ",
            },
          ],
          else: [
            { type: "message", text: "水源が元に戻って、本当によかったです。", speaker: "ミナ" },
            { type: "message", text: "……あの、歪みって、人を襲うことも、あるんですよね。", speaker: "ミナ" },
            { type: "message", text: "え、ええ。今回は、幸い誰も襲われていませんでしたが……", speaker: "ユーリ" },
            { type: "message", text: "そう、ですよね。……すみません、変なことを聞いて。", speaker: "ミナ" },
            {
              type: "message",
              text: "（ミナは、一瞬だけ表情を曇らせた。……何か、思うところがあるのかもしれない）",
            },
            { type: "message", text: "……おい、今の顔。何か知ってるのか？", speaker: "レト" },
            {
              type: "message",
              text: "……いえ、なんでもないです！　それより、次はどこに向かうんですか？",
              speaker: "ミナ",
            },
            { type: "setFlag", flag: "chapter1_mina_friend_hint_seen", value: true },
          ],
        },
      ],
      else: [
        {
          type: "if",
          flag: "chapter1_reported_to_elder",
          equals: true,
          then: [
            {
              type: "message",
              text: "水源、直してきてくださったんですね。ありがとうございます……！",
              speaker: "ミナ",
            },
            {
              type: "message",
              text: "あの、わたしも水紋系の力が少し使えるんです。よかったら、これからの調査、ご一緒させてもらえませんか？",
              speaker: "ミナ",
            },
            { type: "message", text: "村のみんなのためにも、わたしにできることをしたくて……。", speaker: "ミナ" },
            // 追いついて加わったあとに話しかけた場合は、誘いの選択肢を出さない。
            {
              type: "if",
              flag: "chapter1_mina_joined",
              equals: true,
              then: [],
              else: [
                {
                  type: "choice",
                  text: "ミナの申し出にどう答える？",
                  options: [
                    {
                      label: "一緒に来てください",
                      commands: [
                        { type: "message", text: "はい！　足を引っ張らないよう、頑張ります。", speaker: "ミナ" },
                        { type: "setFlag", flag: "chapter1_mina_joined", value: true },
                        // 一度断ってから誘った場合も、仲間なら幼なじみ捜しを本筋にする。
                        { type: "setFlag", flag: "chapter1_mina_declined", value: false },
                        { type: "message", text: "……それと、村を出る前に、ひとつだけいいですか。捜したい子がいるんです。", speaker: "ミナ" },
                        { type: "message", text: "洗濯おばさんが、最後に見かけた場所を知っているはずです。", speaker: "ミナ" },
                      ],
                    },
                    {
                      label: "危ないから村に残ってください",
                      commands: [
                        {
                          type: "message",
                          text: "……そう、ですよね。でも、やっぱり、力になりたいです。気が変わったら、いつでも声をかけてください。",
                          speaker: "ミナ",
                        },
                        { type: "setFlag", flag: "chapter1_mina_declined", value: true },
                      ],
                    },
                  ],
                },
              ],
            },
          ],
          else: [
            {
              type: "if",
              flag: "chapter1_quest_accepted",
              equals: true,
              then: [
                {
                  type: "message",
                  text: "水源のこと、お願いしますね。……本当は、わたしも一緒に行きたいんですけど。",
                  speaker: "ミナ",
                },
                { type: "message", text: "村長さんに止められてしまって。大人しく待ってます。", speaker: "ミナ" },
              ],
              else: [
                { type: "message", text: "はじめまして。麦香野で生まれ育った、ミナといいます。", speaker: "ミナ" },
                {
                  type: "message",
                  text: "水路の水が涸れてしまって……みんな心配しているんです。何とかなるといいんですが。",
                  speaker: "ミナ",
                },
              ],
            },
          ],
        },
      ],
    },
  ];
}

function excavationMarkCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter1_excavation_found",
      equals: true,
      then: [{ type: "message", text: "掘り返された古い跡が、静かに広がっている。" }],
      else: [
        { type: "message", text: "地面が大きく掘り返されている。ずいぶん古い跡のようだ。" },
        { type: "message", text: "……これは、灯り石の採掘跡？　こんな所に？", speaker: "ユーリ" },
        { type: "message", text: "北の穴は、もっと深いところまで続いているようだ。" },
        { type: "setFlag", flag: "chapter1_excavation_found", value: true },
      ],
    },
  ];
}

function mugikanoYugamiCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter1_yugami_defeated",
      equals: true,
      then: [{ type: "message", text: "坑の奥はすっかり静かになった。水も、少しずつ村へ戻り始めている。" }],
      else: [
        {
          type: "if",
          flag: "chapter1_drain_open",
          equals: true,
          then: [
            { type: "message", text: "水の引いた湧き口の底で、何かがうごめいている。" },
            { type: "message", text: "「歪み」が、姿を現した！" },
            { type: "startBattle", battleId: "mugikano-yugami" },
          ],
          else: [{ type: "message", text: "湧き口の前は水の流れが速くて、近づけない。掘り場の水を抜く方法があるはずだ。" }],
        },
      ],
    },
  ];
}
