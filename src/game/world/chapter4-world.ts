import { jingleNpcs, jingleReadyCommands, JINGLE_START_COMMANDS } from "./chapter4-jingle";
import { createSanoneCampData, SANONE_CAMP_LANDMARKS } from "../map/chapter4/sanone-camp";
import { createSanoneTownData, SANONE_TOWN_LANDMARKS } from "../map/chapter4/sanone-town";
import { createSanoneChannelData, SANONE_CHANNEL_LANDMARKS } from "../map/chapter4/sanone-channel";
import type { TileMapData } from "../map/types";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";
import { createSanoneCisternData, SANONE_CISTERN_LANDMARKS } from "../map/chapter4/sanone-cistern";
import { comboSwitchCommands, investigateCommands, whenAllFound } from "./investigate";
import { CAMEL_WITNESS_COMMANDS, WATER_START_COMMANDS, waterNpcs } from "./chapter4-water";

/**
 * 第4章（砂音）の世界。`docs/story/structure.md`「第4章（砂音）」・`docs/story/mystery.md`を反映。
 * 伏線 C-005（ガイドの潔白）の回収と C-008（合議会関係者の噂）を実装（roadmap 4-17）。
 * ボス戦は4-18で追加（専用BGMは4-19まで、第3章のボス曲を仮に流用）。
 */
export const CHAPTER4_MAPS: Record<string, TileMapData> = {
  "sanone-town": createSanoneTownData(),
  "sanone-camp": createSanoneCampData(),
  "sanone-channel": createSanoneChannelData(),
  "sanone-cistern": createSanoneCisternData(),
};

/** 砂音へ到着したとき、一度だけ流す場面つなぎ（`chapter4_intro_seen` フラグで管理）。 */
export const CHAPTER4_OPENING_COMMANDS: EventCommand[] = [
  { type: "message", text: "――砂の海に浮かぶ、隊商の都・砂音。" },
  {
    type: "message",
    text: "鉄鏈鉱山で見つけた「静まりの年」の紙切れ。その手がかりを求めて、ユーリたちは物資の集まるこの町を訪ねた。",
  },
  {
    type: "message",
    text: "町は隊商の荷が行き交い、にぎやかだ。けれど組合の天幕のあたりでは、大人たちが険しい顔で言い争っている。",
  },
  { type: "setFlag", flag: "chapter4_intro_seen", value: true },
];

/** 野営地へ行く前に、町の3人に話を聞く（roadmap 7-12g）。 */
const GATHER = { quest: "chapter4_quest_accepted", defeated: "chapter4_yugami_defeated" };

export const CHAPTER4_NPCS: Record<string, Npc[]> = {
  "sanone-town": [
    {
      id: "sanone-guildmaster",
      tileX: SANONE_TOWN_LANDMARKS.guildMaster.tileX,
      tileY: SANONE_TOWN_LANDMARKS.guildMaster.tileY,
      color: "#8a5a3a",
      commands: guildMasterCommands(),
    },
    {
      id: "sanone-merchant",
      tileX: SANONE_TOWN_LANDMARKS.merchant.tileX,
      tileY: SANONE_TOWN_LANDMARKS.merchant.tileY,
      color: "#6a8a5a",
      commands: merchantCommands(),
    },
    {
      id: "sanone-informant",
      tileX: SANONE_TOWN_LANDMARKS.informant.tileX,
      tileY: SANONE_TOWN_LANDMARKS.informant.tileY,
      color: "#4a4a5a",
      commands: informantCommands(),
    },
    {
      id: "sanone-camel-keeper",
      tileX: SANONE_TOWN_LANDMARKS.camelKeeper.tileX,
      tileY: SANONE_TOWN_LANDMARKS.camelKeeper.tileY,
      color: "#a0804a",
      commands: camelKeeperCommands(),
    },
    {
      id: "sanone-water-seller",
      tileX: SANONE_TOWN_LANDMARKS.waterSeller.tileX,
      tileY: SANONE_TOWN_LANDMARKS.waterSeller.tileY,
      color: "#4a7a9a",
      commands: investigateCommands({
        ...GATHER,
        flag: "chapter4_ask_water",
        speaker: "水売り",
        idle: "水はいかが。砂の町じゃ、水がいちばんの宝だよ。",
        after: "地下の水道を、また水が通るようにしようって話が出てるんだ。",
        settled: { flag: "chapter4_trail_narrowed", text: "水の話は、あれで全部だよ。のどが渇いたら寄っておくれ。" },
        found: [
          { type: "message", text: "野営地の下には、涸れた水道が通ってるんだ。今じゃ誰も使わないはずなんだがね。", speaker: "水売り" },
          { type: "message", text: "夜中に水をくみに行くと、地面の下から車輪の音がすることがある。", speaker: "水売り" },
          { type: "message", text: "（野営地の下に、荷を運べる道がある）" },
        ],
      }),
    },
    ...waterNpcs(),
    ...jingleNpcs(),
  ],
  "sanone-camp": [
    {
      id: "sanone-wagon",
      tileX: SANONE_CAMP_LANDMARKS.wagon.tileX,
      tileY: SANONE_CAMP_LANDMARKS.wagon.tileY,
      color: "#7a5a3a",
      commands: wagonCommands(),
    },
  ],
  "sanone-channel": [
    {
      id: "sanone-channel-record",
      tileX: SANONE_CHANNEL_LANDMARKS.marks.tileX,
      tileY: SANONE_CHANNEL_LANDMARKS.marks.tileY,
      color: "#a09060",
      commands: [
        { type: "message", text: "壁ぎわに、空の木箱と荷札が積まれている。荷札の隊の名は、どれも削り取られていた。" },
        { type: "message", text: "どの隊のせいにもできるように、わざと消してあるのね。", speaker: "ガイド" },
      ],
    },
    {
      id: "sanone-channel-chest",
      tileX: SANONE_CHANNEL_LANDMARKS.chest.tileX,
      tileY: SANONE_CHANNEL_LANDMARKS.chest.tileY,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter4_channel_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の荷箱だ。" }],
          else: [
            { type: "message", text: "隠し荷の置き場に、荷箱がある。中には、灯貨の袋が入っていた。" },
            { type: "message", text: "240灯貨を手に入れた。" },
            { type: "giveGold", amount: 240 },
            { type: "setFlag", flag: "chapter4_channel_chest_opened", value: true },
          ],
        },
      ],
    },
  ],
  "sanone-cistern": cisternNpcs(),
};

/**
 * 地下水道の底の沈み蔵（roadmap 7-12r）。二枚の荷札の差（32 − 20 = 12）だけ、石の台に砂袋を載せる。
 * 仮: セリフと絵は簡易。
 */
function cisternNpcs(): Npc[] {
  const L = SANONE_CISTERN_LANDMARKS;
  const sack = (id: string, at: { tileX: number; tileY: number }, flag: string, weight: number): Npc => ({
    id,
    ...at,
    color: "#b09060",
    commands: comboSwitchCommands({
      flag,
      solvedFlag: "chapter4_scale_open",
      solution: { chapter4_sack_three: false, chapter4_sack_five: true, chapter4_sack_seven: true },
      done: "石の台はつり合っている。このままにしておこう。",
      turnOn: `目盛り${weight}の砂袋を、石の台に載せた。`,
      turnOff: `目盛り${weight}の砂袋を、石の台から下ろした。`,
      success: [{ type: "message", text: "石の台がぐっと沈んで、止まった。奥の格子が、音を立てて上がっていく！" }],
    }),
  });
  return [
    {
      id: "sanone-cistern-record-gate",
      ...L.gateTag,
      color: "#a09060",
      commands: [
        { type: "message", text: "荷札の束がある。「野営地に着いたとき。ラクダの背の荷、目盛り32」" },
        { type: "message", text: "ラクダ番の人が言っていた、重すぎる荷ですね。", speaker: "ユーリ" },
      ],
    },
    {
      id: "sanone-cistern-record-town",
      ...L.townTag,
      color: "#a09060",
      commands: [
        { type: "message", text: "別の荷札の束だ。「町へ出すとき。ラクダの背の荷、目盛り20」" },
        { type: "message", text: "差の分が、この下で抜かれていたのね。", speaker: "ガイド" },
      ],
    },
    {
      id: "sanone-cistern-mural",
      ...L.plate,
      color: "#7a6a5a",
      commands: [
        { type: "message", text: "橋のわきに、大きな石の台がある。「抜いた荷の重さを載せよ。多くても少なくても、戸は開かぬ」と刻まれている。" },
      ],
    },
    sack("sanone-crate-three", L.sackThree, "chapter4_sack_three", 3),
    sack("sanone-crate-five", L.sackFive, "chapter4_sack_five", 5),
    sack("sanone-crate-seven", L.sackSeven, "chapter4_sack_seven", 7),
    {
      id: "sanone-cistern-chest",
      ...L.chest,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter4_scale_open",
          equals: true,
          then: [
            {
              type: "if",
              flag: "chapter4_cistern_chest_opened",
              equals: true,
              then: [{ type: "message", text: "空の荷箱だ。" }],
              else: [
                { type: "message", text: "蔵の隅の荷箱に、灯貨の袋があった。" },
                { type: "message", text: "200灯貨を手に入れた。" },
                { type: "giveGold", amount: 200 },
                { type: "setFlag", flag: "chapter4_cistern_chest_opened", value: true },
              ],
            },
          ],
          else: [{ type: "message", text: "格子の向こうに荷箱が見える。格子が下りていて、手が届かない。" }],
        },
      ],
    },
    { id: "sanone-dorun", ...L.dorun, color: "#5a3a6a", spriteName: "ドルン", presence: { until: "chapter4_yugami_defeated", trace: "footprint" }, commands: behindGrate(dorunCommands()) },
  ];
}

/** 格子が上がるまではドルンに近づけない。ボスを倒したあと（古いセーブを含む）は、そのまま調べられる。 */
function behindGrate(commands: EventCommand[]): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter4_yugami_defeated",
      equals: true,
      then: commands,
      else: [
        {
          type: "if",
          flag: "chapter4_scale_open",
          equals: true,
          then: commands,
          else: [{ type: "message", text: "奥は鉄の格子で閉じられていて、近づけない。石の台が、格子を動かすしかけらしい。" }],
        },
      ],
    },
  ];
}

function guildMasterCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter4_reported",
      equals: true,
      then: [
        {
          type: "message",
          text: "帆走車は好きに使ってくれ。組合として、あんたたちの旅を応援するよ。",
          speaker: "組合長",
        },
      ],
      else: [
        {
          type: "if",
          flag: "chapter4_quest_accepted",
          equals: true,
          then: [
            {
              type: "if",
              flag: "chapter4_yugami_defeated",
              equals: true,
              then: [
                { type: "message", text: "……野営地で、あの男に会ったのか。詳しく聞かせてくれ。", speaker: "組合長" },
                {
                  type: "message",
                  text: "荷馬車の帳面は、組合の印を偽って書かれていた。荷の出どころに、名前の使われた者がいるんだ。",
                  speaker: "組合長",
                },
                {
                  type: "message",
                  text: "ガイドくん。硝子湖の元締めは、君の従兄だと噂されていたね。……済まない、私も一度は疑った。",
                  speaker: "組合長",
                },
                {
                  type: "message",
                  text: "だが帳面の筆跡は従兄殿のものではなかった。従兄殿は名前を勝手に使われていただけだ。君も無関係だと、はっきりした。",
                  speaker: "組合長",
                },
                {
                  type: "message",
                  text: "……そうか。よかった。ずっと胸につかえていたの。",
                  speaker: "ガイド",
                },
                { type: "message", text: "（これで、疑いは晴れたんですね）", speaker: "ミナ" },
                { type: "setFlag", flag: "chapter4_guide_cleared", value: true },
                {
                  type: "message",
                  text: "礼に、組合の帆走車を貸そう。砂の上でも、風に乗ってどこまでも走れる。",
                  speaker: "組合長",
                },
                { type: "message", text: "（世界地図の平原・砂漠・道・荒れ地では、帆走車で速く進めるようになった！）" },
                { type: "setFlag", flag: "chapter4_sailcar_obtained", value: true },
                {
                  type: "message",
                  text: "そのとき、天幕に旅装の使者が駆け込んできた。胸に、灯芯都の合議会の紋章がある。",
                },
                {
                  type: "message",
                  text: "灯りの相談所の皆さまですね。合議会代表・エドレアが、あなた方にお会いしたいと申しております。",
                  speaker: "使者",
                },
                {
                  type: "message",
                  text: "……合議会の代表が、僕たちに？ 何のために……。",
                  speaker: "ユーリ",
                },
                {
                  type: "message",
                  text: "詳しくは、灯芯都でお伝えするとのことです。どうか、お越しください。",
                  speaker: "使者",
                },
                { type: "setFlag", flag: "chapter4_reported", value: true },
              ],
              else: narrowTrailCommands(),
            },
          ],
          else: [
            { type: "message", text: "旅の調査員かね。私は隊商組合の長だ。", speaker: "組合長" },
            {
              type: "message",
              text: "近ごろ、隊商同士が「あいつらが抜け荷をしている」と疑い合っていてな。組合が割れかけている。",
              speaker: "組合長",
            },
            {
              type: "message",
              text: "だが、抜け荷の荷は本物だ。誰かが、隊商の荷にこっそり別の荷を混ぜている。",
              speaker: "組合長",
            },
            {
              type: "choice",
              text: "野営地の荷馬車列を調べますか？",
              options: [
                {
                  label: "調べます",
                  commands: [
                    { type: "setFlag", flag: "chapter4_quest_accepted", value: true },
                    { type: "message", text: "任せてください。", speaker: "ユーリ" },
                    { type: "message", text: "頼もしいな。だが野営地は広い。先に商人とラクダ番、それに水売りの話を聞いてくれ。", speaker: "組合長" },
                  ],
                },
                {
                  label: "少し考えます",
                  commands: [{ type: "message", text: "決まったら、また声をかけてくれ。", speaker: "組合長" }],
                },
              ],
            },
          ],
        },
      ],
    },
  ];
}

/** ラクダ番。水札の段階のあいだは、夜の水袋の話をする。 */
function camelKeeperCommands(): EventCommand[] {
  const usual = investigateCommands({
    ...GATHER,
    flag: "chapter4_ask_camel",
    speaker: "ラクダ番",
    idle: "ラクダは正直だよ。重けりゃ座りこむし、軽けりゃすぐ歩く。",
    after: "荷の重さが帳面どおりに戻った。ラクダも機嫌がいいや。",
    settled: { flag: "chapter4_trail_narrowed", text: "ラクダのことは話したとおりさ。道中、気をつけてな。" },
    found: [
      { type: "message", text: "このごろ、帳面より重い荷を背負わされるラクダがいる。どれも野営地を通る隊だ。", speaker: "ラクダ番" },
      { type: "message", text: "ところが町に着くころには、ちょうど帳面どおりの重さになってるのさ。", speaker: "ラクダ番" },
      { type: "message", text: "（荷の一部は、野営地で下ろされている）" },
    ],
  });
  return [
    {
      type: "if",
      flag: "chapter4_water_solved",
      equals: true,
      then: jingleKeeperCommands(usual),
      else: [{ type: "if", flag: "chapter4_water_started", equals: true, then: CAMEL_WITNESS_COMMANDS, else: usual }],
    },
  ];
}

/** 水札のあとの「消えたラクダの鈴」で、ラクダ番が考える。段階の外では、いつもの話をする。 */
function jingleKeeperCommands(usual: EventCommand[]): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter4_jingle_solved",
      equals: true,
      then: usual,
      else: [
        {
          type: "if",
          flag: "chapter4_yugami_defeated",
          equals: true,
          then: usual,
          else: [{ type: "if", flag: "chapter4_jingle_started", equals: true, then: jingleReadyCommands(), else: usual }],
        },
      ],
    },
  ];
}

/** 水札のあとの組合長。この段階ができる前に、野営地を調べ終えていたセーブは飛ばす。 */
function jingleGuildCommands(remind: EventCommand): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter4_jingle_solved",
      equals: true,
      then: [remind],
      else: [
        {
          type: "if",
          flag: "chapter4_wagon_found",
          equals: true,
          then: [remind],
          else: [
            {
              type: "if",
              flag: "chapter4_jingle_started",
              equals: true,
              then: [{ type: "message", text: "鈴の件は、ラクダ番が調べている。オアシスのそばにいるぞ。", speaker: "組合長" }],
              else: JINGLE_START_COMMANDS,
            },
          ],
        },
      ],
    },
  ];
}

function merchantCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter4_sailcar_obtained",
      equals: true,
      then: [{ type: "message", text: "帆走車かい。風をつかまえるコツは、帆を欲張らないことさ。", speaker: "商人" }],
      else: investigateCommands({
        ...GATHER,
        flag: "chapter4_ask_merchant",
        speaker: "商人",
        idle: "いらっしゃい！ 砂漠の香辛料に、干した果物、なんでもあるよ。……ただ最近、荷の数が帳面と合わなくてねえ。",
        after: "帳面の数が、やっと合うようになったよ。ありがとうね。",
        settled: { flag: "chapter4_trail_narrowed", text: "帳面の話は、さっきのとおりだよ。頼りにしてるね。" },
        found: [
          { type: "message", text: "帳面の数は合ってるのに、木箱の中身が足りないことがあるんだよ。", speaker: "商人" },
          { type: "message", text: "どの隊も、町に入る前の晩は南の野営地に泊まる。封の印は、朝もそのままなんだがねえ。", speaker: "商人" },
          { type: "message", text: "（封の印がそのままなら、印のほうが怪しい）" },
        ],
      }),
    },
  ];
}

/** 3人の話を聞いたあと、荷がどこで入れ替わるかを考える。まちがえても、レトが正して先へ進める。 */
function narrowTrailCommands(): EventCommand[] {
  const remind: EventCommand = { type: "message", text: "調査は、南の野営地の荷馬車列から頼む。あそこの帳面に、答えがあるはずだ。", speaker: "組合長" };
  const narrowed: EventCommand[] = [{ type: "setFlag", flag: "chapter4_trail_narrowed", value: true }, ...WATER_START_COMMANDS];
  const option = (label: string, text: string, speaker: string) => ({
    label,
    commands: [{ type: "message" as const, text, speaker }, ...narrowed],
  });
  const deduce: EventCommand[] = [
    { type: "message", text: "町の者から話は聞けたようだな。荷は、どこで入れ替わっていると思う？", speaker: "組合長" },
    {
      type: "choice",
      text: "抜け荷は、どこで混ぜられている？",
      options: [
        option("町の市場", "市場に着くころには、重さは帳面どおりだったわ。その前よ。野営地ね。", "ガイド"),
        option("砂漠の道の上", "歩きながら木箱は開けられないわ。隊が止まる場所……野営地よ。", "ガイド"),
        option("夜の野営地", "泊まった晩に荷が下ろされ、地下の道から運び出されている。そう考えると、つじつまが合います。", "ユーリ"),
      ],
    },
  ];
  return [
    {
      type: "if",
      flag: "chapter4_trail_narrowed",
      equals: true,
      // 水札の段階（7-14f）。考えたあとの古いセーブは、ここから始まる。
      then: [
        {
          type: "if",
          flag: "chapter4_water_solved",
          equals: true,
          then: jingleGuildCommands(remind),
          else: [
            {
              type: "if",
              flag: "chapter4_water_started",
              equals: true,
              then: [{ type: "message", text: "水番の話を片づけてやってくれ。オアシスの南にいる。", speaker: "組合長" }],
              else: WATER_START_COMMANDS,
            },
          ],
        },
      ],
      else: whenAllFound(
        [
          { flag: "chapter4_ask_merchant", hint: "まずは市場の商人に話を聞いてくれ。荷の数に一番くわしい。" },
          { flag: "chapter4_ask_camel", hint: "オアシスのそばのラクダ番にも聞いてくれ。荷の重さが分かる男だ。" },
          { flag: "chapter4_ask_water", hint: "大通りの南の水売りにも聞いてくれ。あいつは夜に出歩く。" },
        ],
        "組合長",
        deduce,
      ),
    },
  ];
}

function informantCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter4_rumor_heard",
      equals: true,
      then: [{ type: "message", text: "噂は噂さ。信じるも信じないも、あんたたち次第だよ。", speaker: "情報屋" }],
      else: [
        { type: "message", text: "おっと、灯りの相談所の人かい。耳寄りな話がある。銭はいらないよ。", speaker: "情報屋" },
        {
          type: "message",
          text: "隊商の抜け荷を仕切ってる男の後ろに、もっと上の依頼主がいる、って噂だ。それも、灯芯都の合議会に近い人物らしい。",
          speaker: "情報屋",
        },
        { type: "message", text: "合議会の……？ まさか。", speaker: "レト" },
        { type: "message", text: "あくまで噂だよ。名前までは、わたしの耳にも入らない。", speaker: "情報屋" },
        { type: "setFlag", flag: "chapter4_rumor_heard", value: true },
      ],
    },
  ];
}

function wagonCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter4_wagon_found",
      equals: true,
      then: [{ type: "message", text: "荷馬車の帳面は、預かった。組合長に見せよう。" }],
      else: [
        { type: "message", text: "野営地の荷馬車の底に、二重の板が仕込まれている。中から、灯り石の木箱が出てきた。" },
        { type: "message", text: "帳面には、組合の印が押してあります。でも、この印……少し歪んでいませんか？", speaker: "ミナ" },
        { type: "message", text: "偽の印だ。隊商のせいにして、荷を流している者がいる。", speaker: "ユーリ" },
        { type: "message", text: "荷を引きずった跡が、荷馬車の裏の、砂に埋もれた石の戸へ続いている。", speaker: "レト" },
        { type: "setFlag", flag: "chapter4_wagon_found", value: true },
      ],
    },
  ];
}

function dorunCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter4_yugami_defeated",
      equals: true,
      then: [{ type: "message", text: "男の姿はもうない。積もった砂の上に、足跡だけが残っている。" }],
      else: [
        {
          type: "if",
          flag: "chapter4_wagon_found",
          equals: true,
          then: [
            { type: "message", text: "「おや、荷馬車の底を見つけましたか。さすがですね」――ドルンが、積み上げた荷の陰から現れた。" },
            { type: "message", text: "また君か！ 今度は何を企んでいる！", speaker: "レト" },
            {
              type: "message",
              text: "隊商の荷に別の荷を混ぜる。簡単な仕事ですよ。私は、頼まれた仕事をこなしているだけです。",
              speaker: "ドルン",
            },
            { type: "message", text: "頼まれた……？ 誰に頼まれた！", speaker: "ユーリ" },
            {
              type: "message",
              text: "それは言えません。ただ、私の上にも、さらに上の方がいる。とだけ申し上げておきましょう。",
              speaker: "ドルン",
            },
            {
              type: "message",
              text: "ドルンが荷の灯り石を蹴り砕くと、砂が渦を巻いて立ち上がり、歪みの姿になった！",
            },
            { type: "setFlag", flag: "chapter4_dorun_met", value: true },
            { type: "startBattle", battleId: "sanone-yugami" },
          ],
          else: [{ type: "message", text: "灯りのそばで、見慣れない男が背を向けて座っている。今は話しかけづらい雰囲気だ。" }],
        },
      ],
    },
  ];
}
