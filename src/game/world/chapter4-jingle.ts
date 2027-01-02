import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第4章の追加の段階「消えたラクダの鈴」（roadmap 7-12ah、`docs/story/structure.md`）。
 * 水札のあと、隊のラクダの鈴がなくなる。3つの手がかりで、夜に音を立てずに荷を運ぶためだと突きとめる。
 * 野営地の抜け荷の前ぶれで、新しい黒幕や伏線は足さない。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter4_jingle_started", defeated: "chapter4_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/** 鈴がなくなったと知らされる場面（水札の考えごとの終わりに流す）。 */
export const JINGLE_START_COMMANDS: EventCommand[] = [
  narrate("ラクダをつなぐ場所のほうから、若い衆が首ひもだけをぶら下げて歩いてきた。"),
  say("若い衆", "組合長！　つないでおいたラクダの鈴が、ゆうべのうちに何個もなくなった！"),
  say("組合長", "水札の次は鈴か。小さなことに見えるが、気にかかる。ラクダ番を手伝ってやってくれ。"),
  narrate("（調べる場所: 町の南西のつなぎ杭、市場の天幕の南東の布、南の門の近くの砂。調べたらラクダ番に話す）"),
  { type: "setFlag", flag: "chapter4_jingle_started", value: true },
];

export function jingleNpcs(): Npc[] {
  const clue = (flag: string, idle: string, after: string, settledText: string, found: EventCommand[]): EventCommand[] =>
    investigateCommands({ ...STAGE, flag, idle, after, found, settled: { flag: "chapter4_jingle_solved", text: settledText } });
  return [
    {
      id: "sanone-jingle-post",
      tileX: 7,
      tileY: 12,
      color: "#8a6a3a",
      objectKind: "post",
      look: "object",
      commands: clue("chapter4_jingle_post", "ラクダをつなぐ杭が立っている。", "杭には、鈴をつけた首ひもがかけ直されている。", "鈴を外された首ひもが、杭に残っている。", [
        narrate("杭に首ひもだけが残っている。ひもは切られておらず、結び目をていねいにほどいて、鈴だけを外してある。"),
        say("レト", "急ぎの盗みじゃないな。ラクダが騒がないように、ゆっくりやってる。"),
      ]),
    },
    {
      id: "sanone-jingle-cloth",
      tileX: 20,
      tileY: 8,
      color: "#b08a6a",
      objectKind: "cloth",
      look: "object",
      commands: clue("chapter4_jingle_cloth", "天幕のわきに、布の束が置いてある。", "布の束は、きれいに巻き直されている。", "布の束の端は、裂き取られたままだ。", [
        narrate("布の端が、細く何本も裂き取られている。足もとには、丸めた綿くずが落ちている。"),
        say("ガイド", "鈴の中に綿を詰めて、布でくるめば、揺れても鳴らないわ。"),
      ]),
    },
    {
      id: "sanone-jingle-footprint",
      tileX: 14,
      tileY: 12,
      color: "#a08a5a",
      objectKind: "footprint",
      look: "object",
      commands: clue("chapter4_jingle_tracks", "砂の上に、ラクダの足あとが続いている。", "足あとは、風にならされて消えた。", "南の門へ向かう、重い足あとが残っている。", [
        narrate("南の門へ向かう足あとは深い。重い荷を背負った跡だ。けれど夜の見張りは、鈴の音を聞いていない。"),
        say("ユーリ", "何頭も通ったのに、誰も気づきませんでした。音がしなかったんです。"),
      ]),
    },
  ];
}

/** ラクダ番との会話。3つの手がかりがそろったら考える。まちがえても、仲間が正して先へ進める。 */
export function jingleReadyCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("ラクダ番", "……鳴らねえ鈴か。夜に歩くラクダを、誰にも気づかれたくねえってことだな。"),
    say("ラクダ番", "今夜からは、わしが南の門のそばで寝る。あんたたちは野営地を頼むよ。"),
    { type: "setFlag", flag: "chapter4_jingle_solved", value: true },
    narrate("夜の荷は、南の野営地へ向かっている。調べに行こう。"),
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  return whenAllFound(
    [
      { flag: "chapter4_jingle_post", hint: "まずは、町の南西のつなぎ杭を見てくれ。首ひもが残ってる。" },
      { flag: "chapter4_jingle_cloth", hint: "市場の天幕の南東に、裂かれた布があったと聞いたぞ。" },
      { flag: "chapter4_jingle_tracks", hint: "南の門の近くの砂も見てくれ。ゆうべの足あとが残ってるはずだ。" },
    ],
    "ラクダ番",
    [
      say("ラクダ番", "鈴なんぞ持っていって、どうするつもりだと思うね。"),
      {
        type: "choice",
        text: "ラクダの鈴は、なぜ持ち去られた？",
        options: [
          option("売ってお金にするため", say("レト", "売るなら首ひもごと持っていく。鈴だけ外して、布まで裂く必要はないな。")),
          option("ラクダを見分けられなくするため", say("ガイド", "ラクダ番は顔で見分けるわ。鈴がなくても、困らないはずよ。")),
          option("夜に音を立てずに運ぶため", say("ユーリ", "はい。重い荷を、誰にも聞かれずに野営地へ運びたかったのだと思います。")),
        ],
      },
    ],
  );
}
