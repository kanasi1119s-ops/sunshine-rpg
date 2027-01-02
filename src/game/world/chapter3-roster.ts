import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import { SIGNAL_START_COMMANDS } from "./chapter3-signal";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第3章の追加の段階「消えた当番表」（roadmap 7-14e、`docs/story/structure.md`）。
 * 坑道の様子を考えたあと、組合の当番表が消えて会社との言い争いになる。3つの手がかりを集めると、坑道へ入れる。
 * オルカの責任感と、夜の実験（C-006）の前ぶれにつながる。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter3_roster_started", defeated: "chapter3_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/** 当番表が消えたと知らされる場面（オルカの問いの終わりに流す）。 */
export const ROSTER_START_COMMANDS: EventCommand[] = [
  narrate("そこへ、組合の若者が息を切らして走ってきた。"),
  say("組合の若者", "オルカさん！　詰め所の当番表が、なくなってる！　あれがないと、誰が坑の中に残ってるか分からねえ。"),
  say("組合の若者", "みんな、会社が破り捨てたって言って、事務所へ押しかける勢いだ。"),
  say("オルカ", "……待て。今ぶつかれば、坑道どころじゃなくなる。調べてほしい。掲示板と、その周りを。"),
  say("レト", "中に誰が残っているかは、助けに入る前に知っておきたいな。"),
  narrate("（調べる場所: 詰め所の西の掲示板、会社の事務所の東、広場の西の坑夫。調べたらオルカに話す）"),
  { type: "setFlag", flag: "chapter3_roster_started", value: true },
];

/** 坑夫が覚えている当番表の話（坑夫との会話から呼ぶ）。 */
export const MINER_ROSTER_COMMANDS: EventCommand[] = [
  say("坑夫", "当番表かい。ありゃ、毎朝オルカが自分で書いてた。名前と、入る坑の番をな。"),
  say("坑夫", "ゆうべ遅くに、覆面をした見慣れねえ連中が詰め所の前にいた。会社の者なら、顔くらい分かるんだがな。"),
  narrate("（夜の詰め所に、町の者ではない誰かがいた）"),
  { type: "setFlag", flag: "chapter3_roster_witness", value: true },
];

export function rosterNpcs(): Npc[] {
  return [
    {
      id: "tetsukusari-roster-record",
      tileX: 3,
      tileY: 7,
      color: "#c9b98a",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter3_roster_board",
        idle: "組合の掲示板だ。当番の知らせが貼ってある。",
        after: "掲示板には、新しい当番表がきれいに貼り直されている。",
        settled: { flag: "chapter3_roster_solved", text: "掲示板の当番表は、調べたときのまま貼ってある。" },
        found: [
          narrate("掲示板のくぎに、紙の角だけが残っている。やぶいたのではなく、くぎを抜いて、ていねいに外した跡だ。"),
          say("ミナ", "怒って破った人なら、こんなふうに、くぎを元に戻したりしませんよね。"),
          narrate("（当番表は、中身が必要で持ち出されたらしい）"),
        ],
      }),
    },
    {
      id: "tetsukusari-roster-trace",
      tileX: 19,
      tileY: 6,
      color: "#6a6058",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter3_roster_ash",
        idle: "事務所の裏に、何かを燃やした跡がある。",
        after: "燃やした跡は、もうすっかり掃き清められている。",
        settled: { flag: "chapter3_roster_solved", text: "燃やされた当番表の燃え残りが、少しだけ残っている。" },
        found: [
          narrate("灰の中に、燃え残りの紙切れがある。夜の日付が、いくつも並んでいる。"),
          narrate("名前の欄は燃やされ、横に別の手で、番号だけが書きこまれていた。"),
          say("ユーリ", "人の名前を、番号に書き写しています。誰が中にいるかを、数だけで扱う人がいるんです。"),
          narrate("（夜の日付は、坑道から唸り声がした晩と重なる）"),
        ],
      }),
    },
  ];
}

/** 3つの手がかりがそろったら、当番表を持ち出した者を考える。まちがえても、レトが正して先へ進める。 */
export function rosterDeduceCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("オルカ", "……会社と組合が喧嘩をしていれば、夜の坑道は誰も見ない。そういうことか。"),
    narrate("オルカは目を閉じ、中へ入った仲間の名を、一人ずつ口にした。一度もつかえなかった。"),
    say("オルカ", "紙がなくても、覚えている。……入れたのは私だ。忘れるわけにはいかない。"),
    say("ミナ", "オルカさん……一人で全部、背負わないでくださいね。"),
    { type: "setFlag", flag: "chapter3_roster_solved", value: true },
    narrate("組合の若者たちは、事務所へ向かうのをやめた。"),
    ...SIGNAL_START_COMMANDS,
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  return [
    say("オルカ", "当番表を持ち出したのは、誰だと思う。"),
    {
      type: "choice",
      text: "当番表を持ち出したのは、誰？",
      options: [
        option("鉱山会社の事務員", say("レト", "事務員は中身も知らされていない。覆面で夜に動く理由がないな。")),
        option("組合の誰か", say("レト", "仲間なら、名前を番号に書き写したりはしない。よそ者の手だ。")),
        option("喧嘩をさせたい、よその者", say("ユーリ", "会社と組合を争わせておけば、夜の作業に気づかれません。覆面の人たちのしわざだと思います。")),
      ],
    },
  ];
}

export function rosterReadyCommands(): EventCommand[] {
  return whenAllFound(
    [
      { flag: "chapter3_roster_board", hint: "……まず、詰め所の西の掲示板を見てくれ。" },
      { flag: "chapter3_roster_ash", hint: "……会社の事務所の東に、何か燃やした跡があるそうだ。" },
      { flag: "chapter3_roster_witness", hint: "……広場の西の坑夫は、夜も詰め所の前を通る。何か見ていないか。" },
    ],
    "オルカ",
    rosterDeduceCommands(),
  );
}
