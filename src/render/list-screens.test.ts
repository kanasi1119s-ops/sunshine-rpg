import { describe, expect, it } from "vitest";
import { describeBonus, SHOP_ITEMS_BY_ID } from "../game/economy/shop";
import { openShopMenu, withShopMessage } from "../game/economy/shop-menu";
import { openJobMenu } from "../game/job/job-menu";
import { ADVANCED_JOBS, DIVINE_JOBS, INITIAL_JOBS, LEGEND_JOBS } from "../game/job/jobs";
import { masteryExpForStar } from "../game/job/mastery";
import { openPauseMenu } from "../game/menu/pause-menu";
import { renderJobMenu } from "./job-menu-renderer";
import { renderPauseMenu, type StatusRow } from "./pause-menu-renderer";
import { renderShop } from "./shop-renderer";

const ALL_JOBS = [...INITIAL_JOBS, ...ADVANCED_JOBS, ...DIVINE_JOBS, ...LEGEND_JOBS];

/** 文字と窓の位置を記録する代わりの描画先。全角は文字の大きさ、半角はその6割の幅で数える。 */
class RecordingContext {
  fillStyle = "";
  strokeStyle = "";
  font = "10px monospace";
  textBaseline = "";
  textAlign = "";
  imageSmoothingEnabled = false;
  texts: { text: string; left: number; right: number; bottom: number }[] = [];
  windows: { right: number; bottom: number }[] = [];
  fillRect(): void {}
  drawImage(): void {}
  strokeRect(x: number, y: number, w: number, h: number): void {
    this.windows.push({ right: x + w, bottom: y + h });
  }
  createLinearGradient(): { addColorStop: () => void } {
    return { addColorStop: () => undefined };
  }
  measureText(text: string): { width: number } {
    const size = Number.parseInt(this.font, 10);
    let width = 0;
    for (const char of text) width += char.charCodeAt(0) < 128 || char === "▶" ? size * 0.6 : size;
    return { width };
  }
  fillText(text: string, x: number, y: number): void {
    const size = Number.parseInt(this.font, 10);
    this.texts.push({ text, left: x, right: x + this.measureText(text).width, bottom: y + size });
  }
}

const W = 400;
const H = 225;

/** すべての文字が、画面の中の窓におさまっている。 */
function expectInside(ctx: RecordingContext): void {
  expect(ctx.texts.length).toBeGreaterThan(0);
  const right = Math.min(W, ...ctx.windows.map((w) => w.right));
  const bottom = Math.min(H, ...ctx.windows.map((w) => w.bottom));
  for (const t of ctx.texts) {
    expect(t.left, t.text).toBeGreaterThanOrEqual(0);
    expect(t.right, t.text).toBeLessThanOrEqual(right - 3);
    expect(t.bottom, t.text).toBeLessThanOrEqual(bottom - 2);
  }
}

const context = (ctx: RecordingContext) => ctx as unknown as CanvasRenderingContext2D;

describe("一覧の画面が、項目がいちばん多い状態でも切れない", () => {
  it("武具屋（どの町の品ぞろえでも）", () => {
    for (let tier = 1; tier <= 9; tier++) {
      const state = openShopMenu(`tier-${tier}`);
      for (let cursor = 0; cursor < state.items.length; cursor++) {
        const item = state.items[cursor];
        const ctx = new RecordingContext();
        renderShop(
          context(ctx),
          withShopMessage({ ...state, cursor }, `${item.name}を買って、装備した！`),
          999999,
          { [item.category]: item.id },
          W,
          H,
        );
        expectInside(ctx);
        expect(ctx.texts.some((t) => t.text.includes(describeBonus(SHOP_ITEMS_BY_ID[item.id])))).toBe(true);
      }
    }
  });

  it("ジョブ画面（全ジョブ・全員）。役割の説明は、最後の文字まで出る", () => {
    const members = ["ユーリ", "レト", "ミナ", "ガイド", "オルカ", "アヤメ"].map((name) => ({ id: name, name }));
    const jobIds = ALL_JOBS.map((job) => job.id);
    for (const stars of [1, 15]) {
      const mastery = Object.fromEntries(jobIds.map((id) => [id, masteryExpForStar(stars)]));
      const states = Object.fromEntries(members.map((m) => [m.id, { equipped: "immovable-guardian" as const, mastery }]));
      const first = new RecordingContext();
      renderJobMenu(context(first), openJobMenu(), members, states, jobIds, W, H);
      expectInside(first);
      for (let jobCursor = 0; jobCursor < jobIds.length; jobCursor++) {
        const ctx = new RecordingContext();
        renderJobMenu(context(ctx), { ...openJobMenu(), stage: "job", jobCursor }, members, states, jobIds, W, H);
        expectInside(ctx);
        const all = ctx.texts.map((t) => t.text).join("");
        expect(all).toContain(ALL_JOBS[jobCursor].role);
      }
    }
  });

  it("つよさ画面（6人・大きな数値）とメニュー", () => {
    const rows: StatusRow[] = ["ユーリ", "レト", "ミナ", "ガイド", "オルカ", "アヤメ"].map((name) => ({
      name, level: 99, hp: 9999, maxHp: 9999, mp: 999, maxMp: 999, attack: 999, defense: 999, speed: 999, expToNext: 999999,
    }));
    const status = new RecordingContext();
    renderPauseMenu(context(status), { ...openPauseMenu(), screen: "status" }, rows, null, 999999, W, H);
    expectInside(status);
    const menu = new RecordingContext();
    renderPauseMenu(context(menu), openPauseMenu(), rows, null, 0, W, H);
    expectInside(menu);
  });
});
