// ステムの混ぜ直し（2026-12-01）。stems.mjs で書き出したステムを、曲を作り直さずに混ぜ直す（1 分ほど）。
//
//   node tools/composer/remix.mjs <曲.stems.json> --out <出力.wav> [--mute drums,bass-kfbSub] [--gain lead-kfbDreamLead=+2] [--gain vocal=-1]
//        [--space room --space-wet 0.1 --master -13.5 --widen 1.0 --master-preset ...]（書かなければ、ステムを書き出したときの引数と同じ）
//
// やること（作曲ソフトの書き出し song-lib.mjs の build と同じ順番）:
//   ステムを足す（--mute は入れない・--gain は dB で上下）→ プチッを直す → 歌を混ぜる（描いておいた歌を使う。歌い直さない）
//   → 残響（space）→ 仕上げ（master）→ もう一度プチッを直す
// ステムの key は `node tools/composer/remix.mjs <曲.stems.json> --list` で見られる。
import fs from "fs";
import path from "path";
import { execFileSync, execSync } from "child_process";
import { ROOT } from "./song-lib.mjs";
import { masterFile, resolvePreset } from "./master.mjs";
import { makeIr, writeWav, SPACES } from "./space-ir.mjs";

const argv = process.argv.slice(2);
const pos = []; const val = {}; const gains = {}; let list = false;
for (let i = 0; i < argv.length; i++) {
  const a = argv[i];
  if (a === "--list") { list = true; continue; }
  if (!a.startsWith("--")) { pos.push(a); continue; }
  if (a === "--gain") { const [k, d] = argv[++i].split("="); gains[k] = Number(d); continue; }
  val[a] = argv[++i];
}
if (!pos[0]) { console.log(fs.readFileSync(new URL(import.meta.url), "utf8").split("\n").filter((l) => l.startsWith("//")).map((l) => l.slice(3)).join("\n")); process.exit(1); }
const man = JSON.parse(fs.readFileSync(pos[0], "utf8"));
if (list) { for (const s of man.stems) console.log(`${s.key}\t${[...new Set(s.names)].join("・")}`); if (man.vocal) console.log("vocal\t歌"); process.exit(0); }
if (!val["--out"]) { console.error("--out <出力.wav> を書いてください"); process.exit(1); }
// 書き出しのときの引数（--space など）を下地にして、ここで書いたものを上書き
const base = {}; const fa = (man.flags ?? "").split(/\s+/).filter(Boolean);
for (let i = 0; i < fa.length; i++) if (fa[i].startsWith("--")) base[fa[i]] = fa[i + 1] && !fa[i + 1].startsWith("--") ? fa[++i] : true;
const o = { ...base, ...val };
const mute = new Set((o["--mute"] ?? "").split(",").filter(Boolean));
const known = new Set([...man.stems.map((s) => s.key), "vocal"]);
for (const k of [...mute, ...Object.keys(gains)]) if (!known.has(k)) { console.error(`そのステムはありません: ${k}（--list で一覧）`); process.exit(1); }
const out = path.resolve(o["--out"]);

// 1) ステムを足す
const use = man.stems.filter((s) => !mute.has(s.key)).map((s) => [s.wav, String(gains[s.key] ?? 0)]);
// 2026-12-15 MIX_ENGINE=1（または設定の JSON）: 大きさだけでなく、ハイパス・低中域・キック→ベース・歌→伴奏のへこませ・ドラムのバスをかけて足す（tools/vt3/mix_engine.py）
const ENGINE = process.env.MIX_ENGINE; const engCfg = ENGINE && ENGINE !== "1" ? ["--cfg", ENGINE] : [];
const engRep = process.env.MIX_ENGINE_REPORT ? ["--report", process.env.MIX_ENGINE_REPORT] : [];
if (ENGINE) execFileSync("python3", [path.join(ROOT, "tools/vt3/mix_engine.py"), "stems", pos[0], out, "--gains", JSON.stringify(gains), "--mute", [...mute].join(","), ...engCfg, ...engRep], { stdio: "inherit", maxBuffer: 1 << 26 });
else execFileSync("python3", ["-c", `
import sys, json, soundfile as sf, numpy as np
items = json.loads(sys.argv[2]); acc = None; sr = None
for f, g in items:
    x, sr = sf.read(f, dtype="float64", always_2d=True); x = x * (10 ** (float(g) / 20))
    acc = x if acc is None else (acc[:len(x)] + x[:len(acc)] if len(x) != len(acc) else acc + x)
if acc is None: raise SystemExit("ステムが 1 本もありません")
pk = np.abs(acc).max()
if pk > 0.98: acc *= 0.98 / pk
sf.write(sys.argv[1], acc, sr, subtype="PCM_16")
`, out, JSON.stringify(use)], { stdio: "inherit" });
const declick = () => { try { execFileSync("python3", [path.join(ROOT, "tools/audio-check/declick.py"), out], { stdio: "ignore", maxBuffer: 1 << 26 }); } catch { /* 直せなくても続ける */ } };
declick();
// 2) 歌
if (man.vocal && !mute.has("vocal")) {
  const sj = JSON.parse(fs.readFileSync(man.vocal.song, "utf8"));
  if (gains.vocal) sj.vocalLevel = (sj.vocalLevel ?? 1) * Math.pow(10, gains.vocal / 20);
  const tmp = out + ".song.json"; fs.writeFileSync(tmp, JSON.stringify(sj));
  // 2026-12-17 MIX_ENGINE: 歌の存在感（並列のコンプ・言葉の帯域の倍音・4.5kHz と空気感）をかけた歌を、別のファイルにして混ぜる
  let vw = man.vocal.wav; const vtmp = out + ".vocal.wav";
  if (ENGINE) { execFileSync("python3", [path.join(ROOT, "tools/vt3/mix_engine.py"), "vocal", vw, vtmp, ...engCfg, ...engRep], { stdio: "inherit", maxBuffer: 1 << 26 }); vw = vtmp; }
  execFileSync("python3", [path.join(ROOT, "tools/singer/sing.py"), "mix", tmp, out, "--vocal-wav", vw], { stdio: "inherit", maxBuffer: 1 << 26 });
  fs.rmSync(tmp, { force: true }); fs.rmSync(vtmp, { force: true });
}
// 3) 残響（song-lib.mjs と同じ）
const space = o["--space"]; const spaceWet = o["--space-wet"] !== undefined ? Number(o["--space-wet"]) : 0.25;
if (space && space !== true) {
  if (!SPACES[space]) throw new Error(`space は ${Object.keys(SPACES).join("・")} のどれか（${space}）`);
  const ir = out + `.ir-${space}.wav`; writeWav(ir, makeIr(space));
  const tmpv = out + ".space.wav"; const w = Math.max(0, Math.min(1, spaceWet));
  execSync(`ffmpeg -y -loglevel error -i "${out}" -i "${ir}" -filter_complex "[0]asplit[d][w];[w][1]afir=dry=1:wet=10,volume=${(5 * w).toFixed(3)}[r];[d][r]amix=inputs=2:normalize=0:duration=first" -ar 48000 -ac 2 -c:a pcm_s16le "${tmpv}"`);
  fs.renameSync(tmpv, out); fs.rmSync(ir, { force: true });
}
// 4) 仕上げ（song-lib.mjs と同じ。プリセットがあれば使う）
let master = o["--master"] !== undefined ? Number(o["--master"]) : null; let widen = o["--widen"] !== undefined ? Number(o["--widen"]) : null; let pr = null;
if (o["--master-preset"]) { pr = resolvePreset(o["--master-preset"]); if (master === null) master = pr.lufs; if (widen === null) widen = pr.widen; }
if (ENGINE) execFileSync("python3", [path.join(ROOT, "tools/vt3/mix_engine.py"), "bus", out, ...engCfg, ...engRep], { stdio: "inherit", maxBuffer: 1 << 26 });   // 全体のバス・コンプ（仕上げの前）
if (master !== null) {
  const { id: _i, lufs: _l, widen: _w, ...rest } = pr ?? {};
  const mo = { ...rest, lufs: master, widen: widen ?? 1 };
  // 2026-12-20 --glue light など: 仕上げの圧縮の強さ。MIX_ENGINE は前の段で全体のバス・コンプをかけるので、仕上げでも normal（4:1・4ms）で
  // つぶすと二重の圧縮になる（フロート・クイーンで、ドロップの点数が normal 6.9 → light 7.4 に上がった）。stems.json の flags に書いた曲だけ変わる
  if (o["--glue"] && o["--glue"] !== true) mo.glue = o["--glue"];
  for (const [flag, key] of [["--tp", "tp"], ["--lowmono", "lowmono"], ["--side-hpf", "sideHpf"], ["--clip", "clip"], ["--hpf", "hpf"], ["--lpf", "lpf"]]) if (o[flag] !== undefined) mo[key] = Number(o[flag]);
  masterFile(out, mo);
}
declick();
console.log(`○ 混ぜ直し: ${out}${mute.size ? `（抜いた: ${[...mute].join("・")}）` : ""}${Object.keys(gains).length ? `（上下: ${Object.entries(gains).map(([k, d]) => `${k} ${d > 0 ? "+" : ""}${d}dB`).join("・")}）` : ""}`);
