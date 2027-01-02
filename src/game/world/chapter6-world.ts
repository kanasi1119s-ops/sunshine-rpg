import { innTalkCommands } from "./inn-talks";
import { createShimoharaFacilityData, SHIMOHARA_FACILITY_LANDMARKS } from "../map/chapter6/shimohara-facility";
import { createShimoharaFieldData, SHIMOHARA_FIELD_LANDMARKS } from "../map/chapter6/shimohara-field";
import { createShimoharaTownData, SHIMOHARA_TOWN_LANDMARKS } from "../map/chapter6/shimohara-town";
import { createShimoharaCoreData, SHIMOHARA_CORE_LANDMARKS } from "../map/chapter6/shimohara-core";
import type { TileMapData } from "../map/types";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";
import { onceFlag, say } from "./side-story";
import { behindGateCommands, investigateCommands, lampSwitchCommands, whenAllFound } from "./investigate";
import { guideLampNpcs, guideLampReadyCommands, GUIDE_LAMP_START_COMMANDS } from "./chapter6-lamps";
import { ayameSelfIntro, FOOTPRINT_START_COMMANDS, footprintNpcs, footprintReadyCommands, INNKEEPER_WITNESS_COMMANDS } from "./chapter6-footprints";

/**
 * 第6章（霜原）の世界。`docs/story/structure.md`「第6章（霜原）」・`docs/story/mystery.md`を反映。
 * 伏線 C-012（アヤメの観察者めいた態度）と C-013（ドルンの捨て台詞）を実装（roadmap 4-27）。
 * ボス「試作機の歪み」は4-28（`src/game/battle/chapter6-enemies.ts`）、専用BGMは4-29で追加予定（それまで灯里の町の曲を仮に流用）。
 * ジョブチェンジ・システムの解禁（`docs/design/jobs.md`）は、システム本体の実装後に別項目で行う。
 */
export const CHAPTER6_MAPS: Record<string, TileMapData> = {
  "shimohara-town": createShimoharaTownData(),
  "shimohara-facility": createShimoharaFacilityData(),
  "shimohara-core": createShimoharaCoreData(),
  "shimohara-field": createShimoharaFieldData(),
};

/** 雪の戦跡で、施設の扉を探す（roadmap 7-12i）。 */
const SEARCH = { quest: "chapter6_quest_accepted", defeated: "chapter6_yugami_defeated" };

/** 霜原へ到着したとき、一度だけ流す場面つなぎ（`chapter6_intro_seen` フラグで管理）。 */
export const CHAPTER6_OPENING_COMMANDS: EventCommand[] = [
  { type: "message", text: "――雪に閉ざされた北の町・霜原。" },
  {
    type: "message",
    text: "霧断崖の原本に残っていた、祖父の名。「静まりの年」に何があったのか、その痕跡が、大乱期の戦跡に眠っているという。",
  },
  {
    type: "message",
    text: "白い息を吐きながら町に入ると、雪の中に、ひとり静かに立っている人影があった。",
  },
  { type: "setFlag", flag: "chapter6_intro_seen", value: true },
];

export const CHAPTER6_NPCS: Record<string, Npc[]> = {
  "shimohara-town": [
    {
      id: "shimohara-watchman",
      tileX: SHIMOHARA_TOWN_LANDMARKS.watchman.tileX,
      tileY: SHIMOHARA_TOWN_LANDMARKS.watchman.tileY,
      color: "#6a7a8a",
      commands: watchmanCommands(),
    },
    {
      id: "shimohara-innkeeper",
      tileX: SHIMOHARA_TOWN_LANDMARKS.innkeeper.tileX,
      tileY: SHIMOHARA_TOWN_LANDMARKS.innkeeper.tileY,
      color: "#9a7a5a",
      commands: innkeeperStageCommands(),
    },
    {
      id: "shimohara-ayame",
      tileX: SHIMOHARA_TOWN_LANDMARKS.hunter.tileX,
      tileY: SHIMOHARA_TOWN_LANDMARKS.hunter.tileY,
      color: "#9a8fd0",
      spriteName: "アヤメ",
      // 仲間になったら、町には立たない（一緒に歩いている）。
      hiddenAfterFlag: "chapter6_ayame_joined",
      commands: ayameCommands(),
    },
    ...footprintNpcs(),
    ...guideLampNpcs(),
  ],
  "shimohara-field": [
    {
      id: "shimohara-trace-pipe",
      tileX: SHIMOHARA_FIELD_LANDMARKS.pipe.tileX,
      tileY: SHIMOHARA_FIELD_LANDMARKS.pipe.tileY,
      color: "#7a9ab0",
      commands: investigateCommands({
        ...SEARCH,
        flag: "chapter6_trace_pipe",
        idle: "雪が、細い筋の形にへこんでいる。",
        after: "溶けていた筋は、新しい雪でうまりはじめている。",
        settled: { flag: "chapter6_door_found", text: "雪が細い筋の形にとけている。地下の扉へ続く、熱の通り道だ。" },
        found: [
          { type: "message", text: "雪が、細い筋の形に溶けている。さわると、地面がほんのり温かい。" },
          { type: "message", text: "地下に熱い管が通っているんだわ。筋は、北へ向かって太くなってる。", speaker: "ガイド" },
        ],
      }),
    },
    {
      id: "shimohara-tablet-post",
      tileX: SHIMOHARA_FIELD_LANDMARKS.post.tileX,
      tileY: SHIMOHARA_FIELD_LANDMARKS.post.tileY,
      color: "#8a7a5a",
      commands: investigateCommands({
        ...SEARCH,
        flag: "chapter6_trace_post",
        idle: "古い標柱が、雪から頭を出している。",
        after: "古い標柱は、今も北をさしている。",
        settled: { flag: "chapter6_door_found", text: "古い標柱が、二本の壁の間の扉を教えてくれた。" },
        found: [
          { type: "message", text: "大乱期の軍の標柱だ。雪をはらうと、刻まれた文字が出てきた。「北の壕、二本の壁の間」。" },
          { type: "message", text: "軍が使った穴があるってことだ。二本の壁……北の奥に立ってる、あれか。", speaker: "オルカ" },
        ],
      }),
    },
    {
      id: "shimohara-trace-steps",
      tileX: SHIMOHARA_FIELD_LANDMARKS.steps.tileX,
      tileY: SHIMOHARA_FIELD_LANDMARKS.steps.tileY,
      color: "#9aa8b8",
      commands: investigateCommands({
        ...SEARCH,
        flag: "chapter6_trace_steps",
        idle: "雪の上に、足跡のようなくぼみがある。",
        after: "足跡は、もう雪に消えている。",
        settled: { flag: "chapter6_door_found", text: "扉のほうへ続く足跡が、まだ少し残っている。" },
        found: [
          { type: "message", text: "深い靴の跡が、北へ続いている。行きの跡と帰りの跡が、何度も重なっている。" },
          { type: "message", text: "迷った跡がありません。扉の場所を、よく知っている人ですね。", speaker: "ミナ" },
        ],
      }),
    },
    {
      id: "shimohara-mound",
      tileX: SHIMOHARA_FIELD_LANDMARKS.mound.tileX,
      tileY: SHIMOHARA_FIELD_LANDMARKS.mound.tileY,
      color: "#d0dce8",
      commands: moundCommands(),
    },
    {
      id: "shimohara-field-chest",
      tileX: SHIMOHARA_FIELD_LANDMARKS.chest.tileX,
      tileY: SHIMOHARA_FIELD_LANDMARKS.chest.tileY,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter6_field_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の軍用の箱だ。" }],
          else: [
            { type: "message", text: "崩れた壁のかげに、軍用の箱が凍りついている。中には、灯貨の袋があった。" },
            { type: "message", text: "360灯貨を手に入れた。" },
            { type: "giveGold", amount: 360 },
            { type: "setFlag", flag: "chapter6_field_chest_opened", value: true },
          ],
        },
      ],
    },
  ],
  "shimohara-facility": [
    {
      id: "shimohara-log",
      tileX: SHIMOHARA_FACILITY_LANDMARKS.log.tileX,
      tileY: SHIMOHARA_FACILITY_LANDMARKS.log.tileY,
      color: "#b8a878",
      commands: logCommands(),
    },
    {
      id: "shimohara-panel",
      tileX: SHIMOHARA_FACILITY_LANDMARKS.panel.tileX,
      tileY: SHIMOHARA_FACILITY_LANDMARKS.panel.tileY,
      color: "#6a8a9a",
      commands: panelCommands(),
    },
  ],
  "shimohara-core": coreNpcs(),
};

/**
 * 戦跡の施設の床下の動力室（roadmap 7-12t）。三つのてこで、三つの灯をすべてともす。
 * 仮: セリフと絵は簡易。
 */
function coreNpcs(): Npc[] {
  const L = SHIMOHARA_CORE_LANDMARKS;
  const lamps = [
    { flag: "chapter6_lamp_red", name: "赤" },
    { flag: "chapter6_lamp_blue", name: "青" },
    { flag: "chapter6_lamp_white", name: "白" },
  ];
  const lever = (id: string, at: { tileX: number; tileY: number }, label: string, toggles: string[]): Npc => ({
    id,
    ...at,
    color: "#9a8a6a",
    commands: lampSwitchCommands({
      lamps,
      toggles,
      solvedFlag: "chapter6_lamps_open",
      pull: `${label}のてこを引いた。`,
      done: "三つの灯はともったままだ。このままにしておこう。",
      success: [{ type: "message", text: "三つの灯がそろった！　凍りついた防寒の扉が、きしみながら上がっていく。" }],
    }),
  });
  return [
    {
      id: "shimohara-core-record",
      ...L.note,
      color: "#b8a878",
      commands: [
        { type: "message", text: "見張りの覚え書きだ。「一番は赤と青、二番は青と白、三番は白だけにつながる。引くたびに入れ替わる」" },
      ],
    },
    {
      id: "shimohara-core-mural",
      ...L.mural,
      color: "#7a6a5a",
      commands: [{ type: "message", text: "壁の札に「赤・青・白、三つそろって扉は上がる」とある。" }],
    },
    lever("shimohara-lever-one-console", L.leverOne, "一番", ["chapter6_lamp_red", "chapter6_lamp_blue"]),
    lever("shimohara-lever-three-console", L.leverThree, "三番", ["chapter6_lamp_white"]),
    lever("shimohara-lever-two-console", L.leverTwo, "二番", ["chapter6_lamp_blue", "chapter6_lamp_white"]),
    {
      id: "shimohara-core-chest",
      ...L.chest,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter6_core_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の部品箱だ。" }],
          else: [
            { type: "message", text: "部品箱の底に、灯貨の袋が押しこまれていた。" },
            { type: "message", text: "260灯貨を手に入れた。" },
            { type: "giveGold", amount: 260 },
            { type: "setFlag", flag: "chapter6_core_chest_opened", value: true },
          ],
        },
      ],
    },
    {
      id: "shimohara-dorun",
      ...L.dorun,
      color: "#5a3a6a",
      spriteName: "ドルン",
      presence: { until: "chapter6_dorun_farewell", trace: "scorch" },
      commands: behindGateCommands({
        openFlag: "chapter6_lamps_open",
        defeated: "chapter6_yugami_defeated",
        message: "黒い外套の背中は、下りた防寒の扉の向こうだ。広間の三つのてこが、扉につながっているらしい。",
        commands: dorunCommands(),
      }),
    },
  ];
}

/** 3つの痕跡がそろったら、扉の場所を考える。まちがえても、仲間が正して先へ進める。 */
function moundCommands(): EventCommand[] {
  const open: EventCommand[] = [
    { type: "message", text: "二本の壁の間の雪をかき分けると、鉄の扉が現れた。北の端から、施設へ入れる。" },
    { type: "setFlag", flag: "chapter6_door_found", value: true },
  ];
  const option = (label: string, text: string, speaker: string) => ({
    label,
    commands: [{ type: "message" as const, text, speaker }, ...open],
  });
  return [
    {
      type: "if",
      flag: "chapter6_door_found",
      equals: true,
      then: [{ type: "message", text: "雪をかき分けた跡の奥に、鉄の扉がある。" }],
      else: investigateCommands({
        ...SEARCH,
        flag: "chapter6_mound_seen",
        idle: "大きな雪の吹きだまりがある。",
        after: "雪の吹きだまりの奥は、静まり返っている。",
        settled: { flag: "chapter6_door_found", text: "雪をかき分けた跡の奥に、鉄の扉がある。" },
        found: whenAllFound(
          [
            { flag: "chapter6_trace_pipe", hint: "扉を探す手がかりが足りない。西の、雪が筋のように溶けた所を調べよう。" },
            { flag: "chapter6_trace_post", hint: "東に、古い標柱が見えた。何か書いてあるかもしれない。" },
            { flag: "chapter6_trace_steps", hint: "まん中あたりの崩れた防壁の向こうに、足跡があった。どこへ続くか確かめよう。" },
          ],
          "レト",
          [
            {
              type: "choice",
              text: "施設の扉は、どこに隠れている？",
              options: [
                option("足跡がいちばん乱れた所", "乱れているのは行き帰りが重なったからだ。跡の「先」を見よう。標柱の言う、二本の壁の間だ。", "レト"),
                option("二本の壁の間の吹きだまり", "熱の筋も、足跡も、標柱の言葉も、ぜんぶここを指してる。掘ってみよう！", "ユーリ"),
                option("標柱の真下", "標柱は道しるべよ。書いてあるのは「二本の壁の間」。北の奥だわ。", "ガイド"),
              ],
            },
          ],
        ),
      }),
    },
  ];
}

function watchmanCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter6_reported",
      equals: true,
      then: onceFlag("chapter9_cleared", [
        say("番所の守り", "雪の下の施設は、都の人が調べていきました。番所の封は、これからも私が見張ります。"),
      ], [say("番所の守り", "施設の入口は、番所で封をしました。雪がやめば、また静かな町に戻るでしょう。")]),
      else: [
        {
          type: "if",
          flag: "chapter6_quest_accepted",
          equals: true,
          then: [
            {
              type: "if",
              flag: "chapter6_yugami_defeated",
              equals: true,
              then: [
                {
                  type: "message",
                  text: "地下の光が消えたのですね。あの施設が、そんな恐ろしいものだったとは……。",
                  speaker: "番所の守り",
                },
                {
                  type: "message",
                  text: "戦跡の下に何かがあると、先代からは聞いていました。けれど中身までは、誰も知らなかった。",
                  speaker: "番所の守り",
                },
                { type: "setFlag", flag: "chapter6_reported", value: true },
              ],
              else: stepsStageCommands(),
            },
          ],
          else: [
            { type: "message", text: "灯りの相談所の方ですね。霜原の番所を預かっています。", speaker: "番所の守り" },
            {
              type: "message",
              text: "ひと月前から、北の戦跡の雪の下に、地下への入口が現れました。青白い光が漏れ、近づいた猟師が体調を崩しています。",
              speaker: "番所の守り",
            },
            {
              type: "choice",
              text: "地下の施設を調べますか？",
              options: [
                {
                  label: "調べます",
                  commands: [
                    { type: "setFlag", flag: "chapter6_quest_accepted", value: true },
                    { type: "message", text: "任せてください。", speaker: "ユーリ" },
                    { type: "message", text: "ありがとうございます。どうか、お気をつけて。", speaker: "番所の守り" },
                    ...FOOTPRINT_START_COMMANDS,
                  ],
                },
                {
                  label: "少し考えます",
                  commands: [{ type: "message", text: "お待ちしています。", speaker: "番所の守り" }],
                },
              ],
            },
          ],
        },
      ],
    },
  ];
}

/** 番所の守り。依頼のあと、片道の足あと（7-14h）を片づけてから戦跡の話をする。 */
function stepsStageCommands(): EventCommand[] {
  const remind: EventCommand[] = [
    {
      type: "message",
      text: "町の北、古い柵の先の戦跡です。夜ごと青白い光が漏れますが、扉は雪に埋もれています。残った跡を手がかりに探してください。",
      speaker: "番所の守り",
    },
  ];
  return [
    {
      type: "if",
      flag: "chapter6_steps_solved",
      equals: true,
      then: guideLampStageCommands(remind),
      else: [{ type: "if", flag: "chapter6_steps_started", equals: true, then: footprintReadyCommands(), else: FOOTPRINT_START_COMMANDS }],
    },
  ];
}

/** 足あとのあとの「消えた道しるべの灯」。この段階ができる前に、戦跡を調べていたセーブは飛ばす。 */
function guideLampStageCommands(remind: EventCommand[]): EventCommand[] {
  const skip = [
    "chapter6_guide_solved",
    "chapter6_trace_pipe",
    "chapter6_trace_post",
    "chapter6_trace_steps",
    "chapter6_mound_seen",
    "chapter6_door_found",
  ];
  return skip.reduceRight<EventCommand[]>(
    (rest, flag) => [{ type: "if", flag, equals: true, then: remind, else: rest }],
    [{ type: "if", flag: "chapter6_guide_started", equals: true, then: guideLampReadyCommands(), else: GUIDE_LAMP_START_COMMANDS }],
  );
}

/** 宿屋の主人。足あとの段階のあいだは、夜の裏口の話をする。 */
function innkeeperStageCommands(): EventCommand[] {
  const usual = innTalkCommands(6, innkeeperCommands());
  return [
    {
      type: "if",
      flag: "chapter6_steps_solved",
      equals: true,
      then: usual,
      else: [{ type: "if", flag: "chapter6_steps_started", equals: true, then: INNKEEPER_WITNESS_COMMANDS, else: usual }],
    },
  ];
}

function innkeeperCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter6_reported",
      equals: true,
      then: [{ type: "message", text: "温かいスープでも飲んでいってください。今夜は、ゆっくり眠れそうです。", speaker: "宿屋の主人" }],
      else: [
        { type: "message", text: "ここは戦跡のそばの宿です。昔から、雪の下で何かが唸る夜があると言われていましてね。", speaker: "宿屋の主人" },
        { type: "message", text: "大乱期の兵器の名残だと、年寄りたちは言いますが……。", speaker: "宿屋の主人" },
      ],
    },
  ];
}

function ayameCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter6_ayame_joined",
      equals: true,
      then: [{ type: "message", text: "……行きましょう。", speaker: "アヤメ" }],
      else: [
        {
          type: "if",
          flag: "chapter6_reported",
          equals: true,
          then: [
            ayameSelfIntro("霜原で案内人をしています、アヤメです。少し、お時間をください。"),
            {
              type: "message",
              text: "施設の中で、あなた方が戦うのを見ていました。ひとつ、打ち明けなければならないことがあります。",
              speaker: "アヤメ",
            },
            {
              type: "message",
              text: "わたしの祖父は、「静まりの年」に職を追われ、姿を消した三人のうちの一人です。",
              speaker: "アヤメ",
            },
            {
              type: "message",
              text: "だから、あなた方に近づきました。霧断崖の原本を見つけた人たちなら、真相に届くと思ったから。……ただの案内人、というのは嘘です。",
              speaker: "アヤメ",
            },
            {
              type: "message",
              text: "わたしが調べていた相手は、合議会の内側にいます。名を言うのは、証拠が揃ってから。今はまだ、それだけしか。",
              speaker: "アヤメ",
            },
            { type: "message", text: "それなら、うちの祖父も、同じ三人の一人です。……目的は、同じですね。", speaker: "ユーリ" },
            { type: "setFlag", flag: "chapter6_ayame_confessed", value: true },
            // 追いついて加わったあとに話しかけた場合は、誘いの選択肢を出さない。
            {
              type: "if",
              flag: "chapter6_ayame_joined",
              equals: true,
              then: [],
              else: [
                {
                  type: "choice",
                  text: "アヤメの申し出にどう答える？",
                  options: [
                    {
                      label: "一緒に来てほしい",
                      commands: [
                        { type: "message", text: "……ありがとう。調べる相手ではなく、仲間として、お供します。", speaker: "アヤメ" },
                        { type: "setFlag", flag: "chapter6_ayame_joined", value: true },
                      ],
                    },
                    {
                      label: "少し考えさせてほしい",
                      commands: [{ type: "message", text: "分かりました。気持ちが決まったら、声をかけてください。", speaker: "アヤメ" }],
                    },
                  ],
                },
              ],
            },
          ],
          else: [
            {
              type: "if",
              flag: "chapter6_quest_accepted",
              equals: true,
              then: [
                ayameSelfIntro("……灯りの相談所の方ですね。霜原の案内人、アヤメです。"),
                {
                  type: "message",
                  text: "北の施設なら、案内します。ただ、わたしはただの案内人です。戦いの矢面には立ちません。",
                  speaker: "アヤメ",
                },
              ],
              else: [
                { type: "message", text: "……灯りの相談所の方ですね。霜原の案内人、アヤメです。", speaker: "アヤメ" },
                {
                  type: "message",
                  text: "この町のことなら何でも。ただし、あなた方の事情には、深入りしません。",
                  speaker: "アヤメ",
                },
                { type: "message", text: "（表情がほとんど動かない。まるで、こちらを観察しているようだ）", speaker: "ミナ" },
                { type: "setFlag", flag: "chapter6_ayame_met", value: true },
              ],
            },
          ],
        },
      ],
    },
  ];
}

function logCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter6_log_found",
      equals: true,
      then: [{ type: "message", text: "試作機の運用記録。「静まりの年」の日付と、責任者の署名の欄が、黒く塗りつぶされている。" }],
      else: [
        { type: "message", text: "壁ぎわの棚に、凍りついた運用記録が残っていた。" },
        {
          type: "message",
          text: "「灯り石の暴走を人為的に起こす、発生装置の試作一号機。静まりの年の前年、試験運用を開始」……。",
          speaker: "レト",
        },
        { type: "message", text: "歪みは、ここで「作られた」んですね。……自然に起きたものではありませんでした。", speaker: "ミナ" },
        { type: "message", text: "続きに「本体は床下の動力室に置く」とある。装置の裏の床板が、開いたままだ。下りてみよう。", speaker: "レト" },
        { type: "setFlag", flag: "chapter6_log_found", value: true },
      ],
    },
  ];
}

function panelCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter6_yugami_defeated",
      equals: true,
      then: [{ type: "message", text: "操作盤の光は消え、静まり返っている。" }],
      else: [
        { type: "message", text: "操作盤が、いまも青白く点滅している。誰かが最近まで触れていたようだ。" },
        { type: "message", text: "指示の記録がある。……送り先は「灯芯都」。他の施設と同じ宛先だ。", speaker: "レト" },
      ],
    },
  ];
}

function dorunCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter6_yugami_defeated",
      equals: true,
      then: [
        {
          type: "if",
          flag: "chapter6_dorun_farewell",
          equals: true,
          then: [{ type: "message", text: "ドルンの姿はない。床に、砕けた灯り石が散っているだけだ。" }],
          else: [
            {
              type: "message",
              text: "ドルンは肩で息をしながら、壊れた装置にもたれかかっている。",
            },
            { type: "message", text: "……ここまでですか。あなた方は、思ったより厄介だ。", speaker: "ドルン" },
            { type: "message", text: "これ以上は、あの方の領分だ。私の出る幕じゃない。", speaker: "ドルン" },
            { type: "message", text: "待て！ 「あの方」って、誰のことだ！", speaker: "ユーリ" },
            { type: "message", text: "ドルンは灯り石を砕き、白い光の中に姿を消した。" },
            { type: "setFlag", flag: "chapter6_dorun_farewell", value: true },
          ],
        },
      ],
      else: [
        {
          type: "if",
          flag: "chapter6_log_found",
          equals: true,
          then: [
            { type: "message", text: "「おや、あなたたちでしたか。ちょうどいい、少し道を空けてもらえますか」――ドルンが装置の前で振り向いた。" },
            { type: "message", text: "ドルン！ この装置は、お前が動かしていたのか！", speaker: "ユーリ" },
            {
              type: "message",
              text: "動かしていた？ 少し違いますね。私は「整備」を任されているだけです。壊れかけの試作機を、もう一度だけ。",
              speaker: "ドルン",
            },
            {
              type: "message",
              text: "ドルンが装置に灯り石を投げ込むと、青白い光が渦を巻き、歪みの姿になった！",
            },
            { type: "setFlag", flag: "chapter6_dorun_met", value: true },
            { type: "startBattle", battleId: "shimohara-yugami" },
          ],
          else: [{ type: "message", text: "奥の装置の前に、黒い外套の男が立っている。まずは周りの記録を調べてからのほうがよさそうだ。" }],
        },
      ],
    },
  ];
}
