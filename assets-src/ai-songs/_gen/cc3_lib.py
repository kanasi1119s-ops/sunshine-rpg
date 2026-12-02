# キュートコア（決まりから作り直し・2026-12-02）の道具。docs/sound/cutecore-rules.md の「芯」と「道具箱」を書くための手の道具だけ。
#   人間「全部、コアキュート決まりから作り直そう。kawaiifutureベース主体で。色々足りてないと感じた。」
#   曲の中身（形・和音・旋律・どの道具を使うか）は曲ごとの台本に書く。全曲に同じ処理を入れない。
from cc2_lib import *

DUCK = 0.32          # ポンプは浅め（旭さんの見本の凹み 1.5〜2.4dB。前の作り直しは 0.6 で深すぎた）


def scoop_chords(S, tracks, b, pat, lo=60, scoop=True):
    """KFB の和音（wide9）を pat で鳴らす。scoop=True なら最初の音を下からしゃくって入る（ピッチが曲がって入る和音）"""
    v = wide9(S.chords[b].split("|")[0], lo, len(tracks))
    for j, t in enumerate(tracks):
        s = grid(pat, lambda i, j=j: v[j % len(v)]).split()
        if scoop:
            for k, tok in enumerate(s):
                if not tok.startswith("R"): s[k] = tok + "/"; break
        t.bar(b, " ".join(s))


def crush_tracks(S, vol_k=0.1, vol_s=0.09, bits=6):
    """かわいい × 過激: つぶれた（ビットクラッシュ＋ひずみ）キックとスネア。ふだんのドラムとは別に、場面で少しだけ鳴らす"""
    fx = [{"type": "bitcrusher", "bits": bits}, {"type": "tubescreamer", "gain": 14}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.5}]
    CK = S.track("つぶれたキック（ビットクラッシュ）", "kick", volume=vol_k, pan=0, fx=fx)
    CS = S.track("つぶれたスネア（ビットクラッシュ）", "snare", volume=vol_s, pan=0, fx=fx)
    return CK, CS


def lane16(pat, beats=4):
    """16マスの型（x＝打つ）を "x:0.25 R:..." の書き方に。打った音は次の打つ所までのばさない（短く）"""
    n = len(pat); step = beats / n; out = []; i = 0
    while i < n:
        if pat[i] in "xX":
            out.append(f"x:{step:g}" + ("!" if pat[i] == "X" else "")); i += 1
        else:
            L = 1
            while i + L < n and pat[i + L] not in "xX": L += 1
            out.append(f"R:{L * step:g}"); i += L
    return " ".join(out)


BURST_K = ["x..x..x.x..x.x..x.x.xx..x..x.xx.", "x.x..x..x.x..xx.x..x.x.x..xx.x.x", "xx..x.x..x..x.x.xx.x..x.x.x..x.."]
BURST_S = ["..x.xx.xx.x.xxx..x.xx.x.xxxx.xxx", "x..xx.x.xx.xx.x..xx.x.xx.x.xxxxx", ".xx.x.xxx.x.x.xx.xx.xxx.x.xxxxxx"]
def burst(CK, CS, D, b, k=0, beats=4):
    """ブレイクコアの爆発（32分の細かい刻み）を、つぶれたドラムで1小節。ふだんのドラムはその小節を空ける"""
    CK.bar(b, lane16(BURST_K[k % 3], beats)); CS.bar(b, lane16(BURST_S[k % 3], beats))
    n = int(beats * 4); D.set(b, "." * n, "." * n, "." * n)


def pop_hit(CS, b, at, L=0.25):
    """泡や合図の所で、つぶれたスネアを1発だけ"""
    CS.bar(b, (f"R:{at:g} " if at else "") + f"x:{L:g}" + (f" R:{4 - at - L:g}" if 4 - at - L > 1e-6 else ""))
