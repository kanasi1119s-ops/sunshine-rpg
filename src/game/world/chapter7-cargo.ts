import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第7章の追加の段階「数の合わない荷」（roadmap 7-14i、`docs/story/structure.md`）。
 * 依頼を受けると、荷下ろしの札と木箱の数が合わないと分かる。3つの手がかりで荷の行き先を見抜くと、係留庫へ出られる。
 * 表の札に載らない荷があると分かり、拠点の帳簿（C-014）を探す理由になる。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter7_cargo_started", defeated: "chapter7_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/** 荷の数が合わないと知らされる場面（長老の依頼の終わりに流す）。 */
export const CARGO_START_COMMANDS: EventCommand[] = [
  narrate("そこへ、荷運びの若者が、札の束を抱えて駆けこんできた。"),
  say("荷運びの若者", "長老、また荷が足りません！　船から降ろした数と、島に残った数が合わないんです。"),
  say("雲海衆の長老", "盗んだと疑われる者が出る前に、はっきりさせたい。整備区画へ行く前に、この荷のことを調べてもらえませんか。"),
  say("レト", "整備区画に船が出入りしてる、って話とつながるかもしれない。見ていこう。"),
  narrate("（調べる場所: 町の南の荷下ろしの札、町の南西の係留の綱。夜の舟の話は渡し守に聞く。調べたら長老に話す）"),
  { type: "setFlag", flag: "chapter7_cargo_started", value: true },
];

/** 渡し守が見た夜の舟の話（渡し守との会話から呼ぶ）。 */
export const FERRYMAN_WITNESS_COMMANDS: EventCommand[] = [
  say("渡し守", "夜中に、灯りを伏せた舟を見ましたよ。行きは荷で沈むほど重そうで、帰りは軽く浮いていました。"),
  say("渡し守", "舟が向かったのは北です。あっちには、整備区画しかありません。"),
  narrate("（荷は夜のうちに、北へ運ばれている）"),
  { type: "setFlag", flag: "chapter7_cargo_witness", value: true },
];

export function cargoNpcs(): Npc[] {
  return [
    {
      id: "fushima-cargo-tags",
      tileX: 14,
      tileY: 12,
      color: "#c8b080",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter7_cargo_tags",
        idle: "荷下ろしの札が、箱にまとめて入っている。",
        after: "札の箱は、きれいに並べ直されている。",
        settled: { flag: "chapter7_cargo_solved", text: "荷下ろしの札は、調べ終えて箱に戻してある。" },
        found: [
          narrate("札は三十枚。けれど、積んである木箱は二十四しかない。足りない六枚だけ、端に小さな切りこみがある。"),
          say("ミナ", "切りこみのある札は、はじめから分けるための印みたいです。"),
          narrate("（まぎれて消えたのではなく、選んで抜かれている）"),
        ],
      }),
    },
    {
      id: "fushima-cargo-rope",
      tileX: 3,
      tileY: 12,
      color: "#8a7a5a",
      commands: investigateCommands({
        ...STAGE,
        flag: "chapter7_cargo_rope",
        idle: "使い古した係留の綱が、束ねてある。",
        after: "係留の綱は、もう乾いている。",
        settled: { flag: "chapter7_cargo_solved", text: "係留の綱が束ねてある。もう、気になる点はない。" },
        found: [
          narrate("綱の束の中で、一本だけが夜露でしめっている。結び目は、島の人の結び方とは違っていた。"),
          say("オルカ", "きっちり締めて、すぐ解ける結びだ。急いで何度も舟をつけた者の手だな。"),
          narrate("（島の者ではない誰かが、夜に舟を出している）"),
        ],
      }),
    },
  ];
}

/** 3つの手がかりがそろったら、足りない荷がどこへ行ったかを考える。まちがえても、仲間が正して先へ進める。 */
function deduceCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("雲海衆の長老", "島の札には載らぬまま、北へ運ばれていたのですな。……では、盗んだ者は、この町にはおらん。"),
    say("荷運びの若者", "よかった……。仲間を疑わずにすみます。"),
    say("アヤメ", "表の札から抜いた荷には、どこかに裏の控えがあるはずです。整備区画の中を探しましょう。"),
    { type: "setFlag", flag: "chapter7_cargo_solved", value: true },
    narrate("町の疑いは晴れた。町の北から、係留庫へ向かおう。"),
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  return [
    say("雲海衆の長老", "足りない荷は、どこへ行ったのでしょう。"),
    {
      type: "choice",
      text: "数の合わない荷は？",
      options: [
        option("荷運びが盗んだ", say("レト", "盗むなら、切りこみの札を残したりしない。夜の舟は、島の外の結び方だったしね。")),
        option("札を数えまちがえた", say("ミナ", "足りない六枚には、同じ印がありました。まちがいなら、そうはそろいません。")),
        option("印をつけて北へ抜いた", say("ユーリ", "はじめから印をつけた荷だけを、夜の舟で整備区画へ運んでいるんだと思います。")),
      ],
    },
  ];
}

export function cargoReadyCommands(): EventCommand[] {
  return whenAllFound(
    [
      { flag: "chapter7_cargo_tags", hint: "荷下ろしの札の箱を、まず見てください。町の南の荷積み場にあります。" },
      { flag: "chapter7_cargo_rope", hint: "町の南西の、係留の綱も見てもらえますか。" },
      { flag: "chapter7_cargo_witness", hint: "夜の舟のことをよく知っているのは、町の西の渡し守です。話を聞いてみてください。" },
    ],
    "雲海衆の長老",
    deduceCommands(),
  );
}
