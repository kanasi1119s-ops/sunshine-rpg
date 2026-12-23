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
