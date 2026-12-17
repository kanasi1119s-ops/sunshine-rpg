# U17-06「真夜中の設計図」（仮）— NIKKE のマクスウェルの曲（名前・ゲームの言葉は歌詞に入れない）。ピアノと空間系のシンセだけ（ドラム・ベースなし）。
# 2026-12-17 人間「次」→「ピアノと空間系シンセのみで。」→（表と歌詞）→「声3重、FXあり」
#   歌詞の直し（「っ」が入っていた2か所）: 「そっとふれてと」→「やさしくふれてと」／「待っている」→「きみを待つ」
# 物語: 真夜中の工房で、仲間の武器を一人で直している子。みんなの心は読めるのに、自分の心はどの計器にも映らない。
#   最後は「灯りを消さずに、きみを待つ」と歌った最後の音で、後奏なしに切れる。
# 94・ホ長調・102小節（約4分20秒）。形: くじ（form_dice.py --skeleton 121751 270 94）のまま。ノリは「はねる16分」（はね 0.3・少し後ろ）
#   始まり＝無音からピアノの右手だけ／終わり＝歌の最後の音で切れる
# 旋律の芯（くじ）: 1拍めを休み、2拍めの裏から4つの音を細かく。崩し: 句を 3・3・2 小節にする
# この曲だけの音: ピアノのいちばん高い所を短く弾く「カチ、カチ」の歯車（効果音ではなくピアノ）
# 声: テトの3つ重ね（真ん中クリア・左ウィスパー・右キュート）
from kp10_lib import *
import os as _os, sys as _sys, re as _re, copy as _copy
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 94
S = Song("99", "u17-06-maxwell-blueprint", "真夜中の設計図（仮）", "Midnight Blueprint", BPM, 4, "E", "major", "ピアノと空間系シンセ（94・ホ長調・真夜中の工房）")
S.kit = "electro"; S.flags = S.flags + " --piano salamander --space room --space-wet 0.1"
KA = Key("E", "major")
CH = [("A1", "verse", ["Emaj9", "Emaj9", "C#m9", "Amaj7#11", "Amaj7#11", "G#m7", "F#m9", "B6", "Emaj9", "C#m9", "Cmaj7#11", "B6", "Amaj9", "G#m7", "F#m9", "Bsus4"]),
      ("サビ別1", "chorus", ["Cmaj7", "D6", "Emaj9", "C#m9", "Cmaj7", "D6", "Bsus4", "B7"]),
      ("止まる1", "break", ["Bsus4"]),
      ("サビ1", "chorus", ["Amaj9", "B6", "G#m7", "C#m9", "Amaj9", "B6", "Gmaj7#11", "Bsus4"]),
      ("にせ", "build", ["F#m9", "G#m7", "Amaj9", "Bsus4"]),
      ("B", "verse", ["C#m9", "G#m7", "Amaj7#11", "Emaj9/G#", "F#m9", "C#m9", "Dmaj7#11", "Amaj9", "C#m9", "G#m7", "F#m9", "Bsus4"]),
      ("フック", "drop", ["Emaj9", "Cmaj7#11", "Emaj9", "Cmaj7#11", "Amaj9", "G#m7", "F#m9", "Bsus4"]),
      ("止まる2", "break", ["Bsus4"]),
      ("新しい歌", "pre", ["C#m9", "Amaj9", "Emaj9", "B6", "C#m9", "Amaj9", "F#m9", "Bsus4", "Gmaj7", "Amaj9", "Emaj9", "C#m9", "Gmaj7", "Amaj9", "Bsus4", "B7"]),
      ("サビ別2", "chorus", ["Cmaj7", "D6", "Emaj9", "C#m9", "Cmaj7", "D6", "Bsus4", "B7"]),
      ("サビ2", "chorus", ["Amaj9", "B6", "G#m7", "C#m9", "Amaj9", "B6", "Gmaj7#11", "Bsus4"]),
      ("ドロップ", "drop", ["Emaj9", "Cmaj7#11", "Amaj9", "Bsus4"]),
      ("A2", "outro", ["Emaj9", "C#m9", "Amaj7#11", "G#m7", "F#m9", "B6", "Amaj9", "Emaj9"])]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
assert S.nb == 102, S.nb
S.keep_vocal_notes = True; S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝E4。テトの音域 A3〜F#5 → 4,〜2'） =================
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); R_ = ("R", "", "")
class _Flow:
    def __init__(self, LY): self.LY = LY
    def flow(self, bars, ml, text, tag=""):
        ks = [k for p_ in text.split("/") for k in morae(p_)]; out = []; cur = []; k = 0; end = None
        for b, line in zip(bars, ml):
            t = b * S.beats
            for x in line.split():
                L_ = float(x.split(":")[1])
                if not x.startswith("R"):
                    if end is not None and t - end >= 0.45 and cur: out.append("".join(cur)); cur = []
                    cur.append(ks[k] if k < len(ks) else "あ"); k += 1; end = t + L_
                t += L_
        if cur: out.append("".join(cur))
        assert k == len(ks), (tag, k, len(ks))
        self.LY.flow(bars, ml, "/".join(out), tag)
SG.LY = _Flow(LY)
# 2026-12-18 人間「わるもの歌詞と曲の流れあってる？すんごい聴きにくいんだけど。」→「直して」
#   これまでは音の数だけ数えて型にはめていたので、言葉の途中で切れたり（「あくや・く」「わ・・た・・し」）、間があいたりしていた。
#   → 歌詞を言葉のまとまり（空白で区切る）ごとに置く。1つのまとまりは同じ細かさで続けて歌い、途中で休まない。
#   spec は、まとまりごとに「入る位置（16分で 0〜15）＋細かさ（s＝16分・e＝8分・d＝付点8分・q＝4分）」。最後の音は hold までのばし、そのあとが息つぎ
def row(text, deg, spec, hold=14):
    chunks = text.split(); specs = spec.split(); assert len(chunks) == len(specs), (text, spec)
    d = deg.split(); kana = "".join(chunks); assert len(d) == len(morae(kana)), (text, len(morae(kana)), len(d))
    groups = []
    for ch, sp in zip(chunks, specs):
        p = int(sp[:-1]); u = {"s": 1, "e": 2, "d": 3, "q": 4}[sp[-1]]
        groups.append(([p + k * u for k in range(len(morae(ch)))], u))
    flat = [x for g, _ in groups for x in g]
    assert all(a < b for a, b in zip(flat, flat[1:])) and flat[-1] < 16, (text, spec, flat)
    pat = ["."] * 16
    for gi, (g, u) in enumerate(groups):
        for k, x in enumerate(g):
            if k < len(g) - 1: end = g[k + 1]
            elif gi < len(groups) - 1:
                nx = groups[gi + 1][0][0]; end = nx if nx - x <= 2 * u else x + u      # まとまりの間が近ければつなぎ、遠ければ切って休む
            else: end = max(hold, x + 1)
            pat[x] = "x"
            for q in range(x + 1, min(end, 16)): pat[q] = "-"
    return ("".join(pat), deg, kana)
# 旋律の芯: 1拍めを休み、2拍めの裏（6）から、言葉のまとまりを16分で続けて入る
SG.sing("A1", [R_, row("よるの こうぼうに", "3 2 3 5 6 5 3 2", "6s 9s", 15), row("あかりを ひとつ", "1 2 3 2 1 7, 1", "0e 8e", 15), R_,
               row("みんなの こえが", "3 2 3 6 5 3 2", "6s 10s", 15), row("とおく なるころ", "1 2 3 5 3 2 1", "0e 6e", 15), R_,
               row("まがる じゅうしん", "5 4 5 1' 7 6 5", "6s 9s", 15), row("ほどいた ばねを", "6 5 4 3 2 3 4", "0e 8e", 15), R_,
               row("ゆびで たしかめ", "3 2 3 6 5 4 3", "6s 9s", 15), row("なまえを よぶ", "2 3 2 1 7, 1", "0e 10e"),
               row("きのう より", "3 2 3 5 6", "6s 9s", 15), row("すこし かるく", "5 3 2 1 2 3", "0e 8e", 15),
               row("あしたわ", "3 2 3 6", "6s", 15), row("もうすこし とおくへ", "1' 7 6 5 3 2 1 2 3", "0e 10s")])
SG.sing("サビ別1", [row("ねじを ひとつ", "5, 3 3 2 1 2", "0e 8e"), row("しめる たび", "3 5 6 5 3", "0e 6q", 15),
                   row("きみの あしたが", "6, 4 4 3 2 3 4", "0e 6e"), row("うごきだす", "5 6 1' 7 6", "0e", 15),
                   row("だれも しらない", "5, 3 3 4 5 6 5", "0e 6e"), row("よるの おと", "3 4 5 6 5", "0e 6q", 15),
                   row("わたし だけが", "4, 2 2 3 4 3", "0e 6e"), row("きいている", "2 3 4 3 2", "0e", 15)])
SG.sing("サビ1", [row("ひかりの", "5 6 1' 2'", "0e", 15), row("ほうへ", "1' 7 6", "0q", 15), row("とんでいけ", "5 6 5 3 2", "0e", 15), R_,
                 row("わたしの", "6 5 6 1'", "0e", 15), row("ずめんを", "2' 1' 7 6", "0e", 15), row("ぬけだして", "5 6 5 4 3", "0e", 15), R_])
SG.sing("B", [row("くうきを よむのわ", "1 1 2 3 5 3 2 1", "4s 8e", 15), row("とくいなの", "7, 1 2 3 2", "6e", 15), R_,
              row("わらう ところで", "3 3 4 5 6 5 4", "4s 8e", 15), row("わらえるの", "3 4 5 6 5", "6e", 15), R_,
              row("でもね", "6 5 4", "4e", 10), row("じぶんの こころ だけ", "3 3 4 3 2 1 2 3 2", "0s 6e 12e", 15), R_,
              row("どの けいきにも", "1 2 3 5 6 5 3", "4e 8s", 15), row("うつらない", "2 1 7, 6, 7,", "6e", 15), R_])
SG.sing("新しい歌", [R_, row("もしも わたしが", "3 2 3 5 6 5 3", "4s 8e", 15), row("こわれたら", "2 3 2 1 2", "6e", 15), R_,
                     R_, row("だれが わたしを", "3 2 3 6 5 4 3", "4s 8e", 15), row("なおす だろう", "2 3 4 3 2 1", "4e 10e", 15), R_,
                     R_, row("あぶらの においの", "5 4 5 1' 7 6 5 6", "4s 8e", 15), row("てのひらで", "5 6 1' 7 6", "6e", 15), R_,
                     R_, row("やさしく ふれてと", "6 5 6 2' 1' 7 6 5", "4s 8e", 15), row("いえない まま", "6 5 4 3 2 5", "4e 12e", 15), R_])
SG.sing("サビ別2", [row("ねじを ひとつ", "5, 3 3 2 1 2", "2e 8e"), row("しめる たび", "3 5 6 5 3", "0e 6q", 15),
                   row("きみの あしたが", "6, 4 4 3 2 3 4", "2e 8e", 15), row("うごきだす", "5 6 1' 7 6", "0e", 15),
                   row("こわれた ゆめも", "5 5 6 1' 7 6 5", "2e 10e", 15), row("ずめんに して", "6 5 4 3 4 5", "0e 10e", 15),
                   row("もういちど", "6 5 6 1' 2'", "2e", 15), row("くみたてる", "1' 7 6 5 5", "0e", 15)])
# サビ2: 句は 3・3・2 小節。いちばん高い音（2'）はここだけ長く
SG.sing("サビ2", [row("ひかりの ほうへ", "5 6 1' 2' 1' 7 6", "0e 8e", 15), row("とんでいけ", "5 6 1' 2' 1'", "0e", 15), R_,
                 row("わたしの しらない", "6 5 6 1' 2' 1' 7 6", "0e 8e", 15), row("そらまで", "5 6 2' 1'", "0e", 15), R_,
                 row("みおくるよ", "1' 7 6 5 5", "0e", 15), R_])
SG.sing("A2", [row("よるの こうぼうに", "3 2 3 5 6 5 3 2", "6s 9s", 15), row("あかりを ひとつ", "1 2 3 2 1 7, 1", "0e 8e", 15), R_, R_, R_, R_,
               row("きょうも けさずに", "3 2 3 6 5 4 3", "6s 9s", 15), row("きみを まつ", "2 3 2 7, 1", "0e 8q", 16)])   # 歌の最後の音で曲が終わる
assert not SG.BAD, SG.BAD

# ================= 楽器（ピアノと空間系のシンセだけ） =================
SPC = lambda mix, size, pre, lc, wide: [{"type": "filter", "kind": "highpass", "freq": 250, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.15, "predelay": pre, "lowcut": lc}, {"type": "widen", "mix": wide}]
PR = S.track("ピアノ（右手）", "piano", volume=0.05, pan=0.08, reverb=0.32, humanTiming=0.4)
PRC = [S.track(f"ピアノ（右手の和音{i + 1}）", "piano", volume=0.04, pan=(0.12, 0.04, -0.04, -0.12)[i], reverb=0.32, humanTiming=0.3) for i in range(4)]
PL = S.track("ピアノ（左手）", "piano", volume=0.05, pan=-0.08, reverb=0.28, humanTiming=0.35)
PT = S.track("ピアノの歯車（いちばん高い所を短く）", "piano", volume=0.02, pan=0.3, reverb=0.4)
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx, **k)
FP = [NEW(f"音程が落ちるパッド{i + 1}", "kfbVelocityFallPad", -11, (-0.6, 0.6, 0.0)[i], SPC(0.55, 4.8, 40, 450, 0.95), humanTiming=0.0) for i in range(3)]
HZ = NEW("ぼやけたサインのプラック", "kfbHazySinePluck", -8, 0.2, SPC(0.5, 4.4, 30, 500, 0.9))
AIR = NEW("息の層", "kfbLiveAir", -15, 0.0, SPC(0.6, 5.2, 50, 600, 1.0))
FXT = lambda name, v, pn=0.0, rv=0.35: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.35), FXT("効果音の重ね2（逆回し・きらめき）", 0.045, -0.15, 0.4)])

def ev(tr, t, L, note, vel): tr.ev.append((t, L, f"{N(note) if isinstance(note, int) else note}:{L:g}%{max(1, min(127, int(vel)))}"))
def bpc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def lo(b, base=40): return base + ((bpc(S.chords[b]) - base) % 12)                 # 左手の根音（E2〜D#3）
def third(b): return 4 if "m" not in S.chords[b].replace("maj", "") else 3
# 左手の型（はねる16分は全体の swing16 がかける）
LH = {"hold": [(0, 0, 2.0, 1.0), (8, 7, 2.0, 0.8)],                                      # 根音と5度をのばす（静かな所）
      "walk": [(0, 0, 0.75, 1.0), (3, 7, 0.25, 0.6), (4, 12, 0.5, 0.75), (8, 7, 0.75, 0.85), (11, 12, 0.25, 0.55), (14, 16, 0.5, 0.65)],
      "roll": [(0, 0, 0.5, 1.0), (2, 7, 0.25, 0.6), (3, 12, 0.25, 0.65), (4, 16, 0.5, 0.7), (6, 19, 0.5, 0.6), (8, 12, 0.5, 0.8), (10, 7, 0.25, 0.6), (11, 12, 0.25, 0.6), (12, 14, 1.0, 0.7)],
      "pulse": [(0, 0, 0.5, 1.0), (3, 0, 0.25, 0.5), (6, 12, 0.5, 0.75), (8, 7, 0.5, 0.85), (11, 7, 0.25, 0.5), (14, 12, 0.5, 0.7)]}
def lh(b, kind, vel):
    r = lo(b)
    for st, iv, L, k in LH[kind]:
        n = r + iv if iv != 16 else r + 12 + third(b)
        if iv == 19: n = r + 19
        if iv == 14: n = r + 14
        ev(PL, b * 4 + st * 0.25, L, n, vel * k)
def rhc(b, pat, center, vel, L=None):
    va = sorted(voice(S.chords[b], center, 4)); i = 0
    while i < 16:
        if pat[i] in "Xxo":
            n = 1
            while i + n < 16 and pat[i + n] == "-": n += 1
            for j, tr in enumerate(PRC): ev(tr, b * 4 + i * 0.25, L or n * 0.25, va[j], vel * {"X": 1.15, "x": 1.0, "o": 0.6}[pat[i]] - 4 * j)
            i += n
        else: i += 1
def line(tr, t, s, oct=5, vel=70):
    toks = s.split(); marks = [("!" if x.endswith("!") else "?" if x.endswith("?") else "") for x in toks]
    out = KA.mel(" ".join(x.rstrip("!?") for x in toks), oct=oct).split(); tot = 0
    for x, m in zip(out, marks):
        nm, L = x.split(":")[0], float(x.split(":")[1]); tot += L
        if nm != "R": tr.ev.append((t, L, f"{nm}:{L:g}%{int(vel * (1.2 if m == '!' else 0.65 if m == '?' else 1))}"))
        t += L
    assert abs(tot - 4) < 0.01, (s, tot)
def gear(b, vel=40, dense=False):                                                       # 歯車: E7 と B6 を、16分の裏で短く「カチ、カチ」
    for st in ((1, 5, 9, 13) if not dense else (1, 3, 5, 7, 9, 11, 13, 15)):
        ev(PT, b * 4 + st * 0.25, 0.1, 100 if st % 4 == 1 else 95, vel + (6 if st in (1, 9) else 0))
def fpad(b, v=60): 
    va = sorted(voice(S.chords[b], 64, 3))
    for j, tr in enumerate(FP): ev(tr, b * 4, 4, va[j], v - 3 * j)
def hazy(b, beats=(0.5, 2.75), v=54):
    va = sorted(voice(S.chords[b], 79, 4))
    for bt, idx in zip(beats, (3, 1, 2)): ev(HZ, b * 4 + bt, 1.5, va[idx], v)
def air(b, v=48): ev(AIR, b * 4, 4, sorted(voice(S.chords[b], 72, 3))[-1], v)
# 歌のない所の旋律（ピアノの右手）。芯＝1拍め休み・2拍めの裏から16分4つ
HOOK = ["R:1.5 3:0.25 2:0.25 3:0.25 5:0.25 6:1 5:0.5", "R:1.5 3:0.25 2:0.25 3:0.25 6:0.25 5:0.75 3:0.25 2:0.5",
        "R:1.5 5:0.25 4:0.25 5:0.25 1':0.25 7:0.5 6:0.5 5:0.5", "R:1.5 6:0.25 5:0.25 6:0.25 2':0.25 1':1.5",
        "R:1.5 1':0.25 7:0.25 6:0.25 5:0.25 3:1 2:0.5", "R:1.5 3:0.25 2:0.25 1:0.25 7,:0.25 1:0.75 2:0.25 3:0.5",
        "R:1.5 6:0.25 5:0.25 4:0.25 3:0.25 2:0.5 3:0.5 4:0.5", "R:1.5 5:0.25 6:0.25 1':0.25 2':0.25 3':1.5!"]
INTRO = ["R:1.5 3:0.25 2:0.25 3:0.25 5:0.25 2:1.5", "R:4"]

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "A1":                                                     # 無音から右手だけ → 5小節めから左手をのばす → 10小節めから息の層
        if i == 0: line(PR, b * 4, INTRO[0], vel=42)                       # 2026-12-18 前奏の右手が大きく、次の和音で急に小さく聞こえた（-3.9dB）→ 弱くして和音を少し強く
        else: rhc(b, "x-------o-------" if i % 3 != 0 else "........x-------", 72, 54)
        if i >= 4: lh(b, "hold", 52)
        if i >= 9: air(b, 40)
        if i in (6, 12): hazy(b, (1.0,), 46)
        if last: FXB.add(b, 2, "riser", 2)
    elif n in ("サビ別1", "サビ別2"):                                   # 左手が歩き出す。和音は頭と3拍め。2回めは歯車も
        big = n == "サビ別2"
        lh(b, "walk" if not big else "roll", 66 if not big else 74)
        rhc(b, "x-----o-x-----o-" if not big else "X-----x-x---o-x-", 74, 58 if not big else 66)
        if i % 4 == 0: fpad(b, 56 if not big else 62)
        if i % 2 == 1: hazy(b, v=50)
        if big: gear(b, 34); air(b, 46)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("止まる1", "止まる2"):                                    # 余韻だけ（前の和音の響きと、きらめきの逆回し）
        FXB.add(b, 2, "rev", 2)
    elif n in ("サビ1", "サビ2"):                                        # のばす長い句の下で、和音を厚く。パッドとプラックが広げる
        big = n == "サビ2"
        lh(b, "roll", 70 if not big else 80)
        rhc(b, "X-------x-----o-" if not big else "X---o-x-X---o-x-", 76, 64 if not big else 74)
        fpad(b, 60 if not big else 68)
        hazy(b, (0.5, 2.75) if not big else (0.5, 1.75, 2.75), 54 if not big else 60)
        air(b, 50 if not big else 56)
        if big: gear(b, 38, dense=(i % 2 == 1))
        if i == 0: FXB.add(b, 0, "impact", 2)
        if big and last: FXB.add(b, 2, "rev", 2)
    elif n == "にせ":                                                   # 上がりかけて、静かに落とす
        vv = (60, 66, 72, 40)[i]
        lh(b, "pulse" if i < 3 else "hold", vv); rhc(b, "x.x.x.x.x.x.x.x." if i < 3 else "x---------------", 70, vv - 6, 0.2 if i < 3 else None)
        if i < 3: gear(b, 30 + 6 * i, dense=True)
        if i == 1: FXB.add(b, 0, "riser", 2)
        if i == 3: FXB.add(b, 0, "down", 2); fpad(b, 50)
    elif n == "B":                                                      # 休みから入る歌の下で、左手は少なく。3小節ごとにプラック
        lh(b, "hold" if i % 3 != 2 else "pulse", 56)
        rhc(b, "....x-----..o---", 70, 48)
        if i % 3 == 2: hazy(b, (1.0, 3.0), 48)
        if i in (0, 6): fpad(b, 50)
        air(b, 42)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "フック":                                                  # ピアノの旋律と歯車
        line(PR, b * 4, HOOK[i], vel=76); lh(b, "walk", 66); gear(b, 40, dense=i >= 4)
        rhc(b, "x.......o.......", 64, 44)
        if i % 4 == 0: fpad(b, 56); FXB.add(b, 0, "impact", 2)
        hazy(b, (2.75,), 48)
        if last: FXB.add(b, 2, "down", 2)
    elif n == "新しい歌":                                                # 4小節で1句。息の層が少しずつ広がる。後半から左手が転がる
        lh(b, "hold" if i < 8 else "walk", 56 + i)
        rhc(b, "x-----o-......x-" if i < 8 else "x-----o-x-----o-", 72, 48 + i)
        air(b, 40 + i)
        if i % 4 == 0: fpad(b, 50 + i)
        if i >= 8: hazy(b, v=50)
        if i >= 12: gear(b, 30 + 2 * (i - 12))
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ドロップ":                                                # 歌なし: ピアノの和音を細かく、旋律の芯をもう一度
        line(PR, b * 4, HOOK[(0, 2, 4, 7)[i]], vel=82); lh(b, "roll", 76)
        rhc(b, "x.xo.x.xo.x.xo.x", 70, 60, 0.18); gear(b, 42, dense=True); fpad(b, 62); air(b, 54)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: FXB.add(b, 2, "down", 2)
    elif n == "A2":                                                     # はじめの歌にもどる。右手と左手だけ → 最後の歌の音で切る
        lh(b, "hold", 52 - 2 * i); rhc(b, "x-------o-------", 72, 46)
        if i in (0, 4): fpad(b, 48)
        if i < 4: air(b, 40)
FXB.write()

# 楽器の表情（2026-12-17 決まり）: ピアノは強さの上下と、短い音・つなぐ音。パッドはふくらませて入り、プラックは小さくしていく
mark(PR, chain(RUN_LEGATO, LONG_DIM))
for tr in PRC: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.2 else "")
mark(PL, lambda e: ">" if e["L"] >= 1.5 else "_" if e["L"] <= 0.25 else "")
mark(PT, lambda e: "'")
for tr in FP + [AIR]: mark(tr, lambda e: "<")
mark(HZ, lambda e: ">")
S.fade_out = 0
S.desc = ("仮: NIKKE のマクスウェルの曲（名前・ゲームの言葉は歌詞に入れない）。重音テト（声3重）とピアノ・空間系シンセだけの曲（94・ホ長調・約4分20秒）。"
          "真夜中の工房で、仲間の武器を一人で直している子の歌。無音からピアノの右手だけで始まり、歌の最後の音で切れて終わる。"
          "ピアノのいちばん高い所を短く弾く「歯車」。形はくじ（種 121751）")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, TETO_VOICES
path = _sys.argv[1]
if VOCAL:                                                                # 調声（この曲用）: やわらかく話すように。サビの長い音は後ろでゆらし、2回めのサビだけ頭を強く
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        same = x["prev"] is not None and x["midi"] == x["prev"]
        if k == "chorus":
            if x["head"] and L_ >= 0.5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("verse", "pre", "outro"):
            if same and L_ <= 0.25: mk += "?"
            if x["tail"] and L_ >= 0.75: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 8, "chorus": 12, "outro": 4, "build": 0, "drop": 0, "break": 0},
                 scoop=0.1, slash=0.3, vib_min_beats=1.0, vib_start=0.5, auto=0.35, breaths=0.0, head_fade=0.06)
    base = {"verse": -0.1, "pre": -0.04, "chorus": 0.08, "outro": -0.16}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.06 if n_ == "サビ2" else 0)
            dyn += [[st, bs - 0.04], [st + 3, bs + 0.04], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("サビ2", 0, 8, KA)], steps=2, vol=0.18)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # 声の3つ重ね: 真ん中＝クリア（本線）・左＝ウィスパー・右＝キュート。ビブラートの速さはそろえ（うねり防止）、重ねは浅く。B・A2 は重ねを少し引っこめる
    main = js["vocals"][0]; new = []
    main["volume"] = 0.72; main["pan"] = 0.0; main["reverb"] = 0.26
    rng = {n_: (b0 * S.beats, (b0 + L_) * S.beats, k_) for n_, b0, L_, k_ in S.scenes}
    def lay_dyn(d0):
        out = []
        for t_, g_ in d0:
            k_ = next((k for a_, b_, k in rng.values() if a_ <= t_ < b_), "")
            out.append([t_, round(g_ + (-0.15 if k_ in ("outro",) else 0.05 if k_ == "chorus" else 0.0), 3)])
        return out
    for v_, vol_, pan_, hp_ in (("whisper", 0.56, -0.32, 0.8), ("cute", 0.5, 0.32, 1.0)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_]))
        lay.update({"volume": vol_, "pan": pan_, "vibratoRate": main["vibratoRate"], "vibrato": 22, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.3,
                    "scoop": 0.08, "dynamics": lay_dyn(main["dynamics"])}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]
    js["vocalDouble"] = [{"from": a_, "to": b_, "amount": 0.1} for a_, b_, k_ in rng.values() if k_ == "chorus"]
    save(path, js)
js = load(path)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.3; js["grooveFeel"] = "laidback"; js["human"] = 0.4
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("instrument") not in ("kick", "snare", "hihat", "crash", "tom") and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
