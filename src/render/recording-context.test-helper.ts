import { expect } from "vitest";

function fontSize(font: string): number {
  return Number(/(\d+)px/.exec(font)?.[1] ?? 10);
}

/** 文字と窓の位置を記録する代わりの描画先。全角は文字の大きさ、半角はその6割の幅で数える。 */
export class RecordingContext {
  fillStyle = "";
  strokeStyle = "";
  font = "10px monospace";
  textBaseline = "";
  textAlign = "";
  imageSmoothingEnabled = false;
  texts: { text: string; left: number; right: number; bottom: number }[] = [];
  windows: { right: number; bottom: number }[] = [];
  globalAlpha = 1;
  fillRect(): void {}
  save(): void {}
  restore(): void {}
  translate(): void {}
  scale(): void {}
  drawImage(): void {}
  strokeRect(x: number, y: number, w: number, h: number): void {
    this.windows.push({ right: x + w, bottom: y + h });
  }
  createLinearGradient(): { addColorStop: () => void } {
    return { addColorStop: () => undefined };
  }
  measureText(text: string): { width: number } {
    const size = fontSize(this.font);
    let width = 0;
    for (const char of text) width += char.charCodeAt(0) < 128 || char === "▶" ? size * 0.6 : size;
    return { width };
  }
  fillText(text: string, x: number, y: number): void {
    // "bold 22px monospace" のように太字の指定が先に来ても、文字の大きさを読む。
    const size = fontSize(this.font);
    const { width } = this.measureText(text);
    const left = this.textAlign === "center" ? x - width / 2 : x;
    this.texts.push({ text, left, right: left + width, bottom: y + size });
  }
}

export const SCREEN_WIDTH = 400;
export const SCREEN_HEIGHT = 225;

/** すべての文字が、画面の中の窓におさまっている。 */
export function expectInside(ctx: RecordingContext): void {
  expect(ctx.texts.length).toBeGreaterThan(0);
  const right = Math.min(SCREEN_WIDTH, ...ctx.windows.map((w) => w.right));
  const bottom = Math.min(SCREEN_HEIGHT, ...ctx.windows.map((w) => w.bottom));
  for (const t of ctx.texts) {
    expect(t.left, t.text).toBeGreaterThanOrEqual(0);
    expect(t.right, t.text).toBeLessThanOrEqual(right - 3);
    expect(t.bottom, t.text).toBeLessThanOrEqual(bottom - 2);
  }
}
