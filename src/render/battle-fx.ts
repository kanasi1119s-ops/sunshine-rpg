/**
 * 戦闘の見た目の演出。対象の上に重ねる絵（斬撃・炎・風・氷・回復など）と数字、
 * 戦闘が始まるときの画面の切り替え。どれも経過時間だけから形が決まる。
 */
import type { BattleEffect, BattleElement } from "../game/battle/battle-effect";

export interface FxRect {
  x: number;
  y: number;
  w: number;
  h: number;
}

export const INTRO_DURATION = 450;
const INTRO_STRIPES = 8;

/** 戦闘の始まりで、黒い帯が左右に交互に引いていくときの、帯の残りの幅（0〜画面の幅）。 */
export function introStripeWidth(elapsedMs: number, screenWidth: number): number {
  const progress = Math.min(1, Math.max(0, elapsedMs / INTRO_DURATION));
  return Math.round(screenWidth * (1 - progress));
}

export function drawBattleIntro(ctx: CanvasRenderingContext2D, elapsedMs: number, width: number, height: number): void {
  const remain = introStripeWidth(elapsedMs, width);
  if (remain <= 0) {
    return;
  }
  const stripe = Math.ceil(height / INTRO_STRIPES);
  ctx.fillStyle = "#08040f";
  for (let i = 0; i < INTRO_STRIPES; i++) {
    ctx.fillRect(i % 2 === 0 ? 0 : width - remain, i * stripe, remain, stripe);
  }
}

const COLORS: Record<BattleElement, [string, string]> = {
  slash: ["#ffffff", "#9fd8ff"],
  strike: ["#ffd0c0", "#ff5040"],
  fire: ["#ffd860", "#ff6a20"],
  wind: ["#e8fff0", "#70d8a0"],
  ice: ["#f0fbff", "#70b8ff"],
  heal: ["#eaffd8", "#60e080"],
  buff: ["#fff2b0", "#f2b830"],
  debuff: ["#e8c8ff", "#9050d0"],
  sleep: ["#e0e8ff", "#8090e0"],
};

/** 絵の部品1つ（対象の四角の中の割合で場所を決める）。 */
export interface FxParticle {
  x: number;
  y: number;
  size: number;
}

/** 経過（0〜1）に応じた、部品の場所。上がるもの・落ちるもの・回るものを属性で分ける。 */
export function fxParticles(element: BattleElement, progress: number): FxParticle[] {
  const count = 7;
  return Array.from({ length: count }, (_, i) => {
    const spread = (i + 0.5) / count;
    const lag = (i % 3) * 0.12;
    const t = Math.min(1, Math.max(0, progress * 1.25 - lag));
    const size = 2 + (i % 3);
    switch (element) {
      case "fire":
      case "heal":
      case "buff":
        return { x: spread, y: 0.95 - t * 0.85, size };
      case "ice":
      case "debuff":
        return { x: spread, y: 0.05 + t * 0.85, size };
      case "wind": {
        const angle = spread * Math.PI * 2 + progress * Math.PI * 3;
        return { x: 0.5 + Math.cos(angle) * 0.45, y: 0.5 + Math.sin(angle) * 0.3, size };
      }
      case "sleep":
        return { x: 0.5 + spread * 0.4, y: 0.6 - t * 0.55, size };
      default: {
        // 斬撃・打撃は、中心から外へ飛び散る
        const angle = spread * Math.PI * 2;
        return { x: 0.5 + Math.cos(angle) * t * 0.5, y: 0.5 + Math.sin(angle) * t * 0.5, size };
      }
    }
  });
}

function drawParticle(ctx: CanvasRenderingContext2D, element: BattleElement, x: number, y: number, s: number): void {
  if (element === "sleep") {
    ctx.fillText("z", x, y);
  } else if (element === "buff" || element === "debuff") {
    // 上向き・下向きの矢印
    const dir = element === "buff" ? -1 : 1;
    ctx.fillRect(x, y - 3, 2, 6);
    ctx.fillRect(x - 2, y + dir * 2 - 1, 6, 2);
  } else if (element === "heal") {
    ctx.fillRect(x - s, y, s * 2 + 1, 1);
    ctx.fillRect(x, y - s, 1, s * 2 + 1);
  } else if (element === "ice") {
    ctx.fillRect(x, y - s, 2, s * 2);
    ctx.fillRect(x - 1, y - 1, 4, 2);
  } else if (element === "wind") {
    ctx.fillRect(x - s, y, s * 3, 1);
  } else {
    ctx.fillRect(x, y, s, s);
  }
}

export function drawTargetFx(ctx: CanvasRenderingContext2D, rect: FxRect, effect: BattleEffect, progress: number): void {
  const { element, amount } = effect;
  if (!element || progress >= 1) {
    return;
  }
  const [light, deep] = COLORS[element];
  ctx.save();
  ctx.globalAlpha = Math.min(1, (1 - progress) * 2);
  ctx.font = "10px monospace";
  ctx.textBaseline = "top";

  // 斬撃は、ななめの線が走る
  if ((element === "slash" || element === "strike") && progress < 0.4) {
    const t = Math.min(1, progress / 0.25);
    ctx.lineWidth = effect.kind === "crit" ? 4 : 2;
    ctx.strokeStyle = light;
    ctx.beginPath();
    ctx.moveTo(rect.x + rect.w * 0.85, rect.y + rect.h * 0.15);
    ctx.lineTo(rect.x + rect.w * (0.85 - 0.7 * t), rect.y + rect.h * (0.15 + 0.7 * t));
    ctx.stroke();
  }
  fxParticles(element, progress).forEach((p, i) => {
    ctx.fillStyle = i % 2 === 0 ? light : deep;
    drawParticle(ctx, element, Math.round(rect.x + p.x * rect.w), Math.round(rect.y + p.y * rect.h), p.size);
  });

  if (amount !== undefined) {
    const text = String(amount);
    ctx.font = effect.kind === "crit" ? "bold 16px monospace" : "bold 12px monospace";
    // 出た瞬間にはねて、そのあと止まる
    const hop = progress < 0.3 ? Math.sin((progress / 0.3) * Math.PI) * 8 : 0;
    const x = Math.round(rect.x + rect.w / 2 - ctx.measureText(text).width / 2);
    const y = Math.max(1, Math.round(rect.y + rect.h * 0.3 - hop));
    ctx.fillStyle = "#14081c";
    for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) {
      ctx.fillText(text, x + dx, y + dy);
    }
    ctx.fillStyle = element === "heal" ? "#90ff90" : element === "strike" ? "#ff8070" : "#ffffff";
    ctx.fillText(text, x, y);
  }
  ctx.restore();
}
