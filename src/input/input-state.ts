import { resolveDirection, type Direction } from "./direction";

/**
 * キーボードと画面ボタンの両方から書き込める、共有の入力状態。
 * JSのSetは挿入順を保つため、あとから押した方向を優先する resolveDirection と相性がよい。
 */
export class InputState {
  private pressed = new Set<Direction>();
  private tapped: Direction | null = null;

  press(direction: Direction): void {
    // キーの押しっぱなしで届くくり返しは、「押した瞬間」に数えない。
    if (!this.pressed.has(direction)) {
      this.tapped = direction;
    }
    this.pressed.delete(direction);
    this.pressed.add(direction);
  }

  release(direction: Direction): void {
    this.pressed.delete(direction);
  }

  /** すべて離したことにする。別の画面に切り替えると、離した合図が届かないことがあるため。 */
  releaseAll(): void {
    this.pressed.clear();
    this.tapped = null;
  }

  /** いま押されている方向（歩くときに使う）。 */
  getDirection(): Direction | null {
    return resolveDirection(this.pressed);
  }

  /**
   * 前回確かめてから押された方向を、1回だけ返す（カーソルを1つ動かすときに使う）。
   * すぐ離しても覚えているので、ごく短い操作も取りこぼさない。
   */
  consumeTap(): Direction | null {
    const tapped = this.tapped;
    this.tapped = null;
    return tapped;
  }
}
