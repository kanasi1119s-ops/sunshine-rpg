import { describe, expect, it } from "vitest";
import { createEventRunner } from "../event/event-runner";
import type { EventCommand, Flags } from "../event/types";
import { WORLD_NPCS } from "./world";

/** [まとめ終えた印, 調べる物・話を聞く人が立てる印たち] */
const STAGES: [string, string[]][] = [
  ["chapter1_cause_narrowed", ["chapter1_ask_mill", "chapter1_ask_sluice", "chapter1_ask_well"]],
  ["chapter1_quarrel_settled", ["chapter1_quarrel_trace", "chapter1_quarrel_gauge"]],
  ["chapter2_route_narrowed", ["chapter2_ask_merchant", "chapter2_ask_ferry", "chapter2_ask_fisher"]],
  ["chapter2_swap_solved", ["chapter2_swap_tag", "chapter2_swap_boat"]],
  ["chapter2_scale_solved", ["chapter2_scale_beam", "chapter2_scale_weights", "chapter2_scale_ledger"]],
  ["chapter3_shaft_narrowed", ["chapter3_ask_carter", "chapter3_ask_clerk", "chapter3_ask_miner"]],
  ["chapter3_roster_solved", ["chapter3_roster_board", "chapter3_roster_ash"]],
  ["chapter3_signal_solved", ["chapter3_signal_bell", "chapter3_signal_rope", "chapter3_signal_rule"]],
  ["chapter4_trail_narrowed", ["chapter4_ask_water", "chapter4_ask_camel", "chapter4_ask_merchant"]],
  ["chapter4_water_solved", ["chapter4_water_tags", "chapter4_water_chips"]],
  ["chapter4_jingle_solved", ["chapter4_jingle_post", "chapter4_jingle_cloth", "chapter4_jingle_tracks"]],
  ["chapter5_history_narrowed", ["chapter5_ask_bell", "chapter5_ask_pilgrim", "chapter5_ask_scribe"]],
  ["chapter5_bell_solved", ["chapter5_bell_tower", "chapter5_bell_plate"]],
  ["chapter5_knife_solved", ["chapter5_knife_shelf", "chapter5_knife_wash", "chapter5_knife_note"]],
  ["chapter6_steps_solved", ["chapter6_steps_north", "chapter6_steps_swept"]],
  ["chapter6_guide_solved", ["chapter6_guide_post", "chapter6_guide_tracks", "chapter6_guide_stock"]],
  ["chapter6_door_found", ["chapter6_trace_pipe", "chapter6_trace_post", "chapter6_trace_steps", "chapter6_mound_seen"]],
  ["chapter7_cargo_solved", ["chapter7_cargo_tags", "chapter7_cargo_rope"]],
  ["chapter8_witness_solved", ["chapter8_witness_letter", "chapter8_witness_seal"]],
];

function talk(commands: EventCommand[], flags: Flags): string[] {
  const runner = createEventRunner(commands, flags);
  const texts: string[] = [];
  let result = runner.next();
  while (!result.done && result.step) {
    texts.push(result.step.text);
    result = runner.next(result.step.kind === "choice" ? { kind: "choose", index: 0 } : { kind: "advance" });
  }
  return texts;
}

describe("手がかりをまとめ終えたあとの調べ直し", () => {
  const all = Object.values(WORLD_NPCS).flat();
  for (const [settled, clueFlags] of STAGES) {
    for (const flag of clueFlags) {
      it(`${flag} は、${settled} のあとは一言だけになる`, () => {
        const npc = all.find((n) => JSON.stringify(n.commands).includes(`"type":"setFlag","flag":"${flag}","value":true`));
        expect(npc).toBeDefined();
        const chapter = settled.split("_")[0];
        const flags: Flags = { [`${chapter}_quest_accepted`]: true, [settled]: true };
        expect(talk(npc!.commands, flags)).toHaveLength(1);
        expect(flags[flag]).toBeUndefined();
      });
    }
  }
});
