import { GUARD_WITNESS_COMMANDS, WITNESS_START_COMMANDS, witnessNpcs, witnessReadyCommands } from "./chapter8-witness";
import { createToushinLaneData, TOUSHIN_LANE_LANDMARKS } from "../map/chapter8/toushin-lane";
import { createToushinUnderData, TOUSHIN_UNDER_LANDMARKS } from "../map/chapter8/toushin-under";
import { behindGateCommands } from "./investigate";
import { createToushinHallData, TOUSHIN_HALL_LANDMARKS } from "../map/chapter8/toushin-hall";
import { createToushinTownData, TOUSHIN_TOWN_LANDMARKS } from "../map/chapter8/toushin-town";
import type { TileMapData } from "../map/types";
import type { ChoiceOption, EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第8章（灯芯都）の世界。`docs/story/structure.md`「第8章（灯芯都）」・`docs/story/mystery.md`を反映。
 * 議場裏の旧通りで隠れていたドルンを捜す（roadmap 7-12k）→ 議長の審問で集めた手がかりを突きつける推理パート（正解しなくても進む）→ エドレアの正体・動機の告白（伏線 C-016）
 * → ボス「灯芯都の番人の歪み」（4-38、`src/game/battle/chapter8-enemies.ts`）→ エドレアが虚灯宮へ去る（章の引き）。
 * 仮: 町の人のセリフは簡易、地形は単色タイル。
 */
export const CHAPTER8_MAPS: Record<string, TileMapData> = {
  "toushin-town": createToushinTownData(),
  "toushin-hall": createToushinHallData(),
  "toushin-lane": createToushinLaneData(),
  "toushin-under": createToushinUnderData(),
};

/** 灯芯都へ着いたとき、一度だけ流す場面つなぎ（`chapter8_intro_seen` フラグで管理）。 */
export const CHAPTER8_OPENING_COMMANDS: EventCommand[] = [
  { type: "message", text: "――大陸の中央、灯芯都。" },
  {
    type: "message",
    text: "白い石畳の広場の北に、合議会堂の青い扉が見える。エドレアは「広間でお待ちしています」と言った。",
  },
  {
    type: "message",
    text: "ここまでに集めた手がかりが、すべてこの街につながっている。レトもミナも、黙ってうなずいた。",
  },
  { type: "setFlag", flag: "chapter8_intro_seen", value: true },
];

export const CHAPTER8_NPCS: Record<string, Npc[]> = {
  "toushin-town": [
    {
      id: "toushin-clerk",
      tileX: TOUSHIN_TOWN_LANDMARKS.clerk.tileX,
      tileY: TOUSHIN_TOWN_LANDMARKS.clerk.tileY,
      color: "#5a6a9a",
      commands: clerkCommands(),
    },
    {
      id: "toushin-guard",
      tileX: TOUSHIN_TOWN_LANDMARKS.guard.tileX,
      tileY: TOUSHIN_TOWN_LANDMARKS.guard.tileY,
      color: "#8a8a9a",
      commands: guardStageCommands(),
    },
    {
      id: "toushin-innkeeper",
      tileX: TOUSHIN_TOWN_LANDMARKS.innkeeper.tileX,
      tileY: TOUSHIN_TOWN_LANDMARKS.innkeeper.tileY,
      color: "#9a7a5a",
      commands: toushinInnkeeperCommands(),
    },
    ...witnessNpcs(),
  ],
  "toushin-lane": [
    {
      id: "toushin-lane-vendor",
      tileX: TOUSHIN_LANE_LANDMARKS.vendor.tileX,
      tileY: TOUSHIN_LANE_LANDMARKS.vendor.tileY,
      color: "#a87a5a",
      commands: laneVendorCommands(),
    },
    {
      id: "toushin-lane-trace",
      tileX: TOUSHIN_LANE_LANDMARKS.cloak.tileX,
      tileY: TOUSHIN_LANE_LANDMARKS.cloak.tileY,
      color: "#6a5a4a",
      commands: laneClueCommands("chapter8_lane_cloak", "石畳のすみに、ほつれた布きれが落ちている。", [
        { type: "message", text: "この生地……霜原で見た、ドルンの外套と同じだ。", speaker: "レト" },
        { type: "message", text: "布は、北東の荷箱のほうへ引きずられた跡と一緒に残っている。", speaker: "オルカ" },
      ]),
    },
    {
      id: "toushin-lane-record",
      tileX: TOUSHIN_LANE_LANDMARKS.record.tileX,
      tileY: TOUSHIN_LANE_LANDMARKS.record.tileY,
      color: "#b8a878",
      commands: laneClueCommands("chapter8_lane_memo", "壁の割れ目に、小さく折った紙がはさまっている。", [
        { type: "message", text: "灯り石の調整の手順です。……書いた人は、何度も同じ行を消して、直しています。", speaker: "アヤメ" },
        { type: "message", text: "裏に走り書きがある。「議場が見える所で待つ」。", speaker: "ガイド" },
      ]),
    },
    {
      id: "toushin-lane-crate",
      tileX: TOUSHIN_LANE_LANDMARKS.hideout.tileX,
      tileY: TOUSHIN_LANE_LANDMARKS.hideout.tileY,
      color: "#9a8058",
      commands: dornCommands(),
    },
  ],
  "toushin-hall": [
    {
      id: "toushin-chair",
      tileX: TOUSHIN_HALL_LANDMARKS.chair.tileX,
      tileY: TOUSHIN_HALL_LANDMARKS.chair.tileY,
      color: "#6a5a8a",
      commands: chairCommands(),
    },
    {
      id: "toushin-edrea",
      tileX: TOUSHIN_HALL_LANDMARKS.edrea.tileX,
      tileY: TOUSHIN_HALL_LANDMARKS.edrea.tileY,
      color: "#3a4a7a",
      spriteName: "エドレア",
      hiddenAfterFlag: "chapter8_edrea_revealed",
      commands: edreaCommands(),
    },
    {
      id: "toushin-hall-clerk",
      tileX: TOUSHIN_HALL_LANDMARKS.clerk.tileX,
      tileY: TOUSHIN_HALL_LANDMARKS.clerk.tileY,
      color: "#7a7a8a",
      commands: [
        {
          type: "if",
          flag: "chapter8_reported",
          equals: true,
          then: afterClear(
            [{ type: "message", text: "「静まりの年」の記録を、書き直しています。消された名前を、ひとつずつ戻しているところです。", speaker: "書記" }],
            [{ type: "message", text: "議事録には、代表の席が空いたと記されました。……長い一日でした。", speaker: "書記" }],
          ),
          else: [{ type: "message", text: "議事録は、すべて書き留めています。どうぞ、思うところを堂々とお話しください。", speaker: "書記" }],
        },
      ],
    },
  ],
  "toushin-under": underNpcs(),
};

/**
 * 合議会堂の地下の大灯の間（roadmap 7-12v）。三体の像のうち、まことを語るのは一体だけ。鍵の台座は東。
 * 仮: セリフと絵は簡易。
 */
function underNpcs(): Npc[] {
  const L = TOUSHIN_UNDER_LANDMARKS;
  const talk = (id: string, at: { tileX: number; tileY: number }, color: string, text: string): Npc => ({
    id,
    ...at,
    color,
    commands: [{ type: "message", text }],
  });
  const pedestal = (id: string, at: { tileX: number; tileY: number }, correct: boolean): Npc => ({
    id,
    ...at,
    color: "#9a8a6a",
    commands: [
      {
        type: "if",
        flag: "chapter8_seal_open",
        equals: true,
        then: [{ type: "message", text: "石の戸は開いたままだ。" }],
        else: [
          {
            type: "choice",
            text: "この台座の灯り石を押しますか？",
            options: [
              {
                label: "押す",
                commands: correct
                  ? [
                      { type: "message", text: "灯り石が沈み、重い石の戸が横へすべっていく！" },
                      { type: "setFlag", flag: "chapter8_seal_open", value: true },
                    ]
                  : [{ type: "message", text: "灯り石は沈まない。この台座ではないようだ。" }],
              },
              { label: "やめる", commands: [] },
            ],
          },
        ],
      },
    ],
  });
  return [
    talk("toushin-under-record", L.note, "#b8a878", "古い書き付けだ。「戸の鍵は、三つの台座のひとつ。三体の番人のうち、まことを語るのは一体だけ」"),
    talk("toushin-statue-west-mural", L.statueWest, "#7a7a8a", "西の番人の像の足もとに刻まれている。「鍵は、西の台座にある」"),
    talk("toushin-statue-middle-mural", L.statueMiddle, "#7a7a8a", "中の番人の像の足もとに刻まれている。「鍵は、西の台座にはない」"),
    talk("toushin-statue-east-mural", L.statueEast, "#7a7a8a", "東の番人の像の足もとに刻まれている。「鍵は、東の台座にはない」"),
    pedestal("toushin-pedestal-west", L.pedestalWest, false),
    pedestal("toushin-pedestal-middle", L.pedestalMiddle, false),
    pedestal("toushin-pedestal-east", L.pedestalEast, true),
    {
      id: "toushin-under-chest",
      ...L.chest,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter8_under_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の文箱だ。" }],
          else: [
            { type: "message", text: "古い文箱の底に、灯貨の袋があった。" },
            { type: "message", text: "320灯貨を手に入れた。" },
            { type: "giveGold", amount: 320 },
            { type: "setFlag", flag: "chapter8_under_chest_opened", value: true },
          ],
        },
      ],
    },
    {
      id: "toushin-under-edrea",
      ...L.edrea,
      color: "#3a4a7a",
      spriteName: "エドレア",
      hiddenAfterFlag: "chapter8_edrea_fled",
      commands: behindGateCommands({
        openFlag: "chapter8_seal_open",
        defeated: "chapter8_yugami_defeated",
        message: "石の戸の向こうで、エドレアの外套が揺れている。像の言葉を読んで、鍵の台座を探そう。",
        commands: underEdreaCommands(),
      }),
    },
  ];
}

/** 旧通りの手がかり。審問の証言を引き受けてから調べられる。 */
function laneClueCommands(flag: string, found: string, talk: EventCommand[]): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter8_quest_accepted",
      equals: true,
      then: [
        {
          type: "if",
          flag,
          equals: true,
          then: [{ type: "message", text: "もう調べた。ドルンが通ったのは、まちがいなさそうだ。" }],
          else: [{ type: "message", text: found }, ...talk, { type: "setFlag", flag, value: true }],
        },
      ],
      else: [{ type: "message", text: "古い通りだ。今は、気になるものはない。" }],
    },
  ];
}

function laneVendorCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter8_reported",
      equals: true,
      then: [{ type: "message", text: "あの外套の人、裁きの場で全部話したんだってね。……今度は、温かいうちに食べさせてやりたいよ。", speaker: "屋台の女将" }],
      else: [
        {
          type: "if",
          flag: "chapter8_quest_accepted",
          equals: true,
          then: [
            { type: "message", text: "人を捜してる？ ……外套がぼろぼろの男なら、ゆうべ、パンをひとつ買っていったよ。", speaker: "屋台の女将" },
            { type: "message", text: "お代を置いて、こう言ったんだ。「明日、俺が戻らなかったら、残りは誰かにやってくれ」って。", speaker: "屋台の女将" },
            { type: "message", text: "……逃げる人の言葉ではありません。何かを決めた人の言葉です。", speaker: "ミナ" },
            { type: "setFlag", flag: "chapter8_lane_vendor", value: true },
          ],
          else: [{ type: "message", text: "焼きたてのパンはいかが。審問の日は、通りもそわそわしてるねえ。", speaker: "屋台の女将" }],
        },
      ],
    },
  ];
}

/** 荷箱の裏の隠れ場所。3つの手がかりがそろうと、ドルンが見つかる。 */
function dornCommands(): EventCommand[] {
  const talk: EventCommand[] = [
    { type: "message", text: "布きれの跡、走り書き、女将の話。……議場が見えるのは、この荷箱の裏だけだ。", speaker: "ユーリ" },
    { type: "message", text: "荷箱をどけると、ぼろぼろの外套の男が、ひざを抱えて座っていた。" },
    { type: "message", text: "……来たのか。笑いに来たんなら、早く笑え。", speaker: "ドルン" },
    { type: "message", text: "子どものころに拾われて、灯り石の扱いを仕込まれた。「平和のためだ」と言われて、信じた。……それで、あちこちの村を歪ませた。", speaker: "ドルン" },
    { type: "message", text: "麦香野の水も、硝子湖の荷も……！ 信じていたからといって、なかったことにはなりません。", speaker: "ミナ" },
    { type: "message", text: "ならない。……だから、ここから足が動かない。", speaker: "ドルン" },
    {
      type: "choice",
      text: "ドルンに、どう声をかける？",
      options: [
        {
          label: "許すためじゃなく、本当のことを残すために来てほしい",
          commands: [{ type: "message", text: "許すかどうかは、まだ決められない。でも、あなたが黙ったら、本当のことがまた消される。", speaker: "ユーリ" }],
        },
        {
          label: "祖父の時間を取り戻す手がかりがほしい",
          commands: [{ type: "message", text: "祖父は、二十年前に消えました。あなたの言葉が、そこへ続く道になるかもしれないんです。", speaker: "ユーリ" }],
        },
      ],
    },
    { type: "message", text: "わたしも、二十年待ちました。あなたを責める言葉は、裁きの場で言います。……そこまで、歩いてください。", speaker: "アヤメ" },
    { type: "message", text: "ドルンは長いあいだ黙って、それから、のろのろと立ち上がった。" },
    { type: "message", text: "……議場の後ろで聞いてる。言うべき時が来たら、出る。裏口は、開けておいた。", speaker: "ドルン" },
    { type: "setFlag", flag: "chapter8_dorn_found", value: true },
  ];
  const needAll = ["chapter8_lane_cloak", "chapter8_lane_memo", "chapter8_lane_vendor"].reduceRight<EventCommand[]>(
    (then, flag) => [
      {
        type: "if",
        flag,
        equals: true,
        then,
        else: [{ type: "message", text: "荷箱が積んである。決め手がないのに、他人の荷を崩すわけにはいかない。通りをもっと調べよう。" }],
      },
    ],
    talk,
  );
  return [
    {
      type: "if",
      flag: "chapter8_dorn_found",
      equals: true,
      then: [{ type: "message", text: "荷箱の裏は、もう空だ。パンの包み紙だけが、きれいにたたんで置いてある。" }],
      else: [
        {
          type: "if",
          flag: "chapter8_quest_accepted",
          equals: true,
          then: needAll,
          else: [{ type: "message", text: "荷箱が積んである。" }],
        },
      ],
    },
  ];
}

function guardCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter8_reported",
      equals: true,
      then: afterClear(
        [{ type: "message", text: "街もようやく落ち着いた。合議会堂の番も、前より胸を張って立てるよ。", speaker: "衛兵" }],
        [{ type: "message", text: "代表が行方をくらました。街は落ち着かないが、あなた方のおかげで、真実は明るみに出た。", speaker: "衛兵" }],
      ),
      else: [{ type: "message", text: "ここは合議会堂の前だ。審問を受ける方は、議事官に声をかけてから中へどうぞ。", speaker: "衛兵" }],
    },
  ];
}

/** 議事官。依頼のあと、証人の取り下げ（7-14j）を片づけてから審問へ送り出す。 */
function witnessStageCommands(): EventCommand[] {
  const remind: EventCommand[] = [
    { type: "message", text: "審問は合議会堂の議長席で行います。北の旧通りを抜けてお進みください。", speaker: "議事官" },
  ];
  const stage: EventCommand[] = [
    { type: "if", flag: "chapter8_witness_started", equals: true, then: witnessReadyCommands(), else: WITNESS_START_COMMANDS },
  ];
  return [
    {
      type: "if",
      flag: "chapter8_witness_solved",
      equals: true,
      then: remind,
      // ドルンを見つけた・審問が済んだ古いセーブには、段階を始めない。
      else: [
        {
          type: "if",
          flag: "chapter8_dorn_found",
          equals: true,
          then: remind,
          else: [{ type: "if", flag: "chapter8_hearing_done", equals: true, then: remind, else: stage }],
        },
      ],
    },
  ];
}

/** 衛兵。取り下げの段階のあいだは、夜の使いの話をする。 */
function guardStageCommands(): EventCommand[] {
  const usual = guardCommands();
  return [
    {
      type: "if",
      flag: "chapter8_witness_solved",
      equals: true,
      then: usual,
      else: [{ type: "if", flag: "chapter8_witness_started", equals: true, then: GUARD_WITNESS_COMMANDS, else: usual }],
    },
  ];
}

function clerkCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter8_reported",
      equals: true,
      then: afterClear(
        [{ type: "message", text: "おかえりなさい。虚灯宮の報告書は、わたしがまとめています。……長い調べものになりそうです。", speaker: "議事官" }],
        [{ type: "message", text: "議長から話は聞きました。虚灯宮……伝承の最果てへ行かれるのですね。どうか、ご無事で。", speaker: "議事官" }],
      ),
      else: [
        {
          type: "if",
          flag: "chapter8_quest_accepted",
          equals: true,
          then: witnessStageCommands(),
          else: [
            { type: "message", text: "灯りの相談所の方々ですね。エドレア代表から、お通しするよう言いつかっております。", speaker: "議事官" },
            {
              type: "message",
              text: "実は、各地の歪みの件で、合議会の中にも「代表に説明を求めるべきだ」という声が上がっています。今日はその審問の日です。",
              speaker: "議事官",
            },
            {
              type: "message",
              text: "証人として、議長の前で、これまでに見聞きしたことを話していただけませんか。",
              speaker: "議事官",
            },
            {
              type: "choice",
              text: "審問で証言しますか？",
              options: [
                {
                  label: "証言します",
                  commands: [
                    { type: "message", text: "ありがとうございます。北の青い扉の先の旧通りを抜けると、合議会堂です。……それと、あの通りで、ドルンという男を見たという話があります。", speaker: "議事官" },
                    { type: "setFlag", flag: "chapter8_quest_accepted", value: true },
                    ...WITNESS_START_COMMANDS,
                  ],
                },
                {
                  label: "もう少し準備する",
                  commands: [{ type: "message", text: "分かりました。準備ができましたら、またお声がけください。", speaker: "議事官" }],
                },
              ],
            },
          ],
        },
      ],
    },
  ];
}

/** 審問の1問。正解の選択肢は、必要な手がかりのフラグが立っているときだけ「証拠を示せた」ことになる。 */
function quizQuestion(
  text: string,
  correctLabel: string,
  requiredFlag: string,
  okFlag: string,
  hint: string,
  wrongLabels: string[],
): EventCommand {
  const wrong = (label: string): ChoiceOption => ({
    label,
    commands: [{ type: "message", text: `それを裏づける記録は、ありませんな。（${hint}）`, speaker: "議長セイラン" }],
  });
  const options: ChoiceOption[] = [
    {
      label: correctLabel,
      commands: [
        {
          type: "if",
          flag: requiredFlag,
          equals: true,
          then: [
            { type: "message", text: "議場がどよめいた。示された証拠は、たしかに筋が通っている。", speaker: "議長セイラン" },
            { type: "setFlag", flag: okFlag, value: true },
          ],
          else: [
            {
              type: "message",
              text: `その証拠は、まだ手元にない。（${hint}）`,
              speaker: "議長セイラン",
            },
          ],
        },
      ],
    },
    ...wrongLabels.map(wrong),
  ];
  // 選択肢の並びを固定（正解を先頭にしない）。正解を2番目に置く。
  const [first, ...rest] = options;
  return { type: "choice", text, options: [rest[0], first, ...rest.slice(1)] };
}

/** 本編クリア後は `cleared` の話に変える（事件が終わる前の話を残さない。roadmap 7-20bk）。 */
function afterClear(cleared: EventCommand[], before: EventCommand[]): EventCommand[] {
  return [{ type: "if", flag: "chapter9_cleared", equals: true, then: cleared, else: before }];
}

function chairVoyage(greeting: string): EventCommand[] {
  return [
    { type: "message", text: greeting, speaker: "議長セイラン" },
    {
      type: "choice",
      text: "虚灯宮へ向かいますか？",
      options: [
        {
          label: "向かう",
          commands: [
            { type: "message", text: "船の用意はできている。……どうか、ご無事で。", speaker: "議長セイラン" },
            { type: "warp", mapId: "kyotoukyu-court", tileX: 12, tileY: 13 },
          ],
        },
        { label: "まだ準備する", commands: [] },
      ],
    },
  ];
}

function toushinInnkeeperCommands(): EventCommand[] {
  const line = (text: string): EventCommand => ({ type: "message", text, speaker: "宿屋の主人" });
  return afterClear(
    [line("灯芯都へようこそ。合議会も新しい形で動きだしたそうで、街に、いつもの声が戻ってきましたよ。")],
    [
      {
        type: "if",
        flag: "chapter8_reported",
        equals: true,
        then: [line("あのエドレア様が……。お客さんに出すお茶をいれる手も、つい止まってしまいますよ。")],
        else: [
          line("灯芯都へようこそ。今日は合議会の審問があるとかで、街じゅうその話で持ちきりですよ。"),
          line("エドレア様は公正なお方だ。何があっても、きっと正しく裁いてくださる。……そう信じたいですがね。"),
        ],
      },
    ],
  );
}

function chairCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter8_reported",
      equals: true,
      then: afterClear(
        chairVoyage("虚灯宮のことは、すべて聞いた。眠っていた二人も、都で休んでいる。宮へ行くなら、船はいつでも出そう。"),
        chairVoyage("エドレアは虚灯宮へ去った。合議会は、あなた方の旅を全力で支えよう。"),
      ),
      else: [
        {
          type: "if",
          flag: "chapter8_edrea_fled",
          equals: true,
          then: [
            { type: "message", text: "代表席に、灯芯都の紋章の書き付けが残されていたと聞いた。……虚灯宮、か。", speaker: "議長セイラン" },
            {
              type: "message",
              text: "あの場所は、統暦の初めから閉ざされた伝承の地。だが、行き方は合議会の古い記録に残っている。あとはわたしが手配しよう。",
              speaker: "議長セイラン",
            },
            { type: "message", text: "ユーリ、君の祖父を取り戻してくれ。それは、合議会からの依頼でもある。", speaker: "議長セイラン" },
            { type: "message", text: "虚灯宮への道が開かれた！（次の章へ進めるようになった）" },
            { type: "setFlag", flag: "chapter8_kyotoukyu_open", value: true },
            { type: "setFlag", flag: "chapter8_reported", value: true },
          ],
          else: [
            {
              type: "if",
              flag: "chapter8_hearing_done",
              equals: true,
              then: [{ type: "message", text: "審問は続いている。エドレア代表の言葉を最後まで聞き、下へ行ったなら追ってくれ。", speaker: "議長セイラン" }],
              else: [
                {
                  type: "if",
                  flag: "chapter8_quest_accepted",
                  equals: true,
                  then: hearingCommands(),
                  else: [
                    { type: "message", text: "議長のセイランだ。審問の証人になる方は、まず広場の議事官に声をかけてほしい。", speaker: "議長セイラン" },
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

function hearingCommands(): EventCommand[] {
  return [
    { type: "message", text: "灯りの相談所の方々か。これより、各地の歪みについての審問を始める。", speaker: "議長セイラン" },
    { type: "message", text: "代表エドレアも、席についている。……では、証言を聞かせてもらおう。", speaker: "議長セイラン" },
    quizQuestion(
      "各地で起きた歪みは、いったい誰の指示で起きていたのでしょう？",
      "浮嶼の帳簿に、計画の印と代表の署名の跡があった",
      "chapter7_ledger_found",
      "chapter8_q1_ok",
      "浮嶼の隠れ拠点の帳簿を調べていれば、示せる",
      ["ドルンがひとりで企んだことだ", "各地の村人の逆恨みだ"],
    ),
    quizQuestion(
      "「静まりの年」に合議会の要人が消えたのは、なぜでしょう？",
      "記録が書き換えられ、失踪の事実が隠されていた",
      "chapter5_record_found",
      "chapter8_q2_ok",
      "霧断崖の記録の間で碑文の写しを調べていれば、示せる",
      ["大乱の再来で、自然に混乱が起きた", "灯り石が尽きて、争いになった"],
    ),
    {
      type: "if",
      flag: "chapter8_q1_ok",
      equals: true,
      then: [
        {
          type: "if",
          flag: "chapter8_q2_ok",
          equals: true,
          then: [
            { type: "message", text: "二つの証拠は、どちらも動かない。議場のだれもが、代表席のエドレアへ目を向けた。", speaker: "議長セイラン" },
            { type: "setFlag", flag: "chapter8_quiz_perfect", value: true },
          ],
          else: [{ type: "message", text: "帳簿の証拠は確かだ。だが、「静まりの年」のことは、まだ霧の中だな。", speaker: "議長セイラン" }],
        },
      ],
      else: [
        {
          type: "message",
          text: "決め手には欠けるが……。代表、あなたからも、話を聞かせてもらおうか。",
          speaker: "議長セイラン",
        },
      ],
    },
    {
      type: "message",
      text: "そのとき、傍聴席の奥から、ぼろぼろの外套の男が進み出た。ドルンだ。",
    },
    {
      type: "message",
      text: "……俺は、切り捨てられた。灯芯都からの依頼だと言ったのは、嘘じゃない。命じたのは、そこに座っている代表だ。",
      speaker: "ドルン",
    },
    { type: "message", text: "ドルンは、震える指でエドレアを指した。", speaker: undefined },
    { type: "setFlag", flag: "chapter8_hearing_done", value: true },
    { type: "message", text: "エドレアが、ゆっくりと席を立った。（代表席のエドレアに話しかけよう）" },
  ];
}

/** 議場のエドレア。正体を認めると、地下の大灯の間へ下りる（その後は姿が消える）。 */
function edreaCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter8_hearing_done",
      equals: true,
      then: [
        {
          type: "if",
          flag: "chapter8_edrea_revealed",
          equals: true,
          then: [{ type: "message", text: "代表席は空だ。奥の石段の格子が、上がったままになっている。" }],
          else: [
            { type: "message", text: "……そう。すべて、ご存じでしたか。", speaker: "エドレア" },
            {
              type: "message",
              text: "認めましょう。歪みを起こしたのは、わたしです。「静まりの年」に要人を退けたのも、わたしです。",
              speaker: "エドレア",
            },
            {
              type: "message",
              text: "灯り石をめぐる争いが再燃すれば、大乱期の炎がまた大陸を焼く。争いの芽になる人を、先に表から消す。それが、いちばん血の流れない平和でした。",
              speaker: "エドレア",
            },
            { type: "message", text: "そんなの、平和ではありません！ 人を消して、村を壊して……！", speaker: "ミナ" },
            { type: "message", text: "あなたのやり方は、争いの種を自分でまいていただけです。", speaker: "アヤメ" },
            { type: "message", text: "お話の続きは、この下で。大灯の間には、番人がおります。", speaker: "エドレア" },
            { type: "message", text: "エドレアは代表席の奥の石段を下りていった。（右奥の石段から追いかけよう）" },
            { type: "setFlag", flag: "chapter8_edrea_revealed", value: true },
          ],
        },
      ],
      else: [{ type: "message", text: "審問が始まるまで、お待ちなさい。……わたしは、逃げも隠れもしませんよ。", speaker: "エドレア" }],
    },
  ];
}

/** 大灯の間のエドレア。番人との戦いと、そのあとの逃亡。 */
function underEdreaCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter8_yugami_defeated",
      equals: true,
      then: [
        { type: "message", text: "番人が崩れ落ちた。エドレアは、傷ひとつない顔で、静かに外套を羽織った。" },
        {
          type: "message",
          text: "……ここまでにしましょう。あなた方が「正しさ」を選ぶのなら、わたしは、わたしの平和を守るだけです。",
          speaker: "エドレア",
        },
        {
          type: "message",
          text: "ソウイチ殿に会いたければ、虚灯宮へいらっしゃい。あの方は、いまも奥で眠っておられる。二十年前と同じ姿で。",
          speaker: "エドレア",
        },
        { type: "message", text: "おじいちゃんは……生きてるの！？", speaker: "ユーリ" },
        { type: "message", text: "エドレアは煙のように姿を消した。あとには、紋章の書き付けが一枚。書かれているのは「虚灯宮」の三文字だった。" },
        { type: "setFlag", flag: "chapter8_edrea_fled", value: true },
      ],
      else: [
        { type: "message", text: "まだ、続けますか。ならば、この大灯の番人が相手をします。", speaker: "エドレア" },
        { type: "message", text: "大きな灯り石が青白く光り、歪みの姿となって襲いかかってきた！" },
        { type: "startBattle", battleId: "toushin-yugami" },
      ],
    },
  ];
}
