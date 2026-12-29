import { createRoadMugikanoData, ROAD_MUGIKANO_LANDMARKS } from "../map/road/road-mugikano";
import { createRoadNoboriData, ROAD_NOBORI_LANDMARKS } from "../map/road/road-nobori";
import { createRoadYukimiData, ROAD_YUKIMI_LANDMARKS } from "../map/road/road-yukimi";
import { createRoadTsuriData, ROAD_TSURI_LANDMARKS } from "../map/road/road-tsuri";
import { createRoadSunajiData, ROAD_SUNAJI_LANDMARKS } from "../map/road/road-sunaji";
import { createRoadTougeData, ROAD_TOUGE_LANDMARKS } from "../map/road/road-touge";
import { comboSwitchCommands, dialSwitchCommands, jarSwitchCommands, orderedSwitchCommands, whenAllFound } from "./investigate";
import type { EventCommand } from "../event/types";
import type { TileMapData } from "../map/types";
import type { Npc } from "../npc";

/**
 * 章と章の間の街道（roadmap 7-12w〜7-12z、7-12ac・7-12ad）。本筋の伏線には触れない、道中の小さな事件。
 * 仲間がまだ少ない人もいるので、せりふはユーリとレトだけ。文と絵は仮。
 */
export const ROAD_MAPS: Record<string, TileMapData> = {
  "road-mugikano": createRoadMugikanoData(),
  "road-touge": createRoadTougeData(),
  "road-sunaji": createRoadSunajiData(),
  "road-nobori": createRoadNoboriData(),
  "road-tsuri": createRoadTsuriData(),
  "road-yukimi": createRoadYukimiData(),
};

const say = (text: string, speaker?: string): EventCommand => ({ type: "message", text, speaker });
const setFlag = (flag: string, value = true): EventCommand => ({ type: "setFlag", flag, value });
const when = (flag: string, then: EventCommand[], otherwise: EventCommand[]): EventCommand[] => [
  { type: "if", flag, equals: true, then, else: otherwise },
];

/** 一度だけ開けられる箱。 */
function chest(flag: string, gold: number, found: string): EventCommand[] {
  return when(flag, [say("空の箱だ。")], [say(found), say(`${gold}灯貨を手に入れた。`), { type: "giveGold", amount: gold }, setFlag(flag)]);
}

/** 7-12w: 荷車が壊れ、ろばが逃げた行商人を手伝う。 */
function cartNpcs(): Npc[] {
  const at = ROAD_MUGIKANO_LANDMARKS;
  const PEDDLER = "旅の行商人";
  const report: EventCommand[] = [
    say("戻ってきた！　おまえ、けがはないかい。", PEDDLER),
    say("車輪の留め具も見つけました。これで直せると思います。", "ユーリ"),
    say("よし、俺が車を持ち上げる。今のうちに差してくれ。", "レト"),
    say("直った……！　これは、ほんのお礼だ。受け取っておくれ。", PEDDLER),
    say("150灯貨を手に入れた。荷車がわきへ寄り、東への道が開いた。"),
    { type: "giveGold", amount: 150 },
    setFlag("road_cart_cleared"),
  ];
  const peddler = when("road_cart_cleared", [say("このあたりでひと休みしてから行くよ。道中、気をつけて。", PEDDLER)], when(
    "road_cart_asked",
    whenAllFound(
      [
        { flag: "road_cart_donkey", hint: "ろばは北のやぶのほうへ走っていった。まず西の道の足あとを調べてみよう。" },
        { flag: "road_cart_pin", hint: "車輪の留め具は、南のぬかるみのあたりで落としたはずだ。" },
      ],
      "レト",
      report,
    ),
    [
      say("ああ、旅の人。車輪の留め具は飛ぶし、ろばは驚いて逃げるし、もう散々だよ。", PEDDLER),
      say("道ばたで黒いもやが動いてね。それを見たとたん、走り出したんだ。", PEDDLER),
      say("歪みのかけらかもしれません。探すのを手伝います。", "ユーリ"),
      say("ろばは鈴の音を聞くと寄ってくる。この鈴を持っていっておくれ。", PEDDLER),
      setFlag("road_cart_asked"),
    ],
  ));
  const clue = (flag: string, lines: EventCommand[]): EventCommand[] =>
    when("road_cart_asked", [...lines, setFlag(flag)], [say("道ばたに、何かが通った跡がある。")]);
  const call: EventCommand[] = [
    {
      type: "choice",
      text: "ろばが、しげみの奥でふるえている。どうする？",
      options: [
        { label: "静かに鈴を鳴らす", commands: [say("鈴の音に耳を立てて、ろばがそろそろと寄ってきた。")] },
        {
          label: "大きな声で呼ぶ",
          commands: [say("待て、よけいにおびえる。行商人に言われたとおり、鈴だ。", "レト"), say("鈴の音を聞いて、ろばがそろそろと寄ってきた。")],
        },
      ],
    },
    say("もう大丈夫です。いっしょに帰りましょう。", "ユーリ"),
    setFlag("road_cart_donkey"),
  ];
  return [
    { id: "road-cart-peddler", ...at.peddler, color: "#a88a5a", look: "person", commands: peddler },
    {
      id: "road-cart-wagon",
      ...at.cart,
      color: "#8a6a3f",
      objectKind: "wagon",
      look: "object",
      commands: when("road_cart_cleared", [say("直った荷車。つぼや布が、きちんと積み直されている。")], [say("片方の車輪が外れかけた荷車だ。軸の留め具が無くなっている。")]),
    },
    {
      id: "road-cart-hoofprint",
      ...at.hoofprint,
      color: "#8a7a5a",
      objectKind: "footprint",
      look: "object",
      commands: clue("road_cart_tracks", [say("ひづめの跡が、北の分かれ道へ続いている。"), say("水たまりのある南じゃない。北のやぶだな。", "レト")]),
    },
    {
      id: "road-cart-leaves",
      ...at.leaves,
      color: "#5a8a4a",
      objectKind: "trace",
      look: "object",
      commands: clue("road_cart_leaves", [say("若い葉が、かじり取られたばかりだ。"), say("この近くにいます。西の奥のほうかもしれません。", "ユーリ")]),
    },
    {
      id: "road-cart-donkey",
      ...at.donkey,
      color: "#9a8a7a",
      objectKind: "flowers",
      look: "object",
      hiddenUntilFlag: "road_cart_asked",
      hiddenAfterFlag: "road_cart_donkey",
      commands: whenAllFound(
        [
          { flag: "road_cart_tracks", hint: "しげみが揺れた気がした。先に足あとをたどって、確かめよう。" },
          { flag: "road_cart_leaves", hint: "しげみの手前に、まだ調べていない跡がある。" },
        ],
        "レト",
        call,
      ),
    },
    {
      id: "road-cart-pin",
      ...at.pin,
      color: "#9a9a9a",
      objectKind: "machine",
      look: "object",
      commands: when("road_cart_pin", [say("ぬかるみに、車輪の跡だけが残っている。")], clue("road_cart_pin", [say("ぬかるみの中で、何かが光った。車輪の留め具だ。")])),
    },
    {
      id: "road-cart-chest",
      ...at.chest,
      color: "#c8a040",
      commands: chest("road_cart_chest", 80, "林の切れ間に、古い箱が落ちている。"),
    },
  ];
}

/** 7-12x: 霧の峠で帰れなくなった子を、合図灯を順にともして呼び戻す。 */
function passNpcs(): Npc[] {
  const at = ROAD_TOUGE_LANDMARKS;
  const KEEPER = "峠の番人";
  const LAMPS = ["road_pass_lamp_top", "road_pass_lamp_foot", "road_pass_lamp_middle"];
  const lamp = (flag: string, before: string[], success: string): EventCommand[] =>
    when(
      "road_pass_cleared",
      [say("合図灯は静かにともっている。")],
      when(
        "road_pass_asked",
        orderedSwitchCommands({
          flag,
          before,
          resetFlags: LAMPS,
          done: "この灯は、もうともっている。",
          success: [say(success)],
          failure: "風が吹いて、ともした灯がみんな消えてしまった。順番がちがうようだ。",
        }),
        [say("火の消えた合図灯がある。勝手にともすのはやめておこう。")],
      ),
    );
  const keeper = when("road_pass_cleared", [say("あの子は麓の家へ送り届けるよ。峠はもう通れる。気をつけてな。", KEEPER)], when(
    "road_pass_asked",
    [
      {
        type: "if",
        flag: "road_pass_lamp_middle",
        equals: true,
        then: [say("灯がそろったな。東の下り口を見てきてくれ。", KEEPER)],
        else: [say("合図の順は、わしの日誌に書いてある。小屋のわきを見てくれ。", KEEPER)],
      },
    ],
    [
      say("旅の人か。あいにく、この霧じゃ峠は通せん。", KEEPER),
      say("それに、麓の子が薬草を採りに出たまま戻らんのだ。", KEEPER),
      say("合図灯を順にともせば、帰り道の目印になる。足が悪くて、わしは回れん。頼めるか。", KEEPER),
      say("分かりました。順番を教えてください。", "ユーリ"),
      say("日誌に書いてある。順をまちがえると、風で消える仕掛けだ。", KEEPER),
      setFlag("road_pass_asked"),
    ],
  ));
  const found: EventCommand[] = [
    say("灯が見えたから、歩いてこられたの。霧で、どっちが下か分からなくて……。", "峠の子"),
    say("もう大丈夫だ。番小屋まで送るよ。", "レト"),
    say("ありがとう。これ、採った薬草を少しあげる。お金も、おばあちゃんが持たせてくれたの。", "峠の子"),
    say("130灯貨を手に入れた。霧が晴れて、東への道が開いた。"),
    { type: "giveGold", amount: 130 },
    setFlag("road_pass_cleared"),
  ];
  return [
    { id: "road-pass-keeper", ...at.keeper, color: "#6a7a8a", look: "person", commands: keeper },
    {
      id: "road-pass-diary",
      ...at.diary,
      color: "#8a7a5a",
      objectKind: "books",
      look: "object",
      commands: [say("番人の日誌だ。「霧の日は、いちばん高い灯から。次に、いちばん低い灯。おしまいに、中の灯」")],
    },
    {
      id: "road-pass-marker",
      ...at.marker,
      color: "#9a9a9a",
      objectKind: "post",
      look: "object",
      commands: [say("岩棚の道しるべ。「北の岩場の灯が峠でいちばん高く、西の登り口の灯がいちばん低い」と彫ってある。")],
    },
    {
      id: "road-pass-lamp-top",
      ...at.lampTop,
      color: "#c8a040",
      objectKind: "lamp",
      look: "object",
      commands: lamp("road_pass_lamp_top", [], "北の岩場の灯がともった。霧の中に、明るい輪が広がる。"),
    },
    {
      id: "road-pass-lamp-foot",
      ...at.lampFoot,
      color: "#c8a040",
      objectKind: "lamp",
      look: "object",
      commands: lamp("road_pass_lamp_foot", ["road_pass_lamp_top"], "西の登り口の灯がともった。"),
    },
    {
      id: "road-pass-lamp-middle",
      ...at.lampMiddle,
      color: "#c8a040",
      objectKind: "lamp",
      look: "object",
      commands: lamp("road_pass_lamp_middle", ["road_pass_lamp_top", "road_pass_lamp_foot"], "中腹の灯がともった。東のほうから、小さな声が聞こえる。"),
    },
    {
      id: "road-pass-child",
      ...at.child,
      color: "#c98a9a",
      look: "person",
      hiddenUntilFlag: "road_pass_lamp_middle",
      hiddenAfterFlag: "road_pass_cleared",
      commands: found,
    },
    {
      id: "road-pass-chest",
      ...at.chest,
      color: "#c8a040",
      commands: chest("road_pass_chest", 100, "岩かげに、旅人の忘れ物らしい箱がある。"),
    },
  ];
}

/** 7-12y: 量りを無くした水売りのために、2つのかめで4杓を量る。 */
function jarNpcs(): Npc[] {
  const at = ROAD_SUNAJI_LANDMARKS;
  const SELLER = "水売り";
  const seller = when("road_jar_cleared", [say("おかげで商いができる。水はこまめに飲むんだよ。", SELLER)], when(
    "road_jar_solved",
    [
      say("きっかり4杓だ！　これで隊商に約束の水を渡せる。", SELLER),
      say("お礼に、水袋と少しばかりの灯貨を持っていきな。", SELLER),
      say("170灯貨を手に入れた。水の用意ができた。東の砂地を越えられる。"),
      { type: "giveGold", amount: 170 },
      setFlag("road_jar_cleared"),
    ],
    when(
      "road_jar_asked",
      [say("大きいかめに、きっかり4杓だ。北の水場で頼むよ。", SELLER), say("何度やり直してもいい。水は泉からいくらでも汲めるからね。", SELLER)],
      [
        say("弱ったな。量りのひしゃくが割れちまった。", SELLER),
        say("隊商には、水を4杓ちょうど渡す約束なんだ。手元にあるのは5杓と3杓のかめだけさ。", SELLER),
        say("2つのかめを使えば量れるはずです。やってみます。", "ユーリ"),
        say("水がないと、この先の砂地は俺たちも越えられないしな。", "レト"),
        setFlag("road_jar_asked"),
      ],
    ),
  ));
  const jar = (which: 0 | 1): EventCommand[] =>
    when(
      "road_jar_asked",
      jarSwitchCommands({
        prefix: "road_jar",
        which,
        sizes: [5, 3],
        names: ["大きいかめ", "小さいかめ"],
        target: 4,
        solvedFlag: "road_jar_solved",
        done: "大きいかめには、きっかり4杓の水が入っている。",
        success: [say("大きいかめに、ちょうど4杓。水売りに知らせよう。", "ユーリ")],
      }),
      [say("泉のそばに、からのかめが置いてある。")],
    );
  return [
    { id: "road-jar-seller", ...at.seller, color: "#8a7a9a", look: "person", commands: seller },
    {
      id: "road-jar-note",
      ...at.note,
      color: "#8a7a5a",
      objectKind: "post",
      look: "object",
      commands: [say("水場の立て札。「小さいかめに入りきらず、大きいかめに残った水も、立派な目盛りになる」")],
    },
    { id: "road-jar-big", ...at.jarBig, color: "#a8704a", objectKind: "crate", look: "object", commands: jar(0) },
    { id: "road-jar-small", ...at.jarSmall, color: "#b8805a", objectKind: "crate", look: "object", commands: jar(1) },
    {
      id: "road-jar-camel",
      ...at.camel,
      color: "#c2a05c",
      look: "person",
      commands: [say("うちのラクダも、さっきから水場を見てばかりだよ。", "隊商の人")],
    },
    { id: "road-jar-chest", ...at.chest, color: "#c8a040", commands: chest("road_jar_chest", 120, "岩かげの砂に、小さな箱が半分うまっている。") },
  ];
}

/** 7-12z: 霧の上り道で、杖の刻みを手がかりに3つの辻を選び、戻らない手紙運びを見つける。 */
function climbNpcs(): Npc[] {
  const at = ROAD_NOBORI_LANDMARKS;
  const HOST = "登り口の宿番";
  const PASSED = ["road_climb_one", "road_climb_two", "road_climb_three"];
  const host = when("road_climb_cleared", [say("手紙はちゃんと届けさせるよ。上り道、お気をつけて。", HOST)], when(
    "road_climb_asked",
    [say("辻の石積みで、進むほうを選ぶんだ。まちがえると霧に迷って、一の辻からやり直しだ。", HOST), say("古い巡礼の杖が、北西の石仏の台に立てかけてある。", HOST)],
    [
      say("この霧の中を上るのかい。手紙運びの若いのも、朝から戻らないんだ。", HOST),
      say("辻が3つある。昔の巡礼は、杖の刻みで道を覚えたそうだ。", HOST),
      say("手紙運びの人を探しながら、上ってみます。", "ユーリ"),
      setFlag("road_climb_asked"),
    ],
  ));
  const cairn = (index: number, right: "谷側" | "山側", name: string): EventCommand[] => {
    const pick = (side: "谷側" | "山側"): EventCommand[] => {
      if (side !== right) {
        return [say("しばらく歩くと、道は霧の中で行き止まりになった。引き返して、一の辻からやり直そう。"), ...PASSED.map((flag) => setFlag(flag, false))];
      }
      return [say(`${side}の道に、古い足あとが続いている。この道で合っていそうだ。`), setFlag(PASSED[index])];
    };
    const choose: EventCommand[] = [
      {
        type: "choice",
        text: `${name}の石積みだ。どちらへ進む？`,
        options: [
          { label: "谷側の道", commands: pick("谷側") },
          { label: "山側の道", commands: pick("山側") },
        ],
      },
    ];
    const inOrder = index === 0 ? choose : when(PASSED[index - 1], choose, [say("先に、手前の辻を通ってこよう。", "レト")]);
    return when(
      "road_climb_cleared",
      [say("石積みが、霧の晴れた道を見守っている。")],
      when("road_climb_asked", when(PASSED[index], [say("この辻の道は、もう分かっている。")], inOrder), [say("道ばたの石積みだ。")]),
    );
  };
  const courier: EventCommand[] = [
    say("よかった……！　足をくじいて、動けなくなっていたんです。", "手紙運び"),
    say("肩を貸すよ。手紙は無事か？", "レト"),
    say("はい。これは預かっていた酒手です。どうか受け取ってください。", "手紙運び"),
    say("190灯貨を手に入れた。霧がうすれて、霧断崖への道が開いた。"),
    { type: "giveGold", amount: 190 },
    setFlag("road_climb_cleared"),
  ];
  return [
    { id: "road-climb-host", ...at.host, color: "#7a6a5a", look: "person", commands: host },
    {
      id: "road-climb-staff",
      ...at.staff,
      color: "#8a7a5a",
      objectKind: "post",
      look: "object",
      commands: [say("巡礼の杖の刻み。「一つめは谷をのぞき、二つめと三つめは山に手をそえて」")],
    },
    { id: "road-climb-cairn-one", ...at.cairnOne, color: "#9a9a9a", objectKind: "post", look: "object", commands: cairn(0, "谷側", "一の辻") },
    { id: "road-climb-cairn-two", ...at.cairnTwo, color: "#9a9a9a", objectKind: "post", look: "object", commands: cairn(1, "山側", "二の辻") },
    { id: "road-climb-cairn-three", ...at.cairnThree, color: "#9a9a9a", objectKind: "post", look: "object", commands: cairn(2, "山側", "三の辻") },
    {
      id: "road-climb-courier",
      ...at.courier,
      color: "#7a8aa8",
      look: "person",
      hiddenUntilFlag: "road_climb_three",
      hiddenAfterFlag: "road_climb_cleared",
      commands: courier,
    },
    { id: "road-climb-chest", ...at.chest, color: "#c8a040", commands: chest("road_climb_chest", 130, "石仏の足もとに、巡礼の置いていった箱がある。") },
  ];
}

/** 7-12ac: 雪尾根で迷った橇引きの犬のために、3本の風見を帰り道の形にそろえる。 */
function snowNpcs(): Npc[] {
  const at = ROAD_YUKIMI_LANDMARKS;
  const DRIVER = "橇引き";
  const driver = when("road_snow_cleared", [say("風見のおかげで、荷を運ぶ者が迷わずにすむよ。気をつけて行きな。", DRIVER)], when(
    "road_snow_solved",
    [
      say("帰ってきた！　鈴の音が、風見の指すほうから聞こえたんだ。", DRIVER),
      say("うちの犬は賢い。風見の鳴る向きを覚えているのさ。これは礼だ。", DRIVER),
      say("210灯貨を手に入れた。雪尾根の道が分かるようになった。"),
      { type: "giveGold", amount: 210 },
      setFlag("road_snow_cleared"),
    ],
    when(
      "road_snow_asked",
      [say("風見は3本だ。合わせる向きは、小屋の札に書いてある。", DRIVER)],
      [
        say("旅の人、待ちな。この先は吹きだまりで、道が消えてる。", DRIVER),
        say("荷そりの犬が1頭、戻らないんだ。風見の向きがめちゃくちゃにされちまってな。", DRIVER),
        say("風見は風を受けると笛みたいに鳴る。向きをそろえれば、犬は帰れるはずだ。", DRIVER),
        say("分かりました。風見を直してきます。", "ユーリ"),
        say("雪の中は冷えるぞ。さっさと回ろうぜ。", "レト"),
        setFlag("road_snow_asked"),
      ],
    ),
  ));
  const vane = (name: string, symbols: [string, string, string]): EventCommand[] => {
    const flag = `road_snow_vane_${name}`;
    const places: Record<string, string> = { north: "北の見晴らし", middle: "風の原", south: "南の雪だまり" };
    return when(
      "road_snow_asked",
      dialSwitchCommands({
        flag,
        symbols,
        solvedFlag: "road_snow_solved",
        solution: Object.fromEntries(
          ["north", "middle", "south"].flatMap((id) => [
            [`road_snow_vane_${id}_1`, false],
            [`road_snow_vane_${id}_2`, true],
          ]),
        ),
        done: "風見はそろって、低い笛の音を鳴らしている。",
        success: [say("3本の風見がそろって鳴り出した。遠くで、犬の吠える声がする。")],
      }),
      [say(`${places[name]}に立つ風見だ。向きがばらばらになっている。`)],
    );
  };
  const vaneNpc = (name: string, pos: { tileX: number; tileY: number }, symbols: [string, string, string]): Npc => ({
    id: `road-snow-vane-${name}`,
    ...pos,
    color: "#8a9ab8",
    objectKind: "post",
    look: "object",
    commands: vane(name, symbols),
  });
  return [
    { id: "road-snow-driver", ...at.driver, color: "#8a6a5a", look: "person", commands: driver },
    {
      id: "road-snow-note",
      ...at.note,
      color: "#8a7a5a",
      objectKind: "post",
      look: "object",
      commands: [say("小屋の札。「帰り道の風見。北は、山。原は、灯。南は、川」")],
    },
    vaneNpc("north", at.vaneNorth, ["灯", "川", "山"]),
    vaneNpc("middle", at.vaneMiddle, ["山", "川", "灯"]),
    vaneNpc("south", at.vaneSouth, ["山", "灯", "川"]),
    {
      id: "road-snow-sled",
      ...at.sled,
      color: "#8a6a3f",
      objectKind: "wagon",
      look: "object",
      commands: when("road_snow_solved", [say("荷そりのそばに、新しい足あとが小屋のほうへ続いている。")], [say("雪をかぶった荷そりだ。引き綱が、途中で切れている。")]),
    },
    { id: "road-snow-chest", ...at.chest, color: "#c8a040", commands: chest("road_snow_chest", 150, "雪だまりから、箱の角がのぞいている。") },
  ];
}

/** 7-12ad: 吊りかごの重りを13貫にそろえて、浮嶼へ渡る。 */
function liftNpcs(): Npc[] {
  const at = ROAD_TSURI_LANDMARKS;
  const KEEPER = "渡し守";
  const keeper = when("road_lift_cleared", [say("かごはいつでも動く。浮嶼は風が強いから、気をつけな。", KEEPER)], when(
    "road_lift_solved",
    [
      say("おお、かごが水平になった！　これで綱を回せる。", KEEPER),
      say("足止めされてた荷主たちから、礼を預かってる。取っておきな。", KEEPER),
      say("230灯貨を手に入れた。吊りかごが動き、浮嶼への道が開いた。"),
      { type: "giveGold", amount: 230 },
      setFlag("road_lift_cleared"),
    ],
    when(
      "road_lift_asked",
      [say("重り石で、ちょうど13貫だ。石はもう一度調べれば、下ろせる。", KEEPER)],
      [
        say("渡りたいのかい。あいにく、吊りかごが傾いて動かないんだ。", KEEPER),
        say("向こうの荷が13貫。こっちの重り石を、ちょうど同じだけ積まないといけない。", KEEPER),
        say("石には重さが彫ってある。手伝ってくれるなら、積んでくれ。", KEEPER),
        say("13貫ちょうどですね。やってみます。", "ユーリ"),
        setFlag("road_lift_asked"),
      ],
    ),
  ));
  const stone = (id: string, weight: number, pos: { tileX: number; tileY: number }): Npc => ({
    id: `road-lift-stone-${id}`,
    ...pos,
    color: "#9a9a9a",
    objectKind: "crate",
    look: "object",
    commands: when(
      "road_lift_asked",
      comboSwitchCommands({
        flag: `road_lift_stone_${id}`,
        solvedFlag: "road_lift_solved",
        solution: { road_lift_stone_two: false, road_lift_stone_three: true, road_lift_stone_four: true, road_lift_stone_six: true, road_lift_stone_twelve: false },
        done: "吊りかごは水平だ。もう石を動かすことはない。",
        turnOn: `${weight}貫の石を、吊りかごに積んだ。`,
        turnOff: `${weight}貫の石を、吊りかごから下ろした。`,
        success: [say("かごがゆっくり持ち上がって、水平になった。渡し守に知らせよう。", "ユーリ")],
      }),
      [say(`「${weight}貫」と彫られた重り石だ。`)],
    ),
  });
  return [
    { id: "road-lift-keeper", ...at.keeper, color: "#5a7a9a", look: "person", commands: keeper },
    {
      id: "road-lift-board",
      ...at.board,
      color: "#8a7a5a",
      objectKind: "post",
      look: "object",
      commands: [say("渡し場の掟。「荷と重りは同じ重さに。重り石は、3つ積めば足りる」")],
    },
    stone("three", 3, at.stoneThree),
    stone("four", 4, at.stoneFour),
    stone("six", 6, at.stoneSix),
    stone("two", 2, at.stoneTwo),
    stone("twelve", 12, at.stoneTwelve),
    {
      id: "road-lift-trader",
      ...at.basket,
      color: "#a88a5a",
      look: "person",
      commands: when("road_lift_cleared", [say("やっと荷を運べます。空の町で商いをしてきますよ。", "荷主")], [say("かごが動くのを、もう3日も待っているんです。", "荷主")]),
    },
    { id: "road-lift-chest", ...at.chest, color: "#c8a040", commands: chest("road_lift_chest", 170, "張り出しの端に、ひもで結ばれた箱がある。") },
  ];
}

export const ROAD_NPCS: Record<string, Npc[]> = {
  "road-mugikano": cartNpcs(),
  "road-touge": passNpcs(),
  "road-sunaji": jarNpcs(),
  "road-nobori": climbNpcs(),
  "road-yukimi": snowNpcs(),
  "road-tsuri": liftNpcs(),
};
