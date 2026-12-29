import { KYOTOUKYU_UNDER_LANDMARKS } from "../map/chapter9/kyotoukyu-under";
import { investigateCommands, whenAllFound } from "./investigate";
import { say } from "./side-story";
import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";

/**
 * 第8章と終章の間の調査の段階「消えた灯り油」（roadmap 7-12ae、`docs/story/structure.md`）。
 * 環の回廊の扉を開ける灯り油がなくなっている。下道で3つの手がかりを調べ、油の行方を考えて汲み戻す。
 * 本編の真相（黒幕・静めの仕組み）には触れない。仮: セリフと絵は簡易。
 */
const STAGE = { quest: "chapter9_oil_asked", defeated: "chapter9_oil_filled" };
const narrate = (text: string): EventCommand => ({ type: "message", text });
const setFlag = (flag: string): EventCommand => ({ type: "setFlag", flag, value: true });
const KEEPER = "灯守り";

/** 外庭の灯守り。扉の油の話をして、汲み戻したあとは元の案内に戻る。 */
export function oilKeeperCommands(usual: EventCommand[]): EventCommand[] {
  const ask: EventCommand[] = [
    {
      type: "if",
      flag: "chapter9_oil_filled",
      equals: true,
      then: usual,
      else: [
        {
          type: "if",
          flag: "chapter9_oil_asked",
          equals: true,
          then: [say(KEEPER, "東の石段の下が、下道です。油がどこへ行ったのか、どうか確かめてください。")],
          else: [
            say(KEEPER, "……久しぶりに、人の足音を聞きました。わたしは、この宮の灯守り。"),
            say(KEEPER, "奥へ進みたいのですね。ですが、環の回廊の扉は、呼び灯がともらないと開きません。"),
            say(KEEPER, "その油が、蔵の壺から消えてしまったのです。この宮には、わたしのほかに誰もいないはずなのに。"),
            say("レト", "誰かが忍びこんだ、ってことか？"),
            say("ユーリ", "決めつける前に、調べましょう。下道を見せてもらえますか。"),
            narrate("（調べる場所: 外庭の東の石段を下りた下道の、蔵の油壺、通路の床、西の小部屋の日誌。調べたら下の油受けへ）"),
            setFlag("chapter9_oil_asked"),
          ],
        },
      ],
    },
  ];
  // この下道ができる前に回廊を調べたセーブは、油の話をしない。
  return ["chapter9_mural_left", "chapter9_mural_right", "chapter9_yugami_defeated"].reduceRight<EventCommand[]>(
    (rest, flag) => [{ type: "if", flag, equals: true, then: usual, else: rest }],
    ask,
  );
}

export function oilNpcs(): Npc[] {
  const at = KYOTOUKYU_UNDER_LANDMARKS;
  const clue = (flag: string, idle: string, after: string, found: EventCommand[]): EventCommand[] =>
    investigateCommands({ ...STAGE, flag, idle, after, found });
  return [
    {
      id: "kyotoukyu-oil-jar",
      ...at.jar,
      color: "#9a7a5a",
      objectKind: "well",
      look: "object",
      commands: clue("chapter9_oil_jar", "大きな油壺だ。", "油壺には、ひびをふさぐ布が巻かれている。", [
        narrate("大きな油壺は、空になっている。底の近くに、髪の毛ほどの細いひびがある。"),
        say("オルカ", "割れたんじゃない。冷えて縮んで、少しずつ開いたひびだ。鉱山の水がめで、よく見た。"),
      ]),
    },
    {
      id: "kyotoukyu-oil-trail",
      ...at.trail,
      color: "#8a7a3a",
      objectKind: "trace",
      look: "object",
      commands: clue("chapter9_oil_trail", "床が、うっすら光っている。", "床の筋は、ふき取られている。", [
        narrate("床の石の継ぎ目に、油の細い筋が残っている。筋は、下り坂のほうへ続いている。"),
        say("ガイド", "足あとは一つもないよ。油だけが、勝手に下りていったみたい。"),
      ]),
    },
    {
      id: "kyotoukyu-oil-log",
      ...at.log,
      color: "#c9b98a",
      objectKind: "books",
      look: "object",
      commands: clue("chapter9_oil_log", "棚に、古い日誌が並んでいる。", "日誌の新しいページに、「油壺を繕う」と書き足されている。", [
        narrate("灯守りの日誌だ。「三日前の晩、宮がひどく冷えた。翌朝から、蔵の床がすべりやすい」"),
        say("ミナ", "灯守りさんは、盗まれたとは書いていません。冷えた晩から、何かが変わったんですね。"),
      ]),
    },
    {
      id: "kyotoukyu-oil-basin",
      ...at.basin,
      color: "#5a6a7a",
      objectKind: "well",
      look: "object",
      commands: basinCommands(),
    },
    {
      id: "kyotoukyu-oil-chest",
      ...at.chest,
      color: "#c8a040",
      commands: [
        {
          type: "if",
          flag: "chapter9_oil_chest_opened",
          equals: true,
          then: [narrate("空の小箱だ。")],
          else: [
            narrate("石の小箱の底に、灯貨の包みがあった。"),
            narrate("360灯貨を手に入れた。"),
            { type: "giveGold", amount: 360 },
            setFlag("chapter9_oil_chest_opened"),
          ],
        },
      ],
    },
  ];
}

/** 下道のいちばん下の油受け。手がかりがそろったら、油の行方を考える。まちがえても、仲間が正して進める。 */
function basinCommands(): EventCommand[] {
  const truth: EventCommand[] = [
    narrate("石のふたを開けると、油受けの底に、澄んだ油がたっぷりたまっていた。"),
    say("アヤメ", "誰も、盗んでいなかったのですね。ひびから漏れて、ここへ集まっていただけでした。"),
    say("レト", "最初に「忍びこんだ」なんて言ったのは、俺だ。……ここまで来ると、何でも誰かの仕業に見えちまうな。"),
    say("ユーリ", "だから、一つずつ確かめるんです。最後まで、そうしましょう。"),
    narrate("みんなで油を汲み上げ、呼び灯の皿を満たした。上のほうで、重い扉が動く音がした。"),
    setFlag("chapter9_oil_filled"),
  ];
  const option = (label: string, line: EventCommand) => ({ label, commands: [line, ...truth] });
  const deduce: EventCommand[] = [
    say("ユーリ", "手がかりがそろいました。油は、どこへ行ったんでしょう。"),
    {
      type: "choice",
      text: "消えた灯り油は、どこへ？",
      options: [
        option("忍びこんだ誰かが持ち去った", say("ガイド", "それなら足あとが残るよ。油の筋のそばには、一つもなかった。")),
        option("灯守りが使いすぎた", say("ミナ", "日誌には、使った量が毎晩きちんと書いてあります。減り方が合いません。")),
        option("ひびから漏れて、下へ流れた", say("オルカ", "同じ考えだ。冷えた晩のひび、下りの筋。行き着く先は、ここだ。")),
      ],
    },
  ];
  return [
    {
      type: "if",
      flag: "chapter9_oil_filled",
      equals: true,
      then: [narrate("油受けは、きれいに汲み上げられている。")],
      else: [
        {
          type: "if",
          flag: "chapter9_oil_asked",
          equals: true,
          then: whenAllFound(
            [
              { flag: "chapter9_oil_jar", hint: "先に、北西の蔵の油壺を見ておこう。" },
              { flag: "chapter9_oil_trail", hint: "まん中の通路の床に、何か光っていた。そこも見ておこう。" },
              { flag: "chapter9_oil_log", hint: "南西の小部屋の日誌を読めば、いつから消えたのか分かるかもしれない。" },
            ],
            "ユーリ",
            deduce,
          ),
          else: [narrate("石のふたが、固く閉じている。")],
        },
      ],
    },
  ];
}
