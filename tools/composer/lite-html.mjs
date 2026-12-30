// 書き出し用の「軽い作曲ソフト」を作る（2026-12-25）: 決めた曲で使う音源だけを残した HTML。
//
//   node tools/composer/lite-html.mjs <出力.html> <曲.json> [曲.json …] [--drums electro,naked] [--piano salamander] [--bass finger] [--guitar …] [--orchestra …]
//   SUNSHINE_COMPOSER_HTML=<出力.html> node tools/composer/stems.mjs <曲.json> …     … その HTML で書き出す
//
// もとの HTML は、約 370 種類の音源が全部入っていて 1.1GB あり、開くだけで 2.8GB のメモリを使う（1度に1つしか書き出せない）。
// 使わない音源の中身を空にすると、数十 MB になり、2つ同時に書き出せる。音は同じ。使う音源が入っていないときは、音源を読むところで止まる（だまって別の音で鳴ることはない）。
import fs from "fs";
import os from "os";
import path from "path";
import { openSongKit } from "./song-lib.mjs";
import { ensureComposerHtml } from "./stem-lib.mjs";

const pos = []; const val = {}; const argv = process.argv.slice(2);
for (let i = 0; i < argv.length; i++) { if (argv[i].startsWith("--")) val[argv[i].slice(2)] = argv[++i]; else pos.push(argv[i]); }
if (pos.length < 2) { console.error("使い方: node tools/composer/lite-html.mjs <出力.html> <曲.json> … [--drums electro,naked] [--piano salamander]"); process.exit(1); }
const kit = await openSongKit(); const { aiSongToScore } = await kit.load("/src/audio/ai-song.ts"); const { GUITAR_TONES } = await kit.load("/src/audio/guitar-tones.ts"); const programs = new Set(), names = new Set();
for (const f of pos.slice(1)) {
  const song = JSON.parse(fs.readFileSync(f, "utf8")); const { score } = aiSongToScore({ ...song, vocals: undefined });
  for (const t of score.tracks) { if (typeof t.program === "number") programs.add(t.program); names.add(t.instrument); }
  if (score.diGuitar) names.add(`di-${score.diGuitar}`);
  for (const p of song.parts ?? []) { const di = p.di ?? GUITAR_TONES[p.guitarTone]?.partDi; if (di) names.add(`di-${di}`); }      // パートごとに（または参考の音 guitarTone の中で）決めた、歪ませる前のギターの録音
}
await kit.close?.();
const buf = fs.readFileSync(ensureComposerHtml(path.join(os.tmpdir(), "sunshine-stems", "composer.html")));
// いちばん大きい <script>（作曲ソフトの本体）から、「音源の名前 → 埋め込みの番号」を読む
let js = null; for (let i = 0, k; (k = buf.indexOf("<script>", i)) >= 0;) { const e = buf.indexOf("</script>", k); if (!js || e - k > js.length) js = buf.subarray(k + 8, e); i = e + 9; }
js = js.toString("utf8"); const asset = new Map();
for (let i = 0, k; (k = js.indexOf("asset:a", i)) >= 0;) { const id = /^a\d+/.exec(js.slice(k + 6, k + 14))[0]; const v = /([\w$]+)=$/.exec(js.slice(Math.max(0, k - 24), k - 1)); if (v) asset.set(v[1], id); i = k + 6 + id.length; }
const keep = new Set(), used = [];
for (let i = 0, k; (k = js.indexOf(":{programs:[", i)) >= 0;) {
  const id = /["']?([\w$-]+)["']?$/.exec(js.slice(Math.max(0, k - 40), k))[1]; const z = js.indexOf("]", k); const pr = js.slice(k + 12, z).split(",").filter(Boolean).map(Number); const u = /^,url:([\w$]+)/.exec(js.slice(z + 1, z + 40)); i = z;
  if (u && asset.has(u[1]) && (names.has(id) || [...names].some((n) => n.startsWith("di-") && id.startsWith(n)) || pr.some((p) => programs.has(p)))) { keep.add(asset.get(u[1])); used.push(id); }
}
// プロ音源（見本帳の番号つき。音色番号 400＋番号・ドラムは「pro-番号」）は、埋め込みに付けたファイルの名前で見つける（2026-12-30）
const fileId = new Map(); for (let i = 0, k; (k = buf.indexOf('<script type="text/plain" id="asset-', i)) >= 0;) { const g = buf.indexOf(">", k); const m = /asset-(a\d+)" data-file="([^"]+)"/.exec(buf.subarray(k, g).toString()); if (m) fileId.set(m[2], m[1]); i = g; }
const keepPro = (no) => { const id = fileId.get(`pro-${no}.sf3`); if (id) { keep.add(id); used.push(`pro-${no}`); } return !!id; };
for (const p of programs) if (p >= 400 && p < 600) keepPro(p - 400);
for (const slot of ["drums", "bass", "guitar", "orchestra", "piano"]) for (const nm of (val[slot] ?? "").split(",").filter(Boolean)) {
  let hit = 0;
  if (/^pro-\d+$/.test(nm) && keepPro(nm.slice(4))) continue;
  for (const q of [`"${nm}":{`, `${nm}:{`, `'${nm}':{`, `\`${nm}\`:{`]) for (let i = 0, k; (k = js.indexOf(q, i)) >= 0;) { i = k + 3; if (/[\w$-]/.test(js[k - 1] ?? "")) continue; const t = js.slice(k, k + 260), u = /url:([\w$]+)/.exec(t); if (u && asset.has(u[1]) && t.indexOf("}") > t.indexOf("url:")) { keep.add(asset.get(u[1])); hit++; } }
  if (!hit) { console.error(`× ${slot} の「${nm}」の音源が見つかりません`); process.exit(1); }
  used.push(`${slot}:${nm}`);
}
// いつも読む音源（シンセ・本体の録音音源）: 起動のときに setOverlaySoundfont("synth", …) で読むもの
for (const m of js.matchAll(/setOverlaySoundfont\([`"']synth[`"'],\s*[\w$]+\(([\w$]+)\)/g)) if (asset.has(m[1])) { keep.add(asset.get(m[1])); used.push("synth"); }
const fd = fs.openSync(pos[0], "w"); let at = 0, cut = 0;
for (let i = 0, k; (k = buf.indexOf('<script type="text/plain" id="asset-', i)) >= 0;) { const g = buf.indexOf(">", k) + 1, e = buf.indexOf("</script>", g), id = /asset-(a\d+)/.exec(buf.subarray(k, g).toString())[1]; if (!keep.has(id)) { fs.writeSync(fd, buf.subarray(at, g)); at = e; cut++; } i = e; }
fs.writeSync(fd, buf.subarray(at)); fs.closeSync(fd);
console.log(`○ ${pos[0]}: ${(fs.statSync(pos[0]).size / 1e6).toFixed(0)}MB（残した音源 ${keep.size}・空にした音源 ${cut}）: ${used.join("・")}`); process.exit(0);
