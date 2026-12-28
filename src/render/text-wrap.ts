/** 行の頭に置かない文字（句読点・閉じかっこ・長音など）。 */
const NO_LINE_START = new Set("、。，．・」』）】！？!?)…ー");

/**
 * 1文字ずつ幅を測りながら、指定した幅を超えないように改行する。
 * 句読点などが次の行の頭に来るときは、前の行の終わりの文字もいっしょに次の行へ送る。
 */
export function wrapText(
  text: string,
  maxWidth: number,
  measure: (segment: string) => number,
): string[] {
  const lines: string[] = [];
  let current = "";

  for (const char of text) {
    if (char === "\n") {
      lines.push(current);
      current = "";
      continue;
    }
    const attempt = current + char;
    if (current.length > 0 && measure(attempt) > maxWidth) {
      const chars = [...current];
      let cut = chars.length;
      while (cut > 1 && NO_LINE_START.has(cut === chars.length ? char : chars[cut])) {
        cut--;
      }
      lines.push(chars.slice(0, cut).join(""));
      current = chars.slice(cut).join("") + char;
    } else {
      current = attempt;
    }
  }
  lines.push(current);
  return lines;
}
