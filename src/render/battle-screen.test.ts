import { describe, expect, it } from "vitest";
import { BattleController, type BattleUiState } from "../game/battle/battle-controller";
import { CHAPTER0_ITEM, createYugamiBoss } from "../game/battle/chapter0-enemies";
import { createMugikanoYugami } from "../game/battle/chapter1-enemies";
import { createGarasukoYugami } from "../game/battle/chapter2-enemies";
import { createTetsukusariYugami } from "../game/battle/chapter3-enemies";
import { createSanoneSunaarashiYugami } from "../game/battle/chapter4-enemies";
import { createKiriYogenYugami } from "../game/battle/chapter5-enemies";
import { createShimoharaShisakukiYugami } from "../game/battle/chapter6-enemies";
import { createFushimaKanshitakuYugami } from "../game/battle/chapter7-enemies";
import { createToushinBanninYugami } from "../game/battle/chapter8-enemies";
import { createKyotoukyuEdreaYugami } from "../game/battle/chapter9-enemies";
import { createDeepEchoYugami, createShogenYugami } from "../game/battle/chapter10-enemies";
import { createGodYugami, GODS } from "../game/battle/chapter11-enemies";
import { createDungeonEnemy, DUNGEON_ENEMIES } from "../game/battle/chapter12-enemies";
import type { BattleState, Combatant, Skill } from "../game/battle/types";
import { ENCOUNTER_ZONES, WORLD_ENCOUNTER_ZONES } from "../game/encounter/encounter";
import { battleSkillsOf } from "../game/job/party-job";
import { ADVANCED_JOBS, DIVINE_JOBS, INITIAL_JOBS, LEGEND_JOBS } from "../game/job/jobs";
import { DISABLED_COLOR, renderBattle, renderVictoryMessage } from "./battle-renderer";
import { RecordingContext, SCREEN_HEIGHT as H, SCREEN_WIDTH as W } from "./recording-context.test-helper";

const NAMES = ["ユーリ", "レト", "ミナ", "ガイド", "オルカ", "アヤメ"];
const PARTY: Combatant[] = NAMES.map((name) => ({
  id: name, name, maxHp: 9999, hp: 9999, maxMp: 999, mp: 999, attack: 999, defense: 999, speed: 999, isEnemy: false, guarding: false,
}));

const STORY_ENEMIES: Combatant[] = [
  createYugamiBoss(), createMugikanoYugami(), createGarasukoYugami(), createTetsukusariYugami(), createSanoneSunaarashiYugami(),
  createKiriYogenYugami(), createShimoharaShisakukiYugami(), createFushimaKanshitakuYugami(), createToushinBanninYugami(),
  createKyotoukyuEdreaYugami(), createDeepEchoYugami(), createShogenYugami(),
  ...GODS.map(createGodYugami), ...DUNGEON_ENEMIES.map(createDungeonEnemy),
];

/** 出てくる雑魚の名前（同じ種類が3体のときのA〜C付き）。 */
const MOB_NAMES = [...new Set([...Object.values(ENCOUNTER_ZONES), ...Object.values(WORLD_ENCOUNTER_ZONES)].flatMap((z) => z.names))];
const mobs = (name: string): Combatant[] =>
  ["A", "B", "C"].map((letter, i) => ({ ...STORY_ENEMIES[0], id: `mob#${i}`, name: `${name}${letter}`, maxHp: 100, hp: 100 }));

const LONGEST_ENEMY = [...STORY_ENEMIES.map((e) => e.name), ...MOB_NAMES.map((n) => `${n}C`)].sort((a, b) => b.length - a.length)[0];

const ALL_SKILLS: Skill[] = battleSkillsOfAll();
function battleSkillsOfAll(): Skill[] {
  const jobs = [...INITIAL_JOBS, ...ADVANCED_JOBS, ...DIVINE_JOBS, ...LEGEND_JOBS];
  const mastery = Object.fromEntries(jobs.map((j) => [j.id, 999999]));
  return jobs.flatMap((job) => battleSkillsOf({ equipped: job.id, mastery }, true));
}

function draw(state: BattleState, ui: BattleUiState): RecordingContext {
  const ctx = new RecordingContext();
  renderBattle(ctx as unknown as CanvasRenderingContext2D, state, ui, W, H);
  return ctx;
}

/** 同じ高さに並ぶ文字どうしが、重ならない。 */
function expectNoOverlap(ctx: RecordingContext): void {
  // 敵の名前は影として同じ文字を重ねて描くので、同じ文字どうしは比べない。
  for (const a of ctx.texts) {
    for (const b of ctx.texts) {
      if (a.text === b.text || a.bottom !== b.bottom || a.left > b.left) continue;
      expect(a.right, `${a.text} と ${b.text}`).toBeLessThanOrEqual(b.left);
    }
  }
}

/** 窓の外の文字（敵の名前・味方の状態）も含めて、画面の中におさまる。 */
function expectOnScreen(ctx: RecordingContext): void {
  for (const t of ctx.texts) {
    expect(t.left, t.text).toBeGreaterThanOrEqual(0);
    expect(t.right, t.text).toBeLessThanOrEqual(W);
    expect(t.bottom, t.text).toBeLessThanOrEqual(H - 2);
  }
  // 下の窓の中の文字は、窓の内側におさまる。
  const box = ctx.windows[ctx.windows.length - 1];
  for (const t of ctx.texts.filter((t) => t.bottom > H - 56)) {
    expect(t.right, t.text).toBeLessThanOrEqual(box.right - 3);
    expect(t.bottom, t.text).toBeLessThanOrEqual(box.bottom - 2);
  }
}

const state = (enemies: Combatant[]): BattleState => ({ party: PARTY, enemies, log: [], fled: false });

describe("戦闘の画面が、いちばん多い状態でも切れない", () => {
  it("敵の名前（雑魚3体・すべてのボス）と、味方6人の状態", () => {
    const ui: BattleUiState = { kind: "command", actorId: "ガイド", cursor: 2, itemStock: 99 };
    for (const enemies of [...MOB_NAMES.map(mobs), ...STORY_ENEMIES.map((e) => [e])]) {
      const ctx = draw(state(enemies), ui);
      expectOnScreen(ctx);
      expectNoOverlap(ctx);
      for (const enemy of enemies) {
        const label = ctx.texts.find((t) => t.text === enemy.name)!;
        // 敵の名前は、右の味方の状態表示にかからない。
        expect(label.right, enemy.name).toBeLessThanOrEqual(W - 128);
      }
    }
  });

  it("味方の状態表示は、体力の棒と次の人の名前のあいだが空いている", () => {
    const ctx = draw(state(mobs("歪み")), { kind: "command", actorId: "ユーリ", cursor: 0, itemStock: 1 });
    const rows = NAMES.map((name) => ctx.texts.find((t) => t.text.startsWith(`${name} `))!.bottom);
    // 文字（10px）の下に体力の棒（3px）があるので、行の間隔は15px以上ないと棒が次の名前に触れる。
    for (let i = 1; i < rows.length; i++) expect(rows[i] - rows[i - 1]).toBeGreaterThanOrEqual(15);
  });

  it("とくぎの一覧（全ジョブの特技、6件ずつのすべてのページ）", () => {
    expect(ALL_SKILLS.length).toBeGreaterThan(6);
    for (let cursor = 0; cursor < ALL_SKILLS.length; cursor++) {
      const ctx = draw(state(mobs("歪み")), { kind: "skillList", actorId: "ユーリ", skills: ALL_SKILLS, cursor });
      expectOnScreen(ctx);
      expectNoOverlap(ctx);
      expect(ctx.texts.some((t) => t.text.includes(`▶ ${ALL_SKILLS[cursor].name}`))).toBe(true);
    }
  });

  it("とくぎの一覧の3行目は、下の枠の線にかからない", () => {
    const ctx = draw(state(mobs("歪み")), { kind: "skillList", actorId: "ユーリ", skills: ALL_SKILLS, cursor: 0 });
    // 窓の内側の線は、画面の下から5px（下の窓の y+51）。そこより2px以上あける。
    const bottoms = ctx.texts.filter((t) => t.text.includes(" MP") && t.bottom > H - 56).map((t) => t.bottom);
    expect(bottoms.length).toBe(6);
    expect(Math.max(...bottoms)).toBeLessThanOrEqual(H - 56 + 49);
  });

  it("MPが足りない特技と、1つだけの特技の「とくぎ」は暗く出る", () => {
    const colors = new Map<string, string>();
    const ctx = new RecordingContext();
    const fillText = ctx.fillText.bind(ctx);
    ctx.fillText = (text: string, x: number, y: number) => {
      colors.set(text, ctx.fillStyle);
      fillText(text, x, y);
    };
    const low: BattleState = { ...state(mobs("歪み")), party: PARTY.map((c) => ({ ...c, mp: 3 })) };
    const skills: Skill[] = [
      { id: "a", name: "軽い技", mpCost: 3, powerMultiplier: 1 },
      { id: "b", name: "重い技", mpCost: 4, powerMultiplier: 2 },
    ];
    const paint = (ui: BattleUiState) => renderBattle(ctx as unknown as CanvasRenderingContext2D, low, ui, W, H);
    paint({ kind: "skillList", actorId: "ユーリ", skills, cursor: 0 });
    expect(colors.get("▶ 軽い技 MP3")).not.toBe(DISABLED_COLOR);
    expect(colors.get("  重い技 MP4")).toBe(DISABLED_COLOR);
    paint({ kind: "command", actorId: "ユーリ", cursor: 0, skillDisabled: true });
    expect(colors.get("  とくぎ")).toBe(DISABLED_COLOR);
    expect(colors.get("▶ たたかう")).not.toBe(DISABLED_COLOR);
  });

  it("対象選び（味方6人・雑魚3体）", () => {
    for (const enemies of MOB_NAMES.map(mobs)) {
      for (const candidates of [PARTY, enemies]) {
        const ctx = draw(state(enemies), { kind: "target", actorId: "ユーリ", commandKind: "attack", candidateIds: candidates.map((c) => c.id), cursor: candidates.length - 1 });
        expectOnScreen(ctx);
        expectNoOverlap(ctx);
      }
    }
  });

  it("長い文は折り返して、最後の文字まで出る", () => {
    for (const skill of ALL_SKILLS) {
      const text = `${LONGEST_ENEMY} の ${skill.name}！ 会心の一撃！ ${LONGEST_ENEMY} に 99999 のダメージ`;
      const ctx = draw(state(mobs("歪み")), { kind: "message", text });
      expectOnScreen(ctx);
      expect(ctx.texts.filter((t) => t.bottom > H - 56).map((t) => t.text).join("")).toBe(text);
    }
  });

  it("勝利の文は、全員がレベルアップしても折り返して収まる", () => {
    // 本番の文（main.ts）と同じく、名前にレベルを添える。
    const message = `999999の経験値と999999灯貨を得た！ ${NAMES.map((n) => `${n}（Lv99）`).join("、")}がレベルアップ！`;
    const enemies = [{ ...STORY_ENEMIES[0], hp: 0 }];
    const ctx = draw(state(enemies), { kind: "finished", outcome: "won" });
    renderVictoryMessage(ctx as unknown as CanvasRenderingContext2D, message, W, H);
    expectOnScreen(ctx);
    expect(ctx.texts.map((t) => t.text).join("")).toContain(message);
    // 名前は行の途中で切れない。
    for (const n of NAMES) expect(ctx.texts.some((t) => t.text.includes(`${n}（Lv99）`)), n).toBe(true);
    // 「勝利した！」と重ならない。
    const tops = ctx.texts.filter((t) => t.bottom > H - 56).map((t) => t.bottom);
    expect(tops.length).toBeGreaterThan(2);
    expect(new Set(tops).size).toBe(tops.length);
  });

  it("全滅・逃走の文", () => {
    for (const outcome of ["lost", "fled"] as const) {
      expectOnScreen(draw(state(mobs("歪み")), { kind: "finished", outcome }));
    }
  });

  it("実際の戦闘の進行でも使う操作部分が、同じ一覧を出す", () => {
    const controller = new BattleController(PARTY, mobs("歪み"), () => 0.5, { skills: {}, item: CHAPTER0_ITEM, extraSkills: { ユーリ: ALL_SKILLS } });
    controller.moveCursor(1);
    controller.confirm();
    expect(controller.getUiState().kind).toBe("skillList");
    expectOnScreen(draw(controller.getDisplayState(), controller.getUiState()));
  });
});

describe("画面上のボタンがかぶるとき", () => {
  it("敵と味方を内側へ寄せ、敵の名前は味方の状態表示にかからない", () => {
    const ui: BattleUiState = { kind: "command", actorId: "ユーリ", cursor: 0, itemStock: 1 };
    for (const enemies of [mobs("歪み"), [STORY_ENEMIES[0]]]) {
      const plain = draw(state(enemies), ui);
      const ctx = new RecordingContext();
      renderBattle(ctx as unknown as CanvasRenderingContext2D, state(enemies), ui, W, H, null, { left: 29, right: 43 });
      for (const enemy of enemies) {
        const before = plain.texts.find((t) => t.text === enemy.name)!;
        const after = ctx.texts.find((t) => t.text === enemy.name)!;
        expect(after.left).toBeGreaterThan(before.left);
        expect(after.right).toBeLessThanOrEqual(W - 128);
      }
    }
  });
});
