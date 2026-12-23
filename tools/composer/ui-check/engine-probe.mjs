// エンジンについて見つけたこと（docs/sound/composer-knobs.md の 7）を、小さな曲を書き出して、はかり直す（エンジンは変えない）。
//   node tools/composer/build.mjs                    … 先に、作曲ソフトを作る
//   node tools/composer/ui-check/engine-probe.mjs    … 約3分。ffmpeg が要る
//   INSTS=lead,leadGuitar EDS=real SKIP2=1 node tools/composer/ui-check/engine-probe.mjs   … 楽器・版をしぼる／2 を飛ばす
//   1. エコーが自動で鳴る楽器（lead・leadGuitar・keys・bell・cowbell・echoGuitar）の長い音（4拍）が、1.75拍で急に小さくなるか。noRestrike（エコーなし）と同じ大きさで鳴るか
//      （2026-12-23 にエンジンで直した。直す前の鳴り方を見るには、曲に echoCut: true を書く）
//   2. ベースだけで、音量 -12dB が、どれだけ届くか（重ねの音がある・ない）
//      （2026-12-24 にエンジンで直した。ここではかるのは、前の決まり（曲に mixRules を書かない）の数字。新しい決まりは mix-rules-audio.mjs ではかる）
import { execFileSync } from "node:child_process";
import { mkdirSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { loadPlaywright } from "../song-lib.mjs";
const HERE = dirname(fileURLToPath(import.meta.url));
const BUILT = pathToFileURL(resolve(HERE, "../../../dist-composer/index.html")).href;
const OUT = join(tmpdir(), "composer-ui-check");
mkdirSync(OUT, { recursive: true });
const { chromium } = await loadPlaywright();
const b = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required", "--disable-gpu"] });
const page = await b.newPage({ viewport: { width: 1200, height: 800 } });
await page.goto(process.argv[2] ?? BUILT, { waitUntil: "domcontentloaded", timeout: 900000 });
await page.waitForFunction(() => "__composer" in window && document.querySelectorAll(".kn").length > 0, undefined, { timeout: 900000 });
await page.waitForTimeout(3000);
const render = async (name, score, edition) => {
  const b64 = await page.evaluate(async ({ score, edition }) => window.__composer.renderWav(score, edition, { raw: true }), { score, edition });
  const file = `${OUT}/p-${name}.wav`;
  writeFileSync(file, Buffer.from(b64, "base64"));
  return file;
};
const env = (file, windows) => {
  const raw = execFileSync("ffmpeg", ["-v", "error", "-i", file, "-f", "f32le", "-ac", "1", "-ar", "44100", "-"], { maxBuffer: 1 << 28 });
  const x = new Float32Array(raw.buffer, raw.byteOffset, raw.length / 4);
  return windows.map(([a, c]) => { let s = 0, n = 0; for (let i = Math.floor(a * 44100); i < Math.min(x.length, Math.floor(c * 44100)); i++) { s += x[i] * x[i]; n++; } return n ? 10 * Math.log10(s / n + 1e-12) : -120; });
};
// テンポ 120: 1拍 0.5秒。1.75拍＝0.875秒、2.5拍＝1.25秒、4拍＝2秒
const W = [[0.3, 0.8], [0.95, 1.2], [1.3, 1.9], [2.1, 2.5]];
console.log("■ 1. 4拍の長い音（テンポ 120）。区間ごとの平均の大きさ（dB）: 0.3〜0.8秒 ｜ 0.95〜1.2秒（1.75拍のあと） ｜ 1.3〜1.9秒（2.5拍のあと） ｜ 2.1〜2.5秒（音が終わったあと）");
for (const edition of (process.env.EDS ?? "real,modern").split(",")) {
  for (const inst of (process.env.INSTS ?? "lead,leadGuitar,keys,bell,cowbell,echoGuitar,strings").split(",")) {
    const row = [];
    for (const noRestrike of [false, true]) {
      const score = { tempoBpm: 120, loop: false, tracks: [{ waveform: "sawtooth", instrument: inst, volume: 0.15, reverb: 0, ...(noRestrike ? { noRestrike: true } : {}), notes: [{ note: "C5", durationBeats: 4 }, { note: "R", durationBeats: 4 }] }] };
      const e = env(await render(`echo-${edition}-${inst}-${noRestrike ? "no" : "def"}`, score, edition), W);
      row.push(`${noRestrike ? "noRestrike" : "そのまま  "}: ${e.map((v) => v.toFixed(1).padStart(6)).join(" ｜")}`);
    }
    console.log(`  ${edition.padEnd(6)} ${inst.padEnd(8)} ${row.join("   ")}`);
  }
}
if (!process.env.SKIP2) console.log("■ 2. ベースだけ（残響 0）。音量 0dB と -12dB の差");
for (const [edition, extra, label] of process.env.SKIP2 ? [] : [["modern", {}, "版なし・音色番号を書かない（重ねの音あり）"], ["modern", { program: 33 }, "版なし・音色番号 33（重ねの音なし）"], ["real", {}, "実楽器版（重ねの音なし）"]]) {
  const mk = (gainDb) => ({ tempoBpm: 120, loop: false, tracks: [{ waveform: "triangle", instrument: "bass", volume: 0.1, reverb: 0, ...extra, ...(gainDb ? { gainDb } : {}), notes: Array.from({ length: 8 }, (_, i) => ({ note: ["E2", "G2", "A2", "B2"][i % 4], durationBeats: 1 })) }] });
  const a = env(await render(`layer-a`, mk(0), edition), [[0, 4]])[0], c = env(await render(`layer-b`, mk(-12), edition), [[0, 4]])[0];
  console.log(`  ${label}: ${a.toFixed(2)}dB → ${c.toFixed(2)}dB（差 ${(c - a).toFixed(2)}dB）`);
}
await b.close();
