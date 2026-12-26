import type { DebugMenuState } from "../game/debug/debug-menu";

const LINE_HEIGHT = 12;
const PADDING = 6;

export interface DebugMenuRow {
  label: () => string;
}

export function renderDebugMenu(
  ctx: CanvasRenderingContext2D,
  state: DebugMenuState,
  rows: DebugMenuRow[],
  screenWidth: number,
  screenHeight: number,
): void {
  if (!state.open) {
    return;
  }

  const boxWidth = Math.min(screenWidth - 16, 260);
  // 項目が画面に入りきらないときは、選んでいる行が見える範囲だけを出す。
  const visible = Math.min(rows.length, Math.floor((screenHeight - PADDING * 2 - LINE_HEIGHT) / LINE_HEIGHT));
  const first = Math.max(0, Math.min(state.cursor - Math.floor(visible / 2), rows.length - visible));
  const boxHeight = visible * LINE_HEIGHT + PADDING * 2 + LINE_HEIGHT;
  const boxX = (screenWidth - boxWidth) / 2;
  const boxY = (screenHeight - boxHeight) / 2;

  ctx.fillStyle = "rgba(10, 20, 10, 0.95)";
  ctx.fillRect(boxX, boxY, boxWidth, boxHeight);
  ctx.strokeStyle = "#88ff88";
  ctx.strokeRect(boxX, boxY, boxWidth, boxHeight);

  ctx.font = "10px monospace";
  ctx.textBaseline = "top";
  ctx.fillStyle = "#88ff88";
  ctx.fillText("デバッグメニュー（`で閉じる）", boxX + PADDING, boxY + PADDING);

  rows.slice(first, first + visible).forEach((row, i) => {
    const index = first + i;
    const y = boxY + PADDING + LINE_HEIGHT * (i + 1);
    const cursor = index === state.cursor ? "▶" : " ";
    ctx.fillStyle = index === state.cursor ? "#f2c14e" : "#f0f0f0";
    ctx.fillText(`${cursor} ${row.label()}`, boxX + PADDING, y);
  });
}
