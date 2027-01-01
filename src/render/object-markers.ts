import { shadeColor } from "../game/color-utils";

/**
 * マップ上の「物」（宝箱・木箱・階段・石碑・機械・祭壇・焦げ跡・荷馬車）の絵。1マス（16×16）に、
 * 縁取り・地の色・影の2〜3段で描く（ハイライトなし、光は左上）。種類は、物のIDに含まれる言葉で決める（`character-specs.ts`の OBJECT_WORDS）。
 */
export type ObjectKind = "beacon" | "boat" | "chest" | "crate" | "stairs" | "tablet" | "machine" | "altar" | "scorch" | "wagon" | "trace" | "mound" | "lamp"
  | "footprint" | "marten" | "letter" | "post" | "planks" | "rope" | "papers" | "books" | "flowers" | "rock"
  | "shrine" | "helmet" | "sword" | "cloth" | "flag" | "firewood" | "well" | "sleeper" | "bed" | "generic";

export function objectKindOf(id: string): ObjectKind {
  const words = id.split("-");
  const has = (...ws: string[]): boolean => words.some((w) => ws.includes(w));
  if (has("beacon")) return "beacon";
  if (has("trace")) return "trace";
  if (has("mound")) return "mound";
  if (has("lamp")) return "lamp";
  if (has("ferry")) return "boat";
  if (has("chest")) return "chest";
  if (has("crate")) return "crate";
  if (has("stairs", "entrance")) return "stairs";
  if (has("tablet", "note", "mural", "lore", "record", "ledger", "log", "echo", "truth")) return "tablet";
  if (has("machine", "panel", "console")) return "machine";
  if (has("altar", "pedestal", "circle", "fork", "gate")) return "altar";
  if (has("scorch", "excavation")) return "scorch";
  if (has("wagon")) return "wagon";
  return "generic";
}

const INK = "#1c1410";

/** 光がともっている環灯台の番号（`main.ts` が、毎フレーム、フラグから入れる）。 */
let litBeacons = new Set<number>();
export function setLitBeacons(lit: Set<number>): void {
  litBeacons = lit;
}

/** ともっている灯柱のID（`main.ts` が、毎フレーム、フラグから入れる）。 */
let litLamps = new Set<string>();
export function setLitLamps(lit: Set<string>): void {
  litLamps = lit;
}

function r(ctx: CanvasRenderingContext2D, c: string, x: number, y: number, w: number, h: number): void {
  ctx.fillStyle = c;
  ctx.fillRect(x, y, w, h);
}

function ground(ctx: CanvasRenderingContext2D, x: number, y: number, w: number, h: number): void {
  r(ctx, "rgba(0,0,0,0.28)", x + 2, y + h - 3, w - 4, 2);
}

export function drawObjectMarker(ctx: CanvasRenderingContext2D, kind: ObjectKind, color: string, x: number, y: number, w: number, h: number, id = ""): boolean {
  if (kind === "generic") {
    return false;
  }
  ground(ctx, x, y, w, h);
  const top = y + h - 14;
  switch (kind) {
    case "beacon": {
      // 環灯台: 石の塔（左が地・右が影）と、てっぺんの火皿。ともると、神の色の炎と光が灯る。
      const no = Number(id.split("-").pop());
      const lit = litBeacons.has(no);
      const tx = x + 4;
      const ty = y - 10;
      r(ctx, INK, tx - 1, ty + 8, 10, 18);
      r(ctx, "#a8a8b4", tx, ty + 9, 4, 16);
      r(ctx, "#7a7a88", tx + 4, ty + 9, 4, 16);
      for (let k = 0; k < 4; k++) r(ctx, "#5a5a68", tx, ty + 12 + k * 4, 8, 1);
      r(ctx, INK, tx - 2, ty + 4, 12, 5);
      r(ctx, "#6a6a78", tx - 1, ty + 5, 10, 3);
      r(ctx, lit ? shadeColor(color, -0.2) : "#3a3a44", tx + 1, ty + 2, 6, 3);
      if (lit) {
        const t = typeof performance !== "undefined" ? performance.now() : 0;
        const flick = Math.sin(t / 110 + no) > 0 ? 1 : 0;
        r(ctx, color, tx + 2, ty - 2 - flick, 4, 5 + flick);
        r(ctx, "#fff8d0", tx + 3, ty - 0, 2, 3);
        const g = ctx.createRadialGradient(tx + 4, ty, 2, tx + 4, ty, 26);
        g.addColorStop(0, `${color}88`);
        g.addColorStop(1, `${color}00`);
        ctx.save();
        ctx.globalCompositeOperation = "lighter";
        ctx.fillStyle = g;
        ctx.fillRect(tx - 24, ty - 26, 56, 56);
        ctx.restore();
      }
      return true;
    }
    case "trace": {
      // 地面に残った跡（点々と続くくぼみ）
      for (const [dx, dy] of [[3, 10], [6, 7], [8, 11], [11, 5]]) {
        r(ctx, "#5a6a7a", x + dx, top + dy, 3, 3);
        r(ctx, shadeColor(color, -0.15), x + dx + 1, top + dy + 1, 2, 2);
      }
      return true;
    }
    case "mound": {
      // 雪の吹きだまり
      r(ctx, "#5a6a7a", x + 2, top + 6, w - 4, 8);
      r(ctx, "#5a6a7a", x + 5, top + 3, w - 9, 3);
      r(ctx, color, x + 3, top + 7, w - 6, 6);
      r(ctx, color, x + 6, top + 4, w - 11, 3);
      r(ctx, "#ffffff", x + 4, top + 7, 5, 2);
      r(ctx, shadeColor(color, -0.2), x + 9, top + 10, w - 12, 3);
      return true;
    }
    case "lamp": {
      // 灯柱。ともると、青白い灯りがつく。
      const lit = litLamps.has(id);
      r(ctx, INK, x + 6, top + 2, 4, 12);
      r(ctx, "#7a7a88", x + 7, top + 3, 2, 10);
      r(ctx, INK, x + 4, top - 4, 8, 8);
      r(ctx, lit ? "#bfe8ff" : "#3a3a44", x + 5, top - 3, 6, 6);
      if (lit) r(ctx, "#ffffff", x + 7, top - 2, 2, 3);
      return true;
    }
    case "boat": {
      // 渡し場の小舟と桟橋
      r(ctx, "#6a4a2a", x, y + h - 5, w, 2);
      r(ctx, INK, x + 1, y + h - 9, 14, 6);
      r(ctx, "#a0723c", x + 2, y + h - 8, 12, 4);
      r(ctx, "#74502a", x + 8, y + h - 8, 6, 4);
      r(ctx, "#e8dcc0", x + 7, y + h - 15, 1, 6);
      r(ctx, "#f4f0e0", x + 8, y + h - 15, 4, 4);
      return true;
    }
    case "chest": {
      r(ctx, INK, x + 1, top + 3, w - 2, 11);
      r(ctx, "#8a5a2c", x + 2, top + 8, w - 4, 5);   // 胴
      r(ctx, "#6a4220", x + 9, top + 8, w - 11, 5);  // 胴（影の側）
      r(ctx, "#a8742e", x + 2, top + 4, w - 4, 4);   // ふた
      r(ctx, "#7a5020", x + 9, top + 4, w - 11, 4);
      r(ctx, "#e0b038", x + 2, top + 8, w - 4, 1);   // 金の帯
      r(ctx, "#e0b038", x + 7, top + 6, 2, 4);       // 錠
      r(ctx, "#6a4a10", x + 7, top + 8, 2, 1);
      return true;
    }
    case "crate": {
      r(ctx, INK, x + 1, top + 2, w - 2, 12);
      r(ctx, "#a0723c", x + 2, top + 3, w - 4, 10);
      r(ctx, "#7a5228", x + 9, top + 3, w - 11, 10);
      r(ctx, "#5a3a1c", x + 2, top + 3, w - 4, 1);
      for (let i = 0; i < 9; i++) {
        r(ctx, "#5a3a1c", x + 3 + i, top + 4 + i, 1, 1);
        r(ctx, "#5a3a1c", x + 11 - i, top + 4 + i, 1, 1);
      }
      return true;
    }
    case "stairs": {
      r(ctx, INK, x + 1, top + 2, w - 2, 12);
      for (let i = 0; i < 4; i++) {
        r(ctx, i % 2 ? "#6a6a78" : "#8a8a98", x + 2, top + 3 + i * 3, w - 4, 2);
        r(ctx, "#3a3a46", x + 2, top + 5 + i * 3, w - 4, 1);
      }
      return true;
    }
    case "tablet": {
      r(ctx, INK, x + 3, top, w - 6, 14);
      r(ctx, "#8a8f9c", x + 4, top + 1, w - 8, 12);
      r(ctx, "#686d7a", x + 9, top + 1, w - 13, 12);
      const glow = shadeColor(color, 0.3);
      for (let i = 0; i < 4; i++) {
        r(ctx, glow, x + 5 + (i % 2), top + 3 + i * 2, 4 - (i % 2), 1);
      }
      return true;
    }
    case "machine": {
      r(ctx, INK, x + 1, top + 3, w - 2, 11);
      r(ctx, "#6a7684", x + 2, top + 4, w - 4, 9);
      r(ctx, "#4a5462", x + 9, top + 4, w - 11, 9);
      r(ctx, "#2a323c", x + 3, top + 5, 6, 4);
      r(ctx, "#58d878", x + 4, top + 6, 1, 1);
      r(ctx, "#e85858", x + 6, top + 6, 1, 1);
      r(ctx, "#e8c858", x + 11, top + 6, 2, 2);
      r(ctx, "#8a96a4", x + 3, top + 11, 10, 1);
      return true;
    }
    case "altar": {
      r(ctx, INK, x + 2, top + 5, w - 4, 9);
      r(ctx, "#8a8a98", x + 3, top + 6, w - 6, 7);
      r(ctx, "#686876", x + 9, top + 6, w - 12, 7);
      r(ctx, "#a0a0ae", x + 3, top + 6, w - 6, 1);
      // 上に浮かぶ光の結晶（色は物の色）
      const c = shadeColor(color, 0.2);
      r(ctx, INK, x + 6, top, 4, 5);
      r(ctx, c, x + 7, top + 1, 2, 3);
      r(ctx, shadeColor(color, -0.3), x + 8, top + 2, 1, 2);
      return true;
    }
    case "sleeper":
    case "bed": {
      // 寝台。まくらは左。眠る人がいるときは、顔と髪と、盛り上がった掛け布を描く。
      r(ctx, INK, x + 1, top + 4, w - 2, 11);
      r(ctx, "#7a5a3a", x + 2, top + 5, w - 4, 9);
      r(ctx, "#e8e4d8", x + 3, top + 6, w - 6, 7);
      r(ctx, "#f8f6f0", x + 3, top + 7, 4, 5);
      if (kind === "bed") {
        r(ctx, shadeColor(color, -0.15), x + 11, top + 6, w - 14, 7);
        return true;
      }
      r(ctx, INK, x + 3, top + 6, 5, 2);
      r(ctx, "#e8b890", x + 4, top + 8, 3, 3);
      r(ctx, color, x + 7, top + 7, w - 10, 6);
      r(ctx, shadeColor(color, 0.3), x + 8, top + 8, w - 12, 1);
      return true;
    }
    case "scorch": {
      r(ctx, "rgba(20,12,8,0.55)", x + 2, top + 6, w - 4, 7);
      r(ctx, "rgba(20,12,8,0.7)", x + 4, top + 7, w - 8, 5);
      r(ctx, "#e8681c", x + 5, top + 9, 1, 1);
      r(ctx, "#f0a030", x + 9, top + 8, 1, 1);
      r(ctx, "#3a2a22", x + 3, top + 5, 2, 1);
      r(ctx, "#3a2a22", x + 11, top + 11, 2, 1);
      return true;
    }
    case "wagon": {
      r(ctx, INK, x, top + 3, w, 9);
      r(ctx, "#9a6a38", x + 1, top + 4, w - 2, 6);
      r(ctx, "#74502a", x + 9, top + 4, w - 11, 6);
      r(ctx, "#c8b078", x + 2, top + 2, w - 4, 2);   // 幌
      r(ctx, INK, x + 2, top + 10, 5, 5);
      r(ctx, "#5a4630", x + 3, top + 11, 3, 3);
      r(ctx, INK, x + 10, top + 10, 5, 5);
      r(ctx, "#5a4630", x + 11, top + 11, 3, 3);
      return true;
    }
    case "footprint": {
      // 小さな足あと（左右交互）
      for (const [dx, dy] of [[3, 10], [8, 8], [5, 4], [10, 2]]) {
        r(ctx, INK, x + dx, top + dy, 3, 3);
        r(ctx, INK, x + dx, top + dy - 2, 1, 1);
        r(ctx, INK, x + dx + 2, top + dy - 2, 1, 1);
      }
      return true;
    }
    case "marten": {
      // 灯り貂（このゲームの生き物）: 丸くなった小さな体と、光る尾の先
      r(ctx, INK, x + 3, top + 6, 10, 8);
      r(ctx, "#e8c080", x + 4, top + 7, 8, 6);
      r(ctx, "#b88a50", x + 8, top + 10, 4, 3);
      r(ctx, INK, x + 3, top + 4, 2, 3);
      r(ctx, INK, x + 7, top + 4, 2, 3);
      r(ctx, INK, x + 5, top + 9, 1, 1);
      r(ctx, INK, x + 8, top + 9, 1, 1);
      r(ctx, "#fff6b0", x + 12, top + 8, 3, 3);
      return true;
    }
    case "letter": {
      // 封筒
      r(ctx, INK, x + 2, top + 5, 12, 9);
      r(ctx, "#f0e8d0", x + 3, top + 6, 10, 7);
      for (let i = 0; i < 4; i++) {
        r(ctx, "#a09070", x + 3 + i, top + 6 + i, 2, 1);
        r(ctx, "#a09070", x + 11 - i, top + 6 + i, 2, 1);
      }
      r(ctx, "#c04838", x + 7, top + 9, 2, 2);
      return true;
    }
    case "post": {
      // 郵便の箱（柱の上の箱と、差し入れ口）
      r(ctx, INK, x + 7, top + 8, 3, 6);
      r(ctx, "#74502a", x + 8, top + 8, 1, 5);
      r(ctx, INK, x + 3, top - 1, 11, 10);
      r(ctx, "#3a7a9a", x + 4, top, 9, 8);
      r(ctx, "#2a5a74", x + 9, top, 4, 8);
      r(ctx, INK, x + 5, top + 2, 7, 1);
      r(ctx, "#f0e8d0", x + 6, top + 4, 4, 3);
      return true;
    }
    case "planks": {
      // 積んだ板
      for (let i = 0; i < 3; i++) {
        r(ctx, INK, x + 1 + (i % 2), top + 4 + i * 3, 13, 4);
        r(ctx, "#b88a50", x + 2 + (i % 2), top + 5 + i * 3, 11, 2);
        r(ctx, "#e0c088", x + 2 + (i % 2), top + 5 + i * 3, 2, 2);
      }
      return true;
    }
    case "rope": {
      // 束ねた縄
      r(ctx, INK, x + 3, top + 4, 10, 10);
      r(ctx, "#c8a868", x + 4, top + 5, 8, 8);
      r(ctx, "#8a6a38", x + 5, top + 6, 6, 6);
      r(ctx, "#c8a868", x + 6, top + 7, 4, 4);
      r(ctx, INK, x + 7, top + 8, 2, 2);
      r(ctx, "#c8a868", x + 12, top + 12, 3, 1);
      return true;
    }
    case "papers": {
      // 散らばった書類
      for (const [dx, dy] of [[1, 8], [7, 3], [6, 9]]) {
        r(ctx, INK, x + dx, top + dy, 8, 6);
        r(ctx, "#f0e8d0", x + dx + 1, top + dy + 1, 6, 4);
        r(ctx, "#8a8070", x + dx + 2, top + dy + 2, 4, 1);
      }
      return true;
    }
    case "books": {
      // 積んだ帳面
      const covers = ["#8a3a30", "#3a5a7a", "#5a7a40"];
      for (let i = 0; i < 3; i++) {
        r(ctx, INK, x + 2 + i, top + 3 + i * 3 + 1, 11, 4);
        r(ctx, covers[i], x + 3 + i, top + 5 + i * 3, 9, 2);
        r(ctx, "#f0e8d0", x + 10 + i, top + 5 + i * 3, 2, 2);
      }
      return true;
    }
    case "flowers": {
      // 供えられた花束
      r(ctx, "#4a7a3a", x + 7, top + 7, 2, 7);
      r(ctx, "#4a7a3a", x + 5, top + 8, 2, 3);
      r(ctx, "#4a7a3a", x + 9, top + 8, 2, 3);
      for (const [dx, dy, c] of [[3, 4, "#d890a0"], [7, 2, "#f0e8d0"], [10, 5, "#b0a0d0"]] as const) {
        r(ctx, INK, x + dx, top + dy, 5, 5);
        r(ctx, c, x + dx + 1, top + dy + 1, 3, 3);
        r(ctx, "#e0b038", x + dx + 2, top + dy + 2, 1, 1);
      }
      return true;
    }
    case "rock": {
      // 目じるしの岩（風が削った矢印のような筋）
      r(ctx, INK, x + 4, top + 1, 8, 4);
      r(ctx, INK, x + 2, top + 5, 12, 9);
      r(ctx, color, x + 5, top + 2, 6, 3);
      r(ctx, color, x + 3, top + 5, 10, 8);
      r(ctx, shadeColor(color, -0.3), x + 9, top + 5, 4, 8);
      r(ctx, shadeColor(color, -0.5), x + 5, top + 8, 6, 1);
      r(ctx, shadeColor(color, -0.5), x + 9, top + 7, 1, 3);
      return true;
    }
    case "shrine": {
      // 小さな祠
      r(ctx, INK, x + 2, top - 1, 12, 4);
      r(ctx, "#8a5a40", x + 3, top, 10, 2);
      r(ctx, INK, x + 3, top + 3, 10, 11);
      r(ctx, "#a8a8b4", x + 4, top + 3, 8, 10);
      r(ctx, "#2a2430", x + 6, top + 5, 4, 5);
      r(ctx, "#e8c858", x + 7, top + 7, 2, 2);
      return true;
    }
    case "helmet": {
      // 雪に埋もれた、錆びた兜
      r(ctx, INK, x + 4, top + 4, 8, 3);
      r(ctx, INK, x + 3, top + 6, 10, 6);
      r(ctx, "#8a7868", x + 5, top + 5, 6, 2);
      r(ctx, "#8a7868", x + 4, top + 7, 8, 4);
      r(ctx, "#a05a30", x + 9, top + 8, 3, 3);
      r(ctx, INK, x + 6, top + 9, 4, 2);
      r(ctx, "#e8f0f8", x + 1, top + 11, 14, 3);
      return true;
    }
    case "sword": {
      // 雪に刺さった、折れた剣の柄
      r(ctx, INK, x + 6, top, 4, 12);
      r(ctx, "#8a5a2c", x + 7, top + 1, 2, 5);
      r(ctx, "#7ac8e8", x + 7, top + 1, 2, 2);
      r(ctx, INK, x + 3, top + 5, 10, 4);
      r(ctx, "#8a96a4", x + 4, top + 6, 8, 2);
      r(ctx, "#8a96a4", x + 7, top + 9, 2, 3);
      r(ctx, "#e8f0f8", x + 2, top + 11, 12, 3);
      return true;
    }
    case "cloth": {
      // 色あせた布切れ
      r(ctx, INK, x + 2, top + 6, 12, 8);
      r(ctx, "#b07868", x + 3, top + 7, 10, 6);
      r(ctx, "#905a50", x + 9, top + 9, 4, 4);
      r(ctx, "#e8dcc0", x + 5, top + 9, 4, 1);
      r(ctx, "#e8dcc0", x + 4, top + 11, 3, 1);
      r(ctx, "#e8f0f8", x + 1, top + 12, 5, 2);
      return true;
    }
    case "flag": {
      // 目じるしの旗
      r(ctx, INK, x + 4, top - 4, 3, 18);
      r(ctx, "#c8b078", x + 5, top - 3, 1, 16);
      r(ctx, INK, x + 6, top - 4, 9, 8);
      r(ctx, "#d85040", x + 6, top - 3, 8, 6);
      r(ctx, "#a83830", x + 10, top - 1, 4, 4);
      return true;
    }
    case "firewood": {
      // 積んだ薪（切り口が見える）
      for (const [dx, dy] of [[2, 9], [6, 9], [10, 9], [4, 5], [8, 5], [6, 1]]) {
        r(ctx, INK, x + dx, top + dy, 5, 5);
        r(ctx, "#8a5a2c", x + dx + 1, top + dy + 1, 3, 3);
        r(ctx, "#e0c088", x + dx + 2, top + dy + 2, 1, 1);
      }
      return true;
    }
    case "well": {
      // 井戸
      r(ctx, INK, x + 2, top - 3, 2, 10);
      r(ctx, INK, x + 12, top - 3, 2, 10);
      r(ctx, "#8a5a2c", x + 1, top - 4, 14, 2);
      r(ctx, INK, x + 1, top + 5, 14, 9);
      r(ctx, "#8a8a98", x + 2, top + 6, 12, 7);
      r(ctx, "#2a5a8a", x + 4, top + 6, 8, 3);
      r(ctx, "#686876", x + 2, top + 11, 12, 1);
      return true;
    }
  }
  return false;
}
