import type { EventCommand } from "../event/types";

/**
 * 依頼を受けたあとに調べる場所・話を聞く人。調べ終えた印に `flag` を立てる。
 * 依頼の前は `idle`、ボスを倒したあとは `after` だけを表示する。
 */
export function investigateCommands(options: {
  quest: string;
  defeated: string;
  flag: string;
  speaker?: string;
  idle: string;
  after: string;
  found: EventCommand[];
}): EventCommand[] {
  const { quest, defeated, flag, speaker, idle, after, found } = options;
  return [
    {
      type: "if",
      flag: defeated,
      equals: true,
      then: [{ type: "message", text: after, speaker }],
      else: [
        {
          type: "if",
          flag: quest,
          equals: true,
          then: [...found, { type: "setFlag", flag, value: true }],
          else: [{ type: "message", text: idle, speaker }],
        },
      ],
    },
  ];
}

/** `steps` の印がすべてそろっていれば `ready` を、足りなければ、足りない場所を1つ知らせる。 */
export function whenAllFound(
  steps: { flag: string; hint: string }[],
  speaker: string,
  ready: EventCommand[],
): EventCommand[] {
  return steps.reduceRight<EventCommand[]>(
    (then, step) => [
      {
        type: "if",
        flag: step.flag,
        equals: true,
        then,
        else: [{ type: "message", text: step.hint, speaker }],
      },
    ],
    ready,
  );
}

/**
 * 順番のある仕掛け（栓・灯柱）。`before` がそろった状態で動かすと `flag` を立てる。
 * 順がちがえば `resetFlags` をすべて戻す。動かし終えたもの（`flag` が立ったもの）は `done` だけ表示する。
 */
export function orderedSwitchCommands(options: {
  flag: string;
  before: string[];
  resetFlags: string[];
  done: string;
  success: EventCommand[];
  failure: string;
}): EventCommand[] {
  const { flag, before, resetFlags, done, success, failure } = options;
  const reset: EventCommand[] = [
    { type: "message", text: failure },
    ...resetFlags.map((name): EventCommand => ({ type: "setFlag", flag: name, value: false })),
  ];
  const act = before.reduceRight<EventCommand[]>(
    (then, need) => [{ type: "if", flag: need, equals: true, then, else: reset }],
    [...success, { type: "setFlag", flag, value: true }],
  );
  return [{ type: "if", flag, equals: true, then: [{ type: "message", text: done }], else: act }];
}

/**
 * 入れたり切ったりできる仕掛け（風の扉・重り）。`switches` の印がすべて正しい組み合わせになると `solvedFlag` が立つ。
 * そろったあとは `done` だけ表示し、動かせない。
 */
export function comboSwitchCommands(options: {
  flag: string;
  solvedFlag: string;
  solution: Record<string, boolean>;
  done: string;
  turnOn: string;
  turnOff: string;
  success: EventCommand[];
}): EventCommand[] {
  const { flag, solvedFlag, solution, done, turnOn, turnOff, success } = options;
  const check = Object.entries(solution).reduceRight<EventCommand[]>(
    (then, [name, equals]) => [{ type: "if", flag: name, equals, then, else: [] }],
    [...success, { type: "setFlag", flag: solvedFlag, value: true }],
  );
  const toggle = (text: string, value: boolean): EventCommand[] => [
    { type: "message", text },
    { type: "setFlag", flag, value },
    ...check,
  ];
  return [
    {
      type: "if",
      flag: solvedFlag,
      equals: true,
      then: [{ type: "message", text: done }],
      else: [{ type: "if", flag, equals: true, then: toggle(turnOff, false), else: toggle(turnOn, true) }],
    },
  ];
}

/**
 * 回すたびに3つの印が順に変わる石（`symbols[0]` が最初に正面を向いている印）。印は `flag_1`・`flag_2` の2つで覚える。
 * すべての石が `solution` の組み合わせになると `solvedFlag` が立ち、そのあとは `done` だけ表示する。
 */
export function dialSwitchCommands(options: {
  flag: string;
  symbols: [string, string, string];
  solvedFlag: string;
  solution: Record<string, boolean>;
  done: string;
  success: EventCommand[];
}): EventCommand[] {
  const { flag, symbols, solvedFlag, solution, done, success } = options;
  const check = Object.entries(solution).reduceRight<EventCommand[]>(
    (then, [name, equals]) => [{ type: "if", flag: name, equals, then, else: [] }],
    [...success, { type: "setFlag", flag: solvedFlag, value: true }],
  );
  const turn = (index: number): EventCommand[] => [
    { type: "message", text: `石を回した。正面に「${symbols[index]}」の印が来た。` },
    { type: "setFlag", flag: `${flag}_1`, value: index === 1 },
    { type: "setFlag", flag: `${flag}_2`, value: index === 2 },
    ...check,
  ];
  return [
    {
      type: "if",
      flag: solvedFlag,
      equals: true,
      then: [{ type: "message", text: done }],
      else: [
        {
          type: "if",
          flag: `${flag}_1`,
          equals: true,
          then: turn(2),
          else: [{ type: "if", flag: `${flag}_2`, equals: true, then: turn(0), else: turn(1) }],
        },
      ],
    },
  ];
}

/**
 * 引くと、つながっている灯（`toggles`）が「ともる／消える」と入れ替わるてこ。
 * `lamps` がすべてともると `solvedFlag` が立ち、そのあとは `done` だけ表示する。
 */
export function lampSwitchCommands(options: {
  lamps: { flag: string; name: string }[];
  toggles: string[];
  solvedFlag: string;
  pull: string;
  done: string;
  success: EventCommand[];
}): EventCommand[] {
  const { lamps, toggles, solvedFlag, pull, done, success } = options;
  const flip = toggles.map(
    (flag): EventCommand => ({
      type: "if",
      flag,
      equals: true,
      then: [{ type: "setFlag", flag, value: false }],
      else: [{ type: "setFlag", flag, value: true }],
    }),
  );
  // 灯の今のようすを、1つの文にまとめて知らせる。
  const report = (index: number, parts: string[], allLit: boolean): EventCommand[] => {
    if (index === lamps.length) {
      const status: EventCommand = { type: "message", text: `${parts.join("、")}。` };
      return allLit ? [status, ...success, { type: "setFlag", flag: solvedFlag, value: true }] : [status];
    }
    const { flag, name } = lamps[index];
    return [
      {
        type: "if",
        flag,
        equals: true,
        then: report(index + 1, [...parts, `${name}の灯はともっている`], allLit),
        else: report(index + 1, [...parts, `${name}の灯は消えている`], false),
      },
    ];
  };
  return [
    {
      type: "if",
      flag: solvedFlag,
      equals: true,
      then: [{ type: "message", text: done }],
      else: [{ type: "message", text: pull }, ...flip, ...report(0, [], true)],
    },
  ];
}

/**
 * 止まりから止まりへ動かすてこ（浮き橋）。今の止まりは `prefix_1`〜`prefix_<max>` の印で覚える（どれも無ければ零番）。
 * `delta` だけ動かし、端をこえるときは動かない。`target` に止まると `solvedFlag` が立つ。
 */
export function stepSwitchCommands(options: {
  prefix: string;
  max: number;
  delta: number;
  target: number;
  solvedFlag: string;
  stuck: string;
  done: string;
  success: EventCommand[];
}): EventCommand[] {
  const { prefix, max, delta, target, solvedFlag, stuck, done, success } = options;
  const move = (from: number): EventCommand[] => {
    const to = from + delta;
    if (to < 0 || to > max) {
      return [{ type: "message", text: `${stuck}（今は${from}番の止まり）` }];
    }
    const marks = Array.from({ length: max }, (_, i): EventCommand => ({ type: "setFlag", flag: `${prefix}_${i + 1}`, value: i + 1 === to }));
    return [
      { type: "message", text: `鎖が鳴って、浮き橋は${to}番の止まりへ動いた。` },
      ...marks,
      ...(to === target ? [...success, { type: "setFlag" as const, flag: solvedFlag, value: true }] : []),
    ];
  };
  let act = move(0);
  for (let at = max; at >= 1; at--) {
    act = [{ type: "if", flag: `${prefix}_${at}`, equals: true, then: move(at), else: act }];
  }
  return [{ type: "if", flag: solvedFlag, equals: true, then: [{ type: "message", text: done }], else: act }];
}

/** `openFlag` が立つまで `message` だけを表示する。ボスを倒したあと（古いセーブを含む）は、そのまま `commands` を流す。 */
export function behindGateCommands(options: {
  openFlag: string;
  defeated: string;
  message: string;
  commands: EventCommand[];
}): EventCommand[] {
  const { openFlag, defeated, message, commands } = options;
  return [
    {
      type: "if",
      flag: defeated,
      equals: true,
      then: commands,
      else: [{ type: "if", flag: openFlag, equals: true, then: commands, else: [{ type: "message", text: message }] }],
    },
  ];
}
