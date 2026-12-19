// Surge XT のパートを、書き出しの前に「録音トラック」に置きかえる（2026-12-19 人間「作曲ソフトに surge つなげて」）。
// 曲の JSON で surge を書いたパートは、aiSongToScore のあと score.tracks に surge 付きで並ぶ。ここでその音符を集めて
// tools/surge/surgelive.py（Surge XT のエンジン）に弾かせ、できた音を FLAC にして score.audioTracks に入れ、元のトラックは外す。
// 同じ設定（パッチ・つまみ・左右）のトラックは1つの Surge にまとめて弾かせる（和音が1台のシンセで鳴る）。
// 一度作った音は /tmp/surgelive-cache に取っておき、同じ入力なら作り直さない。
import { execFileSync } from "node:child_process";
import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";

const NOTE = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };
function midiOf(name) {
  const m = /^([A-G])([#b]?)(-?\d+)$/.exec(name);
  if (!m) return null;
  return 12 * (Number(m[3]) + 1) + NOTE[m[1]] + (m[2] === "#" ? 1 : m[2] === "b" ? -1 : 0);
}

/** score.tracks の surge 付きトラックを録音トラックにする。戻り値: 置きかえたトラックの数 */
export function surgeTracksToAudio(score, root, { sr = 48000, log = console.log } = {}) {
  const idx = score.tracks.map((t, i) => (t.surge ? i : -1)).filter((i) => i >= 0);
  if (!idx.length) return 0;
  const groups = new Map();
  for (const i of idx) {
    const t = score.tracks[i];
    const key = JSON.stringify([t.surge, t.pan ?? 0]);
    if (!groups.has(key)) groups.set(key, { spec: t.surge, pan: t.pan ?? 0, vols: [], events: [] });
    const g = groups.get(key);
    g.vols.push(t.volume ?? 0.2);
    let pos = 0;
    for (const n of t.notes) {
      const k = n.note === "R" ? null : midiOf(n.note);
      if (k !== null) g.events.push({ t: pos + (t.push ?? 0), dur: Math.max(0.02, n.durationBeats * (n.gate ?? 1)), midi: k, vel: Math.round(Math.max(1, Math.min(127, 100 * (n.velocity ?? 1)))) });
      pos += n.durationBeats;
    }
  }
  const cache = "/tmp/surgelive-cache";
  fs.mkdirSync(cache, { recursive: true });
  score.audioTracks = score.audioTracks ?? [];
  let k = 0;
  for (const g of groups.values()) {
    const input = { sr, bpm: score.tempoBpm, patch: g.spec.patch ?? null, params: g.spec.params ?? {}, mods: g.spec.mods ?? [], sync: g.spec.sync ?? {},
      events: g.events.sort((a, b) => a.t - b.t), human_ms: g.spec.human_ms ?? 3, tail: g.spec.tail ?? 3, seed: 1219 + k };
    const hash = crypto.createHash("sha1").update(JSON.stringify(input)).digest("hex").slice(0, 16);
    const flac = path.join(cache, `${hash}.flac`);
    let seconds;
    if (fs.existsSync(flac) && fs.existsSync(flac + ".json")) {
      seconds = JSON.parse(fs.readFileSync(flac + ".json", "utf8")).seconds;
    } else {
      const jin = path.join(cache, `${hash}.json`), wav = path.join(cache, `${hash}.wav`);
      fs.writeFileSync(jin, JSON.stringify(input));
      const out = execFileSync("python3", [path.join(root, "tools", "surge", "surgelive.py"), "render", jin, wav], { encoding: "utf8" });
      const info = JSON.parse(out.trim().split("\n").pop());
      seconds = info.seconds;
      execFileSync("ffmpeg", ["-v", "error", "-y", "-i", wav, "-c:a", "flac", "-sample_fmt", "s32", flac]);
      fs.writeFileSync(flac + ".json", JSON.stringify(info));
      fs.rmSync(wav, { force: true });
    }
    // 大きさ: パートの volume（0.2 が標準）と surge.gain の倍率。録音トラックの音量は 0〜1.5
    const vol = Math.max(0, Math.min(1.5, (Math.max(...g.vols) / 0.2) * (g.spec.gain ?? 1)));
    score.audioTracks.push({ name: `Surge: ${g.spec.patch ?? "init"}`, volume: vol, pan: g.pan, clips: [{ id: `surge-${hash}`, startBeat: 0, flac: fs.readFileSync(flac).toString("base64"), seconds }] });
    log(`  Surge XT: 「${g.spec.patch ?? "init"}」で ${g.events.length} 音を鳴らしました（${seconds.toFixed(1)}秒・つまみ ${Object.keys(input.params).length} 個）`);
    k++;
  }
  score.tracks = score.tracks.filter((t) => !t.surge);
  return idx.length;
}
