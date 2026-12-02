#!/usr/bin/env python3
"""Kawaii future bass 用の音源を10種類ふやす（2026-12-03）。
人間「kawaiifutureベース用の音源もっと追加したいかも」→「入れ直して」（Surge XT 1.3.4）→「作って」
方針（人間と決めた）: Surge XT の同梱プリセットを土台にして、足りない「動き」だけ作り足す。
  - 音の高さの動き（しゃくり・808 のすべり）は Surge の中で: フィルターEG（modrouting source=16）で音の高さを動かす（12 で約 +9 半音から始まるのを測って確かめた）
  - フィルターの「ポワン」・あたたかいひずみ・逆再生は、録った音を Python で加工する（毎回同じ動きになる）
録り方は tools/surge/sample.py と同じ（3半音ごと・伸ばす音はループ・減る音は1回きり）。プリセットが鍵盤とちがうオクターブで鳴るときは測って合わせる。
使い方: python3 tools/surge/kfb_more.py <名前|all> [--demo-only]
  出力: assets-src/soundfont/extra/kfb-<名前>.sf3 と /tmp/kfbm/demo/<名前>.wav（見本のフレーズ）"""
import argparse, os, subprocess, sys
import numpy as np, soundfile as sf, pedalboard, librosa
from scipy.signal import stft, istft
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import surgestate as S, sample as SM
from patchedit import Patch
SR = 44100; ROOT = SM.ROOT; DATA = SM.DATA; WORK = "/tmp/kfbm"
F = "patches_factory/"; T = "patches_3rdparty/"

SOUNDS = {
  # 名前: (プログラム, プリセット, 書きかえ, モジュレーション, 加工, 役割[, オクターブのずらし（測らずに決める）])
  "powan-chord":   (229, T + "Luna/Leads/96 Osc Supersaw.fxp", {}, [], "powan", "chord"),   # Alias Supersaw は元が暗く（重心 1.2kHz）開いてもこもったので、明るい 96 Osc に
  "scoop-chord":   (230, T + "Luna/Leads/JP8K Supersaw.fxp", dict(a_env2_attack=-8.0, a_env2_decay=-3.4, a_env2_sustain=0.0), [("a_pitch", 16, -3.0)], None, "chord"),
  "808-slide":     (231, T + "Cybersoda/Leads/Simple 808.fxp", dict(a_env2_attack=-8.0, a_env2_decay=-2.6, a_env2_sustain=0.0), [("a_pitch", 16, 9.0)], None, "bass"),
  "munchkin-vox":  (232, T + "Zoozither/Vox/Munchkin 1.fxp", {}, [], None, "answer"),
  "toy-piano":     (233, F + "Plucks/Good Childhood.fxp", {}, [], None, "melody", 0),   # 「Music Toy」は鍵盤どおりの高さで鳴らない（音の高さがばらばら）ので使わない
  "digi-mallet":   (234, T + "Vospi/Plucks/Flat Computer Marimba.fxp", {}, [], None, "arp", 0),   # 自動で測ると打撃音でまちがえる（鳴らして確かめた: ずらし0）
  "fm-bell-pluck": (235, T + "Damon Armani/Plucks/Modern Bell.fxp", {}, [], None, "arp"),
  "warm-drive":    (236, T + "Dan Maurer/Synths/Warm Reception.fxp", {}, [], "warm", "chord"),
  "reverse-swell": (237, F + "Plucks/Diamonds.fxp", {}, [], "reverse", "swell"),
}
FX = {"name": "transition-fx", "program": 238, "keys": [   # 場面転換の効果音（1つの鍵盤に1つの音）
  (60, T + "Giana Brotherz/FX/Pitch Up Drop 1.fxp", 4.0, "上がる音（ライザー）"),
  (62, T + "Cybersoda/FX/Sub Drop.fxp", 2.0, "下がる低い音（サブドロップ）"),
  (64, T + "Vospi/FX/White Noise Flutter.fxp", 3.0, "ノイズのスウィープ"),
  (65, T + "Cybersoda/FX/Tape Stop.fxp", 2.0, "テープが止まる音")]}

PLUG = None
def plugin():
    global PLUG
    if PLUG is None: PLUG = pedalboard.load_plugin(SM.VST)
    return PLUG
def load(path, edits, mods):
    src = os.path.join(DATA, path)
    if edits or mods:
        p = Patch(src); p.set(**edits)
        for name, s, dep in mods: p.mod(name, s, dep)
        src = p.write(os.path.join(WORK, "patch_" + os.path.basename(path)))
    pl = plugin(); S.load_fxp(pl, src); pl([], duration=0.3, sample_rate=SR, reset=False); SM.render_note(pl, 60, 1.0, 0.5)
    return pl
def octave_shift(pl):
    """プリセットが何オクターブずれて鳴るか（C3・C4・C5 を鳴らして基音を測る）"""
    r = []
    for k in (48, 60, 72):
        x = SM.render_note(pl, k, 1.2, 0.3).mean(1)[int(0.25 * SR):int(1.1 * SR)]
        f, v, _ = librosa.pyin(x, fmin=25, fmax=2500, sr=SR, frame_length=4096, hop_length=1024)
        if np.isfinite(f).any(): r.append(12 * np.log2(np.nanmedian(f) / (440 * 2 ** ((k - 69) / 12))))
    return -12 * int(round(np.median(r) / 12)) if r else 0

# ---- 加工 ----
def powan(x):
    """フィルターが 35ms で開いて（400Hz→12kHz）、0.3秒で 5kHz に落ち着く「ポワン」。開ききる所に少しだけ山（共鳴）"""
    f, t, Z = stft(x.T, SR, nperseg=1024, noverlap=1024 - 128)
    fc = np.where(t < 0.035, 400 * (12000 / 400) ** (t / 0.035), 5000 + 7000 * np.exp(-(t - 0.035) / 0.12))
    ff = f[:, None]; g = 1 / np.sqrt(1 + (ff / fc[None]) ** 6) * (1 + 0.35 * np.exp(-((np.log2(ff + 1) - np.log2(fc[None])) ** 2) / 0.08))
    _, y = istft(Z * g[None], SR, nperseg=1024, noverlap=1024 - 128); y = y.T[:len(x)]
    return np.vstack([y, np.zeros((len(x) - len(y), 2))]) if len(y) < len(x) else y
def warm(x):
    """あたたかいひずみ: やわらかい tanh（+6dB で入れて戻す）と、6kHz から上を少し下げる（高音が尖らない）"""
    k = 10 ** (6 / 20); y = np.tanh(x / (np.abs(x).max() + 1e-9) * k) / np.tanh(k)
    Y = np.fft.rfft(y, axis=0); fr = np.fft.rfftfreq(len(y), 1 / SR); Y *= (1 - 0.3 / (1 + (6000 / np.maximum(fr, 1)) ** 2))[:, None]
    y = np.fft.irfft(Y, n=len(y), axis=0); return 0.7 * y * np.abs(x).max() / (np.abs(y).max() + 1e-9) + 0.3 * x

def trim_end(x, db=-60):
    e = np.sqrt(np.convolve(x.mean(1) ** 2, np.ones(2205) / 2205, "same")); c = np.where(e > e.max() * 10 ** (db / 20))[0]
    n = min(len(x), (c[-1] if len(c) else len(x)) + 2205); y = x[:n].copy(); y[-2205:] *= np.linspace(1, 0, 2205)[:, None]; return y
def trim_start(y):
    on = np.where(np.abs(y).max(1) > np.abs(y).max() * 0.003)[0]; s0 = max(0, (on[0] if len(on) else 0) - 44); return y[s0:], s0

def make(name, demo_only=False):
    prog, preset, edits, mods, post, role = SOUNDS[name][:6]
    pl = load(preset, edits, mods); sh = SOUNDS[name][6] if len(SOUNDS[name]) > 6 else octave_shift(pl); print(name, "オクターブのずらし", sh, flush=True)
    t = SM.render_note(pl, 60 + sh, 4.0, 0.5); env = np.sqrt(np.convolve(t.mean(1) ** 2, np.ones(2205) / 2205, "same"))
    sustain = post != "reverse" and env[int(3.4 * SR):int(3.9 * SR)].mean() > env.max() * 10 ** (-24 / 20)
    d = os.path.join(WORK, name); os.makedirs(d, exist_ok=True); keys = list(range(36, 97, 3)); lines = []; SMP = {}
    for k in keys:
        kk = min(120, max(12, k + sh))
        if post == "reverse":
            x = trim_end(SM.render_note(pl, kk, 2.5, 3.0), -50)[::-1].copy()        # 逆再生: 余韻から始まり、鳴り始めで終わる
            n = min(len(x), int(2.4 * SR)); x = x[-n:]; x[:2205] *= np.linspace(0, 1, 2205)[:, None]; x[-200:] *= np.linspace(1, 0, 200)[:, None]
            y, loop = x, None
        elif sustain:
            x = SM.render_note(pl, kk, 5.0, 1.5)
            if post == "powan": x = powan(x)
            if post == "warm": x = warm(x)
            ls, le, c = SM.find_loop(x, int(2.0 * SR), int(4.8 * SR), int(1.2 * SR)); x = SM.crossfade_loop(x, ls, le, int(0.12 * SR)); y = x[:le + 2205]; loop = (ls, le)
        else:
            x = SM.render_note(pl, kk, 6.0, 1.0)
            if post == "powan": x = powan(x)
            if post == "warm": x = warm(x)
            y, loop = trim_end(x), None
        if post != "reverse":
            y, s0 = trim_start(y)
            if loop: loop = (loop[0] - s0, loop[1] - s0)
        y = y / (np.abs(y).max() + 1e-12) * 0.8; SMP[k] = (y, loop)
        fn = f"{name}_{k}.wav"; sf.write(os.path.join(d, fn), y.astype(np.float32), SR, subtype="FLOAT")
        lo = 0 if k == keys[0] else k - 1; hi = 127 if k == keys[-1] else k + 1
        lines.append(f"<region> sample={fn} pitch_keycenter={k} lokey={lo} hikey={hi}" + (f" loop_mode=loop_continuous loop_start={loop[0]} loop_end={loop[1]}" if loop else ""))
    print(name, "伸ばす音" if sustain else "減る音／1回きり", flush=True)
    demo(name, SMP, role)
    if demo_only: return
    sfz = os.path.join(d, f"{name}.sfz"); open(sfz, "w").write("\n".join(lines) + "\n")
    secs = max(len(v[0]) for v in SMP.values()) / SR
    cmd = ["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, f"kfb-{name}", "--program", str(prog), "--seconds", f"{secs + 0.2:.2f}", "--rr", "1", "--q", "7",
           "--release", "0.3" if sustain else "0.4", "--fade", "0.05" if sustain else "0.2", "--stereo"] + (["--loop"] if sustain else [])
    o = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True); print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:])

def make_fx(demo_only=False):
    d = os.path.join(WORK, FX["name"]); os.makedirs(d, exist_ok=True); lines = []; outs = []
    for k, preset, hold, label in FX["keys"]:
        pl = load(preset, {}, []); x = trim_end(SM.render_note(pl, 60, hold, 2.5), -55); x, _ = trim_start(x); x = x / (np.abs(x).max() + 1e-12) * 0.8
        fn = f"fx_{k}.wav"; sf.write(os.path.join(d, fn), x.astype(np.float32), SR, subtype="FLOAT"); outs.append(x)
        lines.append(f"<region> sample={fn} pitch_keycenter={k} lokey={k} hikey={k}"); print(label, f"{len(x) / SR:.1f}秒", flush=True)
    gap = np.zeros((int(0.5 * SR), 2)); dm = np.vstack(sum([[o, gap] for o in outs], [])); write_demo("transition-fx", dm)
    if demo_only: return
    sfz = os.path.join(d, "transition-fx.sfz"); open(sfz, "w").write("\n".join(lines) + "\n"); secs = max(len(o) for o in outs) / SR
    cmd = ["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, "kfb-transition-fx", "--program", str(FX["program"]), "--seconds", f"{secs + 0.2:.2f}", "--rr", "1", "--q", "7",
           "--release", "0.5", "--fade", "0.2", "--stereo"]
    o = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True); print((o.stdout.strip().splitlines() or [""])[-1], o.stderr.strip()[-300:])

# ---- 見本のフレーズ（録った音そのものを、作曲ソフトと同じく近い鍵盤の音を高さだけ変えて鳴らす）----
def voice(SMP, k, dur, vel=1.0):
    kc = min(SMP, key=lambda c: abs(c - k)); y, loop = SMP[kc]; r = 2 ** ((k - kc) / 12); n = int(dur * SR); need = int((n + int(0.4 * SR)) * r) + 2
    if loop and need > len(y):
        ls, le = loop; reps = int(np.ceil((need - le) / (le - ls))) + 1; y = np.vstack([y[:le]] + [y[ls:le]] * reps)
    src = y[:need] if len(y) >= need else np.vstack([y, np.zeros((need - len(y), 2))])
    tt = np.arange(0, len(src) - 1, r); out = np.stack([np.interp(tt, np.arange(len(src)), src[:, c]) for c in range(2)], 1)
    rel = int(0.3 * SR); m = min(len(out), n + rel); out = out[:m].copy()
    if loop and m > n: out[n:] *= np.linspace(1, 0, m - n)[:, None]
    return out * vel
NOTES = {"C": 0, "Db": 1, "D": 2, "Eb": 3, "E": 4, "F": 5, "Gb": 6, "G": 7, "Ab": 8, "A": 9, "Bb": 10, "B": 11}
def nm(s): return 12 * (int(s[-1]) + 1) + NOTES[s[:-1]]
def demo(name, SMP, role):
    bpm = 150; b = 60 / bpm; ev = []
    chords = [["F3", "Ab3", "C4", "Eb4", "G4"], ["Db3", "F3", "Ab3", "C4", "Eb4"], ["Bb2", "Db3", "F3", "Ab3", "C4"], ["Eb3", "G3", "Bb3", "D4", "F4"]]
    mel = [("C5", 1), ("Eb5", 0.5), ("F5", 0.5), ("G5", 1), ("Eb5", 1), ("F5", 0.75), ("Ab5", 0.75), ("G5", 0.5), ("F5", 1), ("Eb5", 1), ("C5", 2), ("Bb4", 2)]
    if role in ("chord", "swell"):
        pat = [(0, 1.5), (1.5, 1.0), (2.5, 1.5)] if role == "chord" else [(0, 4)]
        for i, ch in enumerate(chords * 2):
            for s, dl in pat:
                for p in ch: ev.append(((i * 4 + s) * b, nm(p), dl * b * (0.9 if role == "chord" else 1.0), 0.35))
    elif role == "bass":
        line = [("F1", 1.5), ("F1", 1), ("Ab1", 1.5), ("Db1", 1.5), ("Db2", 1), ("C2", 1.5), ("Bb0", 2), ("Bb1", 2), ("Eb1", 1.5), ("G1", 1), ("Bb1", 1.5)]
        t = 0
        for p, dl in line * 2: ev.append((t * b, nm(p), dl * b * 0.95, 0.9)); t += dl
    elif role == "arp":
        for i, ch in enumerate(chords * 2):
            seq = [ch[j % 5] for j in (0, 1, 2, 3, 4, 3, 2, 1)] + [ch[j % 5] for j in (1, 2, 3, 4)] * 2
            for j, p in enumerate(seq): ev.append(((i * 4 + j * 0.25) * b, nm(p) + 12, 0.22 * b, 0.6 if j % 4 else 0.85))
    else:
        t = 0
        for p, dl in mel * 2:
            ev.append((t * b, nm(p) - (12 if role == "answer" else 0), dl * b * 0.92, 0.7)); t += dl
    L = max(s + dl for s, _, dl, _ in ev) + 2.0; mix = np.zeros((int(L * SR) + SR, 2))
    for s, k, dl, v in ev:
        if k < 12: continue
        o = voice(SMP, k, dl, v); i = int(s * SR); mix[i:i + len(o)] += o[:len(mix) - i]
    write_demo(name, mix)
def write_demo(name, mix):
    os.makedirs(os.path.join(WORK, "demo"), exist_ok=True); mix = mix / (np.abs(mix).max() + 1e-9) * 0.7
    sf.write(os.path.join(WORK, "demo", f"{name}.wav"), mix.astype(np.float32), SR)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--demo-only", action="store_true"); a = ap.parse_args()
    names = list(SOUNDS) + ["transition-fx"] if a.name == "all" else [a.name]
    for n_ in names: make_fx(a.demo_only) if n_ == "transition-fx" else make(n_, a.demo_only)
