import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第6章の追加の段階「消えた道しるべの灯」（roadmap 7-12aj、`docs/story/structure.md`）。
 * 足あとのあと、戦跡への道しるべの灯がともらない。3つの手がかりで、中の灯り石が抜かれて北へ運ばれたと突きとめる。
 * 戦跡の装置が灯り石を使うこと（施設の発生装置・ドルン戦）の前ぶれで、新しい黒幕や伏線は足さない。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter6_guide_started", defeated: "chapter6_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/** 灯がともらないと知らされる場面（足あとの考えごとの終わりに流す）。 */
export const GUIDE_LAMP_START_COMMANDS: EventCommand[] = [
  narrate("出かけようとしたとき、若い見張りが空を見上げて首をかしげた。"),
  say("若い見張り", "守りさま、戦跡への道しるべの灯が、ひとつもつきません。吹雪いたら、帰れなくなります。"),
  say("番所の守り", "灯は冬の命綱です。戦跡へ出る前に、何が起きたのか調べてください。"),
  say("ガイド", "雪原で灯がないのは危ないわ。先に片づけましょう。"),
  narrate("（調べる場所: 番所の東の道しるべの灯、広場の北東の雪、番所の西の札。調べたら番所の守りに話す）"),
  { type: "setFlag", flag: "chapter6_guide_started", value: true },
];

export function guideLampNpcs(): Npc[] {
  const clue = (flag: string, idle: string, after: string, settledText: string, found: EventCommand[]): EventCommand[] =>
    investigateCommands({ ...STAGE, flag, idle, after, found, settled: { flag: "chapter6_guide_solved", text: settledText } });
  return [
    {
      id: "shimohara-guide-lamp",
      tileX: 9,
      tileY: 4,
      color: "#c0b070",
      objectKind: "post",
      look: "object",
      commands: clue("chapter6_guide_post", "戦跡への道しるべの灯だ。", "道しるべの灯に、予備の石が入っている。", "道しるべの灯の留め金は、外されたままだ。", [
        narrate("灯の覆いはこわれていない。留め金がきれいに外され、中の灯り石だけがなくなっていた。"),
        say("オルカ", "石の扱いを知っている手だな。力まかせではない。"),
      ]),
    },
    {
      id: "shimohara-drag-trace",
      tileX: 15,
      tileY: 8,
      color: "#a8b4c4",
      objectKind: "trace",
      look: "object",
      commands: clue("chapter6_guide_tracks", "雪に、何かを引きずった跡がある。", "引きずった跡は、雪にうまっている。", "北の柵へ向かう、引きずった跡が残っている。", [
        narrate("大きな靴の跡と、長い外套の裾が雪をなでた跡が、北の柵へ向かっている。"),
        say("レト", "さっきの小さな足あとじゃない。別の誰かだ。重い袋を持って、北へ行ってる。"),
      ]),
    },
    {
      id: "shimohara-stock-ledger",
      tileX: 4,
      tileY: 6,
      color: "#c9b98a",
      objectKind: "tablet",
      look: "object",
      commands: clue("chapter6_guide_stock", "番所のわきに、灯り石の数を記した札がある。", "札の数は、書き直されている。", "灯り石の数の札は、調べたとおりだ。", [
        narrate("予備の石は一つも減っていない。抜かれたのは、町の外の灯の石ばかりだ。"),
        say("ミナ", "明かりが欲しいなら、箱の予備を持っていくほうが楽です。人目につかない石を集めたのですね。"),
      ]),
    },
  ];
}

/** 3つの手がかりがそろったら、石の行き先を考える。まちがえても、仲間が正して先へ進める。 */
export function guideLampReadyCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("番所の守り", "戦跡の下で、灯り石を使う何かが動いている……。予備の石で、道しるべをともし直します。"),
    { type: "setFlag", flag: "chapter6_guide_solved", value: true },
    narrate("道しるべの灯がともった。町の北から、雪の戦跡へ出よう。"),
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  return whenAllFound(
    [
      { flag: "chapter6_guide_post", hint: "まず、番所の東の道しるべの灯を見てください。" },
      { flag: "chapter6_guide_tracks", hint: "広場の北東の雪に、引きずった跡があったそうです。" },
      { flag: "chapter6_guide_stock", hint: "番所の西の札で、予備の石の数を確かめてください。" },
    ],
    "番所の守り",
    [
      say("番所の守り", "抜かれた灯り石は、どうなったのでしょう。"),
      {
        type: "choice",
        text: "抜かれた灯り石の行き先は？",
        options: [
          option("町の誰かの暖房", say("ガイド", "暖をとるなら、町の中の札の予備を使うわ。跡は北へ出ているのよ。")),
          option("雪に埋もれただけ", say("オルカ", "留め金はきれいに外されていた。雪は留め金を外さない。")),
          option("戦跡へ運んで使う", say("ユーリ", "跡は北へ向かっています。戦跡の青白い光のもとに、石を運んでいるんだと思います。")),
        ],
      },
    ],
  );
}
