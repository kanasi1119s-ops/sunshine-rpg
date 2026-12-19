#!/usr/bin/env python3
"""現代の作曲家がよく使うシンセの音を20種、Surge XT で一から作る（2026-12-19）。
人間「新しい音を作ってみて。とにかく今あるの音じゃなくて、現代の作曲家がよく使う音を20種類作って」「それか、作曲ソフトに surge つなげて」
→ Surge XT を作曲ソフトにつなぎ（tools/surge/surgelive.py・tools/composer/surge-live.mjs）、その上で「Init Saw（何も入っていない音）」から
  1つずつ音を組み立てて、assets-src/surge-patches/modern/<名前>.fxp に保存する（工場出荷のプリセットは使わない）。
  テンポに合わせて動く LFO の速さは、同じ名前の .json の sync に書く（曲のテンポで鳴らし直す）。
使い方: python3 tools/surge/build_modern20.py [名前の一部 …]   → パッチと見本の WAV（/tmp/surge20/<名前>.wav）
"""
import json, os, sys
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import surgelive as L

OUT = os.path.join(L.ROOT, "assets-src", "surge-patches", "modern")
WORK = "/tmp/surge20"
SR = 48000

def hz2cut(f): return 12 * np.log2(f / 440.0)          # フィルターの周波数 → Surge の値（440Hz＝0）
def sec(t): return float(np.log2(max(t, 1e-4)))          # 時間（秒）→ Surge のエンベロープの値（log2 秒）
def vol(d): return float(10 ** (d / 60))                  # 音量（dB）→ Surge の値（0〜1。値の3乗が音の大きさ。1回めはここを dB のまま入れて、2本め・3本めの音が消えていた）

N = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
def m(n):
    i = 2 if len(n) > 2 and n[1] in "#b" else 1
    return 12 * (int(n[i:]) + 1) + N[n[:i]]
def ev(t, d, notes, vel=100): return [{"t": t, "dur": d, "midi": m(x), "vel": vel} for x in notes.split()]

# ---------------- 見本のフレーズ ----------------
CH = ["F3 A3 C4 E4 G4", "E3 G3 B3 D4", "D3 F3 A3 C4 E4", "C3 E3 G3 B3 D4"]          # Fmaj9 → Em7 → Dm9 → Cmaj9
def demo_chord(): return sum((ev(4 * i, 3.8, c, 96) for i, c in enumerate(CH)), [])
def demo_pad(): return sum((ev(8 * i, 7.6, c, 90) for i, c in enumerate(CH[:2])), [])
def demo_stab():      # 3-3-2 で食う刻み（2小節×2）
    out = []
    for i, c in enumerate(CH):
        for b, d in ((0, 0.4), (0.75, 0.35), (1.5, 0.35), (2.5, 0.35), (3.25, 0.5)): out += ev(4 * i + b, d, c, 104 if b == 0 else 92)
    return out
def demo_pump(): return sum((ev(4 * i, 4.0, c, 96) for i, c in enumerate(CH)), [])
def demo_pluck():     # 休みと食いのある刻み（上がって下がるだけのアルペジオにしない）
    pat = [(0, "A5"), (0.75, "E5"), (1.5, "C6"), (2.0, "G5"), (2.75, "E5"), (3.5, "A5"),
           (4, "G5"), (4.75, "D5"), (5.5, "B5"), (6.25, "E5"), (7.0, "G5"),
           (8, "F5"), (8.5, "A5"), (9.25, "E6"), (10.0, "C6"), (10.75, "A5"), (11.5, "D6"),
           (12, "E5"), (12.75, "G5"), (13.5, "B5"), (14.25, "D6"), (15.0, "C6")]
    return [{"t": t, "dur": 0.35, "midi": m(n), "vel": 100 - (i % 3) * 8} for i, (t, n) in enumerate(pat)]
def demo_lead():      # のばす音・しゃくり（つなげた音でグライド）・休み
    ph = [(0, 1.5, "E5"), (1.5, 0.5, "G5"), (2, 2, "A5"), (4.5, 0.5, "C6"), (5, 0.75, "B5"), (5.75, 1.25, "G5"), (7, 1, "E5"),
          (8, 1, "D5"), (9, 1, "E5"), (10, 2.5, "G5"), (12.75, 0.75, "A5"), (13.5, 2.5, "E6")]
    return [{"t": t, "dur": d + (0.06 if i + 1 < len(ph) and abs(ph[i + 1][0] - (t + d)) < 1e-6 else -0.05), "midi": m(n), "vel": 100} for i, (t, d, n) in enumerate(ph)]
def demo_bass():
    ph = [(0, 0.75, "F1"), (0.75, 0.75, "F1"), (1.5, 1.0, "F2"), (2.5, 0.5, "C2"), (3, 1, "D#2"),
          (4, 1.5, "E1"), (5.5, 0.5, "E2"), (6, 1, "G1"), (7, 1, "B1"),
          (8, 0.75, "D1"), (8.75, 0.75, "D1"), (9.5, 1.5, "A1"), (11, 1, "C2"),
          (12, 2, "C1"), (14, 0.5, "G1"), (14.5, 0.5, "C2"), (15, 1, "E2")]
    return [{"t": t, "dur": d * 0.92, "midi": m(n), "vel": 108 if t % 1 == 0 else 92} for t, d, n in ph]
def demo_808():       # のばす音・つなげた音でグライド（同じ指で次の音へすべる）
    ph = [(0, 1.5, "F1"), (1.5, 1.5, "F1"), (3, 1.0, "A#1"), (4, 2.0, "E1"), (6, 0.5, "E1"), (6.5, 1.5, "G1"),
          (8, 1.5, "D1"), (9.5, 1.0, "D2"), (10.5, 1.5, "A1"), (12, 3.0, "C1"), (15, 1, "C2")]
    return [{"t": t, "dur": d + (0.05 if n in ("D2", "C2") else -0.08), "midi": m(n), "vel": 110} for t, d, n in ph]
def demo_acid():      # 16分のうねり＋アクセント＋グライド
    seq = "A1 A1 A2 A1 C2 A1 G2 A1 A1 D2 A1 E2 A1 A1 G1 C2"
    out = []
    for bar in range(2):
        for i, n in enumerate(seq.split()):
            if i in (6, 13) and bar == 1: continue
            glide = i in (3, 9)
            out.append({"t": 4 * bar + i * 0.25, "dur": 0.3 if glide else 0.16, "midi": m(n), "vel": 120 if i in (0, 4, 10) else 80})
    return out
def demo_bell():
    pat = [(0, 1, "E6"), (1, 0.5, "B5"), (1.5, 1.5, "G6"), (3, 1, "D6"), (4, 0.5, "C6"), (4.5, 0.5, "E6"), (5, 2, "A6"), (7.5, 0.5, "G6")]
    return [{"t": t, "dur": d, "midi": m(n), "vel": 96} for t, d, n in pat]
def demo_fx(): return [{"t": 0, "dur": 7.5, "midi": m("C4"), "vel": 110}]
def demo_hit(): return [{"t": 0, "dur": 0.5, "midi": m("C3"), "vel": 120}, {"t": 6, "dur": 0.5, "midi": m("G2"), "vel": 110}]

# ---------------- 20 の音 ----------------
D = {}
def sound(name, ja, demo, params, mods=(), sync=None, bpm=128, base="Init Saw"):
    D[name] = dict(ja=ja, demo=demo, params=params, mods=list(mods), sync=sync or {}, bpm=bpm, base=base)

REV = lambda decay, mix, pre=0.02, size=0.5, hf=0.3: {"FX G1 FX Type": "Reverb 2", "FX G1 Pre-Delay": sec(pre), "FX G1 Room Size": size, "FX G1 Decay Time": sec(decay), "FX G1 HF Damping": hf, "FX G1 Mix": f"{mix}%"}

sound("fb-supersaw-chord", "フューチャーベースの和音（スーパーソウ）", demo_chord, {
    "A Osc 1 Unison Voices": 9, "A Osc 1 Unison Detune": 0.21,
    "A Osc 2 Mute": 0, "A Osc 2 Octave": 1, "A Osc 2 Unison Voices": 5, "A Osc 2 Unison Detune": 0.14, "A Osc 2 Volume": vol(-9),
    "A Filter 1 Type": "LP 12 dB", "A Filter 1 Cutoff": hz2cut(2600), "A Filter 1 FEG Mod Amount": 24, "A Filter 1 Keytrack": 0.4,
    "A Filter EG Attack": sec(0.12), "A Filter EG Decay": sec(0.9), "A Filter EG Sustain": 0.45,
    "A Filter 2 Type": "HP 12 dB", "A Filter 2 Cutoff": hz2cut(170),
    "A Amp EG Attack": sec(0.012), "A Amp EG Sustain": 0.95, "A Amp EG Release": sec(0.35),
    "A Waveshaper Type": "Soft", "A Waveshaper Drive": 3.0, "A Osc Drift": 0.25, **REV(2.2, 18)})
sound("fb-wobble-chord", "フューチャーベースのうねる和音（8分で開閉）", demo_chord, {
    "A Osc 1 Unison Voices": 7, "A Osc 1 Unison Detune": 0.18, "A Osc 2 Mute": 0, "A Osc 2 Type": "Modern", "A Osc 2 Pulse": 1.0, "A Osc 2 Sawtooth": 0.0, "A Osc 2 Octave": 1, "A Osc 2 Volume": vol(-10),
    "A Filter 1 Type": "LP 24 dB", "A Filter 1 Cutoff": hz2cut(900), "A Filter 1 Resonance": 0.25,
    "A LFO 1 Type": "Triangle", "A LFO 1 Unipolar": 1, "A Filter 2 Type": "HP 12 dB", "A Filter 2 Cutoff": hz2cut(180),
    "A Amp EG Attack": sec(0.01), "A Amp EG Release": sec(0.3), "A Waveshaper Type": "Soft", "A Waveshaper Drive": 4.0, **REV(1.8, 16)},
    mods=[("A Filter 1 Cutoff", "lfo1", 0.42)], sync={"A LFO 1 Rate": "1/8"})
sound("hyper-pluck", "明るいプラック（短く切れて鳴る）", demo_pluck, {
    "A Osc 1 Unison Voices": 3, "A Osc 1 Unison Detune": 0.14, "A Osc 2 Mute": 0, "A Osc 2 Type": "Modern", "A Osc 2 Pulse": 1.0, "A Osc 2 Sawtooth": 0.0, "A Osc 2 Octave": 1, "A Osc 2 Volume": vol(-8),
    "A Filter 1 Type": "LP 24 dB", "A Filter 1 Cutoff": hz2cut(420), "A Filter 1 FEG Mod Amount": 52, "A Filter 1 Keytrack": 0.5,
    "A Filter EG Attack": sec(0.0001), "A Filter EG Decay": sec(0.17), "A Filter EG Sustain": 0.0, "A Filter EG Release": sec(0.15),
    "A Amp EG Attack": sec(0.0001), "A Amp EG Decay": sec(0.42), "A Amp EG Sustain": 0.0, "A Amp EG Release": sec(0.3),
    "A Filter 2 Type": "HP 12 dB", "A Filter 2 Cutoff": hz2cut(220), "A Width": 0.7, **REV(1.4, 20)})
sound("glide-lead", "すべるリード（ハイパーポップ風・遅れて揺れる）", demo_lead, {
    "A Osc 1 Type": "Modern", "A Osc 1 Sawtooth": 0.35, "A Osc 1 Pulse": 0.85, "A Osc 1 Unison Voices": 2, "A Osc 1 Unison Detune": 0.07,
    "A Play Mode": "Mono (Fingered Portamento)", "A Portamento": sec(0.07),
    "A Filter 1 Type": "LP 12 dB", "A Filter 1 Cutoff": hz2cut(4200), "A Filter 1 Resonance": 0.12,
    "A LFO 1 Rate": float(np.log2(5.6)), "A LFO 1 Attack": sec(0.35), "A LFO 1 Delay": sec(0.12),
    "A Amp EG Attack": sec(0.006), "A Amp EG Release": sec(0.2), "A Waveshaper Type": "Medium", "A Waveshaper Drive": 5.0, "A Width": 0.35, **REV(1.6, 14)},
    mods=[("A Osc 1 Pitch", "lfo1", 0.03)])
sound("reese-bass", "リースベース（2本のずれでうなる）", demo_bass, {
    "A Osc 1 Unison Voices": 2, "A Osc 1 Unison Detune": 0.24, "A Osc 2 Mute": 0, "A Osc 2 Pitch": 0.11, "A Osc 2 Unison Voices": 2, "A Osc 2 Unison Detune": 0.3,
    "A Play Mode": "Mono", "A Filter 1 Type": "LP 24 dB", "A Filter 1 Cutoff": hz2cut(640), "A Filter 1 Resonance": 0.15,
    "A LFO 1 Rate": float(np.log2(0.35)), "A LFO 1 Type": "Triangle", "A Waveshaper Type": "Asymmetric", "A Waveshaper Drive": 5.0,
    "A Amp EG Attack": sec(0.004), "A Amp EG Release": sec(0.12), "A Width": 0.6},
    mods=[("A Filter 1 Cutoff", "lfo1", 0.06), ("A Osc 2 Unison Detune", "lfo1", 0.15)])
sound("808-glide", "808ベース（のびる低音・グライド・少し歪む）", demo_808, {
    "A Osc 1 Type": "Sine", "A Play Mode": "Mono (Fingered Portamento)", "A Portamento": sec(0.085),
    "A Filter 1 Type": "LP 12 dB", "A Filter 1 Cutoff": hz2cut(2400),
    "A Filter EG Attack": sec(0.0001), "A Filter EG Decay": sec(0.045), "A Filter EG Sustain": 0.0,
    "A Amp EG Attack": sec(0.002), "A Amp EG Decay": sec(1.8), "A Amp EG Sustain": 0.25, "A Amp EG Release": sec(0.25),
    "A Waveshaper Type": "Soft", "A Waveshaper Drive": 9.0, "A Width": 0.0},
    mods=[("A Pitch", "filtereg", 0.45)], bpm=140)
sound("growl-bass", "うなるベース（8分でしゃべるように動く）", demo_bass, {
    "A Osc 1 Type": "FM2", "A Osc 1 M1 Amount": 0.24, "A Osc 1 M1 Ratio": 2, "A Osc 1 Feedback": 0.05,
    "A Osc 2 Mute": 0, "A Osc 2 Octave": -1, "A Osc 2 Volume": vol(-6),
    "A Play Mode": "Mono", "A Filter 1 Type": "LP Vintage Ladder", "A Filter 1 Cutoff": hz2cut(1000), "A Filter 1 Resonance": 0.4,
    "A LFO 1 Type": "Sine", "A LFO 1 Unipolar": 1, "A Waveshaper Type": "Soft", "A Waveshaper Drive": 3.0,
    "A Filter 2 Type": "LP 12 dB", "A Filter 2 Cutoff": hz2cut(5500), "A Filter Configuration": "Serial 1",   # 1回め（ファズ・FMの強い戻り）は高域が刺さった（中心 8kHz）ので丸めた
    "A Amp EG Attack": sec(0.003), "A Amp EG Release": sec(0.1), "A Width": 0.4},
    mods=[("A Filter 1 Cutoff", "lfo1", 0.38), ("A Osc 1 M1 Amount", "lfo1", 0.35)], sync={"A LFO 1 Rate": "1/8"})
sound("analog-pad", "アナログのパッド（ゆっくり広がる・暖かい）", demo_pad, {
    "A Osc 1 Unison Voices": 4, "A Osc 1 Unison Detune": 0.12, "A Osc 2 Mute": 0, "A Osc 2 Type": "Modern", "A Osc 2 Pulse": 1.0, "A Osc 2 Sawtooth": 0.0, "A Osc 2 Volume": vol(-5),
    "A Filter 1 Type": "LP OB-Xd 12 dB", "A Filter 1 Cutoff": hz2cut(1500), "A Filter 1 Keytrack": 0.5, "A Filter 1 Resonance": 0.1,
    "A LFO 2 Rate": float(np.log2(0.35)), "A Amp EG Attack": sec(0.6), "A Amp EG Decay": sec(1.0), "A Amp EG Sustain": 0.85, "A Amp EG Release": sec(1.3),
    "A Osc Drift": 0.4, **REV(3.2, 26, pre=0.03)},
    mods=[("A Osc 2 Width", "lfo2", 0.3), ("A Filter 1 Cutoff", "lfo2", 0.05)])
sound("shimmer-pad", "きらめくパッド（高くて空気のような）", demo_pad, {
    "A Osc 1 Type": "Sine", "A Osc 1 Unison Voices": 3, "A Osc 1 Unison Detune": 0.08, "A Osc 1 Octave": 1,
    "A Osc 2 Mute": 0, "A Osc 2 Unison Voices": 5, "A Osc 2 Unison Detune": 0.16, "A Osc 2 Volume": vol(-5), "A Osc 2 Octave": 1,   # 1回めは暗すぎた（2〜6kHz が −50dB）
    "A Filter 1 Type": "LP 12 dB", "A Filter 1 Cutoff": hz2cut(7000), "A LFO 1 Rate": float(np.log2(0.12)),
    "A Filter 2 Type": "HP 12 dB", "A Filter 2 Cutoff": hz2cut(300),
    "A Amp EG Attack": sec(1.4), "A Amp EG Sustain": 1.0, "A Amp EG Release": sec(3.0),
    "FX A1 FX Type": "Reverb 2", "FX A1 Decay Time": sec(7.5), "FX A1 Room Size": 0.85, "FX A1 HF Damping": 0.1, "FX A1 Mix": "45%", "FX A1 Pre-Delay": sec(0.06)},
    mods=[("A Filter 1 Cutoff", "lfo1", 0.08)])
sound("lofi-ep", "ローファイのエレピ（テープの揺れ）", demo_chord, {
    "A Osc 1 Type": "FM2", "A Osc 1 M1 Amount": 0.22, "A Osc 1 M1 Ratio": 1, "A Osc 1 M2 Amount": 0.06, "A Osc 1 M2 Ratio": 14,
    "A Osc 2 Mute": 0, "A Osc 2 Type": "Sine", "A Osc 2 Octave": 1, "A Osc 2 Volume": vol(-14),
    "A Filter 1 Type": "LP 12 dB", "A Filter 1 Cutoff": hz2cut(3000),
    "A Filter EG Attack": sec(0.0001), "A Filter EG Decay": sec(0.6), "A Filter EG Sustain": 0.0,
    "A Amp EG Attack": sec(0.002), "A Amp EG Decay": sec(1.6), "A Amp EG Sustain": 0.3, "A Amp EG Release": sec(0.45), "A Velocity > VCA Gain": -14,
    "FX A1 FX Type": "Tape", "FX A1 Drive": "40%", "FX A1 Depth": "35%", "FX A1 Amount": "30%", "FX A1 Mix": "100%", **REV(1.6, 16)},
    mods=[("A Osc 1 M1 Amount", "filtereg", 0.25)], bpm=84)
sound("glass-bell", "ガラスのベル（FM・すきとおる）", demo_bell, {
    "A Osc 1 Type": "FM3", "A Osc 1 M1 Amount": 0.42, "A Osc 1 M2 Amount": 0.12,
    "A Filter EG Attack": sec(0.0001), "A Filter EG Decay": sec(0.9), "A Filter EG Sustain": 0.0,
    "A Amp EG Attack": sec(0.001), "A Amp EG Decay": sec(2.2), "A Amp EG Sustain": 0.0, "A Amp EG Release": sec(1.6),
    "A Filter 1 Type": "HP 12 dB", "A Filter 1 Cutoff": hz2cut(250), **REV(2.6, 24, pre=0.03)},
    mods=[("A Osc 1 M1 Amount", "filtereg", 0.35)])
sound("pump-pad", "息をするパッド（4分でふくらむ・サイドチェイン風）", demo_pump, {
    "A Osc 1 Unison Voices": 7, "A Osc 1 Unison Detune": 0.17, "A Filter 1 Type": "LP 12 dB", "A Filter 1 Cutoff": hz2cut(3200),
    "A Filter 2 Type": "HP 12 dB", "A Filter 2 Cutoff": hz2cut(200),
    "A LFO 1 Type": "Sawtooth", "A LFO 1 Unipolar": 1, "A LFO 1 Phase": 0.0,
    "A Amp EG Attack": sec(0.01), "A Amp EG Release": sec(0.4), **REV(2.0, 18)},
    mods=[("A Volume", "lfo1", 0.55)], sync={"A LFO 1 Rate": "1/4"})
sound("synth-brass", "シンセブラス（開いて鳴る金管風）", demo_stab, {
    "A Osc 1 Unison Voices": 3, "A Osc 1 Unison Detune": 0.1, "A Osc 2 Mute": 0, "A Osc 2 Pitch": -0.08, "A Osc 2 Volume": vol(-3),
    "A Filter 1 Type": "LP 24 dB", "A Filter 1 Cutoff": hz2cut(700), "A Filter 1 FEG Mod Amount": 34, "A Filter 1 Keytrack": 0.5,
    "A Filter EG Attack": sec(0.04), "A Filter EG Decay": sec(0.4), "A Filter EG Sustain": 0.4, "A Filter EG Release": sec(0.2),
    "A Amp EG Attack": sec(0.015), "A Amp EG Sustain": 0.9, "A Amp EG Release": sec(0.18), **REV(1.6, 16)})
sound("sub-sine", "サブベース（まるい低音）", demo_808, {
    "A Osc 1 Type": "Sine", "A Play Mode": "Mono", "A Waveshaper Type": "Soft", "A Waveshaper Drive": 3.0,
    "A Filter 1 Type": "LP 12 dB", "A Filter 1 Cutoff": hz2cut(900), "A Amp EG Attack": sec(0.004), "A Amp EG Release": sec(0.08), "A Width": 0.0}, bpm=140)
sound("house-organ-stab", "ハウスのオルガンの刻み（90年代風）", demo_stab, {
    "A Osc 1 Type": "Sine", "A Osc 2 Mute": 0, "A Osc 2 Type": "Sine", "A Osc 2 Octave": 1, "A Osc 2 Volume": vol(-4),
    "A Osc 3 Mute": 0, "A Osc 3 Type": "Sine", "A Osc 3 Octave": 2, "A Osc 3 Volume": vol(-9),
    "A Amp EG Attack": sec(0.007), "A Amp EG Decay": sec(0.28), "A Amp EG Sustain": 0.25, "A Amp EG Release": sec(0.16), "A Osc 1 Retrigger": 1, "A Osc 2 Retrigger": 1, "A Osc 3 Retrigger": 1,   # 1回めは鳴り始めにパチッ（14か所）
    "A Waveshaper Type": "Soft", "A Waveshaper Drive": 5.0, "A Filter 1 Type": "LP 12 dB", "A Filter 1 Cutoff": hz2cut(5000),
    "FX A1 FX Type": "Rotary", "FX A1 Mix": "28%", "FX A1 Drive": "20%", **REV(1.2, 14)}, bpm=124)
sound("tropical-pluck", "トロピカルなプラック（木琴のような）", demo_pluck, {
    "A Osc 1 Type": "FM2", "A Osc 1 M1 Amount": 0.08, "A Osc 1 M1 Ratio": 3,   # 鳴った瞬間だけ明るく、すぐ丸くなる（1回めは向きが逆で、あとから明るくなっていた）
    "A Filter EG Attack": sec(0.0001), "A Filter EG Decay": sec(0.08), "A Filter EG Sustain": 0.0,
    "A Amp EG Attack": sec(0.003), "A Amp EG Decay": sec(0.3), "A Amp EG Sustain": 0.0, "A Amp EG Release": sec(0.22), "A Osc 1 Retrigger": 1,
    "A Filter 1 Type": "HP 12 dB", "A Filter 1 Cutoff": hz2cut(240), **REV(1.3, 18)},
    mods=[("A Osc 1 M1 Amount", "filtereg", 0.4)], bpm=110)
sound("acid-bass", "アシッドベース（うねるフィルター・アクセント）", demo_acid, {
    "A Play Mode": "Mono (Fingered Portamento)", "A Portamento": sec(0.04),
    "A Filter 1 Type": "LP Diode Ladder", "A Filter 1 Cutoff": hz2cut(330), "A Filter 1 Resonance": 0.66, "A Filter 1 FEG Mod Amount": 38,
    "A Filter EG Attack": sec(0.004),   # 一瞬で開くと、強いレゾナンスが鳴り始めにパチッと出た（12か所） "A Filter EG Decay": sec(0.17), "A Filter EG Sustain": 0.0,
    "A Amp EG Attack": sec(0.004), "A Amp EG Sustain": 0.8, "A Amp EG Release": sec(0.07),
    "A Waveshaper Type": "OJD", "A Waveshaper Drive": 7.0, "A Width": 0.0},
    mods=[("A Filter 1 Cutoff", "velocity", 0.12)], bpm=126)
sound("riser", "ライザー（盛り上げる上昇音）", demo_fx, {
    "A Osc 1 Unison Voices": 7, "A Osc 1 Unison Detune": 0.4, "A Noise Mute": 0, "A Noise Volume": 0.7,
    "A Filter 1 Type": "BP 12 dB", "A Filter 1 Cutoff": hz2cut(300), "A Filter 1 Resonance": 0.4, "A Filter 1 FEG Mod Amount": 60,
    "A Filter EG Attack": sec(7.0), "A Filter EG Sustain": 1.0, "A Amp EG Attack": sec(6.5), "A Amp EG Release": sec(0.6),
    "FX A1 FX Type": "Reverb 2", "FX A1 Decay Time": sec(4.0), "FX A1 Mix": "38%", "FX A1 Room Size": 0.7},
    mods=[("A Pitch", "filtereg", 1.0), ("A Osc 1 Pitch", "filtereg", 1.0)])
sound("impact-down", "インパクト（落ちる重い一撃）", demo_hit, {
    "A Osc 1 Type": "Sine", "A Osc 1 Octave": -1, "A Noise Mute": 0, "A Noise Volume": 0.55,
    "A Filter EG Attack": sec(0.0001), "A Filter EG Decay": sec(0.6), "A Filter EG Sustain": 0.0,
    "A Amp EG Attack": sec(0.0005), "A Amp EG Decay": sec(2.6), "A Amp EG Sustain": 0.0, "A Amp EG Release": sec(2.0),
    "A Filter 1 Type": "LP 12 dB", "A Filter 1 Cutoff": hz2cut(1800), "A Filter 1 FEG Mod Amount": 40,
    "A Waveshaper Type": "Soft", "A Waveshaper Drive": 8.0,
    "FX A1 FX Type": "Reverb 2", "FX A1 Decay Time": sec(4.5), "FX A1 Mix": "34%", "FX A1 Room Size": 0.75},
    mods=[("A Pitch", "filtereg", 1.0), ("A Osc 1 Pitch", "filtereg", 1.0)])
sound("vowel-lead", "声のようなリード（「あ」「お」に動く）", demo_lead, {
    "A Osc 1 Type": "Twist", "A Osc 1 Engine": "Vowels/Speech", "A Osc 1 Speak": 0.3, "A Osc 1 Species": 0.4, "A Osc 1 Raw Mix": 0.1,
    "A Play Mode": "Mono (Fingered Portamento)", "A Portamento": sec(0.06),
    "A LFO 1 Rate": float(np.log2(0.5)), "A LFO 1 Type": "Triangle", "A LFO 2 Rate": float(np.log2(5.4)), "A LFO 2 Attack": sec(0.4), "A LFO 2 Delay": sec(0.15),
    "A Amp EG Attack": sec(0.01), "A Amp EG Release": sec(0.25), "A Filter 1 Type": "LP 12 dB", "A Filter 1 Cutoff": hz2cut(6000), **REV(1.8, 18)},
    mods=[("A Osc 1 Speak", "lfo1", 0.25), ("A Osc 1 Pitch", "lfo2", 0.025)])


_SYN = []
def build(name, spec):
    if not _SYN: _SYN.append(L.Synth(SR))
    syn = _SYN[0]; syn.s.loadPatch(L.find_patch(spec["base"])); syn.refresh(); syn.bpm = spec["bpm"]
    syn.apply(spec["params"])
    for t, src, dep in spec["mods"]: syn.mod(t, src, dep)
    for k, v in spec["sync"].items(): syn.set(k, v)
    path = syn.save(os.path.join(OUT, f"{name}.fxp"))
    json.dump({"name": name, "ja": spec["ja"], "sync": spec["sync"], "made": "2026-12-19", "how": "Init Saw から作った（build_modern20.py）",
               "params": {k: (v if isinstance(v, (int, str)) else round(float(v), 4)) for k, v in spec["params"].items()}, "mods": spec["mods"]},
              open(os.path.join(OUT, f"{name}.json"), "w"), ensure_ascii=False, indent=1)
    # 見本: 曲から使うときと同じ道（新しいシンセで .fxp と .json を読み、surgelive.py render で鳴らす）
    import subprocess, tempfile
    jin = os.path.join(WORK, f"{name}.in.json"); os.makedirs(WORK, exist_ok=True)
    json.dump({"sr": SR, "bpm": spec["bpm"], "patch": name, "events": spec["demo"](), "tail": 3.5, "human_ms": 2.0, "seed": 7}, open(jin, "w"))
    raw = os.path.join(WORK, f"{name}.raw.wav")
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "surgelive.py"), "render", jin, raw], check=True, capture_output=True)
    y, _ = sf.read(raw); os.remove(raw); os.remove(jin)
    rms = float(np.sqrt(np.mean(y ** 2)) + 1e-9); y = y * min(10 ** (-18 / 20) / rms, 0.89 / (np.max(np.abs(y)) + 1e-9))
    os.makedirs(WORK, exist_ok=True); sf.write(os.path.join(WORK, f"{name}.wav"), y.astype(np.float32), SR)
    return path, float(np.max(np.abs(y))), float(20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9)), len(y) / SR


if __name__ == "__main__":
    want = sys.argv[1:]
    for name, spec in D.items():
        if want and not any(w in name for w in want): continue
        p, pk, r, s = build(name, spec)
        print(f"{name:20s} {spec['ja']}  ピーク {pk:.2f}  大きさ {r:.1f}dB  {s:.1f}秒")
