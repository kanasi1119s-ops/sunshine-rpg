/** 画面上の位置と大きさ（CSSのピクセル）。 */
export interface ScreenRect {
  left: number;
  right: number;
  top: number;
  bottom: number;
}

/** 戦闘の絵のうち、画面上のボタンが左右から何ドット（ゲーム内の大きさ）かぶっているか。 */
export interface BattleInsets {
  left: number;
  right: number;
}

export const NO_INSETS: BattleInsets = { left: 0, right: 0 };

/**
 * 画面上のボタンが戦闘の絵にかぶる幅を、ゲーム内の大きさ（横 logicalWidth）で求める。
 * 敵と味方は、この幅だけ内側へ寄せて描く。
 * 上下がずれていて重ならないボタン（縦向きの画面など）や、出ていないボタン（大きさ0）は数えない。
 */
export function computeBattleInsets(
  canvas: ScreenRect,
  leftButtons: ScreenRect,
  rightButtons: ScreenRect,
  logicalWidth: number,
): BattleInsets {
  const width = canvas.right - canvas.left;
  if (width <= 0) {
    return NO_INSETS;
  }
  const scale = width / logicalWidth;
  const overlaps = (rect: ScreenRect): boolean =>
    rect.right > rect.left && rect.bottom > canvas.top && rect.top < canvas.bottom;
  const covered = (pixels: number): number => Math.max(0, Math.ceil(pixels / scale));
  return {
    left: overlaps(leftButtons) ? covered(leftButtons.right - canvas.left) : 0,
    right: overlaps(rightButtons) ? covered(canvas.right - rightButtons.left) : 0,
  };
}
