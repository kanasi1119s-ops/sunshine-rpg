#!/usr/bin/env python3
# 新しく作った音（弾き方にこたえるシンセ）を、1つずつ試聴用の mp3 にする（2026-12-16）。
#   はじめに同じ音（または和音）を弱→中→強で鳴らし、そのあと自作の短いフレーズを強弱をつけて鳴らす（8小節）。自動のエコーは止め、残響だけ付ける。
#   ディスクを食わないよう、5音色ずつ書き出して、切り出したらすぐステムを消す。
# 使い方: python3 tools/surge/demo_sounds.py --bpm 150 --out <mp3 を置くフォルダ> [--combined <順に鳴らした mp3>] 音の名前:種類 …
#   種類: mel（旋律）・spk（ゆっくりの旋律）・sup（はずむ和音）・pad（のばす和音）・stb（短い和音）・bass（ベース）・grw（ゆっくりのベース）
import argparse, json, os, subprocess, shutil, sys
import numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = ["A4:0.5%60 D5:0.5%88 F#5:1%122 E5:0.5%85 D5:0.5%60 A4:1%95", "B4:0.5%58 D5:0.5%88 G5:1.5%125 F#5:0.5%86 D5:1%62",
     "E5:0.75%100 F#5:0.25%58 A5:1%128 G5:0.5%90 E5:0.5%62 C#5:1%95", "D5:3%110 R:1",
     "A5:0.75%105 B5:0.25%58 C#6:1%128 A5:0.5%90 E5:0.5%60 A5:1%100", "D6:3.5%122 R:0.5"]
MEL = ["E5:1%50 E5:1%50 E5:1%90 E5:1%90", "E5:1%125 E5:1%125 R:2"] + P
SPK = ["E5:2%50 E5:2%90", "E5:2%125 R:2", "D5:2%70 F#5:2%95", "A5:2%120 G5:2%85", "E5:2%70 A5:2%100", "D6:3%125 R:1", "B5:2%90 A5:2%70", "D5:4%110"]
CH = {"D": ("D4", "F#4", "A4"), "G": ("D4", "G4", "B4"), "A": ("C#4", "E4", "A4"), "Bm": ("D4", "F#4", "B4")}
def chords(bars):
    out = [[], [], []]
    for ch, pat in bars:
        for v in range(3): out[v].append(" ".join((f"{CH[ch][v]}:{d:g}%{vel}" if vel else f"R:{d:g}") for d, vel in pat))
    return out
W = lambda v: [(4, v)]; KW = [(1.5, 100), (1.5, 75), (1, 122)]; ST = [(0.5, 120), (0.25, None), (0.5, 70), (0.75, None), (0.5, 125), (0.5, None), (0.5, 90), (0.5, None)]
PADC = chords([("D", W(50)), ("D", W(125)), ("D", W(70)), ("G", W(90)), ("A", W(110)), ("Bm", W(125)), ("G", W(90)), ("D", W(60))])
SUPC = chords([("D", [(2, 50), (2, 90)]), ("D", [(2, 125), (2, None)]), ("D", KW), ("G", KW), ("A", [(1.5, 105), (1.5, 78), (1, 125)]), ("Bm", [(3, 125), (1, 80)]), ("G", KW), ("D", W(100))])
STBC = chords([("D", [(0.5, 50), (0.5, None), (0.5, 50), (0.5, None), (0.5, 90), (0.5, None), (0.5, 90), (0.5, None)]), ("D", [(0.5, 125), (0.5, None), (0.5, 125), (2.5, None)]), ("D", ST), ("G", ST), ("A", ST), ("Bm", ST), ("G", ST), ("D", [(0.5, 125), (3.5, None)])])
BASS = ["D2:1%50 D2:1%50 D2:1%90 D2:1%90", "D2:1%125 D2:1%125 R:2", "D2:0.5%110 D2:0.5%70 D2:0.5%90 A2:0.5%70 D3:0.5%125 D2:0.5%70 A2:0.5%90 C#3:0.5%80",
        "G2:0.5%110 G2:0.5%70 G2:0.5%90 D3:0.5%70 G2:0.5%125 B2:0.5%70 D3:0.5%95 B2:0.5%75", "A2:0.5%110 A2:0.5%70 A2:0.5%90 E3:0.5%70 A2:0.5%125 C#3:0.5%75 E3:0.5%95 A2:0.5%80",
        "B2:1.5%125 F#2:0.5%80 B2:1%100 D3:1%90", "G2:0.5%110 G2:0.5%70 B2:0.5%90 D3:0.5%80 G2:1%125 A2:1%95", "D2:4%110"]
GRW = ["D2:2%50 D2:2%90", "D2:2%125 R:2", "D2:1.5%110 D2:1.5%75 A2:1%125", "G2:1.5%110 G2:1.5%75 B2:1%125", "A2:1.5%110 A2:1.5%75 C#3:1%125", "B2:3%125 F#2:1%80", "G2:2%100 A2:2%120", "D2:4%125"]
MONO = {"mel": MEL, "spk": SPK, "bass": BASS, "grw": GRW}; POLY = {"pad": PADC, "sup": SUPC, "stb": STBC}
plate = lambda mix, size: [{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": 0.4}]
def cent(s, sr):
    S = np.abs(np.fft.rfft(s * np.hanning(len(s)))); f = np.fft.rfftfreq(len(s), 1 / sr); return (S * f).sum() / (S.sum() + 1e-12)
def enc(x, sr, path, I):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "2", "-i", "-", "-af", f"loudnorm=I={I}:TP=-1.5:LRA=11", "-ar", "44100", "-b:a", "160k", path], input=x.astype(np.float32).tobytes(), check=True)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--bpm", type=int, default=150); ap.add_argument("--out", required=True); ap.add_argument("--combined"); ap.add_argument("--work", default="/tmp/vp25/demo-sounds"); ap.add_argument("items", nargs="+")
    a = ap.parse_args(); order = [x.split(":") for x in a.items]; os.makedirs(a.out, exist_ok=True); os.makedirs(a.work, exist_ok=True); seg = 8 * 4 * 60 / a.bpm; beat = 60 / a.bpm; allx = []; sr = 44100
    for h in range(0, len(order), 5):
        od = order[h:h + 5]; NB = 8 * len(od) + 1; parts = []
        place = lambda i, b: " ".join(["R:4"] * (8 * i) + b + ["R:4"] * (NB - 8 * i - 8))
        for i, (patch, kind) in enumerate(od):
            base = {"patch": patch, "volume": 0.15, "pan": 0.0, "reverb": 0.0, "noRestrike": True, "humanTiming": 0.5, "gainDb": -4, "instrument": "lead"}
            if kind in ("bass", "grw"): parts.append({**base, "role": patch, "notes": place(i, MONO[kind]), "fx": [{"type": "plate", "mix": 0.05, "size": 1.2, "tone": -0.3, "predelay": 0, "lowcut": 300}]})
            elif kind in MONO: parts.append({**base, "role": patch, "notes": place(i, MONO[kind]), "fx": plate(0.24, 2.6)})
            else:
                for v in range(3): parts.append({**base, "role": f"{patch}{v + 1}", "notes": place(i, POLY[kind][v]), "fx": plate(0.3, 3.0), "gainDb": -8})
        j = {"title": f"音のためし{h // 5 + 1}", "description": "仮: 新しい音を1つずつ鳴らす（自作のフレーズ）", "bpm": a.bpm, "beats": 4, "chords": " ".join(["D"] * NB), "barsPerChord": 1, "repeats": 1,
             "autoAccompaniment": False, "feel": "vocaloid", "dynamics": "natural", "human": 0.35, "humanProfile": "role", "humanDist": "triangle", "autoScoop": False, "swing": 0.0, "swing16": 0.0, "parts": parts}
        jp = os.path.join(a.work, "h.json"); json.dump(j, open(jp, "w"), ensure_ascii=False); od_dir = os.path.join(a.work, "o")
        r = subprocess.run(["node", "tools/composer/stems.mjs", jp, "--master", "-13.5", "--widen", "1.0", "--out", od_dir], cwd=ROOT, capture_output=True, text=True)
        if r.returncode: print(r.stdout[-500:], r.stderr[-500:]); sys.exit(1)
        for i, (patch, kind) in enumerate(od):
            fn = os.path.join(od_dir, f"h-stem-lead-{patch}.wav"); sr = sf.info(fn).samplerate
            x, _ = sf.read(fn, start=int(i * seg * sr), frames=int((seg + 2.2) * sr)); m = x[:, 0]; lv = []
            for b in ((0, 4, 4) if kind == "pad" else (0, 2, 4)):
                s = m[int((b * beat + .05) * sr):int((b * beat + .38) * sr)]; lv.append(f"{20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9):.0f}dB/{cent(s, sr):.0f}Hz")
            d = np.abs(np.diff(m)); print(f"{patch:20s} {kind:4s} {' '.join(lv)} | 山 {np.abs(x).max():.2f} とび {d.max():.2f}/{np.percentile(d, 99.99):.2f} 相関 {np.corrcoef(x[:, 0], x[:, 1])[0, 1]:.2f}", flush=True)
            x[-int(0.4 * sr):] *= np.linspace(1, 0, int(0.4 * sr))[:, None]; enc(x, sr, os.path.join(a.out, f"{h + i + 1:02d}_{patch}.mp3"), -16)
            rr = np.sqrt((x ** 2).mean()); allx += [x * (0.09 / (rr + 1e-9)), np.zeros((int(.3 * sr), 2))]
        shutil.rmtree(od_dir, ignore_errors=True)
    if a.combined: enc(np.concatenate(allx), sr, a.combined, -15)
    shutil.rmtree(a.work, ignore_errors=True)

if __name__ == "__main__": main()
