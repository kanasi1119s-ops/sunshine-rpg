/** 雪や砂の明るい地図でも読めるように、暗い影を付けて描く。文字の大きさなどは呼ぶ側で決める。 */
export function drawShadowedText(ctx: CanvasRenderingContext2D, text: string, x: number, y: number, color: string): void {
  ctx.fillStyle = "rgba(10, 8, 24, 0.85)";
  for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1], [1, 1]]) {
    ctx.fillText(text, x + dx, y + dy);
  }
  ctx.fillStyle = color;
  ctx.fillText(text, x, y);
}
