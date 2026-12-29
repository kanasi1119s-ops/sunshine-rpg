import { describe, expect, it } from "vitest";
import { LANDING_GUIDE, renderSaveNotice, renderVehicleNotice, SAVE_NOTICES, VEHICLE_NOTICES } from "./field-notice";
import { expectInside, RecordingContext, SCREEN_HEIGHT as H, SCREEN_WIDTH as W } from "./recording-context.test-helper";

const context = (ctx: RecordingContext) => ctx as unknown as CanvasRenderingContext2D;

/** 下地の四角も記録する描画先。 */
class BackedContext extends RecordingContext {
  backs: { left: number; right: number }[] = [];
  override fillRect(x = 0, _y = 0, w = 0): void {
    this.backs.push({ left: x, right: x + w });
  }
}

describe("地図の画面の1行の知らせが、画面の幅に収まる", () => {
  it("保存などの知らせ", () => {
    for (const text of Object.values(SAVE_NOTICES)) {
      const ctx = new RecordingContext();
      renderSaveNotice(context(ctx), text);
      expectInside(ctx);
    }
  });

  it("乗り物の知らせと着陸の案内は、下地の中に収まる", () => {
    const cases = [...Object.values(VEHICLE_NOTICES).map((n) => ({ hint: n.text as string | null, flying: false })), { hint: null, flying: true }];
    for (const { hint, flying } of cases) {
      const ctx = new BackedContext();
      renderVehicleNotice(context(ctx), hint, flying, W, H);
      expectInside(ctx);
      expect(ctx.texts.map((t) => t.text)).toEqual([hint ?? LANDING_GUIDE]);
      expect(ctx.backs[0].right).toBeGreaterThanOrEqual(ctx.texts[0].right);
      expect(ctx.backs[0].right).toBeLessThanOrEqual(W - 4);
    }
  });

  it("知らせも飛行もないときは、何も描かない", () => {
    const ctx = new BackedContext();
    renderVehicleNotice(context(ctx), null, false, W, H);
    expect(ctx.texts).toEqual([]);
    expect(ctx.backs).toEqual([]);
  });
});
