import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第5章の追加の段階「消えた削り刀」（roadmap 7-12ai、`docs/story/structure.md`）。
 * 鐘の正体が分かったあと、書き写しの部屋から削り刀と軽石がなくなる。3つの手がかりで、古い字を削って書き直すためだと見抜く。
 * 記録の間の碑文の書き換え（C-010）の前ぶれ。新しい黒幕や伏線は足さない。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter5_knife_started", defeated: "chapter5_yugami_defeated" };
const narrate = (text: string): EventCommand => ({ type: "message", text });

/** 道具がなくなったと知らされる場面（鐘の考えごとの終わりに流す）。 */
export const KNIFE_START_COMMANDS: EventCommand[] = [
  narrate("鐘の話がまとまったころ、書記が困った顔で、空の道具箱を差し出した。"),
  say("書記", "司祭さま、書き写しの部屋の削り刀と軽石がありません。新しい墨も、ひと瓶減っています。"),
  say("司祭", "灯りや金ではなく、写しの道具だけを……。記録の間へ入る前に、行き先を確かめてください。"),
  say("ミナ", "何に使うつもりなのか分かれば、記録の間で何を見ればいいかも分かりそうです。"),
  narrate("（調べる場所: 聖堂の西の道具棚、町の南東の石、町の南西の持ち出し札。調べたら司祭に話す）"),
  { type: "setFlag", flag: "chapter5_knife_started", value: true },
];

export function knifeNpcs(): Npc[] {
  const clue = (flag: string, idle: string, after: string, settledText: string, found: EventCommand[]): EventCommand[] =>
    investigateCommands({ ...STAGE, flag, idle, after, found, settled: { flag: "chapter5_knife_solved", text: settledText } });
  return [
    {
      id: "kiri-copy-shelf",
      tileX: 3,
      tileY: 8,
      color: "#8a6a4a",
      objectKind: "crate",
      look: "object",
      commands: clue("chapter5_knife_shelf", "聖堂のわきに、書き写しの道具棚がある。", "道具棚には、新しい錠がかけられている。", "道具棚の削り刀の場所は、まだ空いたままだ。", [
        narrate("削り刀と軽石の場所だけが空いている。紙や筆は、そのまま残っていた。"),
        say("レト", "字を書く道具より、字を消す道具を持っていったのか。"),
      ]),
    },
    {
      id: "kiri-wash-trace",
      tileX: 18,
      tileY: 12,
      color: "#9aa0a8",
      objectKind: "trace",
      look: "object",
      commands: clue("chapter5_knife_wash", "町の南東の石の上に、白い粉が落ちている。", "石の上の粉は、霧に流されている。", "軽石の粉が、石の上に少し残っている。", [
        narrate("軽石の粉にまじって、薄い紙の削りくずがある。くずには、古い字の端が残っていた。"),
        say("ユーリ", "古い紙の表を、削っています。ここで刃のぐあいを試したみたいです。"),
      ]),
    },
    {
      id: "kiri-loan-tablet",
      tileX: 4,
      tileY: 12,
      color: "#c9b98a",
      objectKind: "tablet",
      look: "object",
      commands: clue("chapter5_knife_note", "道具の持ち出し札が、壁にかかっている。", "持ち出し札には「返すまで記録の間は閉める」と足されている。", "持ち出し札には、署名のない書きつけが残っている。", [
        narrate("いちばん下に、署名のない書きつけがある。「修復に使う。今夜じゅうに、年の欄を直す」"),
        say("ミナ", "年の欄……。どの年のことでしょう。「直す」というのも、気になります。"),
      ]),
    },
  ];
}

/** 3つの手がかりがそろったら、道具の使いみちを考える。まちがえても、仲間が正して先へ進める。 */
export function knifeReadyCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    say("司祭", "古い字を削って、上から書く。それは修復ではありません。記録を作り替えることです。"),
    say("レト", "記録の間では、墨の色と紙の表面をよく見よう。"),
    { type: "setFlag", flag: "chapter5_knife_solved", value: true },
    narrate("見るべきところが決まった。北の岩壁の記録の間へ向かおう。"),
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  return whenAllFound(
    [
      { flag: "chapter5_knife_shelf", hint: "まずは、聖堂の西の道具棚を見てください。" },
      { flag: "chapter5_knife_wash", hint: "町の南東の石に、白い粉が落ちていたと聞きました。" },
      { flag: "chapter5_knife_note", hint: "道具の持ち出し札も確かめてください。広場の南西の壁です。" },
    ],
    "司祭",
    [
      say("司祭", "削り刀と軽石を、何に使ったのでしょう。"),
      {
        type: "choice",
        text: "持ち出された道具の使いみちは？",
        options: [
          option("傷んだ巻物の汚れを落とす", say("ミナ", "汚れを落とすだけなら、署名を隠して夜に持ち出さなくてもいいはずです。")),
          option("古い字を削って書き直す", say("ユーリ", "削りくずに古い字が残っていました。年の欄を削って、書き直すつもりです。")),
          option("道具を売ってお金にする", say("レト", "売るなら紙も持っていくさ。選んで持ち出した。使うためだ。")),
        ],
      },
    ],
  );
}
