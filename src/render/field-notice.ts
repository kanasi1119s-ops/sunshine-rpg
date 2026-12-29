import { drawShadowedText } from "./hud-text";

/** 画面の左上に出る、保存などの1行の知らせ。 */
export const SAVE_NOTICES = {
  loaded: "セーブデータを読み込みました",
  loadFailed: "セーブデータを読み込めませんでした",
  slotSaved: "スロット1にセーブしました",
  slotLoaded: "スロット1から読み込みました",
  slotEmpty: "スロット1にセーブデータがありません",
  jobLocked: "ジョブチェンジは、まだ使えない",
} as const;

/** 画面の下に出る、乗り物の1行の知らせ。`ms` は出しておく時間。 */
export const VEHICLE_NOTICES = {
  boardShip: { text: "船にのった。海を進める（海岸に近づくと、自動で降りる）。", ms: 3200 },
  boardAirship: { text: "飛空艇にのった。決定ボタンで着陸できる。", ms: 3200 },
  leaveShip: { text: "船を降りた。船は海岸にとめてある。", ms: 2800 },
  landed: { text: "着陸した。", ms: 2000 },
  cannotLand: { text: "ここには着陸できない。", ms: 1800 },
} as const;

/** 飛空艇で飛んでいるあいだの案内。 */
export const LANDING_GUIDE = "決定ボタンで着陸";

/** 保存などの知らせを、ゲーム名の下の行に描く。 */
export function renderSaveNotice(ctx: CanvasRenderingContext2D, text: string): void {
  ctx.font = "10px monospace";
  ctx.textBaseline = "top";
  ctx.textAlign = "left";
  drawShadowedText(ctx, text, 4, 14, "#f2c14e");
}

/**
 * 乗り物の知らせ（`hint`）か、飛んでいるあいだの着陸の案内を、画面の下に描く。
 * 下地の幅は、文字の実際の幅に合わせる。
 */
export function renderVehicleNotice(
  ctx: CanvasRenderingContext2D,
  hint: string | null,
  flying: boolean,
  screenWidth: number,
  screenHeight: number,
): void {
  const text = hint ?? (flying ? LANDING_GUIDE : null);
  if (text === null) return;
  ctx.font = "9px monospace";
  ctx.textBaseline = "top";
  ctx.textAlign = "left";
  const width = Math.min(screenWidth - 8, Math.ceil(ctx.measureText(text).width) + 8);
  ctx.fillStyle = hint !== null ? "rgba(10,14,34,0.8)" : "rgba(10,14,34,0.6)";
  ctx.fillRect(4, screenHeight - 22, width, 14);
  ctx.fillStyle = hint !== null ? "#f2c14e" : "#dfe8f4";
  ctx.fillText(text, 8, screenHeight - 19);
}
