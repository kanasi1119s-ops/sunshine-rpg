// 組に分けて書き出した曲で、2つめ以降の組の最初の音が曲の頭より遅い（＝前へずれていた）かを調べる
import { createServer } from "vite"; import fs from "fs";
const server = await createServer({ root: process.cwd(), configFile: false, logLevel: "silent", server: { middlewareMode: true, hmr: false, watch: null }, appType: "custom" });
const L = (p) => server.ssrLoadModule(p);
const { aiSongToScore } = await L("/src/audio/ai-song.ts");
const { channelGroups, scoreToMidiInfo } = await L("/src/audio/midi-export.ts");
const ed = await L("/src/audio/real-edition.ts").catch(() => null);
function firstNoteSec(midi, bpm) {
  const d = midi; let p = 14, div = (d[12] << 8) | d[13]; let best = Infinity;
  while (p < d.length) { const len = (d[p+4]<<24)|(d[p+5]<<16)|(d[p+6]<<8)|d[p+7]; let q = p + 8, end = q + len, t = 0, rs = 0;
    while (q < end) { let v = 0, c; do { c = d[q++]; v = (v << 7) | (c & 127); } while (c & 128); t += v; let st = d[q];
      if (st === 0xff) { q += 2; let l = 0; do { c = d[q++]; l = (l << 7) | (c & 127); } while (c & 128); q += l; continue; }
      if (st === 0xf0 || st === 0xf7) { q++; let l = 0; do { c = d[q++]; l = (l << 7) | (c & 127); } while (c & 128); q += l; continue; }
      if (st & 0x80) { rs = st; q++; } const ty = rs & 0xf0; const a = d[q], b = d[q + 1]; q += (ty === 0xc0 || ty === 0xd0) ? 1 : 2;
      if (ty === 0x90 && b > 0) best = Math.min(best, t); }
    p = end; }
  return best / div * 60 / bpm;
}
for (const f of process.argv.slice(2)) {
  try {
    const js = JSON.parse(fs.readFileSync(f, "utf8")); let { score } = aiSongToScore(js);
    if (ed?.realEdition) score = ed.realEdition(score);
    const g = channelGroups(score); if (!g) continue;
    const firsts = g.map((idx) => firstNoteSec(scoreToMidiInfo(score, { only: new Set(idx) }).midi, score.tempoBpm));
    const shift = firsts.slice(1).map((x) => +(x - firsts[0]).toFixed(1));
    console.log(f.split("/").pop(), "組", g.length, "最初の音(秒)", firsts.map((x) => +x.toFixed(1)).join(","), Math.max(...firsts.slice(1)) - firsts[0] > 0.3 ? "★ずれ" : "");
  } catch (e) { console.log(f, "err", String(e).slice(0, 80)); }
}
await server.close();
