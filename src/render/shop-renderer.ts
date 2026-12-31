import { pickHint } from "../input/hint-text";
import { describeBonus } from "../game/economy/shop";
import type { ShopMenuState } from "../game/economy/shop-menu";
import type { EquipmentSlots } from "../game/items/equipment";
import { drawWindow } from "./ui-frame";
import { drawIcon, iconForItem } from "./icon-renderer";

/** 品物の一覧の左端。横向きのスマホで、左下の十字ボタンに隠れないように右へ寄せる。 */
const LIST_X = 104;

/** お店の画面。所持金・品物（値段と効果）・買ったかどうか。 */
export function renderShop(
  ctx: CanvasRenderingContext2D,
  state: ShopMenuState,
  gold: number,
  equipment: EquipmentSlots,
  screenWidth: number,
  screenHeight: number,
): void {
  if (!state.open) {
    return;
  }
  ctx.textBaseline = "top";
  ctx.textAlign = "left";
  drawWindow(ctx, 6, 6, screenWidth - 12, screenHeight - 12);
  ctx.font = "10px monospace";
  ctx.fillStyle = "#f2c14e";
  ctx.fillText(pickHint("武具屋（決定で買う／Xで出る）", "武具屋（決定で買う／「出る」で出る）"), 14, 12);
  ctx.fillText(`灯貨 ${gold}`, screenWidth - 90, 12);
  state.items.forEach((item, i) => {
    const y = 30 + i * 22;
    const owned = equipment[item.category] === item.id;
    ctx.fillStyle = i === state.cursor ? "#f2c14e" : "#f0f0f0";
    ctx.fillText(`${i === state.cursor ? "▶" : "　"}`, LIST_X, y);
    drawIcon(ctx, iconForItem(item.id), LIST_X + 12, y - 2, 16);
    ctx.fillStyle = i === state.cursor ? "#f2c14e" : "#f0f0f0";
    ctx.fillText(`${item.name}${owned ? "（装備中）" : ""}`, LIST_X + 32, y);
    ctx.fillStyle = gold >= item.price ? "#c8e8c8" : "#a08080";
    ctx.fillText(`${describeBonus(item)}　${item.price}灯貨`, LIST_X + 32, y + 10);
  });
  if (state.message) {
    ctx.fillStyle = "#88ff88";
    ctx.fillText(state.message, LIST_X, screenHeight - 24);
  }
}
