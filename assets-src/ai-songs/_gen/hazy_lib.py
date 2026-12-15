# ぼやけたサインのプラック（kfbHazySinePluck）と、音程が落ちるパッド（kfbVelocityFallPad）を、1組の音として作る（2026-12-15）
#   人間「これセットで使うようにして」: 2つは必ずいっしょに、空間系の FX（残響＋左右の広がり）を付けて使う。
#   片方だけで使ったり、FX なしで使ったりしない。空間系の FX は残響と広がりのことで、エコー（やまびこ）は入れない（2026-12-12 の決まり）。
#   音源の作り方は tools/surge/hazy_set.py。響きの量は、人間が渡した録音（空間FXあり）と同じ考え方:
#     プラック: 大きめの部屋・響き 0.42・低い所（300Hz 以下）は響かせない（こもらない）・7000Hz より上は削る
#     パッド: さらに大きい空間・響き 0.5・200Hz 以下は響かせない・6000Hz より上は削る（耳が痛くならない）
#   響きの始まりの遅れ（predelay）と、響かせない低い音（lowcut）は、作曲ソフトの響きのつまみで付ける（2026-12-15 全音源で使えるようにした）。
#   パッドは「離したとき」に音程が落ちる。強く弾くほど深く落ちる（強さ0で約2.5半音・127で1オクターブ）。
#     のばしきって半拍ほど休むと、落ちる所が聞こえる。句の終わりは強く（"!"）弾いて深く落とすとよい。
#   使い方: PLK, PAD = hazy_set(S)              # 2つのパートができる。PLK.bar(b, "C5:0.25 E5:0.25 …")・PAD.bar(b, "C4:3.5 R:0.5") のように書く
#           PLK, PAD = hazy_set(S, space=1.2)    # 響きの量（0.5〜1.5倍）。曲の空気に合わせて変える
#           PLK, PADS = hazy_set(S, pad_voices=3)  # 和音で鳴らすときはパッドを何本か作る（リストで返る）
def hazy_set(S, space=1.0, pluck_vol=0.05, pad_vol=0.012, pad_voices=1, pan=0.0):
    space = max(0.5, min(1.5, float(space)))
    pl_fx = [{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.5},
             {"type": "plate", "mix": round(0.38 * space, 3), "size": round(2.8 * space, 2), "tone": -0.2, "predelay": 25, "lowcut": 300}, {"type": "widen", "mix": round(min(0.9, 0.6 * space), 3)}]
    pd_fx = [{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6},
             {"type": "plate", "mix": round(0.45 * space, 3), "size": round(3.6 * space, 2), "tone": -0.3, "predelay": 15, "lowcut": 200}, {"type": "widen", "mix": round(min(0.95, 0.75 * space), 3)}]
    PLK = S.track("組の音: ぼやけたサインのプラック", "keys", patch="kfbHazySinePluck", volume=pluck_vol, pan=pan, reverb=round(0.42 * space, 3), fx=pl_fx)
    pads = [S.track(f"組の音: 音程が落ちるパッド{'' if pad_voices == 1 else i + 1}", "pad", patch="kfbVelocityFallPad", volume=pad_vol, pan=0.0,
                    reverb=round(0.5 * space, 3), fx=[dict(x) for x in pd_fx]) for i in range(pad_voices)]
    return PLK, (pads[0] if pad_voices == 1 else pads)
