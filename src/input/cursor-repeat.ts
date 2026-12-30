import type { Direction } from "./direction";

/** 押してから、続けて動き始めるまでの時間（ミリ秒）。 */
export const REPEAT_DELAY_MS = 400;
/** 続けて動くときの間隔（ミリ秒）。 */
export const REPEAT_INTERVAL_MS = 110;

/**
 * 一覧のカーソル用。方向を押した瞬間に1回、そのまま押し続けると少し待ってから続けて返す。
 *
 * 続けて動くのは「その画面で押し始めた」ときだけ。歩きながら押したままお店などが開いたり、
 * 次の画面に進んだりしても、押し直すまでカーソルは動かない。
 */
export class CursorRepeat {
  private armed: { direction: Direction; screen: string; waitMs: number } | null = null;

  /**
   * 毎こま呼ぶ。
   * @param tapped このこまで押された方向（InputState.consumeTap）
   * @param held いま押されている方向（InputState.getDirection）
   * @param screen いま出ている一覧を区別する名前。一覧が出ていないときは null
   * @returns このこまでカーソルを動かす方向
   */
  update(tapped: Direction | null, held: Direction | null, screen: string | null, dtMs: number): Direction | null {
    if (tapped) {
      this.armed = screen === null ? null : { direction: tapped, screen, waitMs: REPEAT_DELAY_MS };
      return tapped;
    }
    const armed = this.armed;
    if (!armed || armed.screen !== screen || armed.direction !== held) {
      this.armed = null;
      return null;
    }
    armed.waitMs -= dtMs;
    if (armed.waitMs > 0) {
      return null;
    }
    armed.waitMs += REPEAT_INTERVAL_MS;
    return armed.direction;
  }
}
