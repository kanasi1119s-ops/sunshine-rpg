// 使い方: node tools/soundfont/kit-to-sf3.mjs <一覧.json> <出力.sf3> [--q 5]
// 1打ずつ切り出したドラムの録音（左右）から、作曲ソフトのドラム音源（SF3）を作る（2026-12-30・プロ音源 tools/prosound/to_composer.py 用）
//   一覧.json: { "name": "…", "hits": [{ "file": "Kick112.wav", "key": 36, "lo": 81, "hi": 127, "inst": "Kick" }, …] }
//   GM のドラムセット（0・8・16・32）の入れものを写し、一覧にある鍵盤だけを入れかえる（ほかの鍵盤は、元のまま）。build-drums.mjs の組み立てと同じ
import fs from "fs";
import path from "path";
import { execFileSync } from "child_process";
import { loadBank, compressBank, timecents, BasicSoundBank, GeneratorTypes, SR } from "./lib.mjs";
import { BasicSample, SampleTypes } from "spessasynth_core";
const [listFile, outFile] = process.argv.slice(2); const qi = process.argv.indexOf("--q"); const Q = qi > 0 ? Number(process.argv[qi + 1]) : 5;
const spec = JSON.parse(fs.readFileSync(listFile, "utf8")); const dir = path.dirname(path.resolve(listFile));
const base = loadBank(path.resolve("src/audio/soundfont/game.sf3")); const out = new BasicSoundBank(); out.soundBankInfo = { ...base.soundBankInfo, name: spec.name };
const read = (f) => { const b = execFileSync("ffmpeg", ["-v", "error", "-i", path.join(dir, f), "-ac", "2", "-ar", String(SR), "-f", "f32le", "-"], { maxBuffer: 1 << 28 }); const a = new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength)); const n = a.length >> 1, L = new Float32Array(n), R = new Float32Array(n); for (let i = 0; i < n; i++) { L[i] = a[2 * i]; R[i] = a[2 * i + 1]; } return [L, R]; };
const smp = new Map();
for (const h of spec.hits) if (!smp.has(h.file)) {
  const [L, R] = read(h.file); const nm = h.file.replace(/\.\w+$/, "").slice(0, 16);
  const l = new BasicSample(nm + " L", SR, h.key, 0, SampleTypes.leftSample, 0, 0), r = new BasicSample(nm + " R", SR, h.key, 0, SampleTypes.rightSample, 0, 0);
  l.setAudioData(L, SR); r.setAudioData(R, SR); l.setLinkedSample(r, SampleTypes.leftSample); out.addSamples(l, r); smp.set(h.file, [l, r]);
}
const mine = new Set(spec.hits.map((h) => h.key)); const done = new Set(); let zones = 0;
for (const program of [0, 8, 16, 32]) {
  const src = base.presets.find((p) => p.isGMGSDrum && p.program === program); if (!src) continue;
  for (const pz of out.clonePreset(src).zones) {
    const inst = pz.instrument; if (done.has(inst)) continue; done.add(inst);
    for (let i = inst.zones.length - 1; i >= 0; i--) { const r = inst.zones[i].keyRange; if ([...mine].some((k) => k >= r.min && k <= r.max)) inst.deleteZone(i, true); }
    for (const h of spec.hits) for (const [si, s] of smp.get(h.file).entries()) {
      const z = inst.createZone(s); zones++; z.keyRange = { min: h.key, max: h.key }; z.velRange = { min: h.lo, max: h.hi };
      z.setGenerator(GeneratorTypes.scaleTuning, 0); z.setGenerator(GeneratorTypes.pan, si === 0 ? -500 : 500);
      z.setGenerator(GeneratorTypes.releaseVolEnv, timecents(/^(Crash|Ride|China|Splash|HatOpen|Tom)/.test(h.inst) ? 8 : .5));      // シンバルと太鼓は、鍵盤を離しても、鳴りを止めない
      if (/^Hat/.test(h.inst)) z.setGenerator(GeneratorTypes.exclusiveClass, 1);      // 閉じたら、開いた音が止まる
    }
  }
}
out.flush(); await compressBank(out, Q); const buf = out.writeSF2({}); fs.mkdirSync(path.dirname(path.resolve(outFile)), { recursive: true }); fs.writeFileSync(outFile, Buffer.from(buf));
console.log("書き出し:", outFile, (buf.byteLength / 1048576).toFixed(2) + "MB", "録音", smp.size, "鍵盤", mine.size, "ゾーン", zones);
