import type { EventCommand } from "../event/types";

/**
 * 仲間に加わった直後に一度だけ流す、本人の気がかりの話（roadmap 7-20bj）。
 * 町に残って話しかけられるのを待つと、町と隊列の両方に同じ人がいることになるので、加入の場面の続きで流す。
 * 町で誘った場合も、あとから追いついて加わった場合も、同じ話を使う（出だしと結びの台詞だけ変える）。
 */

const say = (speaker: string, text: string): EventCommand => ({ type: "message", speaker, text });
const heard = (flag: string): EventCommand => ({ type: "setFlag", flag, value: true });

/** ミナが「歪み」の話に表情を曇らせる（幼なじみ捜しの前ぶれ）。 */
export function minaFriendHint(opening: string | null, closing: string): EventCommand[] {
  return [
    ...(opening ? [say("ミナ", opening)] : []),
    say("ミナ", "……あの、歪みって、人を襲うことも、あるんですよね。"),
    say("ユーリ", "え、ええ。今回は、幸い誰も襲われていませんでしたが……"),
    say("ミナ", "そう、ですよね。……すみません、変なことを聞いて。"),
    { type: "message", text: "（ミナは、一瞬だけ表情を曇らせた。……何か、思うところがあるのかもしれない）" },
    say("レト", "……おい、今の顔。何か知ってるのか？"),
    say("ミナ", closing),
    heard("chapter1_mina_friend_hint_seen"),
  ];
}

/** 伏線C-005。ガイドが、怪しい男を知らないと早口で打ち消す。 */
export function guideCousinHint(question: string): EventCommand[] {
  return [
    say("レト", question),
    say("ガイド", "え？ いや、あんな怪しい奴、知り合うわけないでしょ。……知らないよ、本当に。"),
    say("ミナ", "（少し早口だった。……気のせい、でしょうか）"),
    heard("chapter2_guide_cousin_hint_seen"),
  ];
}

/** オルカが、昔の落盤に触れる。 */
export function orcaAccidentHint(question: string): EventCommand[] {
  return [
    say("ミナ", question),
    say("オルカ", "……昔、あそこで落盤があった。それだけだ。"),
    say("レト", "（それだけ、という顔ではなかった）"),
    heard("chapter3_orca_hint_seen"),
  ];
}
