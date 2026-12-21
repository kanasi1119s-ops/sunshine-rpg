#!/usr/bin/env python3
# U17-28「スタンディングオベーション」（仮）— える姉さんの曲 12・応援ソング 1（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-21）
# 人間「順番にあと10曲作ってください。辞書と夜明けで別別に似た曲を5曲ずつ作りましょ。許可は必要ないので完成まで進めてください。
#        中で姉さん応援ソングを4曲お願いします。」→ 辞書に似た曲の1曲め（応援ソング）
# 物語: 朝いちばんに明かりをつけて、だれより早く窓をあける人。小さなため息はかばんの底。みんなの名前を覚えていて、困り顔にはすぐ気づく。
#   自分のことはいつも後回し。だれもたたかない手のひらを、今わたしが鳴らす。「今日のいちばんはあなた」。がんばれとは言わない（もう十分）。
#   ありがとう。ときどき泣いていい。最後は「みんなで」鳴らす。いちばん光る星の名前は、あなたの名前。
# 辞書に似せる所（u15_02_0302a.py 眠れない辞書）: 編成（主役のシンセ modernLead・左右のクリーンギター・指弾きのベース・素直な生ドラム Naked・
#   目立たないピアノ Salamander）・変ホ長調・100 に近いテンポ（112）・シンプルさ・主役のシンセのフックが歌のない所で鳴る
# 辞書と変える所: 始まりはギターの分散和音2小節だけ → すぐ歌・まっすぐ8分（はねない）・サビは 3・3・2 のノリ・ラスサビの前に静かな B・
#   終わりは主役のシンセのフックが残って、ギターの和音で止まる。サビの終わりに Dbmaj7（bVII）
# 形の骨組みはくじ（tools/vt3/form_dice.py 種1301 → 1302 --skeleton）: 長いA（同じ音を連打してから跳ぶ）→ 倍の速さの A → ドロップ（歌なし）→
#   サビ → 立ち上げ → サビ → 新しい場面（ありがとう）→ サビ（4小節のばす長い句）→ にせの立ち上げ → B（静か）→ ラスサビ
# 旋律の芯（くじ）: 裏・裏・表の3音を同じ高さで（だ…れ・も）。崩し: 句の長さを 3・3・2 にする（A倍）・裏から入って4度をのばしてから解く・
#   いちばん高い音（F5）を、曲の中で1回だけ（A倍の「かけたい」）
# この曲だけのもの: 「ありがとう」の4小節は、ピアノとギターだけで歌が裸になる・シンセのブラスが拍手のかわりの応援（サビの合いの手・ドロップ・ラスサビ）。上がる音（キュイーン）は使わない
# 声: クリア（1曲通して1種類）
# 使い方: VB_VOCAL=1 python3 assets-src/ai-songs/_gen/u17_28_eru_ovation.py 出力.json
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, random as _rnd
from expr_lib import mark, chain, LONG_DIM, SWELL_IN, RUN_LEGATO
VOCAL = _os.environ.get("VB_VOCAL") == "1"
BPM = 112

S = Song("99", "u17-28-eru-ovation", "スタンディングオベーション（仮）", "Standing Ovation", BPM, 4, "Eb", "major", "眠れない辞書のバンド（112・変ホ長調・まっすぐ8分）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("Eb", "major")
CH_S = ["Abmaj9", "Bb6", "Gm7", "Cm9", "Fm9", "Bb7sus4", "Ebmaj9", "Eb/G", "Abmaj9", "Bb6", "Gm7", "Cm9", "Dbmaj7", "Bb7sus4", "Ebmaj9", "Bb7sus4"]
CHS = [("前奏", "intro", ["Abmaj9", "Bb7sus4"]),
       ("A", "verse", ["Ebmaj9", "Bb/D", "Cm9", "Abmaj9", "Fm9", "Bb7sus4", "Gm7", "Cm9", "Abmaj9", "Bb/Ab", "Gm7", "Cm9", "Fm9", "Bb7sus4", "Ebmaj9", "Bb7sus4"]),
       ("A倍", "verse", ["Abmaj9", "Bb6", "Gm7", "Fm9", "Bb7sus4", "Cm9", "Abmaj9", "Bb7sus4"]),
       ("ドロップ", "drop", ["Ebmaj9", "Bb/D", "Cm9", "Abmaj9", "Fm9", "Bb7sus4", "Ebmaj9", "Bb7sus4"]),
       ("サビ1", "chorus", CH_S),
       ("間奏", "drop", ["Ebmaj9", "Bb/D", "Cm9", "Abmaj9"]),
       ("立ち上げ", "build", ["Fm9", "Fm9", "Bb7sus4", "Bb7"]),
       ("サビ2", "chorus", ["Abmaj9", "Bb6", "Gm7", "Cm9", "Fm9", "Bb7sus4", "Ebmaj9", "Bb7sus4"]),
       ("ありがとう", "bridge", ["Cm9", "Abmaj9", "Fm9", "Bb7sus4"]),
       ("サビ3", "chorus", CH_S),
       ("にせ", "build", ["Fm9", "Gm7", "Abmaj9", "Bb7sus4"]),
       ("B", "bridge", ["Abmaj9", "Abmaj9", "Gm7", "Gm7", "Fm9", "Fm9", "Dbmaj7", "Bb7sus4"]),
       ("ラスサビ", "chorus", CH_S),
       ("終わり", "outro", ["Abmaj9", "Ebmaj9"])]
SC = [c[0] for c in CHS]
for n_, k_, c_ in CHS: S.scene(n_, len(c_), k_, c_)
assert S.nb == 116, S.nb
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝Eb4。テトの音域 A3〜F#5 → この調では 5,〜2'） =================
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

# A: 同じ音を連打してから跳ぶ（2小節で1句。1小節めは裏から入る）
SG.sing("A", [row("あさ いちばんに", "3 3 3 3 3 6 5", "2e 6e"), row("あかりを つけて", "5 4 3 2 1 2 2", "0e 8e"),
              row("だれより はやく", "3 3 3 3 1' 7 6", "2e 10e"), row("まどを あける", "6 5 4 5 3 2", "0e 8e"),
              row("ちいさな ためいきは", "3 3 3 3 6 5 4 3 2", "0e 8s"), row("かばんの そこ", "2 3 4 3 2 1", "0e 10e"),
              row("しまいこんで", "5, 1 1 1 2 3", "2e"), row("わらう あなた", "3 4 5 4 3 2", "0e 8e"),
              row("みんなの なまえを", "3 3 3 3 6 5 4 5", "2e 10s"), row("おぼえていて", "5 6 5 4 3 2", "0e"),
              row("こまりがおには", "3 3 3 3 1' 7 6", "2e"), row("すぐに きづく", "6 5 3 3 2 3", "0e 8e"),
              row("じぶんの ことは", "3 3 3 3 6 5 4", "2e 10e"), row("いつも あとまわし", "4 3 2 1 2 3 2 1", "0e 6s"),
              row("そんな あなたを", "5, 1 2 3 4 3 2", "2e 8e"), row("みてたよ", "3 2 2 1", "0e")])
# A（倍の速さ）: 句の長さを 3・3・2 小節（崩し）。いちばん高い F5 はここで1回だけ
SG.sing("A倍", [row("はしる はしる", "5 5 6 5 5 6", "0e 8e"), row("きょうも はしる", "1' 7 6 5 6 5", "0e 8e"), R_,
                row("ころんでも すぐに", "5 5 6 5 3 2 3 4", "0e 10s"), row("たちあがる", "5 6 1' 7 6", "0e"), R_,
                row("その せなかに", "3 4 5 6 5 3", "0e 6e"), row("こえを かけたい", "5 6 1' 2' 1' 7 1'", "0e 8e")])
# サビ1: 2小節の句。芯＝裏・裏・表の3音を同じ高さで
CH1 = [row("だ れも たたかない", "1' 1' 1' 7 6 5 6 5", "2e 6e 10s"), row("ての ひらを", "5 6 7 1' 2'", "0e 8e"),
       row("い まわ たしが", "2' 2' 2' 1' 7 6", "2e 6e 10e"), row("ならすから", "5 6 1' 7 1'", "0e"),
       row("きょ うの いちばんは", "6 6 6 5 4 5 6 5", "2e 6e 10s"), row("あなただよ", "4 5 6 5 4", "0e"),
       row("むねを はり", "3 3 3 5 1'", "0e 8e"), row("かえろう", "7 1' 2' 1'", "0e"),
       row("ち いさ なゆうきの", "1' 1' 1' 7 6 5 6 5", "2e 6e 10s"), row("かずだけ", "5 6 7 2'", "0e"),
       row("ほ しが ふえて", "2' 2' 2' 1' 7 6", "2e 6e 10e"), row("いくよ", "5 6 1'", "0e"),
       row("い ちば んひかる", "6 6 6 4 2 4 6", "2e 6e 10s"), row("ほしの なまえ", "5 4 5 6 5 4", "0e 8e"),
       row("そ れは あなたの", "3 3 3 5 6 5 3", "2e 6e 10s"), row("なまえ", "2 1 2", "0q")]
SG.sing("サビ1", CH1)
# サビ2: 休みから入って最後をのばす
SG.sing("サビ2", [row("がんばれ なんて", "3 3 5 6 6 5 3", "4e 12s"), row("いわないよ", "6 5 4 3 5", "0e"),
                 row("もう じゅうぶん", "2' 2' 1' 1' 7 6", "4e 8e"), row("がんばりぬいた", "5 5 6 5 6 1' 1'", "0e"),
                 row("かわりに ここで", "6 6 5 4 5 6 5", "4e 12s"), row("まちながら", "4 5 6 5 4", "0e"),
                 row("あなたの すきな", "3 3 5 1' 2' 1' 7", "4e 12s"), row("うたを ながす", "1' 2' 1' 7 6 5", "0e 8e")])
# ありがとう: 同じ音を連打してから跳ぶ（ピアノとギターだけ）
SG.sing("ありがとう", [row("ありがとう", "5 5 5 5 1'", "0e"), row("ありがとう", "6 6 6 6 2'", "0e"), row("いつも", "4 4 6", "0e"), row("ありがとう", "5 5 4 5 2'", "0e")])
# サビ3: 4小節のばす長い句（サビ1と同じ言葉を、ゆったり）
SG.sing("サビ3", [row("だ れも たたかない", "1' 1' 1' 7 6 5 6 5", "2e 6e 10s"), row("ての", "5 6", "0q"), row("ひらを", "7 2' 2'", "0q"), R_,
                 row("い まわ たしが", "6 6 6 5 4 5", "2e 6e 10e"), row("ならす", "4 5 6", "0q"), row("から", "5 1'", "0q", 16), R_,
                 row("きょ うの いちばんは", "1' 1' 1' 7 6 5 6 5", "2e 6e 10s"), row("あなた", "5 6 7", "0q"), row("だ よ", "2' 7", "0q 8q"), R_,
                 row("むねを はり", "4 4 4 6 2'", "0e 8e"), row("か え", "1' 2'", "0q 8q"), row("ろう", "2' 1'", "0q", 16), R_])
# B（静か）: 4小節のばす長い句
SG.sing("B", [row("ときどき", "3 3 2 1", "0e"), row("ないて", "3 5 6", "0q", 16), row("いいんだよ", "7 7 6 5 7", "0e"), R_,
              row("あめの あとの", "6 6 5 4 5 6", "0e 8e"), row("そらは", "1' 7 6", "0q", 16), row("きれいだから", "6 4 2 4 6 4", "0e"), R_])
# ラスサビ: サビ1の旋律に、みんなで鳴らす言葉
LAST = list(CH1)
LAST[2] = row("い まみ んなで", "2' 2' 2' 1' 7 6", "2e 6e 10e")
LAST[4] = row("きょ うの いちばんも", "6 6 6 5 4 5 6 5", "2e 6e 10s"); LAST[5] = row("あしたの いちばんも", "4 5 6 5 4 5 6 5 4", "0e 8s")
LAST[6] = row("あなたで いて", "3 3 3 5 1' 7", "0e 8e"); LAST[7] = row("いいんだよ", "7 1' 2' 1' 1'", "0e")
SG.sing("ラスサビ", LAST)
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
LEAD = NT.lead(S, lp=5000, bright=0.3).a                 # 主役は modernLead だけ（重ねのパルスは使わない。辞書の家族の曲と音色を分ける）
# この曲の色: シンセのブラス（拍手のかわりの、応援のファンファーレ。サビの合いの手とドロップ・ラスサビで）
BRS = [S.track(f"シンセブラス（応援）{i + 1}", "lead", patch="kfbSynthBrass", volume=0.15, gainDb=-13, pan=(-0.18, 0.18, 0.0)[i], reverb=0.0, noRestrike=True,
               fx=[{"type": "filter", "kind": "highpass", "freq": 180, "q": 0.6}, {"type": "plate", "mix": 0.2, "size": 2.4, "tone": -0.1, "predelay": 15, "lowcut": 350}]) for i in range(3)]
def brass(b, offs, v=74, L=2):
    va = sorted(voice(S.chords[b], 70, 3))
    for j in range(3): pn(BRS[j], b, [(o, L, N(va[j]), max(30, min(118, v + (8 if k == 0 else 0) - j * 3))) for k, o in enumerate(offs)])
BASS = NT.bass(S)
KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.2, pan=(-0.08, 0.0, 0.08)[i], reverb=0.35, sustain=1.5) for i in range(3)]
KL = S.track("ピアノ（左手）", "piano", volume=0.2, pan=-0.04, reverb=0.35, sustain=1.6)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2801), G2.Strummer(GR, S, 2802)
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
# 主役のシンセのフック（歌のない所だけ）: 裏・裏・表の同じ高さ → 4度をのばしてから3度へ解く
HK = ["R:0.5 5:0.5 R:0.5 5:0.5 5:1 4:1", "3:0.5 2:0.5 1:1 R:1 6,:0.5 1:0.5", "R:0.5 1':0.5 R:0.5 1':0.5 1':1 7:0.5 6:0.5", "5:1.5 6:0.5 4:1 3:1"]
def hook(b, k, vel=74): LEAD.bar(b, mv(HK[k % 4], KA, 5, vel))
# ドラム（素直な生ドラム）。この曲の型
K4 = "X...X...X...X..."; S4 = "....x.......x..."
KT = ("X.....X.....X...", "X.....X.....X.x.", "X.....X...X.X...", "X.....X.....X...")         # 3・3・2
ST = ("....X.......X...", "....X..o....X...", "....X.......X.o.", "....X..o....X..o")
HE = ("x.x.x.x.x.x.x.x.", "x.x.xOx.x.x.x.x.", "x.x.x.x.x.x.xOx.", "x.x.x.x.x.x.x.x.")
RB = ("r.r.R.r.r.r.R.r.", "r.r.R.r.r.rrR.r.")
FILLS = [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.........", t="........1.2.3.4.", c=NO),
         dict(k="X.....x.X.......", s="....X...o.o.X.XX", h="x.x.x.x.x.......", t=NO, c=NO),
         dict(k="X.......X..X....", s="....X.......X...", h="x.x.x.x.........", t="..........1.2233", c=NO),
         dict(k="X.......X.......", s="....X.....X.X.X.", h="x.x.x.x.x.......", t="..............44", c=NO)]
BB = ("X---x-o-x---f---", "X---x-o---x-f-a-", "X-x---o-x---f---", "X---x-o-x-o-f-a-")            # 指弾きのベース（まっすぐ8分）

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "前奏":                                                # 右のギターの分散和音だけ（2小節）→ すぐ歌
        arp(b, i)
    elif n == "A":                                                 # A: 前半はギターの分散和音とピアノ、ベースはのばす。後半からまっすぐ4つ打ちと左のかき鳴らし
        arp(b, i); piano(b, ((0, 16),) if i < 8 else ((0, 8), (8, 8)), 50 + min(i, 8))
        if i < 8: bl(b, "X---------------" if i < 4 else "X-------x-------")
        else:
            bl(b, BB[i % 4]); put_bar(D, b, dict(k=K4, s=S4 if i < 12 else ST[i % 4], h=HE[0] if i < 12 else HE[i % 4], t=NO, c=NO))
            clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2])
        if i == 7: put_bar(D, b, dict(k="X...............", s="............o.o.", h=NO, t=NO, c=NO))
        if last: put_bar(D, b, FILLS[0])
    elif n == "A倍":                                               # A（倍の速さ）: ドラムが倍、ギターは8分のダウン（3・3・2 の句に合わせて3小節目で息つぎ）
        put_bar(D, b, dict(k="X...X...X...X...", s="..X...X...X...X.", h="xxxxxxxxxxxxxxxx", t=NO, c=("c" + "." * 15) if i in (0, 3, 6) else NO))
        bl(b, "X-x-o-x-X-x-o-x-"); clean(b, "D-D-D-D-D-D-D-D-", fe=16); piano(b, ((0, 4), (8, 4)), 54)
        if i in (2, 5): put_bar(D, b, dict(k="X.......X.......", s="....X.......X.XX", h="x.x.x.x.x.x.....", t=NO, c=NO))
        if last: put_bar(D, b, FILLS[1])
    elif n in ("ドロップ", "間奏"):                                          # ドロップ（歌なし）: 主役のシンセのフック、バンドは 3・3・2
        put_bar(D, b, dict(k=KT[i % 4], s=ST[i % 4], h=HE[i % 4], t=NO, c=("c" + "." * 15) if i in (0, 4) else NO)); bl(b, BB[i % 4])
        clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16); arp(b, i); piano(b, ((0, 8), (8, 8)), 54); hook(b, i, 78)
        if i % 2 == 1: brass(b, (10, 14), 70)
        if last: put_bar(D, b, FILLS[2])
    elif n in ("サビ1", "サビ2", "サビ3", "ラスサビ"):              # サビ: 3・3・2。サビ2 はライド、ラスサビはライドとハット
        big = n == "ラスサビ"; ride = n in ("サビ2", "ラスサビ")
        put_bar(D, b, dict(k=KT[i % 4], s=ST[i % 4], h=HE[i % 4] if not (ride and not big) else NO, t=NO, c=RB[i % 2] if ride else NO))
        bl(b, BB[i % 4]); piano(b, ((0, 8), (8, 8)), 60 + (4 if big else 0))
        clean(b, ("D-d-D-dud-D-d-du", "D-d-D-d-D-dud-d-")[i % 2], fe=16); arp(b, i)
        if i == 0 or i == 8: CRASH(b)
        if n in ("サビ1", "ラスサビ") and i % 2 == 1: brass(b, (12,) if n == "サビ1" else (10, 14), 72 + (6 if big else 0))
        if big and i % 4 == 0: brass(b, (0,), 80, 4)
        if n == "サビ3" and i % 4 == 3: hook(b, (i // 4) % 4, 70)           # 4小節のばす句のあいだに、フックの答え
        if n == "サビ2" and i == 7: hook(b, 3, 72)
        if last and n != "ラスサビ": put_bar(D, b, FILLS[(1, 3, 0)[("サビ1", "サビ2", "サビ3").index(n)]])
        if last and n == "ラスサビ": put_bar(D, b, FILLS[2])
    elif n in ("立ち上げ", "にせ"):                                 # 立ち上げ: スネアが4分→8分→16分（上がる効果音なし）。にせ は最後の1拍で全員止まる
        sn = ("x...x...x...x...", "x.x.x.x.x.x.x.x.", "x.x.x.x.xxxxxxxx", "xxxxxxxxXXXXXXXX")[i]
        put_bar(D, b, dict(k="X...X...X...X...", s=sn, h=NO, t=NO, c=NO)); bl(b, "x-x-x-x-x-x-x-x-"); clean(b, "D-D-D-D-D-D-D-D-", fe=16)
        piano(b, ((0, 4), (4, 4), (8, 4), (12, 4)), 54 + i * 4)
        if n == "にせ" and last:
            put_bar(D, b, dict(k="X...X...X.......", s="x.x.x.x.X.......", h=NO, t=NO, c=NO)); bl(b, "x-x-x-x-X-------"); clean(b, "D-D-D-D-D-------", fe=16)
    elif n == "ありがとう":                                        # ありがとう: ドラムとベースなし。ピアノと右のギターだけ（歌が裸になる）
        arp(b, i); piano(b, ((0, 16),), 52)
        if last: put_bar(D, b, dict(k="X...............", s="........o.o.X.XX", h=NO, t=NO, c=NO))
    elif n == "B":                                                 # B（静か）: ピアノとギターの分散和音、5小節目からベースとリム
        arp(b, i); piano(b, ((0, 16),) if i % 2 == 0 else ((0, 8), (8, 8)), 56)
        if i >= 4: bl(b, "X-------x-------"); put_bar(D, b, dict(k="X.......X.......", s="............x...", h="x...x...x...x...", t=NO, c=NO))
        if last: put_bar(D, b, FILLS[3])
    elif n == "終わり":                                            # 終わり: 主役のシンセのフックが残って、ギターの和音で止まる
        hook(b, (2, 3)[i], 72 - i * 8); piano(b, ((0, 16),), 54 - i * 6)
        if i == 0: put_bar(D, b, dict(k="X.......", s=NO[:8], h="x.x.x.x.", t=NO[:8], c="c.......") if False else dict(k="X...............", s=NO, h="x.x.x.x.........", t=NO, c="c" + "." * 15)); bl(b, "X---------------"); clean(b, "D---------------")
        else: clean(b, "D---------------"); bl(b, "X---------------")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))

# 楽器の表情（どの楽器も打ち込んだまま鳴らさない）
for tr in KR: mark(tr, lambda e: ">" if e["L"] >= 1.5 else "'" if e["L"] <= 0.5 else "")
mark(KL, lambda e: ">" if e["L"] >= 1.5 else "")
S.fade_out = 0
S.desc = ("仮: える姉さんの曲 12・応援ソング 1（名前は歌詞に入れない）。眠れない辞書のバンド（112・変ホ長調・まっすぐ8分・約4分9秒）。重音テト（クリア）。"
          "だれもたたかない手のひらを、今わたしが鳴らす。ギターの分散和音2小節からすぐ歌い、主役のシンセのフックが残って止まる。")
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
        if x["scene"] in ("ありがとう", "B"): mk += "?"
        if k == "verse":
            if x["tail"] and L_ >= 0.75: mk += "~"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
        elif k == "chorus":
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 5: mk += "/"
            if L_ >= 1: mk += "~"
        elif k == "bridge":
            if L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 10, "chorus": 14, "bridge": 6, "outro": 4, "intro": 0, "drop": 0, "build": 0},
                 scoop=0.15, slash=0.4, vib_min_beats=1.0, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.04, "chorus": 0.12, "bridge": -0.16}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.06 if n_ == "ラスサビ" else -0.02 if n_ == "サビ3" else 0)
            dyn += [[st, bs - 0.05], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    main = js["vocals"][0]; main["volume"] = 0.74; main["pan"] = 0.0; main["reverb"] = 0.18
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0; js["grooveFeel"] = "tight"; js["human"] = 0.45; js["lockToKick"] = True
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
