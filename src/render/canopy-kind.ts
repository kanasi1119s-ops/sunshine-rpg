/**
 * 草むら（しげみ・木の壁）と芝のさかいで、その1ドットを「どの高さの草の絵」にするかを決める。
 * 絵を描く所（ground-decor.ts の canopyBlend）から分けてあるのは、決まりをテストで守るため。
 */

/** 芝／低い草／中くらいの草／ふつうの草（こんもりした木） */
export type CanopyKind = "lawn" | "low" | "mid" | "full";

/**
 * @param depth さかいからの距離（ドット）。草むら（木の壁）の中は＋、芝の側は－
 * @param noise なめらかなゆれ（0〜1）
 * @param grain ドットごとのゆれ（0〜1）
 * @param dense 迷路の森（地図の denseTrees）か
 *
 * ふつう（町のしげみ）: さかいから 0〜6 ドットは低い草、6〜13 は中くらい、それより奥がふつうの草
 * （2026-10-06 人間の指示「しげみの端の方長さを短くしていって、芝となじむようにして」）。
 *
 * 迷路の森（dense）: 木の壁の中（depth が 0 以上）は、ゆれが最大でも必ず「full」。芝の側へは 0〜5 ドットほどはみ出し、
 * その先に中くらいの草・低い草が2ドットずつ。壁は厚さ1マス（16ドット）しかないので、町と同じ決まりだと壁がほとんど
 * 低い草になり、道と見分けがつかない（2026-12-23 人間の報告「最初の森の迷路ぐじゃぐじゃになっていて上手く進めることができませんでした」）。
 */
export function canopyKindAt(depth: number, noise: number, grain: number, dense: boolean): CanopyKind {
  if (dense) {
    const d = depth + 6.7 + (noise - 0.5) * 4 + (grain - 0.5) * 1.2;
    return d < 0 ? "lawn" : d < 2 ? "low" : d < 4 ? "mid" : "full";
  }
  const d = depth + (noise - 0.5) * 7 + (grain - 0.5) * 1.5;
  return d < 0 ? "lawn" : d < 6 ? "low" : d < 13 ? "mid" : "full";
}
