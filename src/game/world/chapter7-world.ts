import { innTalkCommands } from "./inn-talks";
import { CARGO_START_COMMANDS, cargoNpcs, cargoReadyCommands, FERRYMAN_WITNESS_COMMANDS } from "./chapter7-cargo";
import { createFushimaBaseData, FUSHIMA_BASE_LANDMARKS } from "../map/chapter7/fushima-base";
import { createFushimaEngineData, FUSHIMA_ENGINE_LANDMARKS } from "../map/chapter7/fushima-engine";
import { behindGateCommands, stepSwitchCommands } from "./investigate";
import { createFushimaDockData, FUSHIMA_DOCK_LANDMARKS } from "../map/chapter7/fushima-dock";
import { createFushimaTownData, FUSHIMA_TOWN_LANDMARKS } from "../map/chapter7/fushima-town";
import { TOUSHIN_TOWN_ENTRY } from "../map/chapter8/toushin-town";
import { TOURI_TOWN_SPAWN } from "../map/chapter0/touri-town";
import { MUGIKANO_VILLAGE_ENTRY } from "../map/chapter1/mugikano-village";
import { GARASUKO_TOWN_ENTRY } from "../map/chapter2/garasuko-town";
import { TETSUKUSARI_TOWN_ENTRY } from "../map/chapter3/tetsukusari-town";
import { SANONE_TOWN_ENTRY } from "../map/chapter4/sanone-town";
import { KIRI_TOWN_ENTRY } from "../map/chapter5/kiri-town";
import { SHIMOHARA_TOWN_ENTRY } from "../map/chapter6/shimohara-town";
import type { TileMapData } from "../map/types";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第7章（浮嶼）の世界。`docs/story/structure.md`「第7章（浮嶼）」・`docs/story/mystery.md`を反映。
 * 伏線 C-014（各地の事件が黒幕の拠点につながる）と C-015（黒幕が姿を見せ、灯芯都で待つと告げる）を実装（roadmap 4-32）。
 * ボス「監視卓の歪み」は4-33（`src/game/battle/chapter7-enemies.ts`）。専用BGMは4-34で追加予定（それまで霜原などの曲を仮に流用）。
 * 空の乗り物（`chapter7_airship_obtained`）を手に入れると、渡し守に頼んで訪れた町へ飛べる（roadmap 4-35。町を選ぶ簡易な移動で、フィールド上の操縦は無い）。
 */
/** 空の乗り物で飛べる町。3つの方面に分けて、二段階の選択肢で選ぶ。 */
export const AIRSHIP_DESTINATIONS: { area: string; towns: { label: string; mapId: string; tileX: number; tileY: number; gate?: string }[] }[] = [
  {
    area: "西の空（灯里・麦香野・硝子湖）",
    towns: [
      { label: "灯里の町", mapId: "touri-town", ...TOURI_TOWN_SPAWN },
      { label: "麦香野の村", mapId: "mugikano-village", ...MUGIKANO_VILLAGE_ENTRY },
      { label: "硝子湖の町", mapId: "garasuko-town", ...GARASUKO_TOWN_ENTRY },
    ],
  },
  {
    area: "中ほどの空（鉄鏈・砂音）",
    towns: [
      { label: "鉄鏈鉱山の町", mapId: "tetsukusari-town", ...TETSUKUSARI_TOWN_ENTRY },
      { label: "砂音の町", mapId: "sanone-town", ...SANONE_TOWN_ENTRY },
    ],
  },
  {
    area: "東の空（霧断崖・霜原）",
    towns: [
      { label: "霧断崖の町", mapId: "kiri-town", ...KIRI_TOWN_ENTRY },
      { label: "霜原の町", mapId: "shimohara-town", ...SHIMOHARA_TOWN_ENTRY },
    ],
  },
  {
    area: "中央の空（灯芯都）",
    towns: [{ label: "灯芯都", mapId: "toushin-town", ...TOUSHIN_TOWN_ENTRY }],
  },
  {
    area: "最果ての空（虚灯宮）",
    towns: [{ label: "虚灯宮", mapId: "kyotoukyu-court", tileX: 12, tileY: 13, gate: "chapter8_kyotoukyu_open" }],
  },
];

export const CHAPTER7_MAPS: Record<string, TileMapData> = {
  "fushima-town": createFushimaTownData(),
  "fushima-base": createFushimaBaseData(),
  "fushima-dock": createFushimaDockData(),
  "fushima-engine": createFushimaEngineData(),
};

/** 浮嶼へ到着したとき、一度だけ流す場面つなぎ（`chapter7_intro_seen` フラグで管理）。 */
export const CHAPTER7_OPENING_COMMANDS: EventCommand[] = [
  { type: "message", text: "――雲の海に浮かぶ島々、浮嶼。" },
  {
    type: "message",
    text: "ドルンは「あの方」と言い残して消えた。これまでの事件を、ひとつの糸がつないでいるのなら、その端がここにあるのかもしれない。",
  },
  {
    type: "message",
    text: "板張りの通りの向こうに、空を見上げる人々の暮らしがあった。ここは、かつて「雲海衆」と呼ばれた人々の島だ。",
  },
  { type: "setFlag", flag: "chapter7_intro_seen", value: true },
];

export const CHAPTER7_NPCS: Record<string, Npc[]> = {
  "fushima-town": [
    {
      id: "fushima-elder",
      tileX: FUSHIMA_TOWN_LANDMARKS.elder.tileX,
      tileY: FUSHIMA_TOWN_LANDMARKS.elder.tileY,
      color: "#7a8fa6",
      commands: elderCommands(),
    },
    {
      id: "fushima-innkeeper",
      tileX: FUSHIMA_TOWN_LANDMARKS.innkeeper.tileX,
      tileY: FUSHIMA_TOWN_LANDMARKS.innkeeper.tileY,
      color: "#9a7a5a",
      commands: innTalkCommands(7, innkeeperCommands()),
    },
    {
      id: "fushima-ferryman",
      tileX: FUSHIMA_TOWN_LANDMARKS.ferryman.tileX,
      tileY: FUSHIMA_TOWN_LANDMARKS.ferryman.tileY,
      color: "#6a9a8a",
      commands: ferrymanStageCommands(),
    },
    ...cargoNpcs(),
  ],
  "fushima-dock": [
    {
      id: "fushima-dock-note",
      tileX: FUSHIMA_DOCK_LANDMARKS.note.tileX,
      tileY: FUSHIMA_DOCK_LANDMARKS.note.tileY,
      color: "#b8a878",
      commands: [
        { type: "message", text: "荷下ろし場の柱に、古い覚え書きが打ちつけてある。" },
        { type: "message", text: "「扉の灯は三つ。はじめに、朝日の昇る側。つぎに、夕日の沈む側。おわりに、扉の前」" },
        { type: "message", text: "順をまちがえると、ぜんぶ消える……とも書いてある。", speaker: "レト" },
      ],
    },
    {
      id: "fushima-lamp-east",
      tileX: FUSHIMA_DOCK_LANDMARKS.eastLamp.tileX,
      tileY: FUSHIMA_DOCK_LANDMARKS.eastLamp.tileY,
      color: "#e0b050",
      commands: lampCommands("chapter7_lamp_east", [], "東の灯柱"),
    },
    {
      id: "fushima-lamp-west",
      tileX: FUSHIMA_DOCK_LANDMARKS.westLamp.tileX,
      tileY: FUSHIMA_DOCK_LANDMARKS.westLamp.tileY,
      color: "#d08850",
      commands: lampCommands("chapter7_lamp_west", ["chapter7_lamp_east"], "西の灯柱"),
    },
    {
      id: "fushima-lamp-door",
      tileX: FUSHIMA_DOCK_LANDMARKS.doorLamp.tileX,
      tileY: FUSHIMA_DOCK_LANDMARKS.doorLamp.tileY,
      color: "#f0e0a0",
      commands: lampCommands("chapter7_dock_open", ["chapter7_lamp_east", "chapter7_lamp_west"], "扉の前の灯柱"),
    },
    {
      id: "fushima-dock-chest",
      tileX: FUSHIMA_DOCK_LANDMARKS.chest.tileX,
      tileY: FUSHIMA_DOCK_LANDMARKS.chest.tileY,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter7_dock_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の船箱だ。" }],
          else: [
            { type: "message", text: "置き去りの船箱に、灯貨の袋が残っていた。" },
            { type: "message", text: "420灯貨を手に入れた。" },
            { type: "giveGold", amount: 420 },
            { type: "setFlag", flag: "chapter7_dock_chest_opened", value: true },
          ],
        },
      ],
    },
  ],
  "fushima-base": [
    {
      id: "fushima-ledger",
      tileX: FUSHIMA_BASE_LANDMARKS.ledger.tileX,
      tileY: FUSHIMA_BASE_LANDMARKS.ledger.tileY,
      color: "#b8a878",
      commands: ledgerCommands(),
    },
    {
      id: "fushima-base-panel",
      tileX: FUSHIMA_BASE_LANDMARKS.console.tileX,
      tileY: FUSHIMA_BASE_LANDMARKS.console.tileY,
      color: "#6a8a9a",
      commands: basePanelCommands(),
    },
  ],
  "fushima-engine": engineNpcs(),
};

/**
 * 整備区画の床下の機関室（roadmap 7-12u）。巻き上げ（二つ進む）と戻し（一つ下がる）で、浮き橋を三番の止まりに合わせる。
 * 仮: セリフと絵は簡易。
 */
function engineNpcs(): Npc[] {
  const L = FUSHIMA_ENGINE_LANDMARKS;
  const winch = (id: string, at: { tileX: number; tileY: number }, delta: number): Npc => ({
    id,
    ...at,
    color: "#9a8a6a",
    commands: stepSwitchCommands({
      prefix: "chapter7_bridge",
      max: 4,
      delta,
      target: 3,
      solvedFlag: "chapter7_bridge_open",
      stuck: "歯車が空回りした。そちらへは、もう動かない。",
      done: "浮き橋は奥にしっかりかかっている。このままにしておこう。",
      success: [{ type: "message", text: "がちん、と音がして、浮き橋の端が奥の床にかかった！" }],
    }),
  });
  const gated = (commands: EventCommand[]): EventCommand[] =>
    behindGateCommands({
      openFlag: "chapter7_bridge_open",
      defeated: "chapter7_yugami_defeated",
      message: "浮き橋の向こうだ。手前の鎖車で、橋を奥にかける必要がある。",
      commands,
    });
  return [
    {
      id: "fushima-engine-record",
      ...L.note,
      color: "#b8a878",
      commands: [{ type: "message", text: "番人の覚え書きだ。「止まりは零から四まで。橋は零番で眠る。巻き上げは二つ進み、戻しは一つ下がる」" }],
    },
    {
      id: "fushima-engine-mural",
      ...L.mural,
      color: "#7a6a5a",
      commands: [{ type: "message", text: "壁の札に「奥の床にかかるのは、三番の止まり」とある。" }],
    },
    winch("fushima-winch-up-console", L.winchUp, 2),
    winch("fushima-winch-down-console", L.winchDown, -1),
    {
      id: "fushima-engine-chest",
      ...L.chest,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter7_engine_chest_opened",
          equals: true,
          then: [{ type: "message", text: "空の部品箱だ。" }],
          else: [
            { type: "message", text: "鎖の油の缶の裏に、灯貨の袋が隠してあった。" },
            { type: "message", text: "300灯貨を手に入れた。" },
            { type: "giveGold", amount: 300 },
            { type: "setFlag", flag: "chapter7_engine_chest_opened", value: true },
          ],
        },
      ],
    },
    { id: "fushima-console", ...L.console, color: "#6a8a9a", commands: gated(consoleCommands()) },
    { id: "fushima-edrea", ...L.edrea, color: "#3a4a7a", spriteName: "エドレア", presence: { from: "chapter7_yugami_defeated", until: "chapter7_edrea_appeared", trace: "papers" }, commands: gated(edreaCommands()) },
  ];
}

/** 整備区画の地図卓。帳簿を調べたあとは、床下の機関室を示す。 */
function basePanelCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter7_yugami_defeated",
      equals: true,
      then: [{ type: "message", text: "地図の卓は、もう光らない。" }],
      else: [
        {
          type: "if",
          flag: "chapter7_ledger_found",
          equals: true,
          then: [
            { type: "message", text: "地図の卓から太い配線が床へ下りている。大もとの監視卓は、この下だ。" },
            { type: "message", text: "南東の床に、ふたがあった。下りてみよう。", speaker: "レト" },
          ],
          else: [{ type: "message", text: "大きな地図の卓がある。灯りは弱い。まずは周りの記録を調べよう。" }],
        },
      ],
    },
  ];
}

/**
 * 係留庫の灯柱（roadmap 7-12j）。`before` がともっていれば `flag` を立てる。順がちがえば、ぜんぶ消える。
 */
function lampCommands(flag: string, before: string[], name: string): EventCommand[] {
  const reset: EventCommand[] = [
    { type: "message", text: "灯りが一度ふくらんで、すべて消えた。順番がちがうようだ。" },
    { type: "setFlag", flag: "chapter7_lamp_east", value: false },
    { type: "setFlag", flag: "chapter7_lamp_west", value: false },
  ];
  const light: EventCommand[] = [
    { type: "message", text: `${name}に、青白い灯りがともった。` },
    { type: "setFlag", flag, value: true },
    ...(flag === "chapter7_dock_open" ? [{ type: "message" as const, text: "三つの灯りがそろった。重い音をたてて、奥の扉が開いていく。" }] : []),
  ];
  const ordered = before.reduceRight<EventCommand[]>(
    (then, need) => [{ type: "if", flag: need, equals: true, then, else: reset }],
    light,
  );
  const lit: EventCommand = { type: "message", text: `${name}は、ともっている。` };
  return [
    {
      type: "if",
      flag: "chapter7_dock_open",
      equals: true,
      then: [lit],
      else: [
        {
          type: "if",
          flag: "chapter7_quest_accepted",
          equals: true,
          then: [{ type: "if", flag, equals: true, then: [lit], else: ordered }],
          else: [{ type: "message", text: `${name}は消えている。勝手にさわらないほうがよさそうだ。` }],
        },
      ],
    },
  ];
}

function elderCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter7_reported",
      equals: true,
      then: [
        { type: "message", text: "空の乗り物は、あなた方のものです。雲の上でも、どうかご無事で。", speaker: "雲海衆の長老" },
      ],
      else: [
        {
          type: "if",
          flag: "chapter7_quest_accepted",
          equals: true,
          then: [
            {
              type: "if",
              flag: "chapter7_edrea_appeared",
              equals: true,
              then: [
                {
                  type: "message",
                  text: "北の整備区画に、そんな部屋が……。わしらの島が、ずっと見張られていたというのか。",
                  speaker: "雲海衆の長老",
                },
                {
                  type: "message",
                  text: "奪われた空の上に、まだ奪うものがあったとはな。……礼として、島に一隻だけ残っていた空の乗り物を、あなた方に託そう。",
                  speaker: "雲海衆の長老",
                },
                { type: "message", text: "空の乗り物を手に入れた！（浮嶼の渡し守に頼むと、これまで訪れた町へ飛べる）" },
                { type: "setFlag", flag: "chapter7_airship_obtained", value: true },
                { type: "setFlag", flag: "chapter7_reported", value: true },
              ],
              else: cargoStageCommands(),
            },
          ],
          else: [
            { type: "message", text: "灯りの相談所の方ですね。浮嶼の長老をしております。", speaker: "雲海衆の長老" },
            {
              type: "message",
              text: "この島の北に、立入りを禁じられた整備区画があります。二十年以上前、合議会が「接収」して以来、わしらは近づけません。",
              speaker: "雲海衆の長老",
            },
            {
              type: "message",
              text: "近ごろ、そこに明かりがともり、船が出入りしています。どうか、中を確かめてはもらえませんか。",
              speaker: "雲海衆の長老",
            },
            {
              type: "choice",
              text: "整備区画を調べますか？",
              options: [
                {
                  label: "調べます",
                  commands: [
                    { type: "setFlag", flag: "chapter7_quest_accepted", value: true },
                    { type: "message", text: "任せてください。", speaker: "ユーリ" },
                    { type: "message", text: "ありがとうございます。空の上の風は気まぐれです。どうか、お気をつけて。", speaker: "雲海衆の長老" },
                    ...CARGO_START_COMMANDS,
                  ],
                },
                {
                  label: "少し考えます",
                  commands: [{ type: "message", text: "お待ちしています。", speaker: "雲海衆の長老" }],
                },
              ],
            },
          ],
        },
      ],
    },
  ];
}

/** 長老。依頼のあと、数の合わない荷（7-14i）を片づけてから係留庫の話をする。 */
function cargoStageCommands(): EventCommand[] {
  const remind: EventCommand[] = [
    {
      type: "message",
      text: "町の北の入口から、係留庫に出ます。その奥の扉は、灯りを順にともさないと開かぬと聞いております。",
      speaker: "雲海衆の長老",
    },
  ];
  const stage: EventCommand[] = [
    { type: "if", flag: "chapter7_cargo_started", equals: true, then: cargoReadyCommands(), else: CARGO_START_COMMANDS },
  ];
  return [
    {
      type: "if",
      flag: "chapter7_cargo_solved",
      equals: true,
      then: remind,
      // 扉を開けたあとの古いセーブには、段階を始めない。
      else: [{ type: "if", flag: "chapter7_dock_open", equals: true, then: remind, else: stage }],
    },
  ];
}

/** 渡し守。荷の段階のあいだは、夜の舟の話をする。 */
function ferrymanStageCommands(): EventCommand[] {
  const usual = ferrymanCommands();
  return [
    {
      type: "if",
      flag: "chapter7_cargo_solved",
      equals: true,
      then: usual,
      else: [{ type: "if", flag: "chapter7_cargo_started", equals: true, then: FERRYMAN_WITNESS_COMMANDS, else: usual }],
    },
  ];
}

function innkeeperCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter7_reported",
      equals: true,
      then: [{ type: "message", text: "雲の上の朝焼けは格別ですよ。ゆっくり休んでいってください。", speaker: "宿屋の主人" }],
      else: [
        { type: "message", text: "ようこそ、浮嶼へ。風が強い日は、板の通りが少し揺れますが、慣れれば心地いいものです。", speaker: "宿屋の主人" },
        { type: "message", text: "遠くの空に、いつも黒い雲が渦を巻いているでしょう？ あれは嵐雲ですよ。昔からああです。", speaker: "宿屋の主人" },
      ],
    },
  ];
}

function ferrymanCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter7_airship_obtained",
      equals: true,
      then: [
        { type: "message", text: "空の乗り物は、島々を結ぶ道です。行きたい所へ、風が連れて行ってくれますよ。", speaker: "渡し守" },
        ...airshipDestinationCommands(),
      ],
      else: [
        { type: "message", text: "島と島の間は、綱と小舟で渡っています。北の整備区画のほうは、昔から誰も近づきません。", speaker: "渡し守" },
        { type: "message", text: "でも最近、夜になると、あそこから青白い光がのぞくんです。", speaker: "渡し守" },
      ],
    },
  ];
}

/** 行き先に開放の条件（フラグ）があるとき、満たしていなければ断る。 */
function gated(flag: string | undefined, commands: EventCommand[]): EventCommand[] {
  if (!flag) {
    return commands;
  }
  return [
    {
      type: "if",
      flag,
      equals: true,
      then: commands,
      else: [{ type: "message", text: "あそこへの空路は、まだ開かれていません。合議会の許しが要ります。", speaker: "渡し守" }],
    },
  ];
}

function airshipDestinationCommands(): EventCommand[] {
  return [
    {
      type: "choice",
      text: "どちらの空へ行きますか？",
      options: [
        ...AIRSHIP_DESTINATIONS.map((area) => ({
          label: area.area,
          commands: [
            {
              type: "choice" as const,
              text: "どの町へ降りますか？",
              options: [
                ...area.towns.map((town) => ({
                  label: town.label,
                  commands: gated(town.gate, [
                    { type: "message" as const, text: `${town.label}へ向かいます。しっかりつかまって！`, speaker: "渡し守" },
                    { type: "warp" as const, mapId: town.mapId, tileX: town.tileX, tileY: town.tileY },
                  ]),
                })),
                { label: "やめる", commands: [] },
              ],
            },
          ],
        })),
        { label: "やめる", commands: [] },
      ],
    },
  ];
}

function ledgerCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter7_ledger_found",
      equals: true,
      then: [{ type: "message", text: "帳簿の最後の欄には、「灯芯都・合議会」の宛名と、代表の署名の跡が残っている。" }],
      else: [
        { type: "message", text: "壁ぎわの棚に、厚い帳簿が並んでいる。" },
        {
          type: "message",
          text: "灯里、麦香野、硝子湖、鉄鏈鉱山、砂音、霧断崖、霜原……。全部そろってる。歪みが起きた場所と、その日付だ。",
          speaker: "レト",
        },
        {
          type: "message",
          text: "起きた「あと」の記録ではありません。「起こす前」の計画の欄に、印がついています。……全部、ここで決められていたんですね。",
          speaker: "ミナ",
        },
        { type: "setFlag", flag: "chapter7_ledger_found", value: true },
      ],
    },
  ];
}

function consoleCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter7_yugami_defeated",
      equals: true,
      then: [{ type: "message", text: "監視卓の光は消えた。映っていた光点も、もう見えない。" }],
      else: [
        {
          type: "if",
          flag: "chapter7_ledger_found",
          equals: true,
          then: [
            { type: "message", text: "奥の大きな卓に、大陸の地図が浮かんでいる。歪みの起きた場所に、赤い光点がともっている。" },
            {
              type: "message",
              text: "見てください。灯里から霜原まで、光点が一本の線でつながっています。……そして、線の行き先は灯芯都です。",
              speaker: "アヤメ",
            },
            { type: "setFlag", flag: "chapter7_console_found", value: true },
            { type: "message", text: "触れた瞬間、卓が青白く光り、歪みの姿となって襲いかかってきた！" },
            { type: "startBattle", battleId: "fushima-yugami" },
          ],
          else: [{ type: "message", text: "奥に大きな卓がある。まずは周りの記録を調べてからのほうがよさそうだ。" }],
        },
      ],
    },
  ];
}

function edreaCommands(): EventCommand[] {
  return [
    {
      type: "if",
      flag: "chapter7_yugami_defeated",
      equals: true,
      then: [
        {
          type: "if",
          flag: "chapter7_edrea_appeared",
          equals: true,
          then: [{ type: "message", text: "エドレアの姿はもうない。床に、灯芯都の紋章の入った書き付けだけが残っている。" }],
          else: [
            { type: "message", text: "静まった卓の向こうから、ゆっくりと足音が近づいてきた。" },
            {
              type: "message",
              text: "見事な戦いでした。ここまで辿り着く人は、そう多くありません。",
              speaker: "エドレア",
            },
            { type: "message", text: "合議会代表の……エドレア！ あなたが、これを？", speaker: "ユーリ" },
            {
              type: "message",
              text: "わたしの言葉を信じるかどうかは、あなた方次第です。ただ、ここで多くを語るつもりはありません。",
              speaker: "エドレア",
            },
            {
              type: "message",
              text: "続きは、灯芯都で。合議会の広間で、お待ちしています。……真実が知りたければ、いらっしゃい。",
              speaker: "エドレア",
            },
            { type: "message", text: "エドレアは静かに背を向け、待たせていた空の船に乗って雲の向こうへ消えた。" },
            { type: "setFlag", flag: "chapter7_edrea_appeared", value: true },
          ],
        },
      ],
      else: [{ type: "message", text: "拠点の奥は静かだ。人の気配は、まだ感じられない。" }],
    },
  ];
}
