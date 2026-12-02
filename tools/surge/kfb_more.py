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
import pluginstate as PSx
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
# 2026-12-03 2回め: 人間が送った画面録画8本（参考の曲）の音を、スペクトログラムで見て、近い性格の音を作る（メロディは使わない・録画の音は残さない）
SOUNDS.update({
  "bend-saw":     dict(prog=239, preset=T + "Luna/Leads/96 Osc Supersaw.fxp", edits=dict(a_env2_attack=-8.0, a_env2_decay=-1.6, a_env2_sustain=0.0), mods=[("a_pitch", 16, -12.0)],
                       post=["vibrato", "tame"], role="chord", shift=0),          # 参考1: 1オクターブ下から 0.3秒かけて大きくしゃくり上がり、そのあと遅れてビブラート
  "mellow-chord": dict(prog=240, preset=T + "Luna/Leads/96 Osc Supersaw.fxp", post=["mellow"], role="chord", shift=0),   # 参考2: 1.5kHz より上を落とした、やわらかい和音（倍音が 3kHz あたりまで）
  "drop-pluck":   dict(prog=241, preset=F + "Plucks/Square Pop.fxp", post=["drop12"], role="arp", shift=12),   # Square Pop は Surge の中の動きが効かなかったので、録ったあとで高さを動かす                                  # 参考3: 音の頭で高い所から一瞬で落ちる「ピュン」とした矩形波のプラック
  "crush-stab":   dict(prog=242, preset=T + "Luna/Leads/JP8K Supersaw.fxp", post=["crush"], role="chord", shift=0, oneshot=0.35),   # 参考4: ビットクラッシュでざらざらにした短い和音
  "laser-blip":   dict(prog=243, preset=T + "Luna/Plucks/Sine Drops.fxp", post=["drop24"], role="arp", shift=-12),                                 # 参考4: 2オクターブ上から急に落ちる、正弦波の短い「ピッ」
  "vowel-choir":  dict(prog=244, preset=T + "Giana Brotherz/Pads/OAH Choir.fxp", post=["wobble"], role="chord", shift=12),    # 参考5: 声の「オ・ア」の山がある和音に、ゆっくりしたうねり
  "filter-dive":  dict(prog=245, preset=T + "Luna/Leads/96 Osc Supersaw.fxp", post=["dive"], role="swell", shift=0, oneshot=4.0),  # 参考6: 明るい所から 3秒かけてこもっていく
  "snap-pluck":   dict(prog=246, preset=F + "Plucks/Snap.fxp", role="arp", shift=12),   # 参考7: カチッと短い、明るいプラック
})
# 2026-12-03 3回め: 人間「更に追加できない？」→ まだ無い種類（声の短いチョップ・ベルの重ね・矩形波の和音・ゴムのベース・しゃべるプラック・電子のブラス・テープでゆれるオルゴール・
#   1オクターブ上を重ねたきらめくパッド・古いアナログの鍵盤）と、場面転換の効果音をもう6つ
SOUNDS.update({
  "chop-ah":      dict(prog=247, preset=T + "Zoozither/Vox/Munchkin 2.fxp", role="arp", oneshot=0.22),
  "bell-stack":   dict(prog=248, preset=T + "Slowboat/Synths/Bell Square 1.fxp", layers=[(12, 0.25)], post=["tame"], role="arp", shift=0),   # 自動で測ると1オクターブまちがえる（鳴らして確かめた: ずらし0）
  "square-chord": dict(prog=249, preset=T + "Inigo Kennedy/Leads/Fat Detuned Squares.fxp", post=["tame"], role="chord"),
  "rubber-bass":  dict(prog=250, preset=T + "Nick Moritz/Basses/Rubber Bass.fxp", role="bass"),
  "talk-pluck":   dict(prog=251, preset=T + "Damon Armani/Plucks/Talking.fxp", role="arp"),
  "synth-brass":  dict(prog=252, preset=T + "Damon Armani/Plucks/Brass Pluck 1.fxp", post=["tame"], role="chord"),
  "tape-box":     dict(prog=253, preset=F + "Plucks/Magic Music Box.fxp", post=["wow"], role="melody"),
  "shimmer-pad":  dict(prog=254, preset=T + "Luna/Synths/Big Brightness Pad Release.fxp", layers=[(12, 0.18)], post=["tame"], role="swell", shift=12),
  "analog-keys":  dict(prog=255, preset=T + "Landosonic/Keys/Like Old Analog Gear 1.fxp", role="chord"),
})
FX2 = {"name": "transition-fx2", "program": 256, "keys": [
  (60, T + "Damon Armani/Drums/Reverse Crash.fxp", 3.0, "逆再生のシンバル（吸いこむ）"),
  (62, T + "Databroth/FX/Rezdrop.fxp", 2.5, "共鳴しながら落ちる音"),
  (64, T + "John Valentine/FX/Fireworks - Launch.fxp", 2.5, "打ち上がる音"),
  (65, T + "Giana Brotherz/FX/Pitch Up Drop 2.fxp", 3.0, "上がって落ちる音"),
  (67, T + "Noisegeek/FX/Slow-mo Samurai.fxp", 3.0, "スローモーションのうねり"),
  (69, F + "FX/Space Cadet.fxp", 2.5, "宇宙っぽいきらめき")]}
# 2026-12-03 4回め: 人間「プロが使うような音源も欲しい」→「A許可！」。Dexed（DX7 の FM）と Odin 2 を入れた。
#   Odin 2 は公式の工場出荷パッチ（リポジトリ assets/Soundbanks・GPL3）を使う。Dexed は DX7 の音作りを自分で書いた（工場出荷の音色データは写していない）
ODIN = "/home/claude/thewavewarden/odin2/assets/Soundbanks/Factory Presets/"
def op(ratio, level, rates, levels, fine=0, detune=7, vel=2, rs=2): return dict(ratio=ratio, level=level, rates=rates, levels=levels, fine=fine, detune=detune, vel=vel, rs=rs)
DX = {
  # 電子ピアノ（ティン）: 2つの「搬送波＋変調」の組（アルゴリズム5）。変調の 14倍が「チン」という金属の芯、1倍の組が胴の音
  "tine": dict(algorithm=5, feedback=6, ops=[op(1, 99, [96, 25, 25, 67], [99, 75, 0, 0], vel=2), op(14, 58, [95, 50, 35, 78], [99, 75, 0, 0], vel=7, rs=3),
                                             op(1, 99, [95, 20, 20, 50], [99, 95, 0, 0], detune=6), op(1, 86, [95, 29, 20, 50], [99, 95, 0, 0], vel=6),
                                             op(1, 96, [95, 20, 20, 50], [99, 95, 0, 0], detune=8), op(1, 74, [95, 29, 20, 50], [99, 95, 0, 0], detune=9, vel=5)]),
  # ガラスの電子ピアノ: 変調を強め・高く（5倍と14倍）して明るく
  "glass": dict(algorithm=5, feedback=7, ops=[op(1, 99, [99, 30, 20, 60], [99, 80, 0, 0]), op(5, 76, [99, 42, 25, 70], [99, 70, 0, 0], vel=6, rs=3),
                                              op(1, 97, [99, 28, 20, 55], [99, 85, 0, 0], detune=5), op(14, 70, [99, 55, 30, 70], [99, 60, 0, 0], vel=7, rs=4),
                                              op(2, 82, [99, 26, 20, 55], [99, 85, 0, 0], detune=9), op(1, 70, [99, 35, 25, 60], [99, 70, 0, 0], vel=5)]),
  # ベル: 3.5倍（倍音からはずれた金属の音）で変調し、ゆっくり消える
  "bell": dict(algorithm=5, feedback=3, ops=[op(1, 99, [99, 18, 15, 30], [99, 70, 0, 0]), op(3, 80, [99, 22, 15, 35], [99, 60, 0, 0], fine=50, vel=5),
                                             op(2, 92, [99, 16, 12, 28], [99, 70, 0, 0], detune=9), op(7, 70, [99, 25, 15, 35], [99, 50, 0, 0], fine=0, vel=6),
                                             op(4, 80, [99, 30, 20, 30], [99, 40, 0, 0], detune=5), op(9, 60, [99, 40, 25, 40], [99, 30, 0, 0], vel=6)]),
  # きらめき（クリスタル）: 1倍と 7倍を少しずらして重ね、ゆっくり立ち上がる
  "crystal": dict(algorithm=5, feedback=4, ops=[op(1, 95, [60, 25, 20, 35], [99, 90, 80, 0]), op(7, 66, [55, 20, 20, 35], [99, 85, 70, 0], vel=4),
                                                op(1, 95, [58, 25, 20, 35], [99, 90, 80, 0], detune=10), op(3, 62, [50, 20, 20, 35], [99, 85, 70, 0], fine=1, vel=4),
                                                op(2, 80, [62, 25, 20, 35], [99, 90, 80, 0], detune=4), op(14, 50, [45, 20, 20, 35], [99, 80, 60, 0], vel=5)]),
  # FM ベース: 自分自身で強く変調（フィードバック）して、頭だけ明るく「ボン」と鳴る
  "bass": dict(algorithm=1, feedback=7, ops=[op(1, 99, [99, 40, 30, 60], [99, 88, 80, 0], vel=3), op(1, 80, [99, 55, 30, 70], [99, 60, 40, 0], vel=5),
                                             op(1, 0, [99, 50, 50, 50], [99, 90, 0, 0]), op(1, 0, [99, 50, 50, 50], [99, 90, 0, 0]),
                                             op(1, 0, [99, 50, 50, 50], [99, 90, 0, 0]), op(1, 0, [99, 50, 50, 50], [99, 90, 0, 0])]),
  # プラック: 4倍の変調が一瞬で消える、短い木の音のような「ポン」
  "pluck": dict(algorithm=5, feedback=5, ops=[op(1, 99, [99, 45, 35, 60], [99, 30, 0, 0], vel=3), op(4, 78, [99, 70, 50, 70], [99, 20, 0, 0], vel=6, rs=3),
                                              op(1, 95, [99, 42, 35, 60], [99, 30, 0, 0], detune=9), op(2, 70, [99, 65, 50, 70], [99, 20, 0, 0], vel=6),
                                              op(3, 80, [99, 48, 35, 60], [99, 25, 0, 0], detune=5), op(1, 0, [99, 50, 50, 50], [99, 90, 0, 0])]),
}
SOUNDS.update({
  "dx-tine-ep":   dict(prog=257, engine="dexed", voice="tine", role="chord", shift=0),
  "dx-glass-ep":  dict(prog=258, engine="dexed", voice="glass", role="chord", shift=0),
  "dx-bell":      dict(prog=259, engine="dexed", voice="bell", role="arp", shift=0),
  "dx-crystal":   dict(prog=260, engine="dexed", voice="crystal", role="swell", shift=0),
  "dx-fm-bass":   dict(prog=261, engine="dexed", voice="bass", role="bass", shift=0),
  "dx-pluck":     dict(prog=262, engine="dexed", voice="pluck", role="arp", shift=0),
  "odin-glassybell":   dict(prog=263, engine="odin", preset="Chimes/Synth Glassybell.odin", role="arp"),
  "odin-ethereal-bells": dict(prog=264, engine="odin", preset="Chimes/Ethereal Bells.odin", role="arp"),
  "odin-saw-pluck":    dict(prog=265, engine="odin", preset="Stabs/Saw Pluck [Projektor].odin", role="chord"),
  "odin-synthwave-pad": dict(prog=266, engine="odin", preset="Pads/Synthwave Pad.odin", role="swell"),
  "odin-female-aah":   dict(prog=267, engine="odin", preset="Pads/Female aah.odin", role="swell"),
  "odin-edm-lead":     dict(prog=268, engine="odin", preset="Leads/EDM Synth Projektor.odin", post=["tame"], role="melody"),
  "odin-square-lead":  dict(prog=269, engine="odin", preset="Leads/Lead Square A.odin", role="melody"),
  "odin-wobble-bass":  dict(prog=270, engine="odin", preset="Bass/Bass Wobble [4T].odin", role="bass"),
  # "odin-house-stab"（271）は使わない: パッチ自体が和音（5半音上などを重ねて鳴る）なので、和音を弾くと音がにごる
  "odin-toy-piano":    dict(prog=272, engine="odin", preset="Keys/Toy Piano.odin", role="melody"),
})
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
        if p.get("scenemode") not in (None, "0"):              # 2つのシーンを重ねて鳴らすプリセット（96 Osc など）は、シーン B にも同じ動きを入れる
            p.set(**{"b" + k[1:]: v for k, v in edits.items() if k.startswith("a_")})
            for name, s, dep in mods:
                if name.startswith("a_"): p.mod("b" + name[1:], s, dep)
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

def vibrato(x, delay=0.35, ramp=0.4, rate=5.6, semi=0.28):
    """遅れて始まるビブラート（0.35秒から 0.4秒かけて深くなる・5.6Hz・±0.28半音）。読み出す位置を前後にずらして高さをゆらす"""
    n = len(x); t = np.arange(n) / SR; depth = np.clip((t - delay) / ramp, 0, 1) * semi
    r = 2 ** (depth * np.sin(2 * np.pi * rate * t) / 12); pos = np.concatenate([[0], np.cumsum(r)[:-1]]); pos = np.clip(pos, 0, n - 1)
    return np.stack([np.interp(pos, np.arange(n), x[:, c]) for c in range(2)], 1)
def pitch_drop(x, semi, tau):
    """音の頭で semi 半音高い所から始まり、tau 秒で落ちる（読み出す速さを変える）"""
    n = len(x); t = np.arange(n) / SR; r = 2 ** (semi * np.exp(-t / tau) / 12); pos = np.clip(np.concatenate([[0], np.cumsum(r)[:-1]]), 0, n - 1)
    return np.stack([np.interp(pos, np.arange(n), x[:, c]) for c in range(2)], 1)
def wow(x):
    """テープのゆれ（0.6Hz の大きなゆれ＋7Hz の細かいゆれ）と、7kHz から上を落とした古い音"""
    n = len(x); t = np.arange(n) / SR; c = 0.12 * np.sin(2 * np.pi * 0.6 * t) + 0.04 * np.sin(2 * np.pi * 7.0 * t)
    r = 2 ** (c / 12); pos = np.clip(np.concatenate([[0], np.cumsum(r)[:-1]]), 0, n - 1)
    y = np.stack([np.interp(pos, np.arange(n), x[:, k]) for k in range(2)], 1); return lowpass_t(y, lambda tt: np.full_like(tt, 7000.0), 2)
def lowpass_t(x, fc_of_t, order=4):
    f, t, Z = stft(x.T, SR, nperseg=1024, noverlap=1024 - 128); fc = fc_of_t(t)
    g = 1 / np.sqrt(1 + (f[:, None] / fc[None]) ** (2 * order)); _, y = istft(Z * g[None], SR, nperseg=1024, noverlap=1024 - 128); y = y.T[:len(x)]
    return np.vstack([y, np.zeros((len(x) - len(y), 2))]) if len(y) < len(x) else y
def mellow(x): return lowpass_t(x, lambda t: np.full_like(t, 1500.0), 3)
def tame(x): return lowpass_t(x, lambda t: np.full_like(t, 9000.0), 2)    # 高音が尖らないように 9kHz から上をなだらかに下げる
def dive(x): return lowpass_t(x, lambda t: 800 + 11200 * np.exp(-t / 0.9), 3)
def crush(x):
    """6ビット・11kHz に落としてざらざらにし、0.25秒で減らす（短い和音）。高すぎる所は少し下げる"""
    hold = np.repeat(x[::4], 4, axis=0)[:len(x)]; q = 2 ** 5; y = np.round(hold / (np.abs(hold).max() + 1e-9) * q) / q
    y = 0.75 * y + 0.25 * x / (np.abs(x).max() + 1e-9); y = lowpass_t(y, lambda t: np.full_like(t, 9000.0), 2)
    env = np.exp(-np.arange(len(y)) / (0.25 * SR)); return y * env[:, None]
def wobble(x):
    """ゆっくりしたうねり（0.8Hz で明るさが少し上下する）"""
    return lowpass_t(x, lambda t: 3500 * 2 ** (0.8 * np.sin(2 * np.pi * 0.8 * t)), 2)
POST = {"powan": lambda x: powan(x), "warm": lambda x: warm(x), "vibrato": vibrato, "mellow": mellow, "dive": dive, "crush": crush, "wobble": wobble, "tame": tame, "wow": wow,
        "drop12": lambda x: pitch_drop(x, 12, 0.03), "drop24": lambda x: pitch_drop(x, 24, 0.045)}

def trim_end(x, db=-60):
    e = np.sqrt(np.convolve(x.mean(1) ** 2, np.ones(2205) / 2205, "same")); c = np.where(e > e.max() * 10 ** (db / 20))[0]
    n = min(len(x), (c[-1] if len(c) else len(x)) + 2205); y = x[:n].copy(); y[-2205:] *= np.linspace(1, 0, 2205)[:, None]; return y
def trim_start(y):
    on = np.where(np.abs(y).max(1) > np.abs(y).max() * 0.003)[0]; s0 = max(0, (on[0] if len(on) else 0) - 44); return y[s0:], s0

def spec(name):
    v = SOUNDS[name]
    if isinstance(v, dict): return dict(dict(edits={}, mods=[], post=[], shift=None, oneshot=None, layers=[], engine="surge", preset=None), **v)
    return dict(prog=v[0], preset=v[1], edits=v[2], mods=v[3], post=[v[4]] if v[4] else [], role=v[5], shift=v[6] if len(v) > 6 else None, oneshot=None, layers=[])
def make(name, demo_only=False):
    S_ = spec(name); prog, preset, edits, mods, role = S_["prog"], S_["preset"], S_["edits"], S_["mods"], S_["role"]
    posts = S_["post"]; post = "reverse" if "reverse" in posts else None
    if S_["engine"] == "dexed":
        pl = pedalboard.load_plugin("/opt/plugins/dexed/Dexed.vst3"); PSx.dexed(pl, DX[S_["voice"]]); pl([], duration=0.3, sample_rate=SR, reset=False); SM.render_note(pl, 60, 1.0, 0.5)
    elif S_["engine"] == "odin":
        pl = pedalboard.load_plugin("/opt/plugins/odin2/Odin2.vst3"); PSx.set_state(pl, PSx.vc2(PSx.odin_xml(ODIN + preset))); pl([], duration=0.3, sample_rate=SR, reset=False); SM.render_note(pl, 60, 1.0, 0.5)
    else: pl = load(preset, edits, mods)
    sh = S_["shift"] if S_["shift"] is not None else octave_shift(pl); print(name, "オクターブのずらし", sh, flush=True)
    t = SM.render_note(pl, 60 + sh, 4.0, 0.5); env = np.sqrt(np.convolve(t.mean(1) ** 2, np.ones(2205) / 2205, "same"))
    sustain = post != "reverse" and not S_["oneshot"] and env[int(3.4 * SR):int(3.9 * SR)].mean() > env.max() * 10 ** (-24 / 20)
    LAY = []
    for semi, gain in S_["layers"]:                                     # 同じプリセットを高さを変えて重ねる（別の Surge で鳴らす）
        lp = pedalboard.load_plugin(SM.VST); S.load_fxp(lp, os.path.join(DATA, preset)); lp([], duration=0.3, sample_rate=SR, reset=False); SM.render_note(lp, 60, 1.0, 0.5); LAY.append((lp, semi, gain))
    def rn(k, hold, tail):
        x = SM.render_note(pl, k, hold, tail)
        for lp, semi, gain in LAY:
            y = SM.render_note(lp, min(120, k + semi), hold, tail); x = x + gain * y * (np.sqrt((x ** 2).mean()) / (np.sqrt((y ** 2).mean()) + 1e-9))
        return x
    def proc(x):
        for q in posts:
            if q != "reverse": x = POST[q](x)
        return x
    d = os.path.join(WORK, name); os.makedirs(d, exist_ok=True); keys = list(range(36, 97, 3)); lines = []; SMP = {}
    for k in keys:
        kk = min(120, max(12, k + sh))
        if post == "reverse":
            x = trim_end(rn(kk, 2.5, 3.0), -50)[::-1].copy()        # 逆再生: 余韻から始まり、鳴り始めで終わる
            n = min(len(x), int(2.4 * SR)); x = x[-n:]; x[:2205] *= np.linspace(0, 1, 2205)[:, None]; x[-200:] *= np.linspace(1, 0, 200)[:, None]
            y, loop = x, None
        elif sustain:
            x = proc(rn(kk, 5.0, 1.5))
            ls, le, c = SM.find_loop(x, int(2.0 * SR), int(4.8 * SR), int(1.2 * SR)); x = SM.crossfade_loop(x, ls, le, int(0.12 * SR)); y = x[:le + 2205]; loop = (ls, le)
        else:
            x = proc(rn(kk, S_["oneshot"] or 6.0, 2.0 if S_["oneshot"] else 1.0))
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

def make_fx(demo_only=False, FX=FX):
    d = os.path.join(WORK, FX["name"]); os.makedirs(d, exist_ok=True); lines = []; outs = []
    for k, preset, hold, label in FX["keys"]:
        pl = load(preset, {}, []); x = trim_end(SM.render_note(pl, 60, hold, 2.5), -55); x, _ = trim_start(x); x = x / (np.abs(x).max() + 1e-12) * 0.8
        fn = f"fx_{k}.wav"; sf.write(os.path.join(d, fn), x.astype(np.float32), SR, subtype="FLOAT"); outs.append(x)
        lines.append(f"<region> sample={fn} pitch_keycenter={k} lokey={k} hikey={k}"); print(label, f"{len(x) / SR:.1f}秒", flush=True)
    gap = np.zeros((int(0.5 * SR), 2)); dm = np.vstack(sum([[o, gap] for o in outs], [])); write_demo(FX["name"], dm)
    if demo_only: return
    sfz = os.path.join(d, FX["name"] + ".sfz"); open(sfz, "w").write("\n".join(lines) + "\n"); secs = max(len(o) for o in outs) / SR
    cmd = ["node", "tools/soundfont/sfz-to-sf3.mjs", sfz, "kfb-" + FX["name"], "--program", str(FX["program"]), "--seconds", f"{secs + 0.2:.2f}", "--rr", "1", "--q", "7",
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
    names = list(SOUNDS) + ["transition-fx", "transition-fx2"] if a.name == "all" else a.name.split(",")
    for n_ in names:
        if n_ == "transition-fx": make_fx(a.demo_only)
        elif n_ == "transition-fx2": make_fx(a.demo_only, FX2)
        else: make(n_, a.demo_only)
