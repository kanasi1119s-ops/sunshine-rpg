// ブラウザの点検スクリプトで使う、Chromium の読み込み。
import { createRequire } from "node:module";

/** `playwright-core` か `playwright` の、入っているほうを使う。 */
export function loadChromium() {
  const require = createRequire(import.meta.url);
  for (const name of ["playwright-core", "playwright"]) {
    try {
      return require(name).chromium;
    } catch (error) {
      if (error?.code !== "MODULE_NOT_FOUND") {
        throw error;
      }
    }
  }
  console.error("playwright-core も playwright も見つかりません。`npm install --no-save playwright-core` で入れるか、NODE_PATH を指定してください。");
  process.exit(2);
}
