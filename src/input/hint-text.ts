/** 指で遊ぶ端末（主な入力がタッチ）かどうか。テストなど、画面が無いところでは false。 */
export function isTouchOnly(): boolean {
  return typeof window !== "undefined" && window.matchMedia?.("(pointer: coarse)").matches === true;
}

/**
 * ゲーム画面の中の操作の案内文を選ぶ。
 * スマホには X や V のキーが無いので、指で遊ぶ端末には、画面上のボタンの名前だけの案内を出す。
 */
export function pickHint(keyboard: string, touch: string, touchOnly: boolean = isTouchOnly()): string {
  return touchOnly ? touch : keyboard;
}
