# ぼやけたサインのプラック（kfbHazySinePluck）と、音程が落ちるパッド（kfbVelocityFallPad）を、1組の音として作る（2026-12-15）
#   人間「これセットで使うようにして」: 2つは必ずいっしょに、空間系の FX（残響＋左右の広がり）を付けて使う。
#   片方だけで使ったり、FX なしで使ったりしない。空間系の FX は残響と広がりのことで、エコー（やまびこ）は入れない（2026-12-12 の決まり）。
#   音源の作り方は tools/surge/hazy_set.py。
#   使い方: PLK, PAD = hazy_set(S)              # 2つのパートができる。PLK.bar(b, "C5:0.25 E5:0.25 …")・PAD.bar(b, "C4:4") のように書く
#           PLK, PAD = hazy_set(S, space=1.2)    # 響きの量（0.5〜1.5倍）。曲の空気に合わせて変える
#           PADS = hazy_set(S, pad_voices=3)[1]  # 和音で鳴らすときはパッドを何本か作る（リストで返る）
def hazy_set(S, space=1.0, pluck_vol=0.05, pad_vol=0.012, pad_voices=1, pan=0.0):
    space = max(0.5, min(1.5, float(space)))
    pl_fx = [{"type": "filter", "kind": "highpass", "freq": 260, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.5},
             {"type": "plate", "mix": round(0.28 * space, 3), "size": round(2.6 * space, 2), "tone": -0.2}, {"type": "widen", "mix": round(min(0.9, 0.55 * space), 3)}]
    pd_fx = [{"type": "filter", "kind": "highpass", "freq": 180, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.6},
             {"type": "plate", "mix": round(0.38 * space, 3), "size": round(3.4 * space, 2), "tone": -0.3}, {"type": "widen", "mix": round(min(0.95, 0.75 * space), 3)}]
    PLK = S.track("組の音: ぼやけたサインのプラック", "keys", patch="kfbHazySinePluck", volume=pluck_vol, pan=pan, reverb=round(0.4 * space, 3), fx=pl_fx)
    pads = [S.track(f"組の音: 音程が落ちるパッド{'' if pad_voices == 1 else i + 1}", "pad", patch="kfbVelocityFallPad", volume=pad_vol, pan=0.0,
                    reverb=round(0.5 * space, 3), fx=[dict(x) for x in pd_fx]) for i in range(pad_voices)]
    return PLK, (pads[0] if pad_voices == 1 else pads)
