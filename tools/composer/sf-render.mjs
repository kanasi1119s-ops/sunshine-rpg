// 作曲ソフトの音源（SF3）を、ブラウザなしで1つずつ鳴らす（2027-01-01）。「夜明けの窓口」の跳ぶシンセなど、前の曲とまったく同じ音を、tools/prosound の曲でも使うため
//   node tools/composer/sf-render.mjs 音源.sf3 音.json 出力.f32   音.json = {"dur": 秒, "ev": [[はじめ秒, 長さ秒, 高さ, 強さ], …], "program": 0}
//   出力は、44100Hz・左右まじりの 32ビット小数（左 右 左 右 …）。響き・コーラスはかけない（混ぜるときに付ける）
import fs from "node:fs"; import { SpessaSynthProcessor, SoundBankLoader, BasicSoundBank } from "spessasynth_core";
const [sf, js, out] = process.argv.slice(2), SR = 44100, B = 64; const J = JSON.parse(fs.readFileSync(js, "utf8")); await BasicSoundBank.isSF3DecoderReady;
const b = fs.readFileSync(sf), bank = SoundBankLoader.fromArrayBuffer(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength)); const N = Math.ceil(J.dur * SR / B) * B;
const syn = new SpessaSynthProcessor(SR, { enableEffects: false, eventsEnabled: false, enableEventSystem: false }); syn.soundBankManager.addSoundBank(bank, "main"); await syn.processorInitialized;
const pr = bank.presets?.[0], C = 0; syn.programChange(C, J.program ?? pr?.program ?? 0); syn.controllerChange(C, 7, 127); syn.controllerChange(C, 11, 127); syn.controllerChange(C, 10, 64); syn.controllerChange(C, 91, 0); syn.controllerChange(C, 93, 0);
const E = []; for (const [t, d, p, v] of J.ev) { E.push([Math.round(t * SR), 1, p, Math.max(1, Math.min(127, Math.round(v)))]); E.push([Math.round((t + d) * SR), 0, p, 0]); } E.sort((x, y) => x[0] - y[0] || x[1] - y[1]);
const L = new Float32Array(N), R = new Float32Array(N); let k = 0, i = 0;
while (i < N) { while (k < E.length && E[k][0] <= i) { const [, on, p, v] = E[k++]; on ? syn.noteOn(C, p, v) : syn.noteOff(C, p); } const nx = k < E.length ? Math.max(1, Math.min(B, E[k][0] - i)) : B, n = Math.min(nx, N - i); syn.process(L, R, i, n); i += n; }
const o = new Float32Array(N * 2); for (let j = 0; j < N; j++) { o[2 * j] = L[j]; o[2 * j + 1] = R[j]; } fs.writeFileSync(out, Buffer.from(o.buffer)); let m = 0; for (const x of o) m = Math.max(m, Math.abs(x)); console.log("音", J.ev.length, "山", m.toFixed(3), "プログラム", (bank.presets || []).map(p => `${p.program}:${p.name}`).join(" ").slice(0, 200));
