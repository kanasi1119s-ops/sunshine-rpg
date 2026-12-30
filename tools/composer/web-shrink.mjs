// ページ版（build.mjs --web）の音源を、置き場の上限（1つの Artifact は 256MiB まで。2026-12-30 に分かった）に入る大きさにする。
//
//   node tools/composer/web-shrink.mjs <ページ版のフォルダー> <出力フォルダー> [--q 3] [--limit 250] [--jobs 2]
//
// 1. プロ音源（pro-*）は、ぜんぶ入れる。2. いつも読む音源（synths・本体）も入れる。3. 残りの場所に、前からある録音の音源を、よく使う順に入れる。
// 音は同じ録音のまま、圧縮の細かさ（Vorbis の --q）だけを下げる。リポジトリの中の音源は変えない。
// 入らなかった音源は、index.html の一覧（__assetFiles）から消す → 作曲ソフトは、その音を選ぶ所に出さない
import fs from "fs";
import path from "path";
import os from "os";
import { Worker, isMainThread, parentPort, workerData } from "node:worker_threads";
import { SoundBankLoader, BasicSoundBank } from "spessasynth_core";
import { compressBank } from "../soundfont/lib.mjs";

const MiB = 1048576;
if (!isMainThread) {
  await BasicSoundBank.isSF3DecoderReady;
  const { q } = workerData;
  parentPort.on("message", async ({ src, dst }) => {
    try {
      const b = fs.readFileSync(src); const bank = SoundBankLoader.fromArrayBuffer(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength));
      for (const s of bank.samples) s.setAudioData(s.getAudioData(), s.sampleRate);      // いちど波に戻してから、もう一度圧縮する
      await compressBank(bank, q); bank.flush(); const out = Buffer.from(bank.writeSF2({})); const use = out.length < b.length * 0.97 ? out : b; fs.writeFileSync(dst, use); parentPort.postMessage({ src, size: use.length });
    } catch (e) { fs.copyFileSync(src, dst); parentPort.postMessage({ src, size: fs.statSync(dst).size, err: String(e).slice(0, 200) }); }
  });
} else {
  const A = process.argv.slice(2); const opt = (n, d) => { const i = A.indexOf(n); return i >= 0 ? A[i + 1] : d; }; const [IN, OUT] = A; const q = Number(opt("--q", 3)), LIMIT = Number(opt("--limit", 250)) * MiB, jobs = Number(opt("--jobs", 2));
  if (!IN || !OUT) { console.error("使い方: node tools/composer/web-shrink.mjs <ページ版のフォルダー> <出力フォルダー> [--q 3] [--limit 250] [--jobs 2]"); process.exit(1); }
  fs.mkdirSync(OUT + "/sf", { recursive: true });
  const all = fs.readdirSync(IN + "/sf"); const pro = all.filter((f) => /^pro-\d+\.wasm$/.test(f)).sort((a, b) => parseInt(a.slice(4)) - parseInt(b.slice(4)));
  // 前からある音源の順番: いつも読むもの → 作曲ソフトの「音源の切りかえ」で選ぶ録音 → 人間が気に入った音 → そのほか（小さい順）
  const PRI = [/^synths\./, /^GeneralUser/, /^drums-(naked|crocell-punch|jpop|jazz|rock|metal|electro|supra)\./, /^drums-(jpop|jazz|rock|metal|supra)-aux/, /^bass-(finger|pick|jazz|rock|metal|jpop|upright)\./, /^guitar-(emily|nylon-spanish|fsbs-clean-small|fsbs-jazz-small|pluck-)/, /^(piano-upright|piano-salamander|epiano-|organ-|vibraphone|glockenspiel|marimba|xylophone|kalimba|cajon|martin|harpsichord|chimes)/, /^kfb-(square-?pluck|hazy|velocity|pulse)/i];
  const rank = (f) => { const i = PRI.findIndex((r) => r.test(f)); return i < 0 ? PRI.length : i; };
  const size = (f) => fs.statSync(`${IN}/sf/${f}`).size; const rest = all.filter((f) => !pro.includes(f)).sort((a, b) => rank(a) - rank(b) || size(a) - size(b));
  let total = 0; for (const f of ["index.html", "app.js", "worklet-0.js", "worklet-1.js"]) { fs.copyFileSync(`${IN}/${f}`, `${OUT}/${f}`); total += fs.statSync(`${OUT}/${f}`).size; }
  const keep = new Set(); const t0 = Date.now(); const errs = [];
  const run = (list, stopAtLimit) => new Promise((done) => {
    let i = 0, busy = 0; const ws = Array.from({ length: jobs }, () => new Worker(new URL(import.meta.url), { workerData: { q } }));
    const next = (w) => { while (i < list.length) { const f = list[i++]; if (stopAtLimit && total + size(f) * 0.62 > LIMIT) continue; busy++; w.postMessage({ src: `${IN}/sf/${f}`, dst: `${OUT}/sf/${f}` }); return; } if (!busy) { ws.forEach((x) => x.terminate()); done(); } };
    for (const w of ws) { w.on("message", (m) => { busy--; const f = path.basename(m.src); if (m.err) errs.push(`${f}: ${m.err}`); if (total + m.size > LIMIT) fs.rmSync(`${OUT}/sf/${f}`); else { total += m.size; keep.add(f); } next(w); }); next(w); }
  });
  await run(pro, false); console.log(`プロ音源 ${[...keep].length}種類 ここまで ${(total / MiB).toFixed(1)}MiB ${((Date.now() - t0) / 1000).toFixed(0)}秒`);
  await run(rest, true);
  const h = fs.readFileSync(OUT + "/index.html", "utf8"); const m = /globalThis\.__assetFiles=(\{.*?\});<\/script>/s.exec(h); const map = JSON.parse(m[1]); const kept = Object.fromEntries(Object.entries(map).filter(([, v]) => keep.has(path.basename(v))));
  fs.writeFileSync(OUT + "/index.html", h.replace(m[1], () => JSON.stringify(kept)));
  fs.writeFileSync(path.join(OUT, "..", path.basename(OUT) + "-missing.txt"), all.filter((f) => !keep.has(f)).join("\n") + "\n");
  console.log(`できあがり ${keep.size}/${all.length}種類 ${(total / MiB).toFixed(1)}MiB ${((Date.now() - t0) / 1000).toFixed(0)}秒`, errs.length ? "圧縮し直せなかったもの: " + errs.join(" / ") : ""); process.exit(0);
}
