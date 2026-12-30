// 使い方: node tools/composer/build.mjs --web 出力フォルダー … ページ版（index.html・app.js・sf/音源）。音源は使う時に1つずつ読むので、スマホでも開ける（2026-12-30）
// 使い方: node tools/composer/build.mjs [出力先.html] — 実楽器の音で鳴らして作曲・編集できる作曲ソフト（1ファイルのHTML）を作る。
// 再生エンジンと曲データはゲーム本体のものをそのまま束ねる。出力: 既定は dist-composer/index.html（gitには入れない）。
import { build } from "vite";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const root = fileURLToPath(new URL("../../", import.meta.url)).replace(/\\/g, "/"); // Windows でも C:/... の形にする（URL の pathname だと /C:/... になり組み立てに失敗した）
const argv = process.argv.slice(2);
const desktop = argv.includes("--desktop");
const web = argv.includes("--web") ? path.resolve(argv[argv.indexOf("--web") + 1]) : null;
const out = path.resolve(argv.find((a, i) => !a.startsWith("--") && argv[i - 1] !== "--web") || root + "dist-composer/index.html");
// 無料のアンプシミュレーター（NAM）のワークレットとWASMを、データURLにして埋め込む
const nam = await build({
  root, configFile: false, logLevel: "silent",
  build: { write: false, minify: true, lib: { entry: root + "src/audio/nam/nam-processor.ts", name: "NamProcessor", formats: ["es"], fileName: "nam" } },
});
const namCode = (Array.isArray(nam) ? nam[0] : nam).output.find((o) => o.type === "chunk").code;
const namWasm = fs.readFileSync(root + "node_modules/@opendaw/nam-wasm/dist/nam.wasm");
// 同梱のNAMモデル（MIT。assets-src/nam-models/README.md）
const NAM_MODELS = { "builtin:highgain-a": ["ハイゲインアンプA", "highgain-a.nam"], "builtin:highgain-b": ["ハイゲインアンプB", "highgain-b.nam"], "builtin:bass-preamp": ["ベース用プリアンプ", "bass-preamp.nam"], "builtin:darkdays-ss": ["トランジスタのハイゲイン（アンプのみ。キャビネットIRを通す）", "darkdays-ss-highgain-di.nam"], "builtin:jvm-g4": ["マーシャル系の中くらいの歪み（アンプのみ。キャビネットIRを通す）", "marshall-jvm-g4.nam"], "builtin:jvm-g2": ["マーシャル系の浅めの歪み（和音のかき鳴らし向け。アンプのみ。キャビネットIRを通す）", "marshall-jvm-g2.nam"] };  // Dark Days（CC BY 4.0・クレジット必要。docs/assets-credits.md）。Kay 703 は入手元の規約のため外した（2026-10-20）
const namModels = Object.fromEntries(Object.entries(NAM_MODELS).map(([k, [label, file]]) => [k, { label, json: fs.readFileSync(root + "assets-src/nam-models/" + file, "utf8") }]));
// 手元だけのNAMモデル（assets-src/nam-local/。git に入れない。再配布できない規約のもの。docs/assets-credits.md）。ファイルがあるときだけ埋め込む
const LOCAL_NAM = { "local:archon-lead1": ["PRS Archon リード1（ゲイン5・明るめ）", "archon-lead1.nam"], "local:archon-lead2": ["PRS Archon リード2（ゲイン5）", "archon-lead2.nam"], "local:archon-lead3": ["PRS Archon リード3（ゲイン7）", "archon-lead3.nam"], "local:archon-clean2": ["PRS Archon クリーン2", "archon-clean2.nam"], "local:archon-mk2-boost": ["PRS Archon MKII ブースト・ハイゲイン", "archon-mk2-boost.nam"] };
for (const [k, [label, file]] of Object.entries(LOCAL_NAM)) {
  const f = root + "assets-src/nam-local/" + file;
  if (fs.existsSync(f)) namModels[k] = { label, json: fs.readFileSync(f, "utf8") };
}
// 見本のアンプ定義（assets-src/amp-plugins/）
const ampDir = root + "assets-src/amp-plugins/";
const ampSamples = fs.readdirSync(ampDir).filter((f) => f.endsWith(".sunshine-amp.json")).map((f) => JSON.parse(fs.readFileSync(ampDir + f, "utf8")));
// 2026-10-25: 埋め込みが V8 の文字列の上限（約 536MB）を超えたので、音源（assets-src/soundfont の .sf2/.sf3）は JS の本体に入れず、
// HTML の中の <script type="text/plain"> に1つずつ base64 で置く（JS からは "asset:キー" という文字で指し、bytesOf が読む）
const assets = new Map();
// 番号は、フォルダーの中のファイル名の順（読みこむ順だと、作るたびに番号が変わり、app.js と index.html の組が合わなくなることがある。2026-12-30）
const fontList = fs.readdirSync(root + "assets-src/soundfont", { recursive: true }).map((f) => String(f).replace(/\\/g, "/")).filter((f) => /\.sf[23]$/.test(f)).sort();
const assetPlugin = {
  name: "sunshine-soundfont-assets", enforce: "pre",
  async resolveId(src, importer) {
    if (!/\.(sf2|sf3)\?url$/.test(src)) return null;
    const r = await this.resolve(src.replace(/\?url$/, ""), importer, { skipSelf: true });
    if (r && r.id.replace(/\\/g, "/").includes("/assets-src/soundfont/")) return "\0sasset:" + r.id;
    return null;
  },
  load(id) {
    if (!id.startsWith("\0sasset:")) return null;
    const f = id.slice("\0sasset:".length);
    if (!assets.has(f)) { const i = fontList.indexOf(f.replace(/\\/g, "/").split("/assets-src/soundfont/").pop()); assets.set(f, "a" + (i >= 0 ? i : 10000 + assets.size)); }
    return `export default "asset:${assets.get(f)}";`;
  },
};
const result = await build({
  root, configFile: false, logLevel: "warn", plugins: [assetPlugin],
  define: {
    __NAM_PROCESSOR__: JSON.stringify("data:text/javascript;base64," + Buffer.from(namCode).toString("base64")),
    __NAM_WASM__: JSON.stringify(namWasm.toString("base64")),
    __NAM_MODELS__: JSON.stringify(namModels),
    __AMP_SAMPLES__: JSON.stringify(ampSamples),
  },
  build: { write: false, assetsInlineLimit: 100_000_000, minify: true, lib: { entry: root + "tools/composer/entry.ts", name: "Composer", formats: ["iife"], fileName: "bgm" } },
});
const output = (Array.isArray(result) ? result[0] : result).output.find((o) => o.type === "chunk");
const js = output.code.replace(/<\/script/gi, "<\\/script");
// アイコン（desktop/build/icon.svg）を、左上のロゴに使う
const icon = "data:image/svg+xml;base64," + fs.readFileSync(root + "desktop/build/icon.svg").toString("base64");
// 2026-10-25: 作曲ソフトが大きくなり（約 520MB）、文字列を何度も写すとメモリが足りなくなった（クラウドの 8GB で落ちた）。
// 本体（js）は差しこまず、テンプレートの前後と本体を順に書く
let html = fs.readFileSync(root + "tools/composer/template.html", "utf8").replace("/*ICON*/", () => `'${icon}'`);
if (desktop) {
  // デスクトップ版: 外への通信は画面からはしない（AIとのやりとりは本体の側）。読み込めるものを、埋め込んだ部品と文字のフォントだけにする
  const csp = "default-src 'none'; script-src 'unsafe-inline' data: 'wasm-unsafe-eval'; worker-src data: blob:; style-src 'unsafe-inline'; font-src data:; img-src data: blob:; media-src data: blob:; connect-src data: blob:";
  // 文字のフォントは、外から読み込まずに同梱する（OFLライセンス）。日本語はパソコンに入っている文字（游ゴシック・ヒラギノなど）を使う
  const face = (family, pkg, file, weight) => `@font-face{font-family:"${family}";font-weight:${weight};font-style:normal;font-display:swap;src:url(data:font/woff2;base64,${fs.readFileSync(root + "node_modules/@fontsource/" + pkg + "/files/" + file).toString("base64")}) format("woff2")}`;
  const fonts = [face("Orbitron", "orbitron", "orbitron-latin-500-normal.woff2", 500), face("Orbitron", "orbitron", "orbitron-latin-700-normal.woff2", 700), face("Orbitron", "orbitron", "orbitron-latin-800-normal.woff2", 800), face("JetBrains Mono", "jetbrains-mono", "jetbrains-mono-latin-400-normal.woff2", 400), face("JetBrains Mono", "jetbrains-mono", "jetbrains-mono-latin-600-normal.woff2", 600)].join("");
  html = html.replace(/<link rel="stylesheet" href="https:\/\/fonts\.googleapis\.com[^>]*>/, () => `<style>${fonts}</style>`);
  html = html.replace('<meta charset="utf-8">', `<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="${csp}">`);
}
if (web) {
  // ページ版: 本体は app.js、音源は sf/名前.wasm（ページに置ける拡張子にしてある）、音を鳴らす部品（ワークレット）は worklet-番号.js に分ける
  fs.mkdirSync(web + "/sf", { recursive: true }); const files = {};
  for (const [f, key] of [...assets].sort((x, y) => (x[0] < y[0] ? -1 : 1))) { const nm = `sf/${path.basename(f).replace(/\.sf[23]$/, "")}.wasm`; files[key] = nm; if (!fs.existsSync(`${web}/${nm}`) || fs.statSync(`${web}/${nm}`).size !== fs.statSync(f).size) fs.copyFileSync(f, `${web}/${nm}`); }
  let n = 0; const app = js.replace(/data:(?:text|application)\/javascript;base64,([A-Za-z0-9+/=]{20000,})/g, (_, b) => { const nm = `worklet-${n++}.js`; fs.writeFileSync(`${web}/${nm}`, Buffer.from(b, "base64")); return nm; });
  fs.writeFileSync(web + "/app.js", app);
  const at = html.indexOf("/*BUNDLE*/"), sAt = html.lastIndexOf("<script", at), eAt = html.indexOf("</script>", at) + 9;
  const proCount = JSON.parse(fs.readFileSync(root + "src/audio/pro-sounds.json", "utf8")).length;
  const page = html.slice(0, sAt) + `<script>globalThis.__assetFiles=${JSON.stringify(files)};</script>\n<script src="app.js"></script>` + html.slice(eAt);
  const about = `<meta name="claude:search" content="サンシャイン作曲ソフト。ブラウザで曲を作る道具。自動作曲・ピアノロールでの手直し・実楽器の音での再生と、番号つきのプロ音源${proCount}種類（ドラム・ベース・ギター・鍵盤・シンセ・効果音）の試し聞きと差しかえができる。暗い画面に、シアンとマゼンタの光る機材のような見た目。DAW・音楽制作ソフト。">`;
  fs.writeFileSync(web + "/index.html", page.replace("</title>", () => "</title>\n" + about));
  console.log("ページ版:", web, "音源", assets.size, "app.js", (fs.statSync(web + "/app.js").size / 1e6).toFixed(1) + "MB", "index.html", (page.length / 1e3).toFixed(0) + "KB", "部品", n); process.exit(0);
}
fs.mkdirSync(path.dirname(out), { recursive: true });
{
  const at = html.indexOf("/*BUNDLE*/");
  const fd = fs.openSync(out, "w");
  const sAt = html.lastIndexOf("<script", at);
  fs.writeSync(fd, html.slice(0, sAt));
  for (const [f, key] of assets) {
    fs.writeSync(fd, `<script type="text/plain" id="asset-${key}" data-file="${path.basename(f)}">`);
    fs.writeSync(fd, fs.readFileSync(f).toString("base64"));
    fs.writeSync(fd, "</script>\n");
  }
  fs.writeSync(fd, html.slice(sAt, at));
  fs.writeSync(fd, js);
  fs.writeSync(fd, html.slice(at + "/*BUNDLE*/".length));
  fs.closeSync(fd);
}
// SE ラボ（合成 SE の一覧・調整・書き出し。サウンドフォント不要の小さな1ファイル）。出力は作曲ソフトと同じ場所の sfx-lab.html
const lab = await build({
  root, configFile: false, logLevel: "warn",
  build: { write: false, minify: true, lib: { entry: root + "tools/composer/sfx-lab.ts", name: "SfxLab", formats: ["iife"], fileName: "sfx-lab" } },
});
const labJs = (Array.isArray(lab) ? lab[0] : lab).output.find((o) => o.type === "chunk").code.replace(/<\/script/gi, "<\\/script");
const labOut = path.join(path.dirname(out), "sfx-lab.html");
fs.writeFileSync(labOut, fs.readFileSync(root + "tools/composer/sfx-lab.html", "utf8").replace("/*BUNDLE*/", () => labJs));
console.log("書き出し:", labOut, (fs.statSync(labOut).size / 1024).toFixed(0) + "KB");
console.log("書き出し:", out, (fs.statSync(out).size / 1024).toFixed(0) + "KB");
