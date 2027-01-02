import { orcaAccidentHint } from "./companion-hints";
import { signalNpcs, signalReadyCommands, SIGNAL_START_COMMANDS } from "./chapter3-signal";
import { createTetsukusariMineData, TETSUKUSARI_MINE_LANDMARKS } from "../map/chapter3/tetsukusari-mine";
import { createTetsukusariTownData, TETSUKUSARI_TOWN_LANDMARKS } from "../map/chapter3/tetsukusari-town";
import { createTetsukusariDeepData, TETSUKUSARI_DEEP_LANDMARKS } from "../map/chapter3/tetsukusari-deep";
import type { TileMapData } from "../map/types";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";
import { onceFlag, say } from "./side-story";
import { createTetsukusariFurnaceData, TETSUKUSARI_FURNACE_LANDMARKS } from "../map/chapter3/tetsukusari-furnace";
import { comboSwitchCommands, investigateCommands, whenAllFound } from "./investigate";
import { MINER_ROSTER_COMMANDS, ROSTER_START_COMMANDS, rosterNpcs, rosterReadyCommands } from "./chapter3-roster";

/**
 * 第3章（鉄鏈鉱山）の世界。`docs/story/structure.md`「第3章（鉄鏈鉱山）」・
 * `docs/story/mystery.md`・`docs/story/clue-ledger.md`（伏線 C-006・C-007）を反映。
 */
export const CHAPTER3_MAPS: Record<string, TileMapData> = {
  "tetsukusari-town": createTetsukusariTownData(),
  "tetsukusari-mine": createTetsukusariMineData(),
  "tetsukusari-deep": createTetsukusariDeepData(),
  "tetsukusari-furnace": createTetsukusariFurnaceData(),
};

/** 鉄鏈鉱山へ到着したとき、一度だけ流す短い場面つなぎ（`chapter3_intro_seen` フラグで管理）。 */
export const CHAPTER3_OPENING_COMMANDS: EventCommand[] = [
  { type: "message", text: "――灯り石の鉱山町、鉄鏈鉱山。" },
  {
    type: "message",
    text: "硝子湖の一件のあと、ユーリたちは「灯り石の出どころ」を確かめるため、大陸いちの産地であるこの町を訪ねた。",
  },
  {
    type: "message",
    text: "ところが町は、鉱山会社と労働組合の言い争いでぴりぴりしている。北の崖の坑道は、もう何日も閉ざされているらしい。",
  },
  { type: "setFlag", flag: "chapter3_intro_seen", value: true },
];

/** 坑道へ入る前に、町の3人に話を聞く（roadmap 7-12e）。 */
const GATHER = { quest: "chapter3_quest_accepted", defeated: "chapter3_yugami_defeated" };

export const CHAPTER3_NPCS: Record<string, Npc[]> = {
  "tetsukusari-town": [
    {
      id: "tetsukusari-orca",
      tileX: TETSUKUSARI_TOWN_LANDMARKS.orca.tileX,
      tileY: TETSUKUSARI_TOWN_LANDMARKS.orca.tileY,
      color: "#7a5a3a",
      spriteName: "オルカ",
      // 仲間になって、町での話（落盤）を聞き終えたら、町には立たない。
      hiddenAfterAllFlags: ["chapter3_orca_joined", "chapter3_orca_hint_seen"],
      commands: orcaCommands(),
    },
    {
      id: "tetsukusari-clerk",
      tileX: TETSUKUSARI_TOWN_LANDMARKS.officeClerk.tileX,
      tileY: TETSUKUSARI_TOWN_LANDMARKS.officeClerk.tileY,
      color: "#6a7a8a",
      commands: clerkCommands(),
    },
    {
      id: "tetsukusari-miner",
      tileX: TETSUKUSARI_TOWN_LANDMARKS.miner.tileX,
      tileY: TETSUKUSARI_TOWN_LANDMARKS.miner.tileY,
      color: "#9a8a5a",
      commands: minerCommands(),
    },
    {
      id: "tetsukusari-carter",
      tileX: TETSUKUSARI_TOWN_LANDMARKS.carter.tileX,
      tileY: TETSUKUSARI_TOWN_LANDMARKS.carter.tileY,
      color: "#8a6a5a",
      commands: investigateCommands({
        ...GATHER,
        flag: "chapter3_ask_carter",
        speaker: "荷車引き",
        idle: "坑道が閉まっちまって、運ぶ物がねえや。",
        after: "また昼間の荷が運べるようになったよ。やっぱり仕事はお天道さまの下だな。",
        settled: { flag: "chapter3_shaft_narrowed", text: "荷のことなら、話したとおりだ。坑道、気をつけてな。" },
        found: [
          { type: "message", text: "運ぶ物がねえって言ったが……夜はちがうんだ。覆いをかけた荷車が、坑道へ上っていく。", speaker: "荷車引き" },
          { type: "message", text: "下りてくるんじゃねえ。何かを、中へ運びこんでるのさ。", speaker: "荷車引き" },
          { type: "message", text: "（閉じた坑道へ、夜に荷が運びこまれている）" },
        ],
      }),
    },
    ...rosterNpcs(),
    ...signalNpcs(),
  ],
  "tetsukusari-mine": [
    {
      id: "tetsukusari-lost-miner",
      tileX: TETSUKUSARI_MINE_LANDMARKS.lostMiner.tileX,
      tileY: TETSUKUSARI_MINE_LANDMARKS.lostMiner.tileY,
      color: "#a07a4a",
      commands: lostMinerCommands(),
    },
  ],
  "tetsukusari-deep": [
    {
      id: "tetsukusari-deep-record",
      tileX: TETSUKUSARI_DEEP_LANDMARKS.notice.tileX,
      tileY: TETSUKUSARI_DEEP_LANDMARKS.notice.tileY,
      color: "#8a7a5a",
      commands: [
        { type: "message", text: "見張りの当番表が、壁に貼ってある。名前はなく、番号だけだ。" },
        { type: "message", text: "どの番も夜。組合にも会社にも見られない時間を選んでいる。", speaker: "レト" },
      ],
    },
    {
      id: "tetsukusari-deep-chest",
      tileX: TETSUKUSARI_DEEP_LANDMARKS.chest.tileX,
      tileY: TETSUKUSARI_DEEP_LANDMARKS.chest.tileY,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter3_deep_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の道具箱だ。" }],
          else: [
            { type: "message", text: "灯り石の置き場に、道具箱がある。中には、灯貨の袋が入っていた。" },
            { type: "message", text: "180灯貨を手に入れた。" },
            { type: "giveGold", amount: 180 },
            { type: "setFlag", flag: "chapter3_deep_chest_opened", value: true },
          ],
        },
      ],
    },
  ],
  "tetsukusari-furnace": furnaceNpcs(),
};

/**
 * 地の底の炉室（roadmap 7-12q）。風の扉を「西は開け、中は閉じ、東は開ける」にすると熱気が抜ける。
 * 仮: セリフと絵は簡易。
 */
function furnaceNpcs(): Npc[] {
  const L = TETSUKUSARI_FURNACE_LANDMARKS;
  const door = (id: string, at: { tileX: number; tileY: number }, flag: string, name: string): Npc => ({
    id,
    ...at,
    color: "#8a6a40",
    commands: comboSwitchCommands({
      flag,
      solvedFlag: "chapter3_vent_open",
      solution: { chapter3_vent_west: true, chapter3_vent_middle: false, chapter3_vent_east: true },
      done: `${name}は、このままにしておこう。風がよく通っている。`,
      turnOn: `${name}を開けた。`,
      turnOff: `${name}を閉じた。`,
      success: [{ type: "message", text: "ごうっと風が鳴り、こもっていた熱気が抜けていく。炉の間に近づけるようになった！" }],
    }),
  });
  return [
    {
      id: "tetsukusari-furnace-record",
      ...L.chart,
      color: "#8a7a5a",
      commands: [
        { type: "message", text: "古い坑の見取り図が、板に打ちつけてある。「風は西の口から吸い、東の口へ吐かせること」" },
        { type: "message", text: "西と東の扉は、開けておくということだな。", speaker: "レト" },
      ],
    },
    {
      id: "tetsukusari-furnace-note",
      ...L.warning,
      color: "#a09060",
      commands: [
        { type: "message", text: "走り書きの紙が落ちている。「中の扉を開けると、熱が逆に回る。閉じたままにせよ」" },
        { type: "message", text: "この字、装置を動かしている人たちの覚え書きでしょうか。", speaker: "ミナ" },
      ],
    },
    door("tetsukusari-vent-machine-west", L.westDoor, "chapter3_vent_west", "西の風の扉"),
    door("tetsukusari-vent-machine-east", L.eastDoor, "chapter3_vent_east", "東の風の扉"),
    door("tetsukusari-vent-machine-middle", L.middleDoor, "chapter3_vent_middle", "中の風の扉"),
    {
      id: "tetsukusari-furnace-chest",
      ...L.chest,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter3_furnace_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の道具箱だ。" }],
          else: [
            { type: "message", text: "熱に焼けた道具箱がある。中の灯貨は無事だった。" },
            { type: "message", text: "150灯貨を手に入れた。" },
            { type: "giveGold", amount: 150 },
            { type: "setFlag", flag: "chapter3_furnace_chest_opened", value: true },
          ],
        },
      ],
    },
    { id: "tetsukusari-machine", ...L.machine, color: "#5a4a70", commands: behindHeat(machineCommands()) },
    { id: "tetsukusari-dorun", ...L.dorun, color: "#5a3a6a", spriteName: "ドルン", presence: { until: "chapter3_yugami_defeated", trace: "footprint" }, commands: behindHeat(dorunCommands()) },
  ];
}

/** 熱気が抜けるまでは近づけない。ボスを倒したあと（古いセーブを含む）は、そのまま調べられる。 */
function behindHeat(commands: EventCommand[]): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter3_yugami_defeated",
      equals: true,
      then: commands,
      else: [
        {
          type: "if",
          flag: "chapter3_vent_open",
          equals: true,
          then: commands,
          else: [{ type: "message", text: "奥の炉の間から、焼けるような熱気が吹きつけて近づけない。風の扉で、熱を逃がせないだろうか。" }],
        },
      ],
    },
  ];
}

function lostMinerCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter3_yugami_defeated",
      equals: true,
      then: [{ type: "message", text: "足の具合もよくなった。次は、明るいうちに掘りに来るさ。", speaker: "組合の坑夫" }],
      else: [
        {
          type: "if",
          flag: "chapter3_miners_found",
          equals: true,
          then: [{ type: "message", text: "おれたちは、ゆっくり外へ出る。奥の穴を頼んだぜ。", speaker: "組合の坑夫" }],
          else: [
            { type: "message", text: "たいまつの消えた横道で、坑夫がうずくまっていた。" },
            { type: "message", text: "組合の人ですね？ オルカさんに頼まれて来ました。", speaker: "ユーリ" },
            { type: "message", text: "助かった……。覆面の連中に道をふさがれて、足をくじいてな。仲間は先に逃がした。", speaker: "組合の坑夫" },
            { type: "message", text: "連中は、線路の先の穴から下へ行った。灯り石を、ありったけ運びこんでいたよ。", speaker: "組合の坑夫" },
            { type: "message", text: "手当てをしておきます。動けますか？", speaker: "ミナ" },
            { type: "setFlag", flag: "chapter3_miners_found", value: true },
          ],
        },
      ],
    },
  ];
}

/** 3人の話を聞いたあと、閉じた坑道で何が起きているかを考える。まちがえても、レトが正して先へ進める。 */
function narrowShaftCommands(): EventCommand[] {
  const remind: EventCommand = { type: "message", text: "……北の坑道だ。戻らない者たちも、頼む。", speaker: "オルカ" };
  const narrowed: EventCommand[] = [{ type: "setFlag", flag: "chapter3_shaft_narrowed", value: true }, ...ROSTER_START_COMMANDS];
  const option = (label: string, text: string, speaker: string) => ({
    label,
    commands: [{ type: "message" as const, text, speaker }, ...narrowed],
  });
  const deduce: EventCommand[] = [
    { type: "message", text: "……話は聞けたか。あんたは、中で何が起きていると思う。", speaker: "オルカ" },
    {
      type: "choice",
      text: "閉じた坑道では、何が起きている？",
      options: [
        option("ただの安全点検", "点検なら、夜に荷を運びこむ必要はない。誰かが中で何かをしているんだ。", "レト"),
        option("落盤の片づけ", "片づけなら、土は外へ出るはずだ。荷は中へ入っている。別の作業だな。", "レト"),
        option("夜の隠れた作業", "点検と言いながら、夜に荷を運びこんでいます。中で、何かを作っているのかもしれません。", "ユーリ"),
      ],
    },
  ];
  return [
    {
      type: "if",
      flag: "chapter3_shaft_narrowed",
      equals: true,
      // 当番表の段階（7-14e）。考えたあとの古いセーブは、ここから始まる。
      then: [
        {
          type: "if",
          flag: "chapter3_roster_solved",
          equals: true,
          then: signalStageCommands(remind),
          else: [{ type: "if", flag: "chapter3_roster_started", equals: true, then: rosterReadyCommands(), else: ROSTER_START_COMMANDS }],
        },
      ],
      else: whenAllFound(
        [
          { flag: "chapter3_ask_clerk", hint: "……会社の事務所の者に、まず話を聞け。東の建物の前だ。" },
          { flag: "chapter3_ask_miner", hint: "……広場の西の坑夫にも聞け。石のことをよく知っている。" },
          { flag: "chapter3_ask_carter", hint: "……南東の荷車引きにも聞け。荷の動きは、あいつが見ている。" },
        ],
        "オルカ",
        deduce,
      ),
    },
  ];
}

/** 当番表のあとの「鳴らない合図鐘」。この段階ができる前に、坑の中まで進んでいたセーブは飛ばす。 */
function signalStageCommands(remind: EventCommand): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter3_signal_solved",
      equals: true,
      then: [remind],
      else: [
        {
          type: "if",
          flag: "chapter3_miners_found",
          equals: true,
          then: [remind],
          else: [{ type: "if", flag: "chapter3_signal_started", equals: true, then: signalReadyCommands(), else: SIGNAL_START_COMMANDS }],
        },
      ],
    },
  ];
}

function orcaCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter3_yugami_defeated",
      equals: true,
      then: [
        {
          type: "if",
          flag: "chapter3_reported_to_orca",
          equals: true,
          then: [
            {
              type: "if",
              flag: "chapter3_orca_hint_seen",
              equals: true,
              then: [{ type: "message", text: "……行くよ。立ち止まっている暇はない。", speaker: "オルカ" }],
              else: orcaAccidentHint("オルカさん、坑道の入口をずっと見てましたね。"),
            },
          ],
          else: [
            {
              type: "message",
              text: "……話は聞いた。装置も、あの紙切れも。組合の仲間が、こんなものに使われていたなんて。",
              speaker: "オルカ",
            },
            {
              type: "message",
              text: "会社との言い争いは、目くらましだったのか。……私が気づくべきだった。",
              speaker: "オルカ",
            },
            {
              type: "message",
              text: "礼を言う。それと、頼みがある。この件の続きを追うなら、私も連れていって。",
              speaker: "オルカ",
            },
            // 追いついて加わったあとに話しかけた場合は、誘いの選択肢を出さない。
            {
              type: "if",
              flag: "chapter3_orca_joined",
              equals: true,
              then: [],
              else: [
                {
                  type: "choice",
                  text: "オルカの申し出にどう答える？",
                  options: [
                    {
                      label: "一緒に来てほしい",
                      commands: [
                        { type: "message", text: "……私がやる。足は引っ張らない。", speaker: "オルカ" },
                        { type: "setFlag", flag: "chapter3_orca_joined", value: true },
                        ...orcaAccidentHint("オルカさん、さっきから坑道の入口をずっと見てますね。"),
                      ],
                    },
                    {
                      label: "まず町のことを優先してほしい",
                      commands: [
                        {
                          type: "message",
                          text: "……そうか。気が変わったら、詰め所に来て。",
                          speaker: "オルカ",
                        },
                      ],
                    },
                  ],
                },
              ],
            },
            { type: "setFlag", flag: "chapter3_reported_to_orca", value: true },
          ],
        },
      ],
      else: [
        {
          type: "if",
          flag: "chapter3_quest_accepted",
          equals: true,
          then: narrowShaftCommands(),
          else: [
            { type: "message", text: "……調査員か。組合の代表のオルカだ。", speaker: "オルカ" },
            {
              type: "message",
              text: "坑道が閉まって、もう何日にもなる。会社は「安全点検だ」と言い張るが、そんなはずはない。",
              speaker: "オルカ",
            },
            {
              type: "message",
              text: "夜になると、坑道の奥から妙な光と唸り声がする。組合の者も、何人か入ったきり戻らない。",
              speaker: "オルカ",
            },
            {
              type: "choice",
              text: "坑道の奥を調べますか？",
              options: [
                {
                  label: "調べます",
                  commands: [
                    { type: "setFlag", flag: "chapter3_quest_accepted", value: true },
                    { type: "message", text: "わかりました。行ってきます。", speaker: "ユーリ" },
                    { type: "message", text: "……頼む。だが、閉じた坑道にいきなり入るな。事務員と坑夫、それに荷車引きの話を聞け。", speaker: "オルカ" },
                  ],
                },
                {
                  label: "少し考えます",
                  commands: [{ type: "message", text: "……急いでくれ。時間がない。", speaker: "オルカ" }],
                },
              ],
            },
          ],
        },
      ],
    },
  ];
}

function clerkCommands(): EventCommand[] {
  return onceFlag("chapter8_reported", [
    say("事務員", "あの点検の指示書、灯芯都の調べが入るそうです。……今度からは、中身を読ませてもらうまで、判を押しません。"),
  ], investigateCommands({
    ...GATHER,
    flag: "chapter3_ask_clerk",
    speaker: "事務員",
    idle: "組合の方々は誤解しています。坑道は、ただの安全点検で閉じているだけですよ。",
    after: "坑道の件、上から「立ち入り禁止を解く」と連絡がありました。……私は何も知らないんです、本当に。",
    settled: { flag: "chapter3_shaft_narrowed", text: "……お話しすることは、もうありません。" },
    found: [
      { type: "message", text: "坑道は、ただの安全点検で閉じているだけですよ。……そう言うように言われています。", speaker: "事務員" },
      { type: "message", text: "点検の指示書は本社からで、私も中身は見せてもらえないんです。", speaker: "事務員" },
      { type: "message", text: "（会社の下の者も、中で何があるのか知らない）" },
    ],
  }));
}

function minerCommands(): EventCommand[] {
  const usual = minerAskCommands();
  return [
    {
      type: "if",
      flag: "chapter3_roster_solved",
      equals: true,
      then: usual,
      else: [{ type: "if", flag: "chapter3_roster_started", equals: true, then: MINER_ROSTER_COMMANDS, else: usual }],
    },
  ];
}

function minerAskCommands(): EventCommand[] {
  return investigateCommands({
    ...GATHER,
    flag: "chapter3_ask_miner",
    speaker: "坑夫",
    idle: "会社も組合も、言い分ばかりで話にならねえ。おれたちは灯り石を掘りたいだけなんだがな。",
    after: "坑道の唸り声が止んだな。あんたたちのおかげか。ありがとよ。",
    settled: { flag: "chapter3_shaft_narrowed", text: "おれの知ってることは話したぜ。中の連中を頼む。" },
    found: [
      { type: "message", text: "閉まる少し前から、掘り出す灯り石が妙な熱を持ちはじめた。", speaker: "坑夫" },
      { type: "message", text: "奥のほうで、誰かが石に何かしてるんじゃねえかって、仲間と話してたんだ。", speaker: "坑夫" },
      { type: "message", text: "（灯り石の熱は、坑道の奥と関係がありそうだ）" },
    ],
  });
}

function machineCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter3_yugami_defeated",
      equals: true,
      then: [
        {
          type: "if",
          flag: "chapter3_clue_c007_found",
          equals: true,
          then: [{ type: "message", text: "装置は沈黙している。散らばった指示書は、すべて拾い集めた。" }],
          else: [
            { type: "message", text: "壊れた装置の下に、焦げた紙束が落ちている。" },
            { type: "message", text: "「――実験計画書。目的：静まりの年の再現に向けた、発生装置の出力調整――」" },
            { type: "message", text: "……「静まりの年」。カセンさんが言いかけていた言葉だ。", speaker: "ユーリ" },
            { type: "message", text: "ただの鉱山の事件じゃないな、これは。", speaker: "レト" },
            { type: "setFlag", flag: "chapter3_clue_c007_found", value: true },
          ],
        },
      ],
      else: [
        {
          type: "if",
          flag: "chapter3_machine_found",
          equals: true,
          then: [{ type: "message", text: "灯り石を吸い込んで唸る装置。近づくと、肌がちりちりする。" }],
          else: [
            { type: "message", text: "坑道の奥に、見慣れない大きな装置があった。管が何本も、鉱脈の灯り石につながっている。" },
            { type: "message", text: "灯り石から力を吸い上げて、何かを……作り出しているんでしょうか？", speaker: "ミナ" },
            { type: "message", text: "これは、歪みを人の手で作る装置だ。灯里の町外れの歪みも、きっと……。", speaker: "ユーリ" },
            { type: "setFlag", flag: "chapter3_machine_found", value: true },
          ],
        },
      ],
    },
  ];
}

function dorunCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter3_yugami_defeated",
      equals: true,
      then: [{ type: "message", text: "男の姿はもうない。足跡だけが、坑道の奥の闇へ消えている。" }],
      else: [
        { type: "message", text: "「やあ、また会いましたね」――見覚えのある声が、坑道に響いた。" },
        { type: "message", text: "……あなたは！　硝子湖の倉庫にいた男ですね。", speaker: "ユーリ" },
        { type: "message", text: "覚えていてくれましたか。ドルンといいます。以後、お見知りおきを。", speaker: "ドルン" },
        {
          type: "message",
          text: "労働争議は、いい煙幕でした。みなさん会社と組合の喧嘩に気を取られて、奥で何をしているか、誰も見ない。",
          speaker: "ドルン",
        },
        { type: "message", text: "この装置で何をしている！ 答えろ！", speaker: "レト" },
        {
          type: "message",
          text: "調整ですよ、ただの。……でも、今日はここまでです。後始末は、装置に任せましょう。",
          speaker: "ドルン",
        },
        { type: "message", text: "男が装置の栓を引き抜くと、灯り石が悲鳴のような音を立てて歪み始めた！" },
        { type: "startBattle", battleId: "tetsukusari-yugami" },
      ],
    },
  ];
}
