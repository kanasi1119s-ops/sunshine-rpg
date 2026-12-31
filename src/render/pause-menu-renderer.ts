import { pickHint } from "../input/hint-text";
import { PAUSE_ITEMS, type PauseMenuState } from "../game/menu/pause-menu";
import { drawWindow } from "./ui-frame";

export interface StatusRow {
  name: string;
  level: number;
  hp: number;
  maxHp: number;
  mp: number;
  maxMp: number;
  attack: number;
  defense: number;
  speed: number;
  expToNext: number;
}

/** ゲーム中のメニューと、つよさ画面。 */
export function renderPauseMenu(
  ctx: CanvasRenderingContext2D,
  state: PauseMenuState,
  rows: StatusRow[],
  message: string | null,
  gold: number,
  screenWidth: number,
  screenHeight: number,
): void {
  if (!state.open) {
    return;
  }
  ctx.textBaseline = "top";
  ctx.textAlign = "left";
  if (state.screen === "main") {
    const boxW = 150;
    const boxH = PAUSE_ITEMS.length * 16 + 16;
    const x = screenWidth - boxW - 8;
    const y = 18;
    drawWindow(ctx, x, y, boxW, boxH);
    ctx.font = "11px monospace";
    PAUSE_ITEMS.forEach((item, i) => {
      ctx.fillStyle = i === state.cursor ? "#f2c14e" : "#f0f0f0";
      ctx.fillText(`${i === state.cursor ? "▶" : "　"} ${item.label}`, x + 8, y + 8 + i * 16);
    });
    if (message) {
      ctx.fillStyle = "#88ff88";
      ctx.font = "10px monospace";
      ctx.fillText(message, x, y + boxH + 4);
    }
    return;
  }
  drawWindow(ctx, 4, 4, screenWidth - 8, screenHeight - 8);
  ctx.font = "10px monospace";
  ctx.fillStyle = "#f2c14e";
  ctx.fillText(pickHint("つよさ（決定またはXでもどる）", "つよさ（決定でもどる）"), 12, 10);
  ctx.fillText(`灯貨 ${gold}`, screenWidth - 90, 10);
  // 横向きのスマホで左下の十字ボタンに隠れないように、一覧は右へ寄せる。
  const listX = 96;
  rows.forEach((row, i) => {
    const y = 26 + i * 27;
    ctx.fillStyle = "#f0f0f0";
    ctx.fillText(`${row.name}　Lv${row.level}　HP ${row.hp}/${row.maxHp}　MP ${row.mp}/${row.maxMp}`, listX, y);
    ctx.fillStyle = "#c8c8e0";
    // 数値が大きくなっても右の枠からはみ出さないように、区切りは半角の空白にする。
    ctx.fillText(`こうげき${row.attack} ぼうぎょ${row.defense} すばやさ${row.speed} 次のLvまで${row.expToNext}`, listX + 8, y + 11);
  });
}
