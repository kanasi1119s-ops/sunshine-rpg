#!/usr/bin/env python3
"""声だけにかける FX（2026-12-18 人間「曲にFXはいらない。声にFXかけて欲しい。」）。
歌のステム（vocal）に、空間系の FX をかける（エコー＝くり返すやまびこは使わない。2026-12-12 の決まり）。
  1. 本線: 120Hz より下を切る
  2. 残響（ホール）: 50ms 遅らせてから大きな部屋の響きをかける（声のすぐ後ろに空間が広がる）。響きの低い所と高すぎる所は切って、にごらせない
  3. きらめき（シマー）: 1オクターブ上にした声の響きを、とても小さく重ねる（遠くで光る感じ）
  4. 響きだけ左右に広げる（本線は真ん中のまま）
使い方: python3 vocal_fx.py <歌のステム> <出力> [--hall 0.24] [--shimmer 0.06]
"""
import sys, argparse, numpy as np, soundfile as sf
from pedalboard import Pedalboard, HighpassFilter, LowpassFilter, Reverb, Delay, PitchShift

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--hall", type=float, default=0.24, help="残響の大きさ（本線に足す割合）")
ap.add_argument("--shimmer", type=float, default=0.06, help="きらめきの大きさ")
a = ap.parse_args()
x, sr = sf.read(a.src, dtype="float32", always_2d=True)
if x.shape[1] == 1: x = np.repeat(x, 2, 1)
dry = Pedalboard([HighpassFilter(120)])(x.T, sr)
hall = Pedalboard([Delay(delay_seconds=0.05, feedback=0.0, mix=1.0), HighpassFilter(320), Reverb(room_size=0.86, damping=0.45, wet_level=1.0, dry_level=0.0, width=1.0), LowpassFilter(8500)])(x.T, sr)
shim = Pedalboard([HighpassFilter(500), PitchShift(semitones=12), Reverb(room_size=0.95, damping=0.6, wet_level=1.0, dry_level=0.0, width=1.0), LowpassFilter(9000)])(x.T, sr)
def widen(s, w=1.35):
    m = (s[0] + s[1]) / 2; d = (s[0] - s[1]) / 2 * w
    return np.stack([m + d, m - d])
y = dry + a.hall * widen(hall) + a.shimmer * widen(shim)
n = dry.shape[1]; y = y[:, :n]
pk = np.abs(y).max()
if pk > 0.98: y *= 0.98 / pk
sf.write(a.out, y.T, sr, subtype="PCM_24")
print(f"声の FX: 残響 {a.hall}・きらめき {a.shimmer}・山 {pk:.2f}")
