import { pickHint } from "../input/hint-text";
import { CREDIT_LINES, HELP_PAGES } from "../game/title/title-text";
import { titleItemsFor, type TitleState } from "../game/title/title-menu";
import { getTitleArt } from "./title-art";

/** タイトル画面（メニュー／あそびかた／クレジット）。 */
export function renderTitle(ctx: CanvasRenderingContext2D, state: TitleState, gameTitle: string, screenWidth: number, screenHeight: number): void {
  if (!state.open) {
    return;
  }
  const art = state.screen === "menu" ? getTitleArt(screenWidth, screenHeight) : null;
  if (art) {
    ctx.drawImage(art, 0, 0);
  } else {
    // 夜空のようなグラデーションと、ちいさな灯り（あそびかた・クレジットの背景）。
    const grad = ctx.createLinearGradient(0, 0, 0, screenHeight);
    grad.addColorStop(0, "#0c1030");
    grad.addColorStop(1, "#3a2a50");
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, screenWidth, screenHeight);
    ctx.fillStyle = "rgba(242, 193, 78, 0.85)";
    for (const [x, y] of [[40, 30], [120, 60], [300, 40], [350, 90], [70, 110], [230, 20], [180, 100]]) {
      ctx.fillRect(x, y, 2, 2);
    }
  }
  ctx.textBaseline = "top";

  if (state.screen === "menu") {
    ctx.font = "bold 22px monospace";
    ctx.textAlign = "center";
    for (const [dx, dy, c] of [[-1, 0, "#2a1038"], [1, 0, "#2a1038"], [0, -1, "#2a1038"], [0, 2, "#2a1038"], [0, 1, "#7a3a2a"]] as Array<[number, number, string]>) {
      ctx.fillStyle = c;
      ctx.fillText(gameTitle, screenWidth / 2 + dx, screenHeight * 0.14 + dy);
    }
    ctx.fillStyle = "#ffd866";
    ctx.fillText(gameTitle, screenWidth / 2, screenHeight * 0.14);
    ctx.font = "10px monospace";
    ctx.fillStyle = "#c8c8e0";
    ctx.fillText("サンシャインソフトウェア", screenWidth / 2, screenHeight * 0.14 + 28);
    ctx.font = "12px monospace";
    titleItemsFor(state.hasSave).forEach((item, i) => {
      const selected = i === state.cursor;
      ctx.fillStyle = selected ? "#f2c14e" : "#f0f0f0";
      ctx.fillStyle = "rgba(10, 8, 24, 0.7)";
      ctx.fillText(`${selected ? "▶ " : "　"}${item.label}`, screenWidth / 2 + 1, screenHeight * 0.36 + i * 17 + 1);
      ctx.fillStyle = selected ? "#ffd866" : "#f0f0f0";
      ctx.fillText(`${selected ? "▶ " : "　"}${item.label}`, screenWidth / 2, screenHeight * 0.36 + i * 17);
    });
    ctx.font = "9px monospace";
    ctx.fillStyle = "#9a9ab8";
    ctx.fillText("やじるしで えらぶ ／ 決定で すすむ", screenWidth / 2, screenHeight - 16);
    ctx.textAlign = "left";
    return;
  }

  const lines = state.screen === "help" ? HELP_PAGES[state.helpPage] : CREDIT_LINES;
  ctx.textAlign = "left";
  ctx.font = "10px monospace";
  const startY = 8;
  lines.forEach((line, i) => {
    ctx.fillStyle = i === 0 ? "#f2c14e" : "#f0f0f0";
    ctx.fillText(line, 14, startY + i * 11);
  });
  ctx.fillStyle = "#9a9ab8";
  const hasNext = state.screen === "help" && state.helpPage < HELP_PAGES.length - 1;
  const page = state.screen === "help" ? `（${state.helpPage + 1}/${HELP_PAGES.length}）　` : "";
  ctx.fillText(`${page}${hasNext ? pickHint("決定でつぎのページ（Xでもどる）", "決定でつぎのページ") : pickHint("決定（またはX）でもどる", "決定でもどる")}`, 14, screenHeight - 14);
}
