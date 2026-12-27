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
