// 使い方: node tools/audio-check/sf3-phrase-demo.mjs <追加音源.sf3> <番号(128以上可)> <音符.json [[開始秒,鍵,強さ,離す秒],...]> <出力.wav>
//   作曲ソフトと同じ spessasynth で短いフレーズを鳴らす（2026-12-15。音源の作り直しを録音とくらべるため）。リポジトリの直下で実行
import fs from "fs";
import { SpessaSynthProcessor, SoundBankLoader, BasicSoundBank } from "spessasynth_core";
const [ov, prog, notesPath, out] = process.argv.slice(2);
await BasicSoundBank.isSF3DecoderReady;
const SR = 44100;
const proc = new SpessaSynthProcessor(SR, { effectsEnabled: false, maxBufferSize: 512 });
await proc.processorInitialized;
proc.soundBankManager.addSoundBank(SoundBankLoader.fromArrayBuffer(fs.readFileSync("src/audio/soundfont/game.sf3").buffer.slice(0)), "main");
proc.soundBankManager.addSoundBank(SoundBankLoader.fromArrayBuffer(fs.readFileSync(ov).buffer.slice(0)), "ov");
proc.soundBankManager.priorityOrder = ["ov", "main"];
const p = Number(prog); if (p >= 128) proc.controllerChange(0, 0, p >> 7);
proc.programChange(0, p & 127);
const notes = JSON.parse(fs.readFileSync(notesPath, "utf8"));
const ev = []; for (const [s, k, v, e] of notes) { ev.push([s, 1, k, v]); ev.push([e, 0, k, 0]); }
ev.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
const end = Math.max(...notes.map((n) => n[3])) + 3; const total = Math.ceil(end * SR);
const L = new Float32Array(total), R = new Float32Array(total); let ei = 0;
for (let pos = 0; pos < total; pos += 64) {
  while (ei < ev.length && ev[ei][0] * SR <= pos) { const [, on, k, v] = ev[ei++]; on ? proc.noteOn(0, k, v) : proc.noteOff(0, k); }
  proc.process(L, R, pos, Math.min(64, total - pos));
}
const buf = Buffer.alloc(44 + total * 4); const w = (o, s) => buf.write(s, o);
w(0, "RIFF"); buf.writeUInt32LE(36 + total * 4, 4); w(8, "WAVE"); w(12, "fmt "); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22);
buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); w(36, "data"); buf.writeUInt32LE(total * 4, 40);
let pk = 1e-9; for (let i = 0; i < total; i++) pk = Math.max(pk, Math.abs(L[i]), Math.abs(R[i]));
for (let i = 0; i < total; i++) { buf.writeInt16LE(Math.round(L[i] / pk * 0.8 * 32767), 44 + i * 4); buf.writeInt16LE(Math.round(R[i] / pk * 0.8 * 32767), 46 + i * 4); }
fs.writeFileSync(out, buf); console.log("書き出し", out, (total / SR).toFixed(1) + "秒");
