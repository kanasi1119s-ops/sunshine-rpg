import { afterEach, describe, expect, it, vi } from "vitest";
import { GAME_TITLE } from "../core/status";
import { STAFF_LINE_HEIGHT, STAFF_ROLL_LINES } from "../game/title/staff-roll";
import { titleItemsFor, type TitleState } from "../game/title/title-menu";
import { HELP_PAGES } from "../game/title/title-text";
import type { TileMap } from "../game/map/tile-map";
import { WORLD_TOWNS } from "../game/map/world/world-map.generated";
import { WORLD_OVERVIEW } from "../game/map/world/world-overview.generated";
import { RecordingContext, SCREEN_HEIGHT as H, SCREEN_WIDTH as W } from "./recording-context.test-helper";
import { renderStaffRoll } from "./staff-roll-renderer";
import { renderTitle, TITLE_HINT_COLOR } from "./title-renderer";
import { overviewLayout, renderWorldOverview } from "./world-overview";

const context = (ctx: RecordingContext) => ctx as unknown as CanvasRenderingContext2D;
type Text = RecordingContext["texts"][number];

function expectOnScreen(texts: Text[]): void {
  expect(texts.length).toBeGreaterThan(0);
  for (const t of texts) {
    expect(t.left, t.text).toBeGreaterThanOrEqual(0);
    expect(t.right, t.text).toBeLessThanOrEqual(W);
    expect(t.bottom, t.text).toBeLessThanOrEqual(H);
  }
}

afterEach(() => vi.unstubAllGlobals());

describe("タイトル画面の文字が画面に収まる", () => {
  const render = (state: Partial<TitleState>) => {
    const ctx = new RecordingContext();
    renderTitle(context(ctx), { open: true, screen: "menu", cursor: 0, hasSave: true, helpPage: 0, ...state } as TitleState, GAME_TITLE, W, H);
    return ctx.texts;
  };

  it("メニュー（セーブあり・なし、どの項目を選んでも）", () => {
    for (const hasSave of [true, false]) {
      titleItemsFor(hasSave).forEach((_, cursor) => expectOnScreen(render({ hasSave, cursor })));
    }
  });

  it("あそびかた・クレジットは、下の「もどる」の案内に重ならない", () => {
    const pages = [...HELP_PAGES.map((_, helpPage) => ({ screen: "help" as const, helpPage })), { screen: "credits" as const }];
    for (const state of pages) {
      const texts = render(state);
      expectOnScreen(texts);
      const footer = texts[texts.length - 1];
      const footerTop = H - 14;
      for (const t of texts.slice(0, -1)) expect(t.bottom, t.text).toBeLessThanOrEqual(footerTop);
      expect(footer.text).toContain("もどる");
    }
  });
});

describe("操作の案内の色", () => {
  const luminance = (hex: string) => {
    const [r, g, b] = [1, 3, 5].map((i) => {
      const c = parseInt(hex.slice(i, i + 2), 16) / 255;
      return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
    });
    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
  };

  it("あそびかた・クレジットの背景のいちばん明るい色に対して、明るさの比が7以上", () => {
    const ratio = (luminance(TITLE_HINT_COLOR) + 0.05) / (luminance("#3a2a50") + 0.05);
    expect(ratio).toBeGreaterThanOrEqual(7);
  });
});

describe("スタッフロールのすべての行が画面の幅に収まる", () => {
  it("最初から最後まで流して確かめる", () => {
    const seen = new Set<string>();
    const last = H + STAFF_ROLL_LINES.length * STAFF_LINE_HEIGHT;
    for (let offset = 0; offset <= last; offset += STAFF_LINE_HEIGHT) {
      const ctx = new RecordingContext();
      renderStaffRoll(context(ctx), { open: true, offset }, W, H);
      for (const t of ctx.texts) {
        seen.add(t.text);
        expect(t.left, t.text).toBeGreaterThanOrEqual(0);
        expect(t.right, t.text).toBeLessThanOrEqual(W);
      }
    }
    for (const line of STAFF_ROLL_LINES.filter((l) => l !== "")) expect(seen).toContain(line);
  });
});

describe("世界地図の全体図の町の名前", () => {
  const render = () => {
    const canvas = {
      width: 0,
      height: 0,
      getContext: () => ({ createImageData: (w: number, h: number) => ({ data: new Uint8ClampedArray(w * h * 4) }), putImageData: () => undefined }),
    };
    vi.stubGlobal("document", { createElement: () => canvas });
    const map = { data: { width: WORLD_OVERVIEW.width, height: WORLD_OVERVIEW.height } } as TileMap;
    const ctx = new RecordingContext();
    renderWorldOverview(context(ctx), map, { x: 0, y: 0 }, new Set(), W, H, 0);
    return ctx.texts;
  };
  // 影（1ドットずれの黒い文字）を除いた、白い文字と見出し。
  const labels = () => render().filter((_, i, all) => i === all.length - 1 || i % 2 === 1);

  it("地図の全体が、見出しの下から画面の下までに収まる", () => {
    const { x, y, width, height } = overviewLayout(WORLD_OVERVIEW.width, WORLD_OVERVIEW.height, W, H);
    expect(x).toBeGreaterThanOrEqual(0);
    expect(y).toBeGreaterThanOrEqual(3 + 9);
    expect(x + width).toBeLessThanOrEqual(W);
    expect(y + height).toBeLessThanOrEqual(H);
  });

  it("町の名前が画面に収まる", () => {
    expectOnScreen(render());
    expect(labels()).toHaveLength(Object.keys(WORLD_TOWNS).length + 1);
  });

  it("名前どうし、名前と見出しが重ならない", () => {
    const list = labels();
    const overlaps: string[] = [];
    list.forEach((a, i) => {
      for (const b of list.slice(i + 1)) {
        const sizeA = i === list.length - 1 ? 9 : 8;
        if (a.left < b.right && b.left < a.right && a.bottom - sizeA < b.bottom && b.bottom - (b === list[list.length - 1] ? 9 : 8) < a.bottom) {
          overlaps.push(`${a.text} と ${b.text}`);
        }
      }
    });
    expect(overlaps).toEqual([]);
  });
});
