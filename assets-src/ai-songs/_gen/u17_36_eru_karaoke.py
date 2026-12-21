#!/usr/bin/env python3
# U17-36「ソロ・ステージ」（仮）（もとの曲名「ひとりカラオケの夜」・2026-12-21 カタカナに変更）— える姉さんの曲 20（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「順番にあと10曲…辞書と夜明けで別別に似た曲を5曲ずつ…」→ 辞書に似た曲の5曲め
# 物語: 仕事の帰りにひとりでふらり。小さな部屋とふたつのマイク。となりの部屋から手びょうし、わたしも負けずに音をあげる。
#   いつもはだれかの話を聞いてうなずくばかりのこの声を、今日はぜんぶわたしのために使う。「こほん、聞こえてますか。今日も一日おつかれさま。
#   次の歌はわたしにささげます」。点数は七十八点、ゆれる声はまだ不安定、それでもいい、わたしの声だ。静かになった部屋で、あの歌の最後の一行を
#   ふるえる声で歌いきって、少し泣いた。でも少し軽くなれた。あしたもまたがんばれそう。
# 辞書に似せる所: 編成（主役のシンセ modernLead・左右のクリーンギター・指弾きのベース・素直な生ドラム Naked・ピアノ）・9th の響き・シンプルさ
# 辞書と変える所: ト長調・144 の速さ・前のめりの8ビート（静かな場面はあと乗りのハーフ）・始まりはスティックのカウント4つ・
#   間奏はクリーンのリードギターのソロ12小節・静けさに Cm6（借りてきた和音）・終わりはバンドのジャーンで響かせて止まる
# 形の骨組みはくじ（tools/vt3/form_dice.py 種1401 --skeleton）を短くした。終わり方は、ほかの曲と同じにならないよう決めなおした
# 旋律の芯: 1小節の短い句をたたみかける（マイクを にぎれ／こえを だせ）。崩し: 4小節のばす長い句（サビ1・B）・小節のまん中から入る（サビ2・静か）
# 上がる音（キュイーン）は使わない。声: クリア（1曲通して1種類）
# 使い方: VB_VOCAL=1 python3 assets-src/ai-songs/_gen/u17_36_eru_karaoke.py 出力.json
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, random as _rnd
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 144

S = Song("99", "u17-36-eru-karaoke", "ひとりカラオケの夜（仮）", "Solo Karaoke Night", BPM, 4, "G", "major", "眠れない辞書のバンド（144・ト長調・前のめりの8ビート）")
NT.setup(S); S.flags += " --piano salamander --glue light"            # まとめのコンプ（この曲だけ。ロックのまとまり・点数 7.44→7.95 の試し）
KA = Key("G", "major")
CH_S = ["Cmaj9", "D6", "Bm7", "Em9", "Am9", "D7sus4", "Gmaj9", "G7"]
CHS = [("カウント", "intro", ["Gmaj9"]),
       ("サビ0", "chorus", ["Em9", "Cmaj9", "D6", "Bm7", "Em9", "Cmaj9", "Am9", "D7sus4"]),
       ("A倍", "verse", ["Gmaj9", "D/F#", "Em9", "Cmaj9"] * 3),
       ("ドロップ", "drop", ["Cmaj9", "D6", "Bm7", "Em9", "Am9", "D7sus4"]),
       ("A", "verse", ["Gmaj9", "Bm7", "Cmaj9", "D6", "Gmaj9", "Bm7", "Am9", "D7sus4"]),
       ("サビ1", "chorus", ["Cmaj9", "D6", "Bm7", "Em9", "Am9", "D7sus4", "Gmaj9", "G7", "Cmaj9", "D6", "Gmaj9", "D7sus4"]),
       ("ソロ", "drop", ["Em9", "Cmaj9", "D6", "Bm7"] * 3),
       ("語り", "verse", ["Am9", "Am9", "D6", "D6", "Gmaj9", "Gmaj9", "Em9", "Em9", "Cmaj9", "Cmaj9", "D7sus4", "D7"]),
       ("サビ2", "chorus", CH_S),
       ("ドロップ2", "drop", ["Cmaj9", "D6", "Bm7", "Em9", "Am9", "D7sus4"]),
       ("A2", "verse", ["Gmaj9", "D/F#", "Em9", "Cmaj9", "Gmaj9", "D/F#", "Am9", "D7sus4"]),
       ("B", "pre", ["Am9", "Am9", "Bm7", "Bm7", "Cmaj9", "Cmaj9", "D7sus4", "D7"]),
       ("にせ", "build", ["Em9", "Em9", "Cmaj9", "Cmaj9", "Am9", "Am9", "D7sus4", "D7sus4"]),
       ("静か", "bridge", ["Cmaj9", "D6", "Bm7", "Em9", "Am9", "Bm7", "Cmaj9", "D6", "Gmaj9", "G/B", "Cmaj9", "Cm6", "Gmaj9", "D7sus4", "Gmaj9", "D7sus4"]),
       ("ラスサビ", "chorus", CH_S + ["Cmaj9", "D6", "Bm7", "Em9", "Am9", "D7sus4", "Gmaj9", "Gmaj9"]),
       ("終わり", "outro", ["Cmaj9", "D6", "Gmaj9", "Gmaj9"])]
SC = [c[0] for c in CHS]
for n_, k_, c_ in CHS: S.scene(n_, len(c_), k_, c_)
assert S.nb == 145, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝G4。テトの音域 A3〜F#5 → この調では 2,〜7） =================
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
                nx = groups[gi + 1][0][0]; end = nx if nx - x <= 4 else x + 2 * u
            else: end = max(hold, x + 1)
            pat[x] = "x"
            for q in range(x + 1, min(end, 16)): pat[q] = "-"
    return ("".join(pat), deg, kana)

# サビ0（別の和音）: 1小節の短い句をたたみかける（芯）
S0 = [row("マイクを にぎれ", "5 5 6 5 3 2 3", "0e 8e"), row("こえを だせ", "3 3 5 6 5", "0e 8e"), row("だれも いない", "6 6 5 3 2 3", "0e 8e"),
      row("わたしの へや", "5 5 3 2 3 2", "0e 8e"), row("おもいきり", "5 6 5 3 2", "0e"), row("うたえ うたえ", "3 5 6 3 5 6", "0e 8e"),
      row("こころの そこまで", "1' 7 6 5 6 5 3 2", "0e 8e"), row("ひびかせて", "2 3 5 6 5", "0e")]
SG.sing("サビ0", S0)
# A（倍の速さ）: 2小節の句
SG.sing("A倍", [row("しごとの かえりに", "3 3 5 5 6 5 3 2", "0e 8e"), row("ひとりで ふらり", "3 2 1 2 3 2 6,", "0e 8e"),
                row("ちいさな へやと", "3 3 5 5 6 5 3", "0e 8e"), row("ふたつの マイク", "3 2 3 5 6 5 3", "0e 8e"),
                row("となりの へやから", "3 3 5 5 6 5 3 2", "0e 8e"), row("てびょうし きこえる", "3 3 2 1 2 3 2 3", "0e 8e"),
                row("わたしも まけずに", "3 3 5 5 6 5 3 2", "0e 8e"), row("おとを あげる", "3 5 6 5 3 2", "0e 8e"),
                row("リモコンで えらぶ", "3 3 5 5 6 5 3 2", "0e 10e"), row("むかしの うた", "3 2 1 2 3 2", "0e 8e"),
                row("こどもの ころの", "3 3 5 5 6 5 3", "0e 8e"), row("すきな うた", "5 6 1' 6 5", "0e 8e")])
# A: 休みから入って最後をのばす
SG.sing("A", [row("いつもは", "3 3 5 6", "4e"), row("だれかの", "6 5 3 2", "4e"), row("はなしを", "3 3 5 6", "4e"), row("きいて", "6 5 6", "4e", 16),
              row("うなずく", "3 3 5 6", "4e"), row("ばかりの", "6 5 3 2", "4e"), row("この こえを", "1' 7 6 5 3", "4e 8e"), R_])
# サビ1: 4小節のばす長い句
SG.sing("サビ1", [row("きょうは", "3 5 6", "0q"), row("ぜんぶ", "7 6 5", "0q"), R_, R_,
                 row("わたしの", "3 5 6 1'", "0q"), row("ために", "1' 6 5", "0q"), R_, R_,
                 row("つかう", "3 5 6", "0q"), row("ことに", "6 5 6", "0q"), row("した", "5 1", "0q", 16), R_])
# 語り: 4小節のばす長い句（マイクに向かって話すように）
SG.sing("語り", [row("こほん", "2 2 1", "0e"), row("きこえて ますか", "3 3 2 1 2 3 2", "0e 8e"), R_, R_,
                row("きょうも いちにち", "5 5 6 5 3 2 1", "0e 6e"), row("おつかれさま", "2 3 5 6 5 3", "0e"), R_, R_,
                row("つぎの うたは", "3 3 5 6 5 3", "0e 8e"), row("わたしに ささげます", "3 5 6 5 3 2 3 2 1", "0e 8s"), R_, R_])
# サビ2: 小節のまん中から入る
S2 = [row("マイクを", "5 5 6 5", "8e"), row("にぎれ こえを だせ", "6 5 3 3 5 6 5 3", "0e 6e 12e"),
      row("だれも いない", "5 5 6 5 3 2", "8s 11s"), row("わたしの へや", "3 2 3 5 6 5", "0e 8e"),
      row("おもいきり", "1' 1' 7 6 5", "8s"), row("うたえ うたえ", "5 6 1' 5 6 1'", "0e 8e"),
      row("こころの", "3 5 6 5", "8e"), row("そこまで ひびかせて", "3 2 3 5 6 5 4 3 2", "0e 8s")]
SG.sing("サビ2", S2)
# A2: 低い音から6度以上跳ぶ
SG.sing("A2", [row("てんすうは", "5, 3 3 2 3", "0e"), row("ななじゅう はちてん", "2 2 3 2 1 2 3 2", "0e 8e"),
               row("ゆれる こえは", "5, 3 3 2 3 5", "0e 8e"), row("まだ ふあんてい", "6 5 3 2 3 2 3", "0e 6e"),
               row("それでも いいの", "5, 3 3 2 3 5 6", "0e 8e"), R_, row("わたしの こえだ", "1 3 3 2 1 2 3", "0e 8e"), R_])
# B: 4小節のばす長い句
SG.sing("B", [row("すこし", "1 2 3", "0q"), row("かすれた", "3 5 6 5", "0q"), R_, R_, row("わたしの", "3 5 6 1'", "0q"), row("こえが", "1' 6 5", "0q"), row("すき", "5 1'", "0q", 16), R_])
# 静か: 小節のまん中から入る（ピアノとギターだけ）
SG.sing("静か", [row("しずかに", "3 3 5 6", "8e"), row("なる へやの なかで", "6 5 3 2 3 5 6 5", "0e 4e 10e"),
                row("あの うたの", "3 3 5 3 2", "8e 12s"), row("さいごの いちぎょう", "3 2 3 5 6 5 3 2", "0e 8e"),
                row("ふるえる", "1' 7 6 5", "8e"), row("こえで うたいきり", "6 5 3 2 3 5 6 5", "0e 6e"),
                row("すこし", "3 5 6", "8e"), row("ないた", "6 5 6", "0q", 16),
                row("でも すこ", "3 3 5 6", "8e 12s"), row("し かるく なれた", "5 3 2 3 5 6 5", "0e 2e 8e"),
                row("あしたも", "3 5 6 5", "8e"), row("また", "1 1", "0q", 16),
                row("がんばれ", "3 5 6 5", "8e"), row("そう", "1' 5", "0q", 16), R_, R_])
# ラスサビ: サビ2 ＋ あしたの わたしに
SG.sing("ラスサビ", S2 + [row("あしたの", "5 5 6 5", "8e"), row("わたしに", "6 5 3 5", "0e"), row("とどく", "5 6 5", "8e"), row("ように", "3 2 3", "0q", 16),
                         row("きょうの", "1' 7 6", "8e"), row("わたしの", "5 6 1' 5", "0e"), row("いちばんの", "3 5 6 5 3", "8s"), row("こえ", "2 1", "0q", 16)])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
LEAD = NT.lead(S, lp=4800, bright=0.0).a                 # 主役は modernLead だけ（重ねのパルスは使わない。辞書の家族の曲と音色を分ける）
GLEAD = S.track("リードギター（クリーン）", "guitar", volume=0.11, pan=0.1, amp="crystal", chorus=0, reverb=0.3, humanPitch=0, sustain=2.0, release=0.5,
                fx=[{"type": "filter", "kind": "highpass", "freq": 160, "q": 0.7}, {"type": "pingpong", "beats": 0.75, "mix": 0.12, "feedback": 0.25}])
BASS = NT.bass(S)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.2, pan=(-0.08, 0.0, 0.08)[i], reverb=0.35, sustain=1.5) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.2, pan=-0.04, reverb=0.35, sustain=1.6)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 3601), G2.Strummer(GR, S, 3602)
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def low(b, lo): return lo + ((bass_pc(S.chords[b]) - lo) % 12)
def bl(b, pat, lo=31):
    ch = S.chords[b]; r = low(b, lo); nx = low(min(b + 1, S.nb - 1), lo); fifth = r + 12 if "/" in ch else r + 7
    pit = {"x": r, "o": r + 12, "f": fifth, "a": fifth if nx == r else nx - 1}
    BASS.bar(b, grid("".join("X" if c in "XOFA" else "x" if c in "xofa" else c for c in pat), lambda i: pit[pat[i].lower()]))
def mv(line, key=KA, oct=4, vel=72):
    toks = line.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = key.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); assert len(out) == len(toks), line
    assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 0.01, line
    return " ".join(t if t.startswith("R") else f"{t}%{min(120, vel + 30) if m == '!' else max(30, vel - 26) if m == '?' else vel}" for t, m in zip(out, marks))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b])
    try: return G2.open_shape(c)
    except AssertionError: return G2.low_shape(c, with_third=True)
def clean(b, pat, fe=8, st=None): (st or SL).bar(b, pat, sh_open(b), feel=fe)
ARP = ("0-3-1-4-2-3-1-4-", "0---2-4-3---1-3-", "1-0-4-2-3---2-1-", "0-3-4-1---2-3---")      # 跳ぶ・戻る分散和音（なぞるだけにしない）
def arp(b, k, st=None): (st or SR).arp(b, ARP[k % 4], sh_open(b))
def pn(tr, b, items):
    out = []; pos = 0
    for i, L, nm_, v in items:
        assert i >= pos and i + L <= 16, items
        if i > pos: out.append(f"R:{(i - pos) * 0.25:g}")
        out.append(f"{nm_}:{L * 0.25:g}%{v}"); pos = i + L
    if pos < 16: out.append(f"R:{(16 - pos) * 0.25:g}")
    tr.bar(b, " ".join(out))
def piano(b, rs=((0, 8), (8, 8)), v=56, center=66):
    n, i, L, kind = S.scene_of(b); ph = i % 4; va = sorted(voice(S.chords[b], center, 3))
    arc = (3, 6, 5, 2)[ph] + (4 if i == 0 else 0)
    for j in range(3):
        pn(KR[j], b, [(i_, L_, N(va[j]), max(30, min(110, v + arc - 7 * k + (-6, -3, 4)[j] + (5 if k == 0 and i_ == 0 else 0)))) for k, (i_, L_) in enumerate(rs)])
    r = low(b, 43); pn(KL, b, [(0, 8, N(r), max(30, min(110, v + arc + 8))), (8, 8, N(r + 7), max(30, min(110, v + arc - 6)))])
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
# 間奏: クリーンのリードギターのソロ（12小節）
SOLO = ["3:0.5 5:0.5 6:1 5:0.5 3:0.5 2:1", "3:0.5 5:0.5 6:1 1':1 5:1", "6:0.5 5:0.5 3:0.5 2:0.5 2:1 3:1", "3:1 2:0.5 3:0.5 6,:2",
        "6:0.5 1':0.5 2':1 1':0.5 7:0.5 5:1", "5:0.5 7:0.5 1':1 7:0.5 5:0.5 3:1", "6:0.75 5:0.25 3:0.5 2:0.5 3:1 5:1", "6:0.5 5:0.5 3:1 2:2",
        "3:0.25 5:0.25 6:0.25 5:0.25 3:0.5 2:0.5 3:1 5:1", "3:0.5 5:0.5 1':1 2':1 5:1", "2':0.5 1':0.5 6:1 5:0.5 6:0.5 2':1", "3':1 2':1 1':0.5 7:0.5 6:1"]
# 主役のシンセのフック（ドロップ）: 1小節の短い句をたたみかける
HK = ["5:0.5 5:0.5 6:0.5 5:0.5 3:1 R:1", "3:0.5 3:0.5 5:0.5 6:0.5 5:1 R:1", "6:0.5 6:0.5 5:0.5 3:0.5 2:1 R:1", "5:0.5 5:0.5 3:0.5 2:0.5 3:2", "5:0.5 6:0.5 5:0.5 3:0.5 2:1 R:1", "2:0.5 3:0.5 5:0.5 6:0.5 5:2"]
def hook(b, k, vel=74): LEAD.bar(b, mv(HK[k % 6], KA, 5, vel))
# ドラム（素直な生ドラム）: 前のめりの8ビート（サビ・A倍）、あと乗りのハーフ（A・語り・静か）
KD = ("X...X.x.X...X.x.", "X...X.x.X.x.X...", "X.x.X...X...X.x.", "X...X.x.X..xX...")
SD = ("....X.......X...", "....X.......X..o", "....X.......X...", "....X..o....X.XX")
HD = ("xXxXxXxXxXxXxXxX", "xXxXxXxXxXxXxXxO", "xXxXxXxXxXxXxXxX", "xXxXxOxXxXxXxXxX")
KH = ("X.........X.....", "X.......X.x.....", "X.........X...x.", "X.....x...X.....")
SH = ("........X.......", "........X.....o.", "........X.......", "........X..o....")
HH = ("x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.xOx.", "x.x.x.x.x.x.x.x.", "x.x.xOx.x.x.x.x.")
RB = ("r.r.R.r.r.r.R.r.", "r.r.R.r.r.rrR.r.")
FILLS = [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.........", t="........1.2.3.4.", c=NO),
         dict(k="X.....x.X.......", s="....X...o.o.X.XX", h="x.x.x.x.x.......", t=NO, c=NO),
         dict(k="X.......X..X....", s="....X.......X...", h="x.x.x.x.........", t="..........1.2233", c=NO),
         dict(k="X.......X.......", s="....X.....X.X.X.", h="x.x.x.x.x.......", t="..............44", c=NO)]
BB = ("X-x-x-x-X-x-x-x-", "X-x-x-x-X-x-o-x-", "X-x-x-o-X-x-x-x-", "X-x-x-x-X-o-x-a-")      # 指弾きのベース（前のめりの8分）
BH = ("X-------x-----o-", "X-------x-o-----", "X-----o-x-------", "X-------x---o-a-")      # ハーフ
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "カウント":                                            # 始まり: スティックのカウント4つ（ハットを強く4つ）
        put_bar(D, b, dict(k=NO, s=NO, h="X...X...X...X...", t=NO, c=NO))
    elif n in ("サビ0", "サビ2", "ラスサビ"):                      # サビ: 前のめりの8ビート。サビ2 はライド、ラスサビはライドとハット
        big = n == "ラスサビ"; ride = n in ("サビ2", "ラスサビ")
        put_bar(D, b, dict(k=KD[i % 4], s=SD[i % 4], h=HD[i % 4] if not (ride and not big) else NO, t=NO, c=RB[i % 2] if ride else NO))
        bl(b, BB[i % 4]); piano(b, ((0, 8), (8, 8)), 60 + (4 if big else 0))
        clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16); arp(b, i)
        if i == 0 or i == 8: CRASH(b)
        if last and n != "ラスサビ": put_bar(D, b, FILLS[(1, 2)[("サビ0", "サビ2").index(n)]])
        if last and n == "ラスサビ": put_bar(D, b, FILLS[2])
    elif n == "A倍":                                               # A（倍の速さ）: 前のめりの8ビート、左のギターは8分のダウン
        put_bar(D, b, dict(k=KD[i % 4], s=SD[i % 4], h="x.x.x.x.x.x.x.x.", t=NO, c=("c" + "." * 15) if i in (0, 8) else NO))
        bl(b, BB[i % 4]); clean(b, "D-D-D-D-D-D-D-D-", fe=16); piano(b, ((0, 4), (8, 4)), 54)
        if i in (3, 7): put_bar(D, b, dict(k="X...X.x.X.......", s="....X.......X.XX", h="x.x.x.x.x.x.....", t=NO, c=NO))
        if last: put_bar(D, b, FILLS[0])
    elif n in ("ドロップ", "ドロップ2"):                            # ドロップ（歌なし）: 主役のシンセのフック、前のめりの8ビート
        put_bar(D, b, dict(k=KD[i % 4], s=SD[i % 4], h=HD[i % 4], t=NO, c=("c" + "." * 15) if i == 0 else NO)); bl(b, BB[i % 4])
        clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16); arp(b, i); piano(b, ((0, 8), (8, 8)), 54); hook(b, i, 78)
        if last: put_bar(D, b, FILLS[3])
    elif n in ("A", "A2", "語り"):                                  # A・語り: あと乗りのハーフ、右のギターの分散和音、ピアノ。A2 は左の短い「チャッ」
        put_bar(D, b, dict(k=KH[i % 4], s=SH[i % 4], h=HH[i % 4], t=NO, c=("c" + "." * 15) if i == 0 else NO)); bl(b, BH[i % 4]); arp(b, i)
        piano(b, ((0, 8), (8, 8)), 52)
        if n == "A2": clean(b, "....D-......D-..", st=SL)
        if last: put_bar(D, b, FILLS[1])
    elif n == "サビ1":                                             # サビ1（4小節の長い句）: ハーフ、ギターはのばす、ピアノ
        put_bar(D, b, dict(k=KH[i % 4], s=SH[i % 4], h=HH[i % 4], t=NO, c=("c" + "." * 15) if i % 4 == 0 else NO))
        bl(b, BH[i % 4]); clean(b, "D-------D-------"); arp(b, i); piano(b, ((0, 16),), 60)
        if i % 4 == 3 and i < 11: hook(b, i // 4, 70)
        if last: put_bar(D, b, FILLS[0])
    elif n == "ソロ":                                              # ソロ: クリーンのリードギター、前のめりの8ビート
        GLEAD.bar(b, mv(SOLO[i], KA, 4, 80 + (i % 4) * 2))
        put_bar(D, b, dict(k=KD[i % 4], s=SD[i % 4], h=HD[i % 4], t=NO, c=("c" + "." * 15) if i in (0, 4, 8) else NO)); bl(b, BB[i % 4])
        clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16); piano(b, ((0, 8), (8, 8)), 54)
        if last: put_bar(D, b, FILLS[2])
    elif n == "B":                                                 # B: ライドで刻んで、だんだん厚く
        put_bar(D, b, dict(k=KH[i % 4] if i < 4 else KD[i % 4], s=SH[i % 4] if i < 4 else SD[i % 4], h=NO, t=NO, c=RB[i % 2])); bl(b, BB[i % 4])
        clean(b, ("D-d-D-d-D-dud-d-", "D-d-D-dud-D-d-du")[i % 2], fe=16); arp(b, i); piano(b, ((0, 8), (8, 8)), 56 + i * 2)
        if last: put_bar(D, b, FILLS[0])
    elif n == "にせ":                                              # にせの立ち上げ: スネアが4分→8分→16分で上げて、最後の小節は全員止まる（静かな場面へ）
        sn = ("x...x...x...x...", "x...x...x...x...", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.xxxxxxxx", "xxxxxxxxxxxxxxxx", "xxxxxxxxXXXXXXXX", "X...............")[i]
        put_bar(D, b, dict(k="X...X...X...X..." if i < 7 else "X...............", s=sn, h=NO, t=NO, c=NO))
        bl(b, "x-x-x-x-x-x-x-x-" if i < 7 else "X---------------"); clean(b, "D-D-D-D-D-D-D-D-" if i < 7 else "D---------------", fe=16)
        piano(b, ((0, 4), (4, 4), (8, 4), (12, 4)) if i < 7 else ((0, 16),), 52 + i * 3)
    elif n == "静か":                                              # 静か: ドラムとベースなし。ピアノと右のギターの分散和音だけ（Cm6 は借りてきた和音）
        arp(b, i); piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 56)
        if i >= 12: bl(b, "X-------x-------"); put_bar(D, b, dict(k="X.......X.......", s="............x...", h="x...x...x...x...", t=NO, c=NO))
        if last: put_bar(D, b, FILLS[3])
    elif n == "終わり":                                            # 終わり: バンドのジャーンで響かせて止まる（ドラムのロールとシンバル）
        if i < 2: put_bar(D, b, dict(k=KD[i % 4], s=SD[i % 4], h=HD[i % 4], t=NO, c=NO)); bl(b, BB[i % 4]); clean(b, "D-d-D-dud-D-d-du", fe=16); piano(b, ((0, 8), (8, 8)), 60); GLEAD.bar(b, mv(SOLO[(10, 11)[i]], KA, 4, 80))
        elif i == 2: put_bar(D, b, dict(k="X...............", s="xxxxxxxxxxxxxxxx", h=NO, t="........1.2.3.4.", c="c" + "." * 15)); bl(b, "X---------------"); clean(b, "D---------------"); piano(b, ((0, 16),), 64)
        else: put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c" + "." * 15)); bl(b, "X---------------"); clean(b, "D---------------"); piano(b, ((0, 16),), 60)
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（どの楽器も打ち込んだまま鳴らさない）
mark(GLEAD, chain(RUN_LEGATO, LONG_DIM))
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.5 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
S.fade_out = 0
S.desc = ("仮: える姉さんの曲 20（名前は歌詞に入れない）。眠れない辞書のバンド（144・ト長調・前のめりの8ビート・約4分2秒）。重音テト（クリア）。"
          "仕事帰りのひとりカラオケ。スティックのカウントで始まり、クリーンのリードギターのソロ、バンドのジャーンで終わる。")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends
path = _sys.argv[1]
js = load(path)
def _vel_safe(st, js):
    for s_, tr in enumerate(st.tr):
        want = [v for _, v in sorted(st.vel[s_], key=lambda x: x[0])]
        for p_ in js["parts"]:
            if p_.get("role") != tr.role or not want: continue
            nn = [t for t in p_["notes"].split() if not t.startswith("R") and "%" not in t]
            if len(nn) != len(want): print(f"  強さを付けなかった弦: {tr.role}（{len(nn)} 音 / {len(want)}）"); continue
            out, k = [], 0
            for t in p_["notes"].split():
                if t.startswith("R") or "%" in t: out.append(t); continue
                out.append(f"{t}%{want[k]}"); k += 1
            p_["notes"] = " ".join(out)
for _st in (SL, SR): _vel_safe(_st, js)
for s_ in js.get("sections", []): s_["from"] = "none"
save(path, js)
if VOCAL:
    backing(path, 0.9)
    def tune(x):                                                       # 調声（この曲用）: サビの頭を強く・跳ぶ所でしゃくる・のばす音だけゆらす。ありがとうと B はそっと
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if x["scene"] in ("静か", "語り"): mk += "?"
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "pre"):
            if L_ >= 1.5 or (k == "pre" and L_ >= 1): mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 10, "chorus": 14, "bridge": 6, "outro": 4, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.15, slash=0.4, vib_min_beats=1.0, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "pre": 0.02, "chorus": 0.12, "bridge": -0.16}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.06 if n_ == "ラスサビ" else -0.04 if n_ == "サビ1" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    main = js["vocals"][0]; main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.18
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0; js["grooveFeel"] = "pushed"; js["human"] = 0.45; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
