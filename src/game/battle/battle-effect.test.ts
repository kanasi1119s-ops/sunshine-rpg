import { describe, expect, it } from "vitest";
import { battleEffectFor, shakeOffset } from "./battle-effect";

const party = ["ユーリ", "レト"];

describe("battleEffectFor", () => {
  it("味方がダメージを受けたら画面がゆれる", () => {
    expect(battleEffectFor("灯里の歪み の体当たり！ ユーリ に 5 のダメージ", party)?.kind).toBe("shake");
  });
  it("敵に当てたら敵が光り、会心は強く光る", () => {
    expect(battleEffectFor("ユーリ の斬撃！ 灯里の歪み に 9 のダメージ", party)?.kind).toBe("hit");
    expect(battleEffectFor("ユーリ の斬撃！ 会心の一撃！ 灯里の歪み に 20 のダメージ", party)?.kind).toBe("crit");
  });
  it("回復は緑に光り、敵を倒したときは消える演出、味方が倒れたときは何もしない", () => {
    expect(battleEffectFor("ミナ のHPが 8 回復した", party)?.kind).toBe("heal");
    expect(battleEffectFor("灯里の歪み を倒した！", party)?.kind).toBe("down");
    expect(battleEffectFor("レト を倒した！", party)).toBeNull();
  });
  it("関係のない文では演出しない", () => {
    expect(battleEffectFor("敵があらわれた！", party)).toBeNull();
  });
  it("ゆれは時間とともに小さくなり、終わると0になる", () => {
    expect(shakeOffset(1, 500)).toBe(0);
    expect(Math.abs(shakeOffset(0.1, 25))).toBeLessThanOrEqual(4);
  });
});

describe("対象と数字", () => {
  it("ダメージは対象・数字・属性が分かる", () => {
    expect(battleEffectFor("ユーリ の斬撃！ 岩かじりA に 9 のダメージ", party)).toMatchObject({
      target: "岩かじりA",
      amount: 9,
      element: "slash",
    });
    expect(battleEffectFor("岩かじりA の たたかう！ レト に 4 のダメージ", party)).toMatchObject({
      target: "レト",
      amount: 4,
      element: "strike",
    });
  });
  it("回復・強化・眠りは、技名ではなく受けた人が対象になる", () => {
    expect(battleEffectFor("ミナ の癒やし！ レト のHPが 12 回復した", party)).toMatchObject({ target: "レト", amount: 12 });
    expect(battleEffectFor("レト は 薬 を使った。ユーリ のHPが回復した", party)).toMatchObject({ target: "ユーリ" });
    expect(battleEffectFor("レト の号令！ ユーリ のこうげきが上がった", party)).toMatchObject({ target: "ユーリ", element: "buff" });
    expect(battleEffectFor("ミナ の唄！ 岩かじりA は眠ってしまった", party)).toMatchObject({ target: "岩かじりA", element: "sleep" });
  });
});
