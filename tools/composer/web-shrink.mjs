// ページ版（build.mjs --web）の音源を、置き場の上限（1つの Artifact は 256MiB まで。2026-12-30 に分かった）に入る大きさにする。
//
//   node tools/composer/web-shrink.mjs <ページ版のフォルダー> <出力フォルダー> [--q 3] [--limit 255] [--jobs 2]
//
// はじめは12分くらいかかる。2回目からは、変わっていない音源を写しから使うので早い（写しの置き場は、環境変数 SHRINK_CACHE か、一時フォルダーの web-shrink-cache）
// 1. プロ音源（pro-*）は、ぜんぶ入れる。2. 残りの場所に、前からある音源を、ORDER の順（いつも読むもの → サウンドセット → 気に入った音 → 前の曲でよく使っている順）に入れる。
// 小さくする方法（リポジトリの中の音源は変えない）:
//   ・使われていない録音を捨てる　・左右が同じ録音は、1つにまとめて真ん中に置く（聞こえ方は同じ）
//   ・ドラムの音源に入っている、もとの音源の小物（拍手・カウベルなど）は、圧縮を強くする（太鼓とシンバルは、もとのまま）　・高さのある音は Vorbis の --q で圧縮し直す
// 入らなかった音源は、index.html の一覧（__assetFiles）から消す → 作曲ソフトは、その音を選ぶ所に出さない
import fs from "fs";
import path from "path";
import crypto from "crypto";
import os from "os";
import { execFileSync } from "child_process";
import { Worker, isMainThread, parentPort, workerData } from "node:worker_threads";
import { pathToFileURL } from "url";
import { SoundBankLoader, BasicSoundBank, GeneratorTypes, SampleTypes } from "spessasynth_core";

const MiB = 1048576;
/** 前からある音源の順番（ファイル名のはじめ。「前の曲」は、assets-src/ai-songs の 227曲で使っている回数の順） */
const ORDER = [
  "synths",
  // サウンドセットと「音源の切りかえ」で使う録音（オーケストラは、使わないと決めているので入れない）
  "drums-naked", "drums-crocell-punch", "bass-finger", "bass-pick", "bass-rock", "bass-jpop", "bass-jazz", "bass-upright", "drums-supra", "drums-rock", "drums-jazz", "drums-electro", "piano-salamander", "guitar-gretsch",
  // 気に入った音
  "kfb-pulse-glide", "kfb-pulse-pluck", "kfb-hazy-sine-pluck", "kfb-velocity-fall-pad", "kfb-square-pluck",
  // ふつうの音色の番号で鳴る音（自動作曲や、楽器の一覧から選んだ時に使う）
  "synth-bass-reese", "synth-pluck-edm", "fx-electro", "guitar-noise-emily", "synth-pluck-glass", "framedrum-vcsl", "cajon-vcsl", "synth-modern-arp", "synth-pad-supersaw-air", "synth-modern-chop", "synth-chip-pulse25", "synth-chip-pulse12", "synth-modern-pluck", "synth-modern-bell",
  // 前の曲
  "kawaii-fx", "kfb-sub", "kfb-supersaw", "kfb-fm-bass", "xylophone-vcsl", "surge-keys-fm-e-piano-1-3-5", "surge-pad-crystals", "surge-keys-dx-ep", "surge-bass-warm-square", "kfb-growl-bass", "kfb-supersaw-swell", "kfb-glocken", "kfb-music-box", "kfb-sparkle-pad", "kfb-saw-stab", "kfb-bright-bells", "kfb-supersaw-wide", "kfb-sine-lead", "kfb-formant-lead", "kalimba-vcsl", "kfb-glass-ep", "synth-pico-lead-round", "kfb-charm-organ", "kfb-square-lead", "kfb-dream-lead", "kfb-rave-stab", "kfb-boops", "guitar-fx-egipt",
  "guitar-hofner", "GeneralUser-GS",
];
/** 使わないと決めている楽器（オーケストラ・アコーディオン・バンジョー・笛）は、場所が余っても入れない */
const SKIP = /^(orchestra|accordion|banjo|bagpipe|ocarina|violin|viola|cello|fiddle|strings|trumpet|trombone|tuba|horn|clarinet|oboe|bassoon|flute|piccolo|tin-whistle|whistle)/;
/** 同じ音源の作りちがい（小物つきなど）は、あとまわし */
const LATER = /-aux\.|-heavy\.|-warm\.|muldjord/;

function encoder(q) {
  return async (audio, rate) => {
    const d = fs.mkdtempSync(path.join(os.tmpdir(), "sf3-")), ogg = path.join(d, "o.ogg");
    try { execFileSync("ffmpeg", ["-v", "error", "-y", "-f", "f32le", "-ar", String(rate), "-ac", "1", "-i", "pipe:0", "-c:a", "libvorbis", "-q:a", String(q), ogg], { input: Buffer.from(audio.buffer, audio.byteOffset, audio.byteLength), maxBuffer: 1 << 30 }); return new Uint8Array(fs.readFileSync(ogg)); } finally { fs.rmSync(d, { recursive: true }); }
  };
}
/** 左右が同じ録音の組を、1つ（真ん中）にまとめる。左右に置いた2つの音は、それぞれ片方だけで鳴る。真ん中の1つは両方で 0.707倍に鳴るので、録音を 1.414倍にして、同じ大きさにそろえる */
export function mergeSame(bank) {
  let n = 0;
  for (const L of [...bank.samples]) {
    const R = L.linkedSample; if (!R || L.sampleType !== SampleTypes.leftSample) continue;
    const a = L.getAudioData(), b = R.getAudioData(); if (a.length !== b.length) continue; let m = 0, s = 0; for (let i = 0; i < a.length; i++) { m += (a[i] + b[i]) ** 2; s += (a[i] - b[i]) ** 2; } if (s > m * 1e-6) continue;
    const ins = bank.instruments.filter((x) => x.zones.some((z) => z.sample === L || z.sample === R)); const pan = (x, z) => z.getGenerator(GeneratorTypes.pan, x.globalZone.getGenerator(GeneratorTypes.pan, 0));
    const zl = ins.map((x) => x.zones.filter((z) => z.sample === L)), zr = ins.map((x) => x.zones.filter((z) => z.sample === R));
    if (!ins.every((x, i) => zl[i].length === zr[i].length && zl[i].every((z) => pan(x, z) === -500) && zr[i].every((z) => pan(x, z) === 500))) continue;      // 左いっぱい・右いっぱいに置いてある組だけ
    ins.forEach((x, i) => { for (const z of zl[i]) z.setGenerator(GeneratorTypes.pan, 0); for (const z of zr[i]) x.deleteZone(x.zones.indexOf(z), true); });
    L.unlinkSample(); L.setSampleType(SampleTypes.monoSample); L.setAudioData(a.map((v) => v * Math.SQRT2), L.sampleRate); n++;
  }
  return n;
}
const CACHE = process.env.SHRINK_CACHE || path.join(os.tmpdir(), "web-shrink-cache");
/** 写しの名前（もとの音源の中身・圧縮の細かさ・ドラムかどうか・この道具の版） */
export const cacheKey = (b, q, drum) => crypto.createHash("sha1").update(b).digest("hex") + `-q${q}${drum ? "d" : ""}-v2`;
/** 音源1つを小さくする */
export async function shrink(b, { q = 3, drum = false } = {}) {
  await BasicSoundBank.isSF3DecoderReady; const bank = SoundBankLoader.fromArrayBuffer(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength));
  bank.removeUnusedElements(); const merged = mergeSame(bank); bank.removeUnusedElements(); const hi = encoder(q), lo = encoder(Math.min(q, 0));
  const en = (d) => { let e = 1e-12; for (let i = 0; i < d.length; i++) e += d[i] * d[i]; return e; };
  for (const s of bank.samples) {
    const old = s.isCompressed ? s.getRawData(true) : null; const kit = drum && !!s.linkedSample; if (kit && old) continue;      // 太鼓とシンバルは、もとのまま（圧縮し直すと、ハイハットのざらつきが 1dB ほど大きくなる）
    const d = s.getAudioData(), e = en(d); s.setAudioData(d, s.sampleRate); await s.compressSample(drum ? lo : hi);
    if (drum) { const g = Math.sqrt(e / en(s.getAudioData())); if (Math.abs(20 * Math.log10(g)) > 0.2) { s.setAudioData(d.map((v) => v * g), s.sampleRate); await s.compressSample(lo); } }      // 強い圧縮で変わった大きさを、もとにそろえる
    if (old && (s.getRawData(true).length > old.length * 0.97 || (!drum && Math.abs(10 * Math.log10(en(s.getAudioData()) / e)) > 0.4))) s.setCompressedData(old);      // 小さくならない・大きさが変わる録音は、もとのまま
  }
  bank.flush(); const out = Buffer.from(bank.writeSF2({})); return { out: out.length < b.length * 0.98 ? out : b, merged };
}
if (!isMainThread) {
  parentPort.on("message", async ({ src, dst, drum }) => {
    try {
      const b = fs.readFileSync(src), copy = path.join(CACHE, cacheKey(b, workerData.q, drum));
      if (fs.existsSync(copy)) { fs.copyFileSync(copy, dst); parentPort.postMessage({ src, size: fs.statSync(dst).size, merged: 0 }); return; }
      const { out, merged } = await shrink(b, { q: workerData.q, drum }); fs.writeFileSync(dst, out); fs.mkdirSync(CACHE, { recursive: true }); fs.writeFileSync(copy, out); parentPort.postMessage({ src, size: out.length, merged });
    }
    catch (e) { fs.copyFileSync(src, dst); parentPort.postMessage({ src, size: fs.statSync(dst).size, err: String(e).slice(0, 200) }); }
  });
} else if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  const A = process.argv.slice(2); const opt = (n, d) => { const i = A.indexOf(n); return i >= 0 ? A[i + 1] : d; }; const [IN, OUT] = A; const q = Number(opt("--q", 3)), LIMIT = Number(opt("--limit", 255)) * MiB, jobs = Number(opt("--jobs", 2));
  if (!IN || !OUT) { console.error("使い方: node tools/composer/web-shrink.mjs <ページ版のフォルダー> <出力フォルダー> [--q 3] [--limit 255] [--jobs 2]"); process.exit(1); }
  fs.mkdirSync(OUT + "/sf", { recursive: true });
  const all = fs.readdirSync(IN + "/sf"); const pro = all.filter((f) => /^pro-\d+\.wasm$/.test(f)).sort((a, b) => parseInt(a.slice(4)) - parseInt(b.slice(4)));
  const table = fs.existsSync(new URL("../../src/audio/pro-sounds.json", import.meta.url)) ? JSON.parse(fs.readFileSync(new URL("../../src/audio/pro-sounds.json", import.meta.url), "utf8")) : []; const drums = new Set(table.filter((p) => p.program === null).map((p) => `pro-${p.no}.wasm`));
  const size = (f) => fs.statSync(`${IN}/sf/${f}`).size; const rank = (f) => { const i = ORDER.indexOf(f.replace(/\.wasm$/, "")); return i >= 0 ? i : ORDER.length + (LATER.test(f) ? 1 : 0); };
  for (const o of ORDER) if (!all.includes(o + ".wasm")) console.log("（見つからない音源:", o + "）");
  const rest = all.filter((f) => !pro.includes(f) && !SKIP.test(f)).sort((a, b) => rank(a) - rank(b) || size(a) - size(b));
  let total = 0; for (const f of ["index.html", "app.js", "worklet-0.js", "worklet-1.js"]) { fs.copyFileSync(`${IN}/${f}`, `${OUT}/${f}`); total += fs.statSync(`${OUT}/${f}`).size; }
  const keep = new Set(); const t0 = Date.now(); const errs = []; let merged = 0;
  const run = (list, stopAtLimit) => new Promise((done) => {
    let i = 0, busy = 0, over = 0; const ws = Array.from({ length: jobs }, () => new Worker(new URL(import.meta.url), { workerData: { q } }));
    const next = (w) => { while (i < list.length && over < 12) { const f = list[i++]; if (stopAtLimit && total + size(f) * 0.55 > LIMIT) { over++; continue; } busy++; w.postMessage({ src: `${IN}/sf/${f}`, dst: `${OUT}/sf/${f}`, drum: drums.has(f) || /^drums-/.test(f) }); return; } if (!busy) { ws.forEach((x) => x.terminate()); done(); } };
    for (const w of ws) { w.on("message", (m) => { busy--; const f = path.basename(m.src); merged += m.merged ?? 0; if (m.err) errs.push(`${f}: ${m.err}`); if (total + m.size > LIMIT) { fs.rmSync(`${OUT}/sf/${f}`); over++; } else { total += m.size; keep.add(f); } next(w); }); next(w); }
  });
  await run(pro, false); console.log(`プロ音源 ${[...keep].length}種類 ここまで ${(total / MiB).toFixed(1)}MiB まとめた組 ${merged} ${((Date.now() - t0) / 1000).toFixed(0)}秒`);
  await run(rest, true);
  const h = fs.readFileSync(OUT + "/index.html", "utf8"); const m = /globalThis\.__assetFiles=(\{.*?\});<\/script>/s.exec(h); const map = JSON.parse(m[1]); const kept = Object.fromEntries(Object.entries(map).filter(([, v]) => keep.has(path.basename(v))));
  fs.writeFileSync(OUT + "/index.html", h.replace(m[1], () => JSON.stringify(kept)));
  fs.writeFileSync(path.join(OUT, "..", path.basename(OUT) + "-missing.txt"), all.filter((f) => !keep.has(f)).join("\n") + "\n");
  console.log(`できあがり ${keep.size}/${all.length}種類 ${(total / MiB).toFixed(1)}MiB まとめた組 ${merged} ${((Date.now() - t0) / 1000).toFixed(0)}秒`, errs.length ? "圧縮し直せなかったもの: " + errs.join(" / ") : ""); process.exit(0);
}
