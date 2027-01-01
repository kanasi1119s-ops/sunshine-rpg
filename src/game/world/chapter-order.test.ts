import { describe, expect, it } from "vitest";
import { exitProblems } from "../map/tile-map";
import { PORTRAIT_ALIASES, PORTRAITS } from "../portrait/portraits";
import { CHAPTER2_NPCS } from "./chapter2-world";
import { WORLD_MAPS } from "./world";

/** 町の東の出口（次の章へ向かう道）と、開くのに要る「前の章の報告」の印。 */
const EAST_EXITS: [town: string, next: string, reported: string][] = [
  ["touri-town", "mugikano-village", "chapter0_reported_to_kasen"],
  ["garasuko-town", "road-touge", "chapter2_reported_to_guide"],
  ["tetsukusari-town", "road-sunaji", "chapter3_reported_to_orca"],
  ["sanone-town", "road-nobori", "chapter4_reported"],
  ["kiri-town", "road-yukimi", "chapter5_reported"],
  ["shimohara-town", "road-tsuri", "chapter6_reported"],
];

const exitTo = (town: string, next: string) => {
  const exit = (WORLD_MAPS[town].exits ?? []).find((e) => e.targetMapId === next);
  if (!exit) {
    throw new Error(`${town} から ${next} への出口が無い`);
  }
  return exit;
};

describe("章は順番に進む", () => {
  it.each(EAST_EXITS)("%s の東の出口は、章を終えて報告するまで通れない", (town, next, reported) => {
    expect(exitProblems(exitTo(town, next), {}).length).toBeGreaterThan(0);
    expect(exitProblems(exitTo(town, next), { [reported]: true })).toEqual([]);
  });

  it("ドルンは、名乗る前（第2章）は名前の欄に名前が出ず、顔は同じ", () => {
    const text = JSON.stringify(CHAPTER2_NPCS);
    expect(text).not.toContain('"speaker":"ドルン"');
    expect(text).toContain('"speaker":"仲介人"');
    expect(PORTRAITS[PORTRAIT_ALIASES["仲介人"]]).toBeDefined();
  });
});
