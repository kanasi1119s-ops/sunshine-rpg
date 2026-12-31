import { pickHint } from "../input/hint-text";
import { COMMANDS, type BattleUiState } from "../game/battle/battle-controller";
import type { BattleState, Combatant } from "../game/battle/types";
import { baseEnemyId, findCombatant } from "../game/battle/types";
import { SPRITE_DATA } from "../game/art/sprite-data.generated";
import { getSpriteCanvas } from "../game/art/sprite";
import { hueOfHex, mobPalette } from "../game/art/mob-palette";
import { getBackdropCanvas, type Biome } from "./battle-backdrop";
import { drawWindow } from "./ui-frame";
import { NO_INSETS, type BattleInsets } from "../input/battle-insets";
import { PORTRAITS } from "../game/portrait/portraits";
import { spriteSpecFromPortrait } from "../game/sprite/character-specs";
import { drawSprite } from "./sprite-renderer";
import { frameAt, SPRITE_FEET_ROW } from "../game/sprite/overworld-sprite";

let currentBiome: Biome = "grass";
/** これから始まる戦闘の背景（場所）を決める。 */
export function setBattleBiome(biome: Biome): void {
  currentBiome = biome;
}
import { wrapText } from "./text-wrap";
import { shakeOffset, TARGET_FX_DURATION, type BattleEffect } from "../game/battle/battle-effect";
import { drawTargetFx, type FxRect } from "./battle-fx";

/** 進行中の演出（種類と経過ミリ秒）。 */
export interface BattleEffectView {
  effect: BattleEffect;
  elapsedMs: number;
}
import { buildMonsterCells, MONSTER_GRID_SIZE, MONSTERS } from "../game/monster/monsters";

const LINE_HEIGHT = 12;
/** 選べない項目の文字の色。 */
export const DISABLED_COLOR = "#808080";
/** 味方の状態表示の、1人ぶんの行の高さ（名前と体力の棒、そのすきま）。 */
const PARTY_ROW_HEIGHT = 16;

function drawHpBar(
  ctx: CanvasRenderingContext2D,
  combatant: Combatant,
  x: number,
  y: number,
  width: number,
  height = 4,
): void {
  const ratio = combatant.maxHp > 0 ? combatant.hp / combatant.maxHp : 0;
  ctx.fillStyle = "#333";
  ctx.fillRect(x, y, width, height);
  ctx.fillStyle = ratio > 0.3 ? "#4caf50" : "#e05555";
  ctx.fillRect(x, y, width * Math.max(0, ratio), height);
}

/** 状態表示の下に敷く、うすい暗い板の色。明るい空や雲の上でも文字が読めるようにする。 */
const PLATE_COLOR = "rgba(16, 16, 40, 0.76)";

/** 敵の名前と体力の棒（板つき）。 */
function drawEnemyLabel(
  ctx: CanvasRenderingContext2D,
  enemy: Combatant,
  x: number,
  nameY: number,
  barY: number,
  barWidth: number,
): void {
  const width = Math.max(ctx.measureText(enemy.name).width, barWidth);
  ctx.fillStyle = PLATE_COLOR;
  ctx.fillRect(x - 3, nameY - 2, width + 6, barY - nameY + 8);
  ctx.fillStyle = "#f0f0f0";
  shadowText(ctx, enemy.name, x, nameY);
  drawHpBar(ctx, enemy, x, barY, barWidth);
}

/**
 * `MONSTERS`に登録がある敵は、手続き的なドット絵で描く。未登録の敵
 * （動作確認用の仮データなど）や、倒された敵は、これまで通り色付き
 * 四角のままにする（倒れた・消えたことが一目で分かるように）。
 */
function drawEnemySprite(
  ctx: CanvasRenderingContext2D,
  enemy: Combatant,
  x: number,
  y: number,
  size: number,
): void {
  const spec = enemy.hp > 0 ? MONSTERS[baseEnemyId(enemy.id)] : undefined;
  if (!spec) {
    ctx.fillStyle = enemy.hp > 0 ? "#8a4a4a" : "#333";
    ctx.fillRect(x, y, size, size);
    return;
  }
  const cellSize = size / MONSTER_GRID_SIZE;
  for (const cell of buildMonsterCells(spec)) {
    ctx.fillStyle = cell.color;
    ctx.fillRect(x + cell.col * cellSize, y + cell.row * cellSize, cellSize, cellSize);
  }
}

/** 雑魚の敵の絵（64×64。形ごとの手描きの絵を、地方の色相で塗る）。描けたら true。 */
function drawMobSprite(ctx: CanvasRenderingContext2D, enemy: Combatant, x: number, y: number, size = 64): boolean {
  // その敵だけの絵（`enemy:<id>`、96×96。AIの下絵→ドット絵化→手直し→エディタで描いたもの）があれば、それを使う
  const own = enemy.hp > 0 ? getSpriteCanvas(`enemy:${baseEnemyId(enemy.id)}`, SPRITE_DATA) : null;
  if (own) {
    ctx.imageSmoothingEnabled = true;
    ctx.imageSmoothingQuality = "high";
    ctx.drawImage(own, x, y, size, size);
    return true;
  }
  const spec = enemy.hp > 0 ? MONSTERS[baseEnemyId(enemy.id)] : undefined;
  if (!spec?.shape || spec.shape === "blob") {
    return false;
  }
  const canvas = getSpriteCanvas(`mob:${spec.shape}`, SPRITE_DATA, mobPalette(hueOfHex(spec.body)));
  if (!canvas) {
    return false;
  }
  ctx.imageSmoothingEnabled = false;
  ctx.drawImage(canvas, x, y, size, size);
  return true;
}

/** ボスの大きな絵（256×256）。あれば画面の中央に大きく描く。描けたら true。 */
/** 戦闘画面の左右: 敵が右、味方が左（`ENEMIES_ON_RIGHT` を false にすると逆になる）。 */
const ENEMIES_ON_RIGHT = false;

/** 敵の側の、絵の左端x（絵の幅 w。画面の端から余白を空ける）。 */
/** 敵と味方の、画面の左右のふちからのもとの間隔。画面上のボタンがこれより内側までかぶるときは、その分だけ寄せる。 */
const ENEMY_MARGIN = 14;
const PARTY_MARGIN = 24;

function enemySideX(screenWidth: number, w: number, shift: number): number {
  return ENEMIES_ON_RIGHT ? screenWidth - w - 16 : 16 + shift;
}

const partySpecCache = new Map<string, ReturnType<typeof spriteSpecFromPortrait> | null>();
function partySpecFor(name: string): ReturnType<typeof spriteSpecFromPortrait> | null {
  if (!partySpecCache.has(name)) {
    const portrait = PORTRAITS[name];
    partySpecCache.set(name, portrait ? spriteSpecFromPortrait(portrait, name) : null);
  }
  return partySpecCache.get(name) ?? null;
}

function drawBossSprite(ctx: CanvasRenderingContext2D, enemy: Combatant, screenWidth: number, shift: number): boolean {
  if (enemy.hp <= 0) {
    return false;
  }
  const canvas = getSpriteCanvas(`boss:${baseEnemyId(enemy.id)}`, SPRITE_DATA);
  if (!canvas) {
    return false;
  }
  // 敵の側（右）に大きく描き、名前とHPは絵の下に置く
  const size = 132;
  const x = enemySideX(screenWidth, size, shift);
  ctx.imageSmoothingEnabled = true;
  ctx.imageSmoothingQuality = "high";
  ctx.drawImage(canvas, x, 2, size, size);
  drawEnemyLabel(ctx, enemy, x, 136, 150, size);
  return true;
}

function renderBattleBody(
  ctx: CanvasRenderingContext2D,
  battleState: BattleState,
  uiState: BattleUiState,
  screenWidth: number,
  screenHeight: number,
  effectView?: BattleEffectView | null,
  insets: BattleInsets = NO_INSETS,
): void {
  const enemyShift = Math.max(0, insets.left - ENEMY_MARGIN);
  const partyShift = Math.max(0, insets.right - PARTY_MARGIN);
  ctx.fillStyle = "#1c1030";
  ctx.fillRect(0, 0, screenWidth, screenHeight);
  const backdrop = getBackdropCanvas(currentBiome, screenWidth, screenHeight - 56);
  if (backdrop) {
    ctx.drawImage(backdrop, 0, 0);
  }

  const progress = effectView ? effectView.elapsedMs / effectView.effect.duration : 1;
  const active = effectView && progress < 1 ? effectView.effect.kind : null;

  ctx.font = "10px monospace";
  ctx.textBaseline = "top";

  // 会心の一撃のときは、敵だけを短く小きざみにゆらす。
  const enemyShake = active === "crit" && effectView ? shakeOffset(progress, effectView.elapsedMs) : 0;
  ctx.save();
  ctx.translate(enemyShake, 0);
  // 対象の上に絵と数字を出すため、描いた場所を名前ごとに覚えておく
  const anchors = new Map<string, FxRect>();
  const bossSize = 132;
  const drawEnemy = (enemy: Combatant, index: number): void => {
    if (drawBossSprite(ctx, enemy, screenWidth, enemyShift)) {
      return;
    }
    // 1体だけの強敵（ボス・神など、体力が大きい敵）は、敵の側に大きく描く。
    if (battleState.enemies.length === 1 && enemy.maxHp >= 250 && enemy.hp > 0 && MONSTERS[baseEnemyId(enemy.id)]) {
      const size = 80;
      const bx = enemySideX(screenWidth, 128, enemyShift);
      // 手描きの絵がある形は、2倍（128）で大きく描く（きれいに拡大できる整数倍）
      if (drawMobSprite(ctx, enemy, bx, 2, 128)) {
        drawEnemyLabel(ctx, enemy, bx, 134, 148, 110);
        return;
      }
      drawEnemySprite(ctx, enemy, bx + 24, 10, size);
      drawEnemyLabel(ctx, enemy, bx, 134, 148, 110);
      return;
    }
    // ふつうの敵は、敵の側に、少しずらして縦に並べる（名前とHPは絵の内側＝画面の中央がわ）
    const stagger = (index % 2) * 34;
    const sx = ENEMIES_ON_RIGHT ? screenWidth - 64 - ENEMY_MARGIN - stagger : ENEMY_MARGIN + enemyShift + stagger;
    const sy = 4 + index * 48;
    const labelX = ENEMIES_ON_RIGHT ? sx - 70 : sx + 68;
    if (drawMobSprite(ctx, enemy, sx, sy)) {
      drawEnemyLabel(ctx, enemy, labelX, sy + 20, sy + 34, 64);
      return;
    }
    drawEnemySprite(ctx, enemy, sx + 12, sy + 10, 40);
    drawEnemyLabel(ctx, enemy, labelX, sy + 20, sy + 34, 40);
  };
  battleState.enemies.forEach((enemy, index) => {
    const big = getSpriteCanvas(`boss:${baseEnemyId(enemy.id)}`, SPRITE_DATA) !== null;
    const huge = battleState.enemies.length === 1 && enemy.maxHp >= 250;
    const stagger = (index % 2) * 34;
    const smallX = ENEMIES_ON_RIGHT ? screenWidth - 64 - ENEMY_MARGIN - stagger : ENEMY_MARGIN + enemyShift + stagger;
    anchors.set(
      enemy.name,
      big || huge
        ? { x: enemySideX(screenWidth, bossSize, enemyShift), y: 2, w: bossSize, h: bossSize }
        : { x: smallX, y: 4 + index * 48, w: 64, h: 64 },
    );
    if (enemy.hp > 0) {
      drawEnemy(enemy, index);
      return;
    }
    // 倒した直後は、沈みながら消える。そのあとは何も描かない。
    if (active === "down" && effectView?.effect.target === enemy.name) {
      ctx.save();
      ctx.globalAlpha = 1 - progress;
      ctx.translate(0, Math.round(progress * 10));
      drawEnemy({ ...enemy, hp: 1 }, index);
      ctx.restore();
    }
  });

  ctx.restore();

  // 敵への命中・会心・撃破・回復の光（敵のいる上の部分だけ）。
  // 味方がダメージを受けたときは、画面のふちを赤くする（ゆれに重ねる）。
  if (active === "shake") {
    ctx.fillStyle = `rgba(220, 40, 40, ${0.18 * (1 - progress)})`;
    ctx.fillRect(0, 0, screenWidth, screenHeight - 56);
  }
  // 対象が分かるときは、対象の上の絵で見せるので、画面全体を光らせるのは会心だけにする
  if (active && active !== "shake" && (active === "crit" || !effectView?.effect.target)) {
    const fade = 1 - progress;
    const color = active === "heal" ? "80, 220, 120" : active === "crit" ? "255, 210, 90" : "255, 255, 255";
    const alpha = (active === "down" ? 0.25 : active === "heal" ? 0.22 : 0.35) * fade;
    ctx.fillStyle = `rgba(${color}, ${alpha})`;
    ctx.fillRect(0, 0, screenWidth, screenHeight - 56);
  }

  // 味方は、味方の側（右）の地面の上に、2列にずらして立つ。名前・HP・MPは上に小さく並べる。
  const count = battleState.party.length;
  const nowMs = typeof performance !== "undefined" ? performance.now() : 0;
  const SPR = 1; // 歩く絵（16×32）を等倍で描く（5人でも重ならない大きさ）
  const groundY = screenHeight - 56 - 4; // 手前の列の足元
  const textX = ENEMIES_ON_RIGHT ? 8 : screenWidth - 128;
  // 明るい空の上でも読めるように、状態表示の下に、うすい暗い板を敷く。
  ctx.fillStyle = PLATE_COLOR;
  ctx.fillRect(textX - 4, 0, 128, count * PARTY_ROW_HEIGHT + 2);
  battleState.party.forEach((member, index) => {
    const isActing = uiState.kind === "command" && uiState.actorId === member.id;
    // 状態表示（1人1行）。6人でも、体力の棒と次の人の名前のあいだが空く間隔にする。
    const ty = 2 + index * PARTY_ROW_HEIGHT;
    ctx.fillStyle = isActing ? "#f2c14e" : "#f0f0f0";
    shadowText(ctx, `${member.name.split(/[\s　]/)[0]} ${member.hp}/${member.maxHp} MP${member.mp}`, textX, ty);
    drawHpBar(ctx, member, textX, ty + 10, 118, 3);
    // 地面に立つ姿
    const spec = partySpecFor(member.name.split(/[\s　]/)[0]);
    if (!spec || member.hp <= 0) {
      return;
    }
    const row = index % 2;
    const col = Math.floor(index / 2);
    const feetY = groundY - row * 18;
    const leftX = ENEMIES_ON_RIGHT ? 20 + col * 30 + row * 14 : screenWidth - 40 - partyShift - col * 30 - row * 14;
    const x = leftX + (isActing ? (ENEMIES_ON_RIGHT ? 4 : -4) : 0);
    anchors.set(member.name, { x, y: feetY - SPR * (SPRITE_FEET_ROW + 1), w: 16, h: SPRITE_FEET_ROW + 1 });
    const step = isActing ? frameAt(true, nowMs) : 0;
    ctx.fillStyle = "rgba(0,0,0,0.28)";
    ctx.fillRect(x + 1, feetY - 2, 14, 3); // 足元の影
    ctx.save();
    ctx.translate(x, feetY - SPR * (SPRITE_FEET_ROW + 1));
    ctx.scale(SPR, SPR);
    drawSprite(ctx, spec, ENEMIES_ON_RIGHT ? "right" : "left", step, 0, 0);
    ctx.restore();
  });

  const target = effectView?.effect.target;
  const anchor = target === undefined ? undefined : anchors.get(target);
  if (effectView && anchor) {
    drawTargetFx(ctx, anchor, effectView.effect, effectView.elapsedMs / TARGET_FX_DURATION);
  }

  const boxY = screenHeight - 56;
  drawWindow(ctx, 2, boxY, screenWidth - 4, 54);
  ctx.fillStyle = "#f0f0f0";

  // 選び直せる画面では、もどるキーを右上に小さく出す（コマンド画面は、2人目から）。
  const firstAlive = battleState.party.find((m) => m.hp > 0)?.id;
  if (uiState.kind === "skillList" || uiState.kind === "target" || (uiState.kind === "command" && uiState.actorId !== firstAlive)) {
    ctx.fillStyle = "#a8a8c0";
    const hint = pickHint("X：もどる", "");
    ctx.fillText(hint, screenWidth - 10 - ctx.measureText(hint).width, boxY + 6);
    ctx.fillStyle = "#f0f0f0";
  }

  if (uiState.kind === "command") {
    const actor = findCombatant(battleState, uiState.actorId);
    ctx.fillText(`${actor?.name ?? ""} の コマンド`, 8, boxY + 6);
    COMMANDS.forEach((command, index) => {
      const cursor = index === uiState.cursor ? "▶" : " ";
      // どうぐは、残りの数を添える（使い切ったら暗くする）。
      const stock = command.kind === "item" ? uiState.itemStock : undefined;
      const label = stock === undefined ? command.label : `${command.label}（${stock}）`;
      const disabled = stock === 0 || (command.kind === "skill" && uiState.skillDisabled);
      ctx.fillStyle = disabled ? DISABLED_COLOR : "#f0f0f0";
      ctx.fillText(`${cursor} ${label}`, 16 + (index % 3) * 90, boxY + 20 + Math.floor(index / 3) * LINE_HEIGHT);
    });
    return;
  }

  if (uiState.kind === "skillList") {
    // 覚えた特技が多いときは、6つ（2列×3行）ずつのページに分けて見せる。
    const perPage = 6;
    const page = Math.floor(uiState.cursor / perPage);
    const pages = Math.ceil(uiState.skills.length / perPage);
    ctx.fillText(pages > 1 ? `どのとくぎ？（${page + 1}/${pages}）` : "どのとくぎ？", 8, boxY + 6);
    const actorMp = findCombatant(battleState, uiState.actorId)?.mp ?? Infinity;
    uiState.skills.slice(page * perPage, (page + 1) * perPage).forEach((skill, i) => {
      const index = page * perPage + i;
      const cursor = index === uiState.cursor ? "▶" : " ";
      // MPが足りない特技は、暗く出す。3行目が下の枠に寄らないよう、題のすぐ下から並べる。
      ctx.fillStyle = skill.mpCost > actorMp ? DISABLED_COLOR : "#f0f0f0";
      ctx.fillText(`${cursor} ${skill.name} MP${skill.mpCost}`, 16 + (i % 2) * 140, boxY + 17 + Math.floor(i / 2) * 11);
    });
    return;
  }

  if (uiState.kind === "target") {
    ctx.fillText("だれに？", 8, boxY + 6);
    uiState.candidateIds.forEach((id, index) => {
      const target = findCombatant(battleState, id);
      const cursor = index === uiState.cursor ? "▶" : " ";
      // 6人ぶんでも入るよう、3列×2行に並べる。
      ctx.fillText(`${cursor} ${target?.name ?? id}`, 16 + (index % 3) * 125, boxY + 20 + Math.floor(index / 3) * LINE_HEIGHT);
    });
    return;
  }

  if (uiState.kind === "message") {
    // 長いメッセージ（長い名前・特技名）は、コマンド欄の幅で折り返す（最大4行）。
    const lines = wrapText(uiState.text, screenWidth - 16, (segment) => ctx.measureText(segment).width);
    lines.slice(0, 4).forEach((line, i) => ctx.fillText(line, 8, boxY + 6 + i * LINE_HEIGHT));
    return;
  }

  const outcomeText =
    uiState.outcome === "won" ? "勝利した！" : uiState.outcome === "lost" ? "全滅してしまった…" : "逃げ出した";
  ctx.fillText(outcomeText, 8, boxY + 6);
  if (uiState.outcome === "lost") {
    // 詰まらないように、次にできることを伝える（ボスは、町の装備を持っている想定の強さ）。
    ctx.fillText(DEFEAT_HINT, 8, boxY + 6 + LINE_HEIGHT);
  }
}

/**
 * 勝ったあとの「経験値と灯貨」の文を、下の窓の「勝利した！」の下に描く。
 * 全員がレベルアップすると長くなるので、窓の幅で折り返す（最大3行）。
 */
export function renderVictoryMessage(
  ctx: CanvasRenderingContext2D,
  message: string,
  screenWidth: number,
  screenHeight: number,
): void {
  ctx.fillStyle = "#f2c14e";
  ctx.font = "10px monospace";
  ctx.textBaseline = "top";
  const lines = wrapByPhrase(message, screenWidth - 16, (segment) => ctx.measureText(segment).width);
  lines.slice(0, 3).forEach((line, i) => ctx.fillText(line, 8, screenHeight - 56 + 6 + (i + 1) * LINE_HEIGHT));
}

/** 「、」と空白のあとで折り返し、仲間の名前が行の途中で切れないようにする。 */
function wrapByPhrase(text: string, maxWidth: number, measure: (segment: string) => number): string[] {
  const lines: string[] = [""];
  for (const phrase of text.split(/(?<=[、 ])/)) {
    const last = lines[lines.length - 1];
    if (last && measure(last + phrase) > maxWidth) {
      lines.push(phrase);
    } else {
      lines[lines.length - 1] = last + phrase;
    }
  }
  return lines;
}

/** 全滅したときのヒント。 */
export const DEFEAT_HINT = "町の武具屋で装備をそろえるか、レベルを上げよう。";

/** 背景が明るい所でも読めるよう、暗い影をつけて文字を描く。 */
function shadowText(ctx: CanvasRenderingContext2D, text: string, x: number, y: number): void {
  const fill = ctx.fillStyle;
  ctx.fillStyle = "rgba(10, 8, 24, 0.85)";
  ctx.fillText(text, x + 1, y + 1);
  ctx.fillText(text, x - 1, y + 1);
  ctx.fillStyle = fill;
  ctx.fillText(text, x, y);
}

/** 戦闘画面を描く。味方がダメージを受けたときは画面全体をゆらす。 */
export function renderBattle(
  ctx: CanvasRenderingContext2D,
  battleState: BattleState,
  uiState: BattleUiState,
  screenWidth: number,
  screenHeight: number,
  effectView?: BattleEffectView | null,
  insets: BattleInsets = NO_INSETS,
): void {
  ctx.save();
  if (effectView && effectView.effect.kind === "shake") {
    ctx.translate(shakeOffset(effectView.elapsedMs / effectView.effect.duration, effectView.elapsedMs), 0);
  }
  renderBattleBody(ctx, battleState, uiState, screenWidth, screenHeight, effectView, insets);
  ctx.restore();
}
