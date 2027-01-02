import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第3章の追加の段階「鳴らない合図鐘」（roadmap 7-12ag、`docs/story/structure.md`）。
 * 当番表のあと、坑の中と外をつなぐ合図の鐘が鳴らないと分かる。3つの手がかりで、綱が刃物で切られたことを突きとめる。
 * 夜の実験（C-006）の前ぶれで、新しい黒幕や伏線は足さない。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter3_signal_started", defeated: "chapter3_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/** 鐘が鳴らないと知らされる場面（当番表の考えごとの終わりに流す）。 */
export const SIGNAL_START_COMMANDS: EventCommand[] = [
  narrate("詰め所を出ようとしたところで、坑夫見習いに呼び止められた。"),
  say("坑夫見習い", "合図の鐘が鳴らねえんだ！　中で綱を引けば、坑口の鐘が鳴るはずなのに。"),
  say("オルカ", "……中に残った者は、助けを呼べないということか。入る前に、わけを調べてほしい。"),
  say("ミナ", "鐘と、綱と、合図の決まり。順に確かめましょう。"),
  narrate("（調べる場所: 坑口の西の合図鐘、坑口の東の岩のわき、詰め所の前の決まり札。調べたらオルカに話す）"),
  { type: "setFlag", flag: "chapter3_signal_started", value: true },
];

export function signalNpcs(): Npc[] {
  const clue = (flag: string, idle: string, after: string, settledText: string, found: EventCommand[]): EventCommand[] =>
    investigateCommands({ ...STAGE, flag, idle, after, found, settled: { flag: "chapter3_signal_solved", text: settledText } });
  return [
    {
      id: "tetsukusari-signal-bell",
      tileX: 10,
      tileY: 3,
      color: "#b0903a",
      objectKind: "post",
      look: "object",
      commands: clue("chapter3_signal_bell", "坑口の合図鐘だ。", "合図の鐘は、新しい綱でつながれている。", "坑口の合図鐘は、こわれていない。", [
        narrate("鐘をたたくと、よい音がする。割れてもいないし、舌も落ちていない。けれど引き綱は、手ごたえがなく軽い。"),
        say("ユーリ", "鐘はこわれていません。おかしいのは、綱の先のようです。"),
      ]),
    },
    {
      id: "tetsukusari-signal-rope",
      tileX: 13,
      tileY: 4,
      color: "#a08860",
      objectKind: "rope",
      look: "object",
      commands: clue("chapter3_signal_rope", "岩のわきに、綱の切れ端が落ちている。", "古い綱は、もう片づけられている。", "切られた綱の切れ端が、岩のわきに残っている。", [
        narrate("切り口は、まっすぐでそろっている。すり切れた綱のように、ほつれてはいない。"),
        say("レト", "刃物で一度に切ってるな。しかも、外から手の届く場所でだ。"),
      ]),
    },
    {
      id: "tetsukusari-signal-rule",
      tileX: 7,
      tileY: 6,
      color: "#c9b98a",
      objectKind: "tablet",
      look: "object",
      commands: clue("chapter3_signal_rule", "詰め所の前に、合図の決まり札がかかっている。", "決まり札の下に「綱は毎朝たしかめること」と書き足されている。", "「鐘三つは、中に人がいる合図」と書かれた札だ。", [
        narrate("「鐘三つは、中に人がいる合図。聞いた者は、仕事をおいて迎えに行くこと」"),
        say("ミナ", "この鐘が鳴れば、町じゅうが坑の中に目を向けます。それが困る人がいたのでしょうか。"),
      ]),
    },
  ];
}

/** 3つの手がかりがそろったら、綱が切られたわけを考える。まちがえても、仲間が正して先へ進める。 */
export function signalReadyCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("オルカ", "……鐘が鳴らなければ、外の者は「中は無事だ」と思いこむ。ひどいことをする。"),
    say("オルカ", "綱は張り直させる。私たちが三つ鳴らしたら、町の者が動けるように。"),
    { type: "setFlag", flag: "chapter3_signal_solved", value: true },
    narrate("新しい綱が張られ、坑口の鐘が澄んだ音を立てた。北の坑道へ入れるようになった。"),
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  return whenAllFound(
    [
      { flag: "chapter3_signal_bell", hint: "……まず、坑口の西の合図鐘を見てくれ。" },
      { flag: "chapter3_signal_rope", hint: "……坑口の東の岩のわきに、綱が落ちていたそうだ。" },
      { flag: "chapter3_signal_rule", hint: "……詰め所の前の決まり札も読んでくれ。鐘が何の合図か、書いてある。" },
    ],
    "オルカ",
    [
      say("オルカ", "合図の綱は、なぜ切れていたと思う。"),
      {
        type: "choice",
        text: "合図の綱は、なぜ切れていた？",
        options: [
          option("古くなってすり切れた", say("レト", "切り口はまっすぐだった。すり切れたんなら、ほつれるはずだ。")),
          option("落ちた岩にはさまれた", say("ユーリ", "切れ端は坑口の外にありました。落盤の跡もありません。")),
          option("中から助けを呼べなくするため", say("ミナ", "はい。鐘が鳴れば、町じゅうが坑の中を気にします。それを防ぎたかったのだと思います。")),
        ],
      },
    ],
  );
}
