import { createKiriArchiveData, KIRI_ARCHIVE_LANDMARKS } from "../map/chapter5/kiri-archive";
import { createKiriTownData, KIRI_TOWN_LANDMARKS } from "../map/chapter5/kiri-town";
import { createKiriVaultData, KIRI_VAULT_LANDMARKS } from "../map/chapter5/kiri-vault";
import { createKiriSteleData, KIRI_STELE_LANDMARKS } from "../map/chapter5/kiri-stele";
import type { TileMapData } from "../map/types";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";
import { behindGateCommands, dialSwitchCommands, investigateCommands, whenAllFound } from "./investigate";
import { knifeNpcs, knifeReadyCommands, KNIFE_START_COMMANDS } from "./chapter5-knife";
import { BELL_START_COMMANDS, bellNpcs, bellReadyCommands, RINGER_WITNESS_COMMANDS } from "./chapter5-bell";

/**
 * 第5章（霧断崖）の世界。`docs/story/structure.md`「第5章（霧断崖）」・`docs/story/mystery.md`を反映。
 * 伏線 C-010（静まりの年に要人が失脚・失踪した記録）と C-011（記録の中のユーリの祖父の名）を実装（roadmap 4-22）。
 * 敵データ・バランスは4-23、専用BGMは`src/audio/catalog.ts`（town-kiri・archive・boss-kiri）。
 */
export const CHAPTER5_MAPS: Record<string, TileMapData> = {
  "kiri-town": createKiriTownData(),
  "kiri-archive": createKiriArchiveData(),
  "kiri-vault": createKiriVaultData(),
  "kiri-stele": createKiriSteleData(),
};

/** 霧断崖へ到着したとき、一度だけ流す場面つなぎ（`chapter5_intro_seen` フラグで管理）。 */
export const CHAPTER5_OPENING_COMMANDS: EventCommand[] = [
  { type: "message", text: "――断崖に張り付く、霧の古都・霧断崖。" },
  {
    type: "message",
    text: "砂音で聞いた「合議会に近い誰か」の噂。その手がかりと、紙切れの「静まりの年」の意味を求めて、ユーリたちは環信仰の聖地を訪ねた。",
  },
  {
    type: "message",
    text: "町は深い霧に包まれている。巡礼者たちは声をひそめ、しきりに聖堂のほうを気にしている。",
  },
  { type: "setFlag", flag: "chapter5_intro_seen", value: true },
];

/** 記録の間へ入る前に、町の3人に話を聞く（roadmap 7-12h）。 */
const GATHER = { quest: "chapter5_quest_accepted", defeated: "chapter5_yugami_defeated" };

export const CHAPTER5_NPCS: Record<string, Npc[]> = {
  "kiri-town": [
    {
      id: "kiri-priest",
      tileX: KIRI_TOWN_LANDMARKS.priest.tileX,
      tileY: KIRI_TOWN_LANDMARKS.priest.tileY,
      color: "#d8d0b8",
      commands: priestCommands(),
    },
    {
      id: "kiri-pilgrim",
      tileX: KIRI_TOWN_LANDMARKS.pilgrim.tileX,
      tileY: KIRI_TOWN_LANDMARKS.pilgrim.tileY,
      color: "#7a8aa0",
      commands: pilgrimCommands(),
    },
    {
      id: "kiri-scribe",
      tileX: KIRI_TOWN_LANDMARKS.scribe.tileX,
      tileY: KIRI_TOWN_LANDMARKS.scribe.tileY,
      color: "#5a5a6a",
      commands: scribeCommands(),
    },
    {
      id: "kiri-bell-ringer",
      tileX: KIRI_TOWN_LANDMARKS.bellRinger.tileX,
      tileY: KIRI_TOWN_LANDMARKS.bellRinger.tileY,
      color: "#8a7060",
      commands: bellRingerCommands(),
    },
    ...bellNpcs(),
    ...knifeNpcs(),
  ],
  "kiri-archive": [
    {
      id: "kiri-record",
      tileX: KIRI_ARCHIVE_LANDMARKS.record.tileX,
      tileY: KIRI_ARCHIVE_LANDMARKS.record.tileY,
      color: "#c8b890",
      commands: recordCommands(),
    },
  ],
  "kiri-vault": [
    {
      id: "kiri-vault-record",
      tileX: KIRI_VAULT_LANDMARKS.desk.tileX,
      tileY: KIRI_VAULT_LANDMARKS.desk.tileY,
      color: "#c8b890",
      commands: [
        { type: "message", text: "机の上に、同じ一文を何度も書いた紙が重ねてある。古い字の癖を、まねる練習をしたようだ。" },
        { type: "message", text: "書き換えは、思いつきじゃない。時間をかけて用意していたんだ。", speaker: "レト" },
      ],
    },
    {
      id: "kiri-vault-chest",
      tileX: KIRI_VAULT_LANDMARKS.chest.tileX,
      tileY: KIRI_VAULT_LANDMARKS.chest.tileY,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter5_vault_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の文箱だ。" }],
          else: [
            { type: "message", text: "巻物の置き場に、古い文箱がある。中には、灯貨の袋がしまわれていた。" },
            { type: "message", text: "300灯貨を手に入れた。" },
            { type: "giveGold", amount: 300 },
            { type: "setFlag", flag: "chapter5_vault_chest_opened", value: true },
          ],
        },
      ],
    },
    {
      id: "kiri-ledger",
      tileX: KIRI_VAULT_LANDMARKS.ledger.tileX,
      tileY: KIRI_VAULT_LANDMARKS.ledger.tileY,
      color: "#8a6a4a",
      commands: ledgerCommands(),
    },
  ],
  "kiri-stele": steleNpcs(),
};

/**
 * 封じ書庫の下の碑の間（roadmap 7-12s）。三つの回し石を、巡礼歌の順（鐘・霧・月）に西から合わせる。
 * 仮: セリフと絵は簡易。
 */
function steleNpcs(): Npc[] {
  const L = KIRI_STELE_LANDMARKS;
  // 石ごとに、最初に正面を向いている印がちがう（`symbols[0]`）。
  const dial = (
    id: string,
    at: { tileX: number; tileY: number },
    flag: string,
    symbols: [string, string, string],
  ): Npc => ({
    id,
    ...at,
    color: "#8a9088",
    commands: dialSwitchCommands({
      flag,
      symbols,
      solvedFlag: "chapter5_dials_open",
      solution: {
        chapter5_dial_west_1: false,
        chapter5_dial_west_2: true,
        chapter5_dial_middle_1: true,
        chapter5_dial_middle_2: false,
        chapter5_dial_east_1: true,
        chapter5_dial_east_2: false,
      },
      done: "三つの印は歌の順に並んでいる。石の戸は開いたままだ。",
      success: [{ type: "message", text: "三つの石が、かちりと重い音を立てた。奥の石の戸が、ゆっくり横へ開いていく！" }],
    }),
  });
  return [
    {
      id: "kiri-stele-record",
      ...L.song,
      color: "#c8b890",
      commands: [
        { type: "message", text: "巡礼歌を写した紙だ。「鐘が鳴れば人は戸を閉め、霧が立てば道は消え、月が出れば筆は走る」" },
        { type: "message", text: "鐘で人を遠ざけて、霧にまぎれて、月明かりで書く……。書き換えの手順みたいですね。", speaker: "ミナ" },
      ],
    },
    {
      id: "kiri-stele-mural",
      ...L.mural,
      color: "#7a6a5a",
      commands: [
        { type: "message", text: "壁に文字が彫られている。「回し石は三つ。歌の起こる順に、西より東へ並べよ」" },
      ],
    },
    dial("kiri-dial-west-pedestal", L.dialWest, "chapter5_dial_west", ["霧", "月", "鐘"]),
    dial("kiri-dial-middle-pedestal", L.dialMiddle, "chapter5_dial_middle", ["鐘", "霧", "月"]),
    dial("kiri-dial-east-pedestal", L.dialEast, "chapter5_dial_east", ["霧", "月", "鐘"]),
    {
      id: "kiri-stele-chest",
      ...L.chest,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter5_stele_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の供え箱だ。" }],
          else: [
            { type: "message", text: "古い供え箱に、灯貨の袋が残っていた。" },
            { type: "message", text: "240灯貨を手に入れた。" },
            { type: "giveGold", amount: 240 },
            { type: "setFlag", flag: "chapter5_stele_chest_opened", value: true },
          ],
        },
      ],
    },
    {
      id: "kiri-keeper",
      ...L.keeper,
      color: "#3a3a4a",
      // 歪みを倒すと男は姿を消す。床に、砕けた灯り石が残る。
      presence: { until: "chapter5_yugami_defeated", trace: "rock" },
      commands: behindGateCommands({
        openFlag: "chapter5_dials_open",
        defeated: "chapter5_yugami_defeated",
        message: "黒いローブの影は、閉じた石の戸の向こうだ。広間の回し石が、戸を動かすしかけらしい。",
        commands: keeperCommands(),
      }),
    },
  ];
}

function priestCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter5_reported",
      equals: true,
      then: [
        {
          type: "message",
          text: "環の教えは、人を怖がらせるためのものではありません。それを取り戻せたのは、あなた方のおかげです。",
          speaker: "司祭",
        },
      ],
      else: [
        {
          type: "if",
          flag: "chapter5_quest_accepted",
          equals: true,
          then: [
            {
              type: "if",
              flag: "chapter5_yugami_defeated",
              equals: true,
              then: [
                {
                  type: "message",
                  text: "そうですか……記録の間の予言の碑文は、誰かが書き換えていたのですね。",
                  speaker: "司祭",
                },
                {
                  type: "message",
                  text: "「静まりの年」に、合議会の要人が幾人も職を追われ、消えた。その記録が、原本から抜き取られていたとは。",
                  speaker: "司祭",
                },
                {
                  type: "message",
                  text: "しかも、原本の綴りには、灯芯都の元合議会員の名が――あなたの祖父君の名が、残っていたのですね。",
                  speaker: "司祭",
                },
                { type: "message", text: "……おじいちゃんの名前が、どうして……。", speaker: "ユーリ" },
                {
                  type: "message",
                  text: "私に分かるのは、ここまでです。真実を知る者は、灯芯都にいるでしょう。どうか、気をつけて。",
                  speaker: "司祭",
                },
                { type: "setFlag", flag: "chapter5_reported", value: true },
              ],
              else: narrowHistoryCommands(),
            },
          ],
          else: [
            { type: "message", text: "ようこそ、霧断崖へ。灯りの相談所の方々とお見受けします。", speaker: "司祭" },
            {
              type: "message",
              text: "先日、聖堂の予言の碑に「霧が町を呑み、人々は灯を失う」という一節が浮かび上がりました。",
              speaker: "司祭",
            },
            {
              type: "message",
              text: "巡礼者は怯え、町を去る者も出ています。けれど、こんな一節は、私が知る限り古い記録にありません。",
              speaker: "司祭",
            },
            {
              type: "choice",
              text: "記録の間を調べますか？",
              options: [
                {
                  label: "調べます",
                  commands: [
                    { type: "setFlag", flag: "chapter5_quest_accepted", value: true },
                    { type: "message", text: "お任せください。", speaker: "ユーリ" },
                    { type: "message", text: "ありがとうございます。その前に、巡礼者と書記、鐘つきの話を聞いてみてください。", speaker: "司祭" },
                  ],
                },
                {
                  label: "少し考えます",
                  commands: [{ type: "message", text: "お気持ちが決まったら、いつでもどうぞ。", speaker: "司祭" }],
                },
              ],
            },
          ],
        },
      ],
    },
  ];
}

/** 鐘つき。鐘の段階のあいだは、夜に聞いた音の話をする。 */
function bellRingerCommands(): EventCommand[] {
  const usual = investigateCommands({
    ...GATHER,
    flag: "chapter5_ask_bell",
    speaker: "鐘つき",
    idle: "霧の日は、鐘を多めにつくんだ。道に迷う人が出ないようにな。",
    after: "町の人の顔が明るくなった。鐘の音まで、軽く聞こえるよ。",
    settled: { flag: "chapter5_history_narrowed", text: "鐘のことは、話したとおりだ。足もとに気をつけてな。" },
    found: [
      { type: "message", text: "夜の鐘をつきに出ると、記録の間に灯りがともっていることがある。", speaker: "鐘つき" },
      { type: "message", text: "朝になると誰もいない。あそこには、下の階へ続く階段があったはずだがね。", speaker: "鐘つき" },
      { type: "message", text: "（夜のうちに、記録の間で誰かが働いている）" },
    ],
  });
  return [
    {
      type: "if",
      flag: "chapter5_bell_solved",
      equals: true,
      then: usual,
      else: [{ type: "if", flag: "chapter5_bell_started", equals: true, then: RINGER_WITNESS_COMMANDS, else: usual }],
    },
  ];
}

function pilgrimCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter5_reported",
      equals: true,
      then: [{ type: "message", text: "霧が晴れたら、また巡礼を続けます。教えの道は、まだ先ですから。", speaker: "巡礼者" }],
      else: investigateCommands({
        ...GATHER,
        flag: "chapter5_ask_pilgrim",
        speaker: "巡礼者",
        idle: "予言の碑に「霧が町を呑む」と出たそうです。私はもう、帰ろうかと……。",
        after: "あの一節は、作り物だったのですね。胸のつかえが取れました。",
        settled: { flag: "chapter5_history_narrowed", text: "碑の話は、お聞かせしたとおりです。もう少し、町で様子を見ます。" },
        found: [
          { type: "message", text: "古い巡礼歌には、そんな恐ろしい一節はありません。私は子どものころから歌っています。", speaker: "巡礼者" },
          { type: "message", text: "歌にあるのは「静まりの年、鐘は黙し、人は名を呼ぶ」という一節だけです。", speaker: "巡礼者" },
          { type: "message", text: "（古い歌が伝えているのは、予言ではなく、ある年の出来事らしい）" },
        ],
      }),
    },
  ];
}

function scribeCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter5_ledger_found",
      equals: true,
      then: [{ type: "message", text: "原本と写しの綴りが合わない……。書き手の癖まで、真似ていたのですね。", speaker: "書記" }],
      else: investigateCommands({
        ...GATHER,
        flag: "chapter5_ask_scribe",
        speaker: "書記",
        idle: "私は聖堂の書記です。記録の間の書き写しも、私の役目でして。",
        after: "抜き取られた記録を、もう一度そろえ直しています。時間はかかりますが。",
        settled: { flag: "chapter5_history_narrowed", text: "私からお話しできることは、先ほどのとおりです。" },
        found: [
          { type: "message", text: "ここ数年、古い巻物の一部が「修復」の名目で、灯芯都から来た方に預けられているのです。", speaker: "書記" },
          { type: "message", text: "灯芯都から……？", speaker: "レト" },
          { type: "message", text: "戻ってきた巻物は、どれも「静まりの年」のあたりのものでした。", speaker: "書記" },
          { type: "message", text: "（書き直されたのは、静まりの年の記録らしい）" },
        ],
      }),
    },
  ];
}

/** 3人の話を聞いたあと、記録の間で何を調べるかを決める。まちがえても、レトが正して先へ進める。 */
function narrowHistoryCommands(): EventCommand[] {
  const remind: EventCommand = { type: "message", text: "調べは、北の岩壁の「記録の間」からお願いします。碑文の原本は、そこにあります。", speaker: "司祭" };
  const narrowed: EventCommand[] = [{ type: "setFlag", flag: "chapter5_history_narrowed", value: true }, ...BELL_START_COMMANDS];
  const option = (label: string, text: string, speaker: string) => ({
    label,
    commands: [{ type: "message" as const, text, speaker }, ...narrowed],
  });
  const deduce: EventCommand[] = [
    { type: "message", text: "皆の話を聞いてくださったのですね。あの一節は、どこから来たとお考えですか。", speaker: "司祭" },
    {
      type: "choice",
      text: "不吉な一節の正体は？",
      options: [
        option("本物の予言", "巡礼歌にも無いのに、急に現れた。まず疑うのは、人の手だな。", "レト"),
        option("自然に浮かんだ傷", "傷が文章になるのは出来すぎだ。「修復」に出された巻物を調べよう。", "レト"),
        option("記録の書き換え", "静まりの年の記録が、誰かに書き直されたのだと思います。写しを確かめさせてください。", "ユーリ"),
      ],
    },
  ];
  return [
    {
      type: "if",
      flag: "chapter5_history_narrowed",
      equals: true,
      // 鐘の段階（7-14g）。考えたあとの古いセーブは、ここから始まる。
      then: [
        {
          type: "if",
          flag: "chapter5_bell_solved",
          equals: true,
          then: knifeStageCommands(remind),
          else: [{ type: "if", flag: "chapter5_bell_started", equals: true, then: bellReadyCommands(), else: BELL_START_COMMANDS }],
        },
      ],
      else: whenAllFound(
        [
          { flag: "chapter5_ask_pilgrim", hint: "まずは、宿坊の前の巡礼者の話を聞いてあげてください。" },
          { flag: "chapter5_ask_scribe", hint: "広場の書記にもお尋ねください。記録のことなら、あの者です。" },
          { flag: "chapter5_ask_bell", hint: "大通りの南の鐘つきにもお尋ねください。夜の町を知っています。" },
        ],
        "司祭",
        deduce,
      ),
    },
  ];
}

/** 鐘のあとの「消えた削り刀」。この段階ができる前に、記録の間を調べていたセーブは飛ばす。 */
function knifeStageCommands(remind: EventCommand): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter5_knife_solved",
      equals: true,
      then: [remind],
      else: [
        {
          type: "if",
          flag: "chapter5_record_found",
          equals: true,
          then: [remind],
          else: [{ type: "if", flag: "chapter5_knife_started", equals: true, then: knifeReadyCommands(), else: KNIFE_START_COMMANDS }],
        },
      ],
    },
  ];
}

function recordCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter5_record_found",
      equals: true,
      then: [{ type: "message", text: "書き換えられた碑文の写し。「静まりの年」の欄だけ、インクの色が違う。" }],
      else: [
        { type: "message", text: "閲覧机に、予言の碑文の写しが広げられている。「静まりの年」の欄に目が留まった。" },
        {
          type: "message",
          text: "この欄だけ、インクが新しい。古い文字を削って、上から書き直してある。",
          speaker: "ミナ",
        },
        {
          type: "message",
          text: "削られた跡から、元の文字がうっすら読める。「この年、合議会の要人、四名が職を退き、うち三名は行方を絶つ」……。",
          speaker: "ユーリ",
        },
        { type: "message", text: "合議会の要人が、一度に失踪した……？ それを隠したい誰かが、書き換えたんだ。", speaker: "レト" },
        { type: "message", text: "削られる前の原本は、この机の奥の階段の下に移されたのかもしれない。", speaker: "レト" },
        { type: "setFlag", flag: "chapter5_record_found", value: true },
      ],
    },
  ];
}

function ledgerCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter5_ledger_found",
      equals: true,
      then: [{ type: "message", text: "書架の奥の綴り。祖父の名が記された一枚は、預かっておこう。" }],
      else: [
        {
          type: "if",
          flag: "chapter5_record_found",
          equals: true,
          then: [
            { type: "message", text: "書架の奥に、布で包まれた古い綴りが隠されていた。書き換えられる前の、原本の一部のようだ。" },
            {
              type: "message",
              text: "失踪した三名の名が並んでいる。その一番下の名前に、ユーリの目が止まった。",
            },
            { type: "message", text: "「ソウイチ」……。おじいちゃんの名前だ。", speaker: "ユーリ" },
            {
              type: "message",
              text: "灯芯都の元合議会員が、「静まりの年」に姿を消した三人のうちの一人……。",
              speaker: "レト",
            },
            { type: "message", text: "そのとき、書架の陰で足音がした。黒いローブの影が、東の隅の階段を駆けおりていく！" },
            { type: "setFlag", flag: "chapter5_ledger_found", value: true },
          ],
          else: [{ type: "message", text: "古い綴りの棚だ。まずは、閲覧机の碑文の写しを確かめたほうがよさそうだ。" }],
        },
      ],
    },
  ];
}

function keeperCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter5_yugami_defeated",
      equals: true,
      then: [{ type: "message", text: "黒いローブの男は姿を消し、床に砕けた灯り石だけが残っている。" }],
      else: [
        {
          type: "if",
          flag: "chapter5_ledger_found",
          equals: true,
          then: [
            { type: "message", text: "「……原本を見つけてしまいましたか」――黒いローブの男が、石の碑の陰から振り向いた。" },
            {
              type: "message",
              text: "碑文を書き換えたのは、あなたですね。誰の命令で、こんなことを！",
              speaker: "ユーリ",
            },
            {
              type: "message",
              text: "私は「修復」を頼まれただけです。あるお方から、古い記録は正しい形に直すよう命じられて。",
              speaker: "写字官",
            },
            {
              type: "message",
              text: "名は申せません。ただ……そのお方は、灯芯都の高い場所におられる、とだけ。",
              speaker: "写字官",
            },
            {
              type: "message",
              text: "写字官が灯り石を握りつぶすと、碑文の文字が霧になって立ち上がり、歪みの姿になった！",
            },
            { type: "setFlag", flag: "chapter5_keeper_met", value: true },
            { type: "startBattle", battleId: "kiri-yugami" },
          ],
          else: [{ type: "message", text: "黒いローブの男が、碑の前で巻物を整理している。今は話しかけづらい雰囲気だ。" }],
        },
      ],
    },
  ];
}
