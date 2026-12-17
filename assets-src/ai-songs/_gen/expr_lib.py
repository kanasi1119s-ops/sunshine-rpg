# 楽器の表情（2026-12-17 人間「これわりと普通のことじゃない？」「今後は必ず使う用に記録残して」）
#   どの曲でも、楽器の音に表情を付ける（歌だけでなく）。ただし同じ処理を機械的に全部へかけず、曲と楽器ごとに選ぶ。
#   作曲ソフトの記号（src/audio/ai-song.ts の parseNotes）: > ＝伸ばしながら小さく／< ＝ふくらませて入る（<@拍 で立ち上がりの長さ）／_ ＝つなげる（次の音へ）／
#     ' ＝短く切る／! ＝強く（%数字があればそちらが強さ）／^ ＝ベンド（^@拍）／/ ＝しゃくり／\ ＝落とす（\@位置）／~. ~ ~~ ＝ゆれ
# 使い方（台本の最後、finish の前）:
#   from expr_lib import mark, LONG_DIM, SWELL_IN, RUN_LEGATO, chain
#   mark(MEL, chain(RUN_LEGATO, LONG_DIM, SWELL_IN))      # 主役: 速い上り下りはつなげる・句の終わりののばす音は小さく・句の頭ののばす音はふくらませる
#   mark(PAD, lambda e: "<")                               # パッド: ふくらませて入る
# fn は e（dict: t 始まりの拍・L 長さ・next 次の音の始まり・prev 前の音 (t, L)・head 句の頭か・tail 句の終わりか）を受け取り、記号の文字列を返す（"" なら何もしない）

def mark(tr, fn):
    evs = sorted(tr.ev, key=lambda e_: e_[0]); out = []
    for k, (t0, L, x) in enumerate(evs):
        nxt = evs[k + 1][0] if k + 1 < len(evs) else 1e9; prv = (evs[k - 1][0], evs[k - 1][1]) if k else None
        e = dict(t=t0, L=L, next=nxt, prev=prv, head=prv is None or t0 - (prv[0] + prv[1]) >= 0.25, tail=nxt - (t0 + L) >= 0.25)
        mk = fn(e)
        if mk and ":" in x:
            nm, rest = x.split(":", 1); d, v = (rest.split("%") + [""])[:2]
            x = f"{nm}:{d}{mk}" + (f"%{v}" if v else "")
        out.append((t0, L, x))
    tr.ev[:] = out

def chain(*fns):
    """先に記号を返したものを使う"""
    def f(e):
        for g in fns:
            m = g(e)
            if m: return m
        return ""
    return f

LONG_DIM = lambda e: ">" if e["L"] >= 0.75 and e["tail"] else ""            # 句の終わりの、のばす音: 伸ばしながら小さく
SWELL_IN = lambda e: "<" if e["L"] >= 0.75 and e["head"] else ""            # 句の頭の、のばす音: ふくらませて入る
RUN_LEGATO = lambda e: "_" if e["L"] <= 0.25 and e["next"] - (e["t"] + e["L"]) < 0.01 else ""   # すき間なく続く速い音: つなげる
SHORT_STAC = lambda e: "'" if e["L"] <= 0.5 and e["next"] - (e["t"] + e["L"]) >= 0.25 else ""   # あとに休みがある短い音: 短く切る
