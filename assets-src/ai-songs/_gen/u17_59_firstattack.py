#!/usr/bin/env python3
# U17-59「FIRSTAttack」（仮）— 重音テト（クリア）の、重いギター × 電子音のラウドメタル。4分の4・160・イ短調（いちばん低い弦をラまで下げたギター）。172小節・4分23秒。
# 2026-12-27 人間「Crossfaithみたいなラウドメタルを作りましょう。曲名はFIRSTAttackで」（重いバンドと電子音楽をまぜるジャンルとして作る。旋律・リフ・歌詞は、どれもまねしていない）
# 物語: 暗い海の底の牢屋。二百八十の夜を数えて、壁をこじあけて逃げ出す。「看守」の手はやさしく、壁ごしに毎晩歌っていて、むこうがわでも誰かが叫んでいる。最後に分かる: これは、生まれてくる子の話。
#   はじめて壁をけった夜、あなたは笑った。先に泣いていたのも、あなただった。はじめまして。 曲名の言葉は、歌わない。
# この曲だけのもの:
#   ① リフは、打つ間が 7・6・5・4・3・2・1（16分）と縮んでいく。陣痛の間かく（歌詞の「十分おき」「五分おき」）と同じ。間のまん中で、電子音が打ち返す（バンドと電子音の、ワン・ツー）
#      前奏では同じ形を「拍」で（壁をけるたび、ひびから音があふれる）、「門」では8分で縮んで・ひらく。「一分おき」では、縮みきるたびに、倍の速さでもう一度縮む
#   ② 次の場面が、毎回、予想より早くなぐりこむ: 半拍・半拍・1拍・1拍・1拍半・1拍半・2拍・2拍・3拍・3拍・まる1小節。最後の一撃だけ、ぴったり拍の上に来る
#   ③ サビの歌は、同じ低い音（ミ）から、6度・7度・オクターブと、跳ぶたびに高くなる。低音は、1小節に1段ずつ、ずっと下りつづける（2本の低音が入れかわって、底がない）。最後のサビだけ、1段ずつ上りつづける
#   ④ 壁ごしの「おいで」は、ラ・ド・ラ。場面が進むほど、はっきり聞こえる。産声は、同じラ・ド・ラの形で返事をする（生まれたばかりの子の泣き声の高さは、およそ 400〜460Hz。ラ＝440Hz）
#   ⑤ サビ3の終わりの文は「きこえるか これが ぼくの」で切れる。1小節の無音のあと、産声が、その続きになる
#   ⑥ 「あの手」で、サビの跳びは、とうとう1オクターブをこえる（ミ → ファ）。抱きとめた手は、壁ごしに背中をなぞっていた「看守」の手だった
# 形のくじ（種1228）の骨組みから: 最後の旋律を別の楽器で先に聞かせて始まる／早口・立ち上げ・止まる・ドロップ／始まりと同じ音にもどって終わる。サビの前の助走は、1つめのサビには置かない（いきなり来る）
# 使わないもの: クラップ・上がっていく効果音・オーケストラの楽器・歌をなぞるリード・刻みで始まる前奏・ギターのビブラート・駆け上がる分散和音・声の息の音
# 使い方: python3 u17_59_firstattack.py sing [voc・voc2・cho・cho2・call・gang] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
import sys, os, math
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *; import songrun, songvoc, gtr as GT; from song1_expr import chord as pc_chord
GT.TU.update({6: 33, 5: 40, 4: 45, 3: 50, 2: 54, 1: 59})      # ドロップA: ラ・ミ・ラ・レ・ファ♯・シ
TITLE = "FIRSTAttack（仮）"; BPM = 160; WORK = os.environ.get("WORK", "/tmp/song59")
CUTS = [("壁ごし", 8, .5), ("ひび", 8, .5), ("二百八十の夜", 16, 1), ("サビ1", 16, 1), ("看守の手", 10, 1.5), ("十分おき", 12, 1.5), ("サビ2", 16, 2), ("五分おき", 16, 2), ("門", 12, 3), ("水の底", 12, 3), ("一分おき", 8, 4), ("サビ3", 21, 0), ("産声", 4, 0), ("あの手", 8, 0), ("はじめまして", 8, 0), ("一撃", 2, 0)]      # 場面・小節・次の場面が早く来る拍
SC = [(n, l - c / 4) for n, l, c in CUTS]
KIND = {"壁ごし": "intro", "ひび": "verse", "サビ1": "chorus", "看守の手": "bridge", "十分おき": "pre", "サビ2": "chorus", "門": "solo", "水の底": "bridge", "一分おき": "build", "サビ3": "chorus", "産声": "chorus", "あの手": "chorus", "はじめまして": "outro", "一撃": "outro"}
AT = {}; _b = 0.0
for _n, _l in SC: AT[_n] = _b; _b += _l
BARS = _b; LEN = dict(SC); FIN = lambda n: (AT[n] + LEN[n]) * 4
s = Song(BPM, BARS, WORK, swing=.0, pre=1, tail=5.0, seed=59)
for n, p in dict(dr=20, brk=15, hk=17, chl=21, bs=32, ree=38, gro=41, sub=36, ana=40, gl="loudL", gr="loudR", ol="openL", orr="openR", amb=53, ld="leadR", pno=62, deep=85, air=84, saw=79, stb=115, hyp=98, seq=97, oct=91, gat=92, mel=88).items(): s.use(n, p)
DOWN = "Am9 Em7/G Fmaj7 C/E Dm9 Am7/C Bbmaj7 Am7 C/G Fmaj7 Em7 Dm7 Am7/C Bbmaj7 Am7 G".split()      # 低音が下りつづける16小節
for n, c in {"壁ごし": DOWN[:8], "ひび": "Am " * 8, "二百八十の夜": "Am Am Bbmaj7 Bbmaj7 Am7 Am7 Gm7 Gm7 Fmaj7 Fmaj7 Gm7 Gm7 Am7 Am7 Bbmaj7 C", "サビ1": DOWN, "看守の手": "Fmaj7 C/E Dm9 Bbmaj7 Fmaj7 C/E Gm7 Bbmaj7 Am7 C", "十分おき": "Dm7 Dm7 Bbmaj7 Bbmaj7 Gm7 Gm7 Ebmaj7 Ebmaj7 Fmaj7 Gm7 Am7 Bbmaj7", "サビ2": DOWN,
             "五分おき": "Am Am C Bbmaj7 Am Am Ebmaj7 Dm7 Fmaj7 G Am C Fmaj7 G Bbmaj7 Bbmaj7", "門": "Am " * 12, "水の底": "Fmaj7 Fmaj7 C/E C/E Dm9 Dm9 Bbmaj7 Bbmaj7 Am7 Am7 Bbmaj7 C", "一分おき": "Dm7 Em7 Fmaj7 G Am7 Bbmaj7 C", "サビ3": "Fmaj7 G Am7 Bbmaj7 C Dm7 Em7 Fmaj7 G Am7 Bbmaj7 C Dm7 C/E Fmaj7 G Am7 Bbmaj7 C C C",
             "産声": "Fmaj7 C/E Dm7 Am7/C", "あの手": "Fmaj7 G Am7 C/E Fmaj7 C/E Dm7 Bbmaj7", "はじめまして": "Fmaj7 C/E Dm9 Bbmaj7 Fmaj7 Dm7 Bbmaj7 Bbmaj7", "一撃": "Am Am"}.items(): s.chords(AT[n], c)
CH = s.CH; _K = sorted(CH)
def ch(b):
    """小節（半ぱな所から始まる場面もある）→ 和音"""
    import bisect; return CH[_K[max(0, bisect.bisect_right(_K, b + 1e-6) - 1)]]
def PCS(b, d=0):
    """ハモリに使える音。シ♭の和音では、シ♭そのものは歌わない（和音の中のラと、となりどうしになる）"""
    c = ch((b + min(d, 1) * .5) / 4); q = pc_chord(c.replace("maj7", "").replace("m9", "m7"))[1]; return [2, 5, 9] if c == "Bbmaj7" else q
HI = {"Am": "C4,E4,A4", "Am7": "C4,E4,A4", "Am9": "C4,E4,A4", "Am7/C": "C4,E4,A4", "Em7": "D4,G4,B4", "Em7/G": "D4,G4,B4", "Fmaj7": "C4,F4,A4", "F/A": "C4,F4,A4", "C": "C4,E4,G4", "C/E": "C4,E4,G4", "C/G": "C4,E4,G4", "Dm7": "D4,F4,A4", "Dm9": "D4,F4,A4", "Bbmaj7": "D4,F4,A4", "Gm7": "Bb3,D4,F4", "G": "B3,D4,G4", "Ebmaj7": "Bb3,Eb4,G4"}
PAD = {"Am": "A2,E3,A3", "Am7": "A2,E3,G3", "Am9": "A2,E3,C4", "Am7/C": "C3,A3,E4", "Em7": "E3,G3,B3", "Em7/G": "G2,D3,B3", "Fmaj7": "F2,C3,A3", "F/A": "A2,F3,C4", "C": "C3,G3,E4", "C/E": "E3,G3,C4", "C/G": "G2,E3,C4", "Dm7": "D3,A3,C4", "Dm9": "D3,F3,A3", "Bbmaj7": "Bb2,F3,D4", "Gm7": "G2,D3,Bb3", "G": "G2,D3,B3", "Ebmaj7": "Eb3,G3,Bb3"}
SHP = {"Am": "0-0-0-5-6-5", "Am7": "0-0-0-5-6-5", "Am9": "0-0-0-5-6-5", "Am7/C": "3-0-0-2-3-1", "Em7": "x-0-2-0-1-0", "Em7/G": "x-3-2-0-1-0", "Fmaj7": "x-1-3-3-3-1", "F/A": "0-1-3-3-3-1", "C": "3-3-3-2-1-1", "C/E": "x-0-3-5-6-5", "C/G": "x-3-3-2-1-1", "Dm7": "x-x-5-7-6-6", "Dm9": "x-x-5-7-8-6", "Bbmaj7": "1-1-1-0-3-3", "Gm7": "x-3-5-3-4-3", "G": "x-3-5-5-5-3", "Ebmaj7": "6-6-6-5-4-4"}
P = lambda n: f"{n}-{n}-{n}-x-x-x"
WL = {"Am": P(0), "Am7": P(0), "Am9": P(0), "Am7/C": P(3), "Em7": P(7), "Em7/G": P(10), "Fmaj7": P(8), "F/A": "0-1-3-x-x-x", "C": P(3), "C/E": "7-8-10-x-x-x", "C/G": "10-8-10-x-x-x", "Dm7": P(5), "Dm9": P(5), "Bbmaj7": P(1), "Gm7": P(10), "G": P(10), "Ebmaj7": P(6)}
WR = {"Am": "x-5-7-7-6-x", "Am7": "x-5-7-7-6-x", "Am9": "x-5-7-7-6-x", "Am7/C": "x-5-7-7-6-x", "Em7": "7-7-7-5-x-x", "Em7/G": "7-7-7-5-x-x", "Fmaj7": "8-8-8-7-x-x", "F/A": "x-1-3-3-3-x", "C": "3-3-3-2-x-x", "C/E": "x-8-7-5-x-x", "C/G": "3-3-3-2-x-x", "Dm7": "5-5-5-3-x-x", "Dm9": "5-5-5-3-x-x", "Bbmaj7": "1-1-1-0-x-x", "Gm7": "10-10-10-8-x-x", "G": "10-10-10-9-x-x", "Ebmaj7": "6-6-6-5-x-x"}
RT = {"A": 33, "Bb": 34, "B": 35, "C": 36, "D": 38, "Eb": 39, "E": 28, "F": 29, "G": 31}; LOW = {**RT, "D": 26, "C": 24, "Eb": 27}
name = lambda c: c.split("/")[1] if "/" in c else re.match(r"[A-G][#b]?", c)[0]
MIN = [9, 10, 11, 0, 2, 4, 5, 7]
def comp(st, b, pat, V=HI, v=92, **k): s.comp(st, b, V[ch(b)], pat, v=v, **k)
def bl(b, pat, v=98, st="bs", up=0, gate=.97, R0=RT):
    """ベース。r 根音・3・5・7・R 1オクターブ上・- のばす・. 休む・i＝次の根音のとなり"""
    c = ch(b); r = R0[name(c)]; q = {x % 12 for x in pc_chord(c)[1]}; bs = r % 12; ok = lambda i: (bs + i) % 12 in q; t3 = next((i for i in (4, 3, 5, 2) if ok(i)), 7); f5 = next((i for i in (7, 8, 9, 5, 6) if ok(i)), 7); s7 = next((i for i in (10, 11, 9) if ok(i)), 12); off = {"r": 0, "3": t3, "5": f5, "7": s7, "R": 12, "2": 12}; i = 0; R = s.R(st, b, pat); nr = R0[name(ch(b + 1))]
    while i < len(pat):
        L = 1
        while i + L < len(pat) and pat[i + L] == "-": L += 1
        if pat[i] != ".":
            p = r + off[pat[i]] if pat[i] in off else next(nr + j for j in (2, -1, 1, -2) if (nr + j) % 12 in MIN and nr + j >= 24); s.add(st, b * 4 + i / 4 + R.normal(0, .003), L / 4 * gate, p + up, v + (8 if i == 0 else 3 if i % 8 == 0 else -4) + (4 if pat[i] in "R2" else 0) + R.normal(0, 2))
        i += L
g_ = {n: s.gtr(n, 41 + i) for i, n in enumerate(("gl", "gr", "ol", "orr", "amb", "ld"))}; gl, gr, ol, orr, amb, ld = g_.values()
def ch_(g, q, d, sh, v=112, sp=.007, sl=0, sec=.09):
    """歪みの和音を1回。sl＝何半音下から、すべり上げるか"""
    F = g.fr(sh); j = g.R.normal(0, .004)
    for i, k in enumerate(sorted(F, reverse=True)): g.S[k].append([q + j + i * sp, max(.04, d - i * sp), GT.TU[k] + F[k], float(np.clip(v - i * 2 + g.R.normal(0, 2), 30, 126)), sl, sec, False])
def line(g, b, txt, v=100, tr=0, oc=False, beat=0.0):
    """1音ずつのギター。音/何半音下からすべる:長さ、印は + ! - ~"""
    t = beat
    for k in txt.replace("|", " ").split():
        n, L = k.rsplit(":", 1); mk = "".join(c for c in L if c in "+-!~"); L = float(L.rstrip("+-!~")); q = n.split("/"); sl = float(q[1]) if len(q) > 1 else 0
        if n != "r":
            p = n2m(q[0]) + tr; st_ = 1 if p >= 69 else 2 if p >= 64 else 3 if p >= 60 else 4 if p >= 55 else 5; vv = float(np.clip(v + (10 if "+" in mk else 18 if "!" in mk else -10 if "-" in mk else 0) + g.R.normal(0, 2), 30, 124)); g.S[st_].append([b * 4 + t + g.R.normal(0, .005), L * (1.0 if "~" in mk else .97), p, vv, sl, min(L * .6, .10 + .035 * sl), False])
            if oc: g.S[min(6, st_ + 2)].append([b * 4 + t + .006, L * .97, p - 12, vv - 8, sl, min(L * .6, .10 + .035 * sl), False])
        t += L
def wall(b, pl, pr=None, v=106): ol.pat(b, WL[ch(b)], pl, v, .97, .009); orr.pat(b, WR[ch(b)], pr or pl, v - 2, .97, .011)
def ambs(b0, n, v=82):
    for i in range(n): amb.strum((b0 + i) * 4, 3.95, SHP[ch(b0 + i)], "D", v, .06)
def dr(b, v=1.0, st="dr", **k): s.dr(st, b, v=v, **k)
def cut(st, a, z):
    """a〜z 拍の音を消し、a より前から続く音は a で止める"""
    if st in s.g:
        for g in s.g[st]:
            for q in g.S: g.S[q] = [[n[0], min(n[1], max(.05, a - n[0])), *n[2:]] if n[0] < a - .03 and n[0] + n[1] > a else n for n in g.S[q] if not a - .03 <= n[0] < z - .03]
    else: s.ev[st] = [e if isinstance(e[1], str) or not (e[0] < a - .03 and e[0] + e[1] > a) else (e[0], max(.05, a - e[0]), *e[2:]) for e in s.ev[st] if not a - .03 <= e[0] < z - .03]
def held(st, n):
    """ピアノの音は、次の小節の和音にかぶらない所まで"""
    s.ev[st] = [e if not AT[n] * 4 - .05 <= e[0] < FIN(n) else (e[0], min(e[1], AT[n] * 4 + (int((e[0] - AT[n] * 4 + .06) / 4) + 1) * 4 + .04 - e[0]), *e[2:]) for e in s.ev[st]]
def shut(n, gap=0):
    """この場面を、決めた所で切る（次の場面が、早くなぐりこんでくる）。gap: その前の何拍かは、全員が止まって、歌だけにする"""
    for st in s.P: cut(st, FIN(n) - gap, 1e9)
FILL = {"tom": dict(S="........o.o.....", T1="...........xo...", T3=".............xo.", T4="..............oo"), "sn": dict(S="........x-xxooOO"), "flam": dict(S="..........-xO.O."), "sync": dict(S="......o..o..o...", T4="........o..o..oo"), "hands": dict(S="........oo..oo..", K="..........oo..oo"), "four": dict(S="........oooo....", T4="............oooo", K="........o...o...")}
def fill(b, k, v=1.0): dr(b, v=v, **FILL[k])
# ============ リフ: 打つ間が 7・6・5・4・3・2・1 と縮む ============
GP = [7, 6, 5, 4, 3, 2, 1]; HIT = [0, 7, 13, 18, 22, 25, 27, 28]; ANS = [4, 10, 16, 20, 24, 26]      # 打つ所（16分の32マス）と、電子音の返事（間のまん中）
VAR = {"a": (0, 0, 1, 0, 3, 5, 6, 7), "b": (0, 0, 1, 0, 6, 5, 3, 1), "c": (0, 0, 5, 3, 1, 3, 1, 0), "d": (0, 0, 3, 5, 6, 7, 8, 10)}
TRI = {0: "A4,C5,E5", 1: "Bb4,D5,F5", 3: "G4,C5,E5", 5: "A4,D5,F5", 6: "Bb4,Eb5,G5", 7: "B4,E5,G5", 8: "C5,F5,A5", 10: "B4,D5,G5"}
RP = lambda n: (P(n) if n else "0-0-0-2-x-x")      # 開いた弦のときは、上に5度を足す
def riff(b, var="a", v=0, ans=True, bass=True, idx=range(8), st=4, last=3.6, gits=(gl, gr), stab_v=100, low=()):
    """2小節のリフ（st=2 なら、8分で4小節）"""
    F = VAR[var]
    for i in idx:
        t = b * 4 + HIT[i] / st; d = (GP[i] if i < 7 else last) / st; f = F[i]; vv = 112 + v + (6 if i in (0, 7) else 0)
        for g, k in zip((ol, orr) if d >= 1 else gits, (0, -2)): ch_(g, t + (.004 if k else 0), d * .97, RP(f), vv + k, .006, 1 if i in (2, 4) else 0, .06)      # 長くのばす一打は浅い歪み（音の中身が聞こえる）、短い一打は深い歪み
        if bass: s.add("bs", t, d * .96, 33 + f, 114 if d >= .5 else 106)
        for z in low: s.add(z, t, d * .97, 33 + f, 104)
        if low: [s.add("pno", t, d * .95, 33 + f + o, 108 + (6 if i in (0, 7) else 0) - o // 3) for o in (0, 12, 24)]
        s.hit("dr", t, "K", 122)
    if ans:
        for a in ANS: f = F[max(i for i in range(8) if HIT[i] <= a)]; [s.add("stb", b * 4 + a / st, .30, n2m(p), stab_v + (8 if a < 20 else 0)) for p in TRI[f].split(",")]
def pulse(b0, n, p="A3", v=78, acc=HIT):
    """同じ音の16分の刻み。リフの打つ所だけ、1オクターブ上に跳ぶ"""
    for i in range(int(n * 16)): k = i % 32; hi = k in acc; s.add("seq", b0 * 4 + i / 4 + s.R("seq", b0, i).normal(0, .002), .2, n2m(p) + (12 if hi else 0), v + (18 if hi else 6 if k % 4 == 0 else 0))
def hit_(q, d, c, v=116, crash="C1", sn=True):
    """全員で1回"""
    ol.strum(q, d, WL[c], "D", v, .010); orr.strum(q + .006, d, WR[c], "D", v - 2, .012); s.add("bs", q, d * .98, RT[name(c)], 114); s.hit("dr", q, "K", 122); sn and s.hit("dr", q, "S", 116); crash and s.hit("dr", q, crash, 112)
def ks(b, q, v=1.0): dr(b, v=v, K=q)
# ============ 1. 壁ごし（外の音楽が、こもって聞こえる。壁をけるたびに、一瞬だけあふれる） ============
B = AT["壁ごし"]; KICKS_ = [4 + x for x in (0, 7, 13, 18, 22, 25, 27)]      # 拍: 7・6・5・4・3・2拍おき。次は1拍あとのはずが、半拍で壁がこわれる
HOOK = ["C5:1.5+ B4:.5 A4:1 E4:.5 E4:.5", "D5:1+ C5:.5 B4:.5 G4:.5 A4:.5 E4:.5 E4:.5", "E5:1.5+ D5:.5 C5:.5 A4:.5 C5:1", "r:.5 D5:.5 D5:.5 C5:.5 B4:.5 G4:.5 A4:.5 G4:.5", "F4:.5 A4:.5 D5:1+ C5:.5 A4:1.5", "r:.5 G4:.5 A4:.5 C5:1+ D5:1.5", "D5:1+ C5:.5 A4:.5 C5:.5 D5:.5 A4:1", "r:.5 G4:.5 E4:.5 A4:1.5+ E4:.5 E4:.5"]
for i in range(8):
    b = B + i; s.mel("hyp", b, HOOK[i], v=100, beat=1e-9); comp("saw", b, "..O_..O_..O_..O_", v=96); bl(b, "..rr..rr..rr..rr", 108, "ree", 0, .9); dr(b, st="hk", K="o...o...o...o...", O="..o...o...o...o.", S="....o.......o..."); comp("pno", b, "O_______O_______", v=88)
pulse(B, 8, "A3", 82)
for j, q in enumerate(KICKS_):
    c = ch(q / 4); d = min(3.2, (GP[j] if j < 6 else 1) * .9); hit_(q, d, c, 114 + j, ("C1", "C2")[j % 2]); s.hit("dr", q, "T4", 120)
    if j >= 3: s.hit("dr", q - .25, "K", 104)
dr(B + 7, K="..........o.oo..", S="............oO..", T4="........o.o.....")
shut("壁ごし")
# ============ 2. ひび（リフ） ============
B = AT["ひび"]
for i, k in enumerate("abad"): riff(B + i * 2, k, v=i, idx=range(8 if i < 3 else 7), low=("ree",)); pulse(B + i * 2, 2, "A3", 80 + i * 2)
for i in range(8):
    b = B + i; e = i % 2
    if i < 4: dr(b, S="........O......." if not e else "........O...o...", RD=("....x...x...x...", "x...x...x...x...")[e], **({"C1": "o..............."} if not e else {"CH": "............o...", "K": "............o..o"}))
    else: dr(b, S=("....o..-....o..-", "....o..-....o...")[e], RD="x.x.x.x.x.x.x.x.", K=("..x.......x.....", "..............oo")[e], **({"C1": "o..............."} if not e else {"CH": "............o..."}))
s.dr("dr", B + 3, T1="..........o.....", T3="...........o....", T4="..............oo"); comp("saw", B, "O_______________", v=88); comp("saw", B + 4, "O_______________", v=92)
line(ld, B + 5, "r:3 E5/2:1+", 100); line(ld, B + 7, "r:1.5 Eb5/1:1+ D5:.5 E5/2:.5+", 104)
shut("ひび")
# ============ 3. 二百八十の夜（速い太鼓と、うねる低音） ============
B = AT["二百八十の夜"]
BK = ("o.o.......oo....", "..o....o..o.....", "o..o......oo..o.", "o.....o.o.o...oo"); BS_ = ("....o..-.-..o..-", "....o..-.-..o.-.", "....o..-..-.o..-", "....o..-.o..o.oo")
RE = ("r-----r---r-----", "r-----r-----5-i-", "r-----r---r-----", "r---r---R---7-i-")
for i in range(16):
    b = B + i; dr(b, v=.98, st="brk", K=BK[i % 4], S=BS_[i % 4], HC="x.x-x.x.x-x.x.x-", **({"O": "..............x."} if i % 4 == 1 else {}), **({"C1": "o..............."} if i % 8 == 0 else {}))
    bl(b, RE[i % 4], 104, "ree"); s.add("sub", b * 4, 3.8, RT[name(ch(b))] + (0 if RT[name(ch(b))] >= 31 else 12), 84)
    comp("air", b, "O_______________", V=PAD, v=62 + i); comp("gat", b, "O_______________", v=70 + i // 2)
    if i >= 8: bl(b, ("r-----r---r---5-", "r-----r-----5-i-")[i % 2], 102); ol.pat(b, WL[ch(b)], ("D.....d...D.....", "D.....d.....D.d.")[i % 2], 100 + i // 2, .97, .010); orr.strum(b * 4, 3.9, WR[ch(b)], "D", 98 + i // 2, .014); dr(b, v=.94, K=("o.....o...o.....", "o.....o.....o.o.")[i % 2], S="....o.......o...", RD="x...x...x...x...", **({"C1": "o..............."} if i in (8, 12) else {})); comp("pno", b, ("O_____O___O_____", "O_____O_____O___")[i % 2], v=86 + i // 2)
for i in (2, 6): riff(B + i, "b", idx=range(4, 8), ans=False, last=2.4); [s.add("stb", (B + i) * 4 + a / 4, .3, n2m(p), 98) for a in (24, 26) for p in TRI[3].split(",")]
s.dr("dr", B + 7, S="............oooO", T4="..............oo", K="............o.o."); fill(B + 11, "sync")
line(ld, B + 8, "r:3 C5:1 | r:4 | r:3 D5:1 | r:4", 92); dr(B + 15, S="..x.oO..........", T4="....o...........", K="....o...........")
shut("二百八十の夜", 1.5)
# ============ 4. サビ（低音が、1小節に1段ずつ下りつづける。2本が入れかわって、底がない） ============
QL = ("D.....D.....D...", "D.....D...D.....", "D.....D.....d.D.", "D...D.....D...D."); QR = ("D...............", "D.........D.....", "D...............", "D.......D.....D.")
KB = ("o...o...o..oo...", "o..oo...o...o.x.", "o...o..xo...o...", "o..oo...o.o.o.o."); SB = ("....o.......o...", "....o..-....o..-", "....o.......o.-.", "....o..-.-..o...")
KD = ("o.oo..o.o.oo..o.", "o..oo.o.o.oo..oo", "o.oo..o.o.oo..o.", "o.oo..o.oooooooo")
SW = ("O_____o___o_____", "O_____o___O___o_", "O_____o___o_____", "O___o___O_____o_")
def chorus(B, a, z, mode=1, v=0, up=False, k=0):
    """mode 1＝四つ打ちに、ライド。2＝8分のライド。3＝ツーバス"""
    for i in range(a, z):
        b = B + i; j = i + k; q = j % 4; c = ch(b); r = LOW[name(c)] if not up else {"F": 29, "G": 31, "A": 33, "Bb": 34, "C": 36, "D": 38, "E": 40}[name(c)]
        if up and i >= 7: r = {"F": 29, "G": 31, "A": 33, "Bb": 34, "C": 36, "D": 38, "E": 40}[name(c)]
        wall(b, QL[q], QR[q], 106 + v); R0 = {**LOW, name(c): r}; bl(b, ("r-r-r-r-r-r-r-r-", "r-r-r-R-r-r-r-r-", "r-r-r-r-r-r-R-r-", "r-r-R-r-r-r-r-r-")[q], 104 + v, R0=R0)
        f = (i % 7) / 6; s.add("ree", b * 4, 3.9, r + (12 if r < 36 else 0), 74 + 26 * (f if not up else 1 - f))      # もう1本の低音: 高い所は弱く、下りるほど強く（無限に下りる階段）
        comp("saw", b, SW[q], v=98 + v); comp("pno", b, ("O_____O___O_o_o_", "O___o_O_____O___", "O_____O___O_o_o_", "O___O___o_O___o_")[q], v=94 + v)
        dr(b, v=1.0 + v * .006, K=(KD if mode == 3 else KB)[q], S=SB[q], **({"RD": "o...o...o...o...", "P": "..x...x...x...x."} if mode == 1 else {"RD": "x.x.x.x.x.x.x.x.", "RB": "o.......o......."} if mode == 2 else {"RD": "o.x.o.x.o.x.o.x."}), **({"C1": "o..............."} if j % 4 == 0 else {"C2": "x..............."} if j % 4 == 2 and mode > 1 else {}))
B = AT["サビ1"]; chorus(B, 0, 8, 1); chorus(B, 8, 16, 2, v=2); fill(B + 7, "tom"); dr(B + 3, S="............o.oo"); dr(B + 11, S=".........-..o.oo", T4=".............o.."); dr(B + 15, S="......o.oooO....", T4="........o.oo....")
for i, t in ((3, "r:3 G5:1"), (5, "r:3 G5:.5 A5:.5"), (7, "r:2.5 E5:.5 G5:.5 A5:.5"), (11, "r:3.5 A5:.5"), (12, "G5:3 r:1"), (15, "r:1 D5:.5 G5:1.5 r:1")): s.mel("hyp", B + i, t, v=90, beat=1e-9)
shut("サビ1")
# ============ 5. 看守の手 ============
B = AT["看守の手"]; ambs(B, 9, 84)
for i in range(10):
    b = B + i; comp("deep", b, "O_______________", V=PAD, v=76); comp("air", b, "O_______________", v=58); s.add("sub", b * 4, 3.8, RT[name(ch(b))] + (12 if RT[name(ch(b))] < 32 else 0), 82)
    if i < 9: dr(b, v=.78, st="chl", K=("o.....o.........", "o.........o.....")[i % 2], S="........o.......", HC=("x.-.x.-.x.-.x-x-", "x.-.x.-.x-x.-.x.")[i % 2])
s.mel("pno", B, "r:3 C5:.5- A4:.5- | r:2.5 E4:.5- G4:1- | r:3 A4:.5- F4:.5- | r:3 D5:1- | r:3 C5:.5- A4:.5- | r:3.5 E5:.5- | r:3.5 D5:.5- | r:3 F5:.5- D5:.5-", v=86, gate=1.5)
dr(B + 9, K="o...o...o.......", T4="..x.x.x.oo......", S="....x.x.oO......"); wall(B + 9, "D.......D.......", "D.......D.......", 104); bl(B + 9, "r-r-r-r-r-......", 104)
held("pno", "看守の手"); shut("看守の手")
# ============ 6. 十分おき（四つ打ち。2小節ごとに、壁の打つ数がふえていく） ============
B = AT["十分おき"]; NHIT = [2, 3, 5, 6]
for i in range(12):
    b = B + i; k4 = "o...o...o...o..."; dr(b, st="hk", v=.96, K=k4, O="..o...o...o...o.", H="x.x-x.x-x.x-x.x-", S="....o.......o..." if i >= 4 else "................"); bl(b, "..r-..r-..r-..r-", 104 + i, "ana"); comp("stb", b, ("...o..o....o..o.", "...o..o.........")[i % 2], v=90 + i, gate=.8); comp("gat", b, "O_______________", v=76 + i)
    if i >= 8: wall(b, ("D.......D...D...", "D.....D.....D.D.")[i % 2], ("D...............", "D.......D.......")[i % 2], 102 + i); bl(b, ("r-r-r-r-r-r-5-i-", "r-r-r-r-r-r-r-i-")[i % 2], 100 + i // 2); dr(b, v=.98, K=k4, S=("....o.......o..-", "....o..-....o...")[i % 2], RD="x.x.x.x.x.x.x.x.", **({"C1": "o..............."} if i == 8 else {})); comp("pno", b, "O___O___O___O___", v=90 + i)
for j, n in enumerate(NHIT):      # 壁が鳴る: リフの終わりから2つ・3つ・5つ・6つ
    c = ch(B + j * 2 + 1); f0 = {"D": 5, "Bb": 1, "G": 10, "Eb": 6}[name(c)]
    for i in range(8 - n, 8):
        t = (B + j * 2) * 4 + HIT[i] / 4; d = (GP[i] if i < 7 else 3.4) / 4; sh = P(f0) if i != 6 else P(max(0, f0 - 1)); ch_(gl, t, d * .97, sh, 112 + j * 2, .006); ch_(gr, t + .004, d * .97, sh, 110 + j * 2, .007); s.add("bs", t, d * .96, 33 + (f0 if i != 6 else max(0, f0 - 1)), 112); s.hit("dr", t, "K", 118); s.hit("dr", t, ("C1", "O")[i % 2] if i > 5 else "T4", 108)
    s.hit("dr", (B + j * 2) * 4 + 7, "S", 118)
pulse(B, 8, "D3", 74); dr(B + 7, S="..........x.o...", T4="..............oo"); dr(B + 11, S="..oO............", T4="..o.............")
line(ld, B + 8, "C5:4~ | D5:4~ | E5:4~", 90)
shut("十分おき", 1.5)
# ============ 7. サビ2 ============
B = AT["サビ2"]; chorus(B, 0, 8, 2, v=2, k=1); chorus(B, 8, 16, 3, v=3); fill(B + 3, "flam"); fill(B + 7, "hands"); fill(B + 11, "tom"); dr(B + 15, S="..o.oooO........", T4="....o.oo........")
for i in range(15): s.six("oct", B + i, {0: "E4 E5 A4 E5 C5 E5 A4 E4 E5 A4 C5 E5 A4 E5 C5 A4", 1: "D4 D5 G4 D5 B4 D5 G4 D4 D5 G4 B4 D5 G4 D5 B4 G4"}[1 if name(ch(B + i)) in "G" or ch(B + i) in ("Em7", "Em7/G") else 0] if ch(B + i) not in ("Fmaj7", "Bbmaj7", "Dm9", "Dm7") else "D4 D5 A4 D5 F5 D5 A4 D4 D5 A4 F4 D5 A4 D5 F5 A4" if ch(B + i)[0] != "F" else "C4 C5 A4 C5 F5 C5 A4 C4 C5 A4 F4 C5 A4 C5 F5 A4", v=80)
for i, t in ((0, "A4:4~"), (1, "B4:4~"), (2, "C5:4~"), (3, "r:2 G4:1 C5:1"), (4, "D5:4~"), (5, "E5:4~"), (6, "F5:4~"), (7, "E5:3~ r:1"), (13, "D5:4~"), (14, "C5:4~")): line(ld, B + i, t, 90)
shut("サビ2")
# ============ 8. 五分おき（倍の速さ。いちばん速い歌） ============
B = AT["五分おき"]; TW = ("..o...o...o...o.", "..o...o...o.-.oo"); KT = ("o...o.x.o...o.x.", "o.x.o...o.x.o.x."); GA = ("D...D.d.D...D.d.", "D.d.D...D.d.D.D.", "D...D.d.D.d.D...", "D.d.D.d.D...D.d.")
for i in range(16):
    b = B + i; wall(b, GA[i % 4], ("D.......D.......", "D.......D...D...")[i % 2], 104 + i // 4); bl(b, ("r-r-r-r-r-r-5-i-", "r-r-R-r-r-r-r-i-")[i % 2], 106); comp("saw", b, ("O_____o_________", "O_______O_____o_")[i % 2], v=86 + i // 2)
    if i < 8: dr(b, K=KT[i % 2], S=TW[i % 2], HC="x...x...x...x...", **({"C1": "o..............."} if i % 4 == 0 else {}))
    else: dr(b, K=("oo..oo..oo..oo..", "oo..oo..oooooooo")[i % 2], S=TW[i % 2], RD="x...x...x...x...", **({"C1": "o..............."} if i % 4 == 0 else {}))
for i in (3, 7, 11): dr(B + i, S="............oooO", T4="...........o..oo")
for i, t in ((1, "r:3.5 E5:.25 G5:.25"), (3, "r:3.5 F5:.25 D5:.25"), (5, "r:3.5 C5:.25 E5:.25"), (7, "r:3.5 D5:.25 F5:.25"), (9, "r:3.5 B4:.25 D5:.25"), (13, "r:3.5 D5:.25 G5:.25")): s.mel("hyp", B + i, t, v=96, beat=1e-9)
pulse(B, 14, "A3", 72, acc=(3, 6, 11, 14, 19, 22, 27, 30)); B2 = (B + 15) * 4
for g in ("ol", "orr", "bs", "dr", "saw"): cut(g, B2, B2 + 4)
for k, (q, f) in enumerate(((0, 1), (.5, 1), (1, 0), (1.5, 0))): ch_(gl, B2 + q, .46, P(f), 116 + k); ch_(gr, B2 + q + .004, .46, P(f), 114 + k); s.add("bs", B2 + q, .46, 33 + f, 114); s.hit("dr", B2 + q, "K", 120); s.hit("dr", B2 + q, "S", 108 + k * 5); s.hit("dr", B2 + q + .25, "K", 110)
shut("五分おき")
# ============ 9. 門（半分の速さ。縮んで、ひらく） ============
B = AT["門"]; WID = [0, 1, 3, 6, 10, 15, 21, 28]
riff(B, "a", v=4, st=2, last=3.6, ans=False, low=("sub",))
for i, f in enumerate((7, 6, 5, 3, 1, 0, 0, 1)):      # ひらく: 1・2・3・4・5・6・7
    t = (B + 4) * 4 + WID[i] / 2; d = (i + 1 if i < 7 else 3.8) / 2; GL_, GR_ = (ol, orr) if d >= 1 else (gl, gr); ch_(GL_, t, d * .97, RP(f), 118, .006, 1 if i == 4 else 0, .08); ch_(GR_, t + .004, d * .97, RP(f), 116, .007, 1 if i == 4 else 0, .08); s.add("bs", t, d * .96, 33 + f, 116); s.add("sub", t, d * .97, 33 + f, 104); [s.add("pno", t, d * .95, 33 + f + o, 110 - o // 3) for o in (0, 12, 24)]; s.hit("dr", t, "K", 124)
riff(B + 8, "c", v=6, st=2, last=3.6, ans=False, low=("sub",))
for i in range(12):
    b = B + i; dr(b, S="........O.......", RB="x...x...x...x...", **({"C1": "o...............", "CH": "x..............."} if i % 4 == 0 else {}))
for b0, T in ((B, [x / 2 for x in ANS]), (B + 4, [2.25, 4, 6.5, 9, 12.5]), (B + 8, [x / 2 for x in ANS])):      # うなる低音が、すき間で打ち返す
    for k, t in enumerate(T): s.add("gro", b0 * 4 + t, .62 if k < 3 else .4, (45, 43, 46, 45, 48, 46)[k % 6], 112); s.add("gro", b0 * 4 + t + .75, .3, (40, 40, 41, 39, 40, 41)[k % 6], 104) if k < 2 else None
for i in (3, 7): dr(B + i, K="..............oo", S="..............-.")
for i in range(11): comp("gat", B + i, "O_______________", V={"Am": "A4,D5"}, v=92)      # すき間を、刻むパッドでうめる
[s.add("saw", (B + 4 + i * 2) * 4, 7.6, n2m(p), 92 + i * 4) for i in range(2) for p in ("A4", "D5")]; s.dr("dr", B + 11, K="oooo............", S="o.oO............")
shut("門")
# ============ 10. 水の底 ============
B = AT["水の底"]; ambs(B, 11, 80)
PQ = ("F2:1- C3:.5- A3:.5- C4:2-", "F2:1- C3:.5- A3:.5- G4:2-", "E2:1- C3:.5- G3:.5- C4:2-", "E2:1- G3:.5- C4:.5- E4:2-", "D2:1- A2:.5- F3:.5- A3:2-", "D2:1- A2:.5- F3:.5- C4:2-", "Bb1:1- F2:.5- D3:.5- A3:2-", "Bb1:1- F2:.5- D3:.5- F3:2-", "A1:1- E2:.5- C3:.5- G3:2-", "A1:1- E2:.5- C3:.5- E3:2-", "Bb1:1- F2:.5- D3:.5- F3:2-", "C2:1- r:3")
for i in range(12):
    b = B + i; comp("deep", b, "O_______________", V=PAD, v=70 + (i >= 8) * 4); comp("air", b, "O_______________", v=54); s.mel("pno", b, PQ[i], v=96, gate=1.7); i >= 4 and i < 11 and s.add("sub", b * 4, 3.8, RT[name(ch(b))] + (12 if RT[name(ch(b))] < 32 else 0), 78)
    if 8 <= i < 11: dr(b, v=.7 + (i - 8) * .1, K="o...o...o...o...", T4="..x...x...x...x." if i > 8 else "................")
dr(B + 11, S="oooO............", T4="..oo............", K="o.o.............")
held("pno", "水の底"); shut("水の底")
# ============ 11. 一分おき（縮みきるたび、倍の速さで、もう一度縮む） ============
B = AT["一分おき"]; q0 = B * 4; UPS = "Dm7 Em7 Fmaj7 G Am7 Bbmaj7 C".split()
for k in [k for k in CH if B - .01 <= k < B + LEN["一分おき"]]: del CH[k]
for st_, cs in ((2, UPS), (4, UPS), (8, ["C"] * 7)):      # 8分・16分・32分の、7・6・5・4・3・2・1。和音も、打つたびに1段ずつ上る。3回めは太鼓だけ（ギターとベースは、のばしたまま）
    t = q0
    for i, n in enumerate(GP):
        c = cs[i]; CH[t / 4] = c; d = n / st_; e = max(.1, d * .97); fr = {"D": 5, "E": 7, "F": 8, "G": 10, "A": 0, "Bb": 1, "C": 3}[name(c)]
        if st_ < 8 or i == 0:
            e2 = 3.4 if st_ == 8 else e; GL_, GR_ = (ol, orr) if e2 >= .9 else (gl, gr); ch_(GL_, t, e2, P(fr), 108 + i, .006); ch_(GR_, t + .004, e2, WR[c] if d >= .5 or st_ == 8 else P(fr), 106 + i, .007); s.add("bs", t, e2, RT[name(c)], 110 + i); s.hit("dr", t, "K", 120); [s.add("pno", t, e2, n2m(p), 90 + i * 2) for p in (HI[c] + "," + PAD[c]).split(",")]; [s.add("saw", t, e2, n2m(p), 88 + i * 2) for p in HI[c].split(",")]
        s.hit("dr", t, "S", (104 + i * 2) if st_ < 8 else 78 + i * 6); i % 2 == 0 and st_ < 8 and s.hit("dr", t, "T4", 98); i == 0 and s.hit("dr", t, "C1", 112); t += d
    q0 = t
CH[q0 / 4] = "C"; _K[:] = sorted(CH)
for i in range(7): b = B + i; dr(b, st="hk", v=.9 + i * .02, K="o...o...o...o..." if i < 6 else "................", H="x.x.x.x.x.x.x.x.")
for i in range(20): q = B * 4 + i; q < q0 - 3.6 and [s.add("ana", q + .5 + j * .25, .22, RT[name(ch((q + .5) / 4))], 100 + i // 2) for j in range(2)]
_e = q0 / 4 - B; assert 6 <= _e < 6.2, _e      # 縮みは 24.5 拍で終わる。のこりは、ツーバスと全員の2つ打ち
for k in range(6): s.hit("dr", q0 + k * .25, "K", 112 + k)
for k, q in enumerate((q0, q0 + .75, q0 + 1.5)): hit_(q, .7, "C", 114 + k * 2, ("C1", "C2", "C1")[k])
dr(B + 6, S="..........oO....", T4="..........oo....", K="........o.o.....")
shut("一分おき", 1.5)
# ============ 12. サビ3（低音が、はじめて上りだす） ============
B = AT["サビ3"]; chorus(B, 0, 8, 2, v=5, up=True, k=1); chorus(B, 8, 16, 1, v=5, up=True); chorus(B, 16, 20, 3, v=6, up=True); fill(B + 3, "hands"); fill(B + 7, "tom"); fill(B + 11, "sync"); fill(B + 15, "four"); dr(B + 19, S="........ooooooO.", T4="..........o.o.o.")
OC = {"F": "C4 C5 A4 C5 F5 C5 A4 C4 C5 A4 F4 C5 A4 C5 F5 A4", "G": "D4 D5 G4 D5 B4 D5 G4 D4 D5 G4 B4 D5 G4 D5 B4 G4", "A": "E4 E5 A4 E5 C5 E5 A4 E4 E5 A4 C5 E5 A4 E5 C5 A4", "Bb": "D4 D5 A4 D5 F5 D5 A4 D4 D5 A4 F4 D5 A4 D5 F5 A4", "C": "E4 E5 G4 E5 C5 E5 G4 E4 E5 G4 C5 E5 G4 E5 C5 G4", "D": "D4 D5 A4 D5 F5 D5 A4 D4 D5 A4 F4 D5 A4 D5 F5 A4", "E": "E4 E5 G4 E5 B4 E5 G4 E4 E5 G4 B4 E5 G4 E5 B4 G4"}
for i in range(20): s.six("oct", B + i, OC["C" if ch(B + i) == "C/E" else name(ch(B + i))], v=84)
for i, t in ((0, "A4:4~"), (1, "B4:4~"), (2, "C5:4~"), (3, "D5:4~"), (4, "E5:4~"), (5, "F5:4~"), (6, "G5:4~"), (7, "A5:3~ r:1"), (12, "A4:4~"), (13, "C5:4~"), (14, "F5:4~"), (15, "G5:4~"), (18, "D5/2:4~"), (19, "G5/2:3.5~ r:.5")): line(ld, B + i, t, 94)
for st in s.P: cut(st, (B + 19) * 4 + 3.5, 1e9)      # 「これが ぼくの」で、全部が止まる。1小節の無音
# ============ 13. 産声 ============
B = AT["産声"]      # つづけて「あの手」まで（はじめの4小節は、半分の速さで大きく）
for i in range(12):
    b = B + i; q = i % 4; c = ch(b); r = {"F": 29, "E": 28, "D": 38, "C": 36, "Bb": 34, "A": 33, "G": 31}[name(c)]; full = i >= 4
    wall(b, ("D...............", "D.......D.......")[i % 2] if not full else QL[q], "D..............." if not full else QR[q], 112); bl(b, "r-----r-r-----r-" if not full else ("r-r-r-r-r-r-r-r-", "r-r-r-R-r-r-r-i-")[i % 2], 108, R0={**RT, name(c): r}); s.add("ree", b * 4, 3.9, r + (12 if r < 34 else 0), 92)
    comp("saw", b, "O_______________" if not full else SW[q], v=106); comp("pno", b, "O_______O_______" if not full else ("O_____O___O_o_o_", "O___o_O_____O___")[i % 2], v=100)
    if not full: dr(b, v=1.04, K=("o.....o.....o...", "o.....o...o.....")[i % 2], S="........O.......", RD="o...x...o...x...", **({"C1": "o..............."} if i % 2 == 0 else {}))
    else: dr(b, v=1.03, K=KB[q], S=SB[q], RD="o.x.o.x.o.x.o.x.", **({"C1": "o..............."} if i % 4 == 0 else {"C2": "o..............."} if i % 4 == 2 else {}))
    i >= 4 and s.six("oct", b, OC["C" if c == "C/E" else name(c) if c != "F/A" else "F"] if c != "Gm7" else "D4 D5 G4 D5 Bb4 D5 G4 D4 D5 G4 Bb4 D5 G4 D5 Bb4 G4", v=86)
b = B + 10; q = b * 4 - 1      # 「あの 看守の 手だ」: 全員の一打が、ここでも1拍早く来る。そのひびきの上で、言葉だけが残る
for st in ("dr", "bs", "ree", "saw", "pno", "oct", "ol", "orr", "hyp"): cut(st, q, (b + 1) * 4)
hit_(q, 4.9, "Dm7", 118, "C1"); [s.add("saw", q, 4.9, n2m(p), 104) for p in HI["Dm7"].split(",")]; [s.add("pno", q, 4.9, n2m(p), 108) for p in ("D2", "D3", "A3", "D4", "F4", "A4")]; dr(b, S="..............oO", T4="............o.oo")
fill(B + 3, "four"); fill(B + 7, "tom"); dr(B + 11, S="....o...oooooooO", T4="..........o.o.oo")
for i, t in ((0, "r:3.5 E5:.5"), (1, "r:3.5 G5:.5"), (2, "r:3.5 F5:.5"), (7, "r:2.5 G5:.5")): s.mel("hyp", B + i, t, v=100, beat=1e-9)
for i, t in ((4, "A4:4~"), (5, "B4:4~"), (6, "C5:4~"), (7, "E5:3~ r:1"), (8, "F5:4~"), (9, "G5:4~"), (10, "A5:4~"), (11, "A5:3~ r:1")): line(ld, B + i, t, 96)
# ============ 14. はじめまして → 15. 一撃（ぴったり、拍の上） ============
B = AT["はじめまして"]; ambs(B, 7, 78)
for i in range(7): b = B + i; comp("deep", b, "O_______________", V=PAD, v=76); comp("air", b, "O_______________", v=52); s.add("sub", b * 4, 3.8, RT[name(ch(b))] + (12 if RT[name(ch(b))] < 32 else 0), 84); s.mel("pno", b, ("F2:1- C3:.5- A3:.5- C4:2-", "E2:1- C3:.5- G3:.5- E4:2-", "D2:1- A2:.5- F3:.5- A3:2-", "Bb1:1- F2:.5- D3:.5- A3:2-", "F2:1- C3:.5- A3:.5- C4:2-", "D2:1- A2:.5- F3:.5- C4:2-", "Bb1,F2,D3,A3:4-")[i], v=94, gate=1.6)
held("pno", "はじめまして"); [cut(st, (B + 7) * 4 + 2, 1e9) for st in s.P]
Q = AT["一撃"] * 4; ch_(gl, Q, 8.4, "0-0-0-2-x-x", 120, .008); ch_(gr, Q + .004, 8.4, "0-0-0-2-x-x", 118, .009); ol.strum(Q, 8.4, "0-0-0-x-x-x", "D", 116, .01); orr.strum(Q + .006, 8.4, "x-0-0-2-x-x", "D", 114, .012); s.add("bs", Q, 8.2, 33, 118); s.add("ree", Q, 7.0, 33, 100); s.add("sub", Q, 6.0, 33, 104); [s.hit("dr", Q, k, 122) for k in ("K", "S", "C1", "C2", "T4")]; [s.add("saw", Q, 5.0, n2m(p), 104) for p in ("A3", "E4", "A4", "E5")]; [s.add("pno", Q, 8.0, n2m(p), 116) for p in ("A1", "A2", "E3", "A3", "E4", "A4")]
# ============ 歌（助詞の「は」「へ」は「わ」「え」と歌う。っ＝短い間） ============
SING = {
    "二百八十の夜": "r0.5 A3つ0.5 A3め0.5 C4で0.5 r0.5 D4か0.5 C4べ0.5 A3に0.5 | r0.5 E4ほ0.25 r0.25 E4た0.5 D4き0.5 C4ず1.5 r0.5 | r0.5 D4に0.5 D4ひゃ0.5 D4く0.5 F4は0.5 F4ち0.5 D4じゅ0.5 C4う0.5 | r0.5 D4よ0.5 F4る0.5 D4わ0.5 r0.5 C4な0.5 Bb3が0.5 A3い0.5 | r0.5 E4さ0.5 E4か0.5 G4さ0.5 E4づ0.5 D4り0.5 C4で1 | r0.5 E4い0.5 G4き0.5 A4を0.5 r0.5 G4こ0.5 E4ろ0.5 D4し0.5 | r0.5 D4こ0.5 F4ぶ0.5 G4し0.5 r0.5 Bb4だ0.5 A4け0.5 G4わ0.5 | r0.5 F4ひ0.5 G4ら0.5 Bb4か0.5 G4な0.5 F4い1.5 | A4い0.25 r0.25 A4ぽ0.5 G4ん0.5 A4の0.5 r0.5 C5つ0.5 A4な0.5 G4に0.5 | r0.5 A4い0.5 C5か0.5 A4さ0.5 F4れ0.5 G4て1.5 | r0.5 Bb4か0.5 A4お0.5 G4も0.5 r0.5 D5し0.5 C5ら0.5 Bb4ぬ0.5 | r0.5 D5だ0.5 C5れ0.5 Bb4か0.5 A4の0.5 G4う0.5 A4た1 | r0.5 C5か0.5 C5べ0.5 A4の0.5 r0.5 C5む0.5 D5こ0.5 C5う0.5 | A4で0.5 r0.5 E4に0.5 G4じ0.5 A4ん0.5 C5で0.5 A4る1 | r0.5 D5て0.5 D5き0.5 C5か0.5 r0.5 D5み0.5 F5か0.5 D5た0.5 | C5か1 r0.5 E4こ0.75 E4じ0.75",
    "サビ1": "C5あ1.5 B4け0.5 A4ろ1 E4よ0.5 E4る0.5 | D5の1 C5つ0.5 B4ぎ0.5 G4め0.5 A4を0.5 E4い0.5 E4き0.5 | E5の1.5 D5し0.5 C5か0.5 A4た0.5 C5も1 | r0.5 D5し0.5 D5ら0.5 C5な0.5 B4い0.5 G4く0.5 A4せ0.5 G4に0.5 | F4あ0.5 A4た0.5 D5ま1 C5か0.5 A4ら1.5 | r0.5 G4ひ0.5 A4か0.5 C5り1 D5え1.5 | D5な1 C5ま0.5 A4え0.5 C5も0.5 D5な0.5 A4い1 | r0.5 G4ま0.5 E4ま0.5 A4で1.5 E4か0.5 G4み0.5 | C5つ1 E5け1.5 r0.5 D5あ0.5 C5の0.5 | A4ま0.5 C5ぶ0.5 A4し1 G4さ0.5 A4に1.5 | r0.5 G4い0.5 B4た0.5 B4い0.5 D5な0.5 B4ら1 r0.5 | r0.5 A4そ0.5 A4れ0.5 C5が0.5 D5く0.5 C5う0.5 A4き0.5 F4だ0.5 | r0.5 E4よ0.5 G4ん0.5 C5で0.5 D5い0.5 E5る1.5 | r0.5 D5こ0.5 D5え0.5 F5が0.5 D5す0.5 C5る1.5 | E5い1 C5ま1 r0.5 C5こ0.5 C5わ0.5 D5し0.5 | B4に0.5 A4い0.5 G4く2",
    "看守の手": "r1 C5お0.5 C5り0.5 A4に0.5 r0.5 G4し0.5 A4て0.5 | G4わ1 r0.5 E4あ0.5 G4た0.5 G4た0.5 C5か0.5 G4い0.5 | r0.5 A4か0.5 A4ん0.5 C5しゅ0.5 A4に0.5 r0.5 F4し0.5 A4て0.5 | G4わ1 r0.5 F4や0.5 A4さ0.5 C5し0.5 A4い0.5 A4て0.5 | r0.5 C5か0.5 C5べ0.5 D5ご0.5 C5し0.5 A4に1 r0.5 | r0.5 G4せ0.5 C5な0.5 B4か0.5 G4を0.5 E4な0.5 G4ぞ0.5 E4る0.5 | r0.5 Bb4ま0.5 A4い0.5 Bb4ば0.5 D5ん0.5 D5お0.5 C5な0.5 Bb4じ0.5 | r0.5 D5う0.5 D5た0.5 C5を0.5 A4う0.5 F4た0.5 A4う1 | r4 | r2.5",
    "十分おき": "D4じゅ0.25 r0.25 D4ぷ0.5 D4ん0.5 F4お0.5 D4き0.5 F4に0.5 r1 | A4か0.5 A4べ0.5 F4が0.5 G4な0.5 A4る0.5 r1.5 | D4ご0.5 D4ふ0.5 D4ん0.5 F4お0.5 F4き0.5 D4に0.5 r1 | Bb4い0.5 A4き0.5 F4が0.5 A4つ0.5 Bb4ま0.5 A4る0.5 r1 | G4み0.5 G4ず0.5 G4が0.5 Bb4ぬ0.5 A4け0.5 G4る0.5 r1 | D5ほ0.5 D5し0.5 Bb4が0.5 C5ち0.5 D5ぢ0.5 C5む0.5 r1 | Bb4せ0.5 Bb4ま0.5 D5く0.5 C5な0.5 Bb4る1 r1 | D5せ0.5 D5ま0.5 F5く0.5 Eb5な0.5 D5る0.5 r1.5 | r0.5 C5さ0.5 C5き0.5 A4に0.5 r0.5 A4う0.5 C5ご0.5 D5い0.5 | D5た1 r0.5 D5ほ0.5 D5う0.5 Bb4の1 r0.5 | E5か1 C5ち1 E5だ2 | r1 E4こ0.75 E4じ0.75",
    "サビ2": "C5あ1.5 B4け0.5 A4ろ1 E4よ0.5 E4る0.5 | D5の1 C5つ0.5 B4ぎ0.5 G4め0.5 A4を0.5 E4ま0.5 E4ぶ0.5 | E5た1 D5の0.5 D5あ0.5 C5け0.5 A4か0.5 C5た1 | r0.5 D5し0.5 D5ら0.5 C5な0.5 B4い0.5 G4く0.5 A4せ0.5 G4に0.5 | D5ほ0.5 D5ね0.5 C5ま0.5 A4で0.5 r0.5 A4た0.5 C5た0.5 A4ん0.5 | G4で1 r0.5 C5く0.5 D5ぐ1 C5れ1 | D5も0.5 D5ど0.5 C5る0.5 A4み1 C5ち0.5 A4わ1 | r0.5 G4も0.5 E4う0.5 G4な1 A4い0.5 E4か0.5 G4み0.5 | C5つ1 E5け1.5 r0.5 D5あ0.5 C5の0.5 | A4つ0.5 C5め0.5 A4た1 G4さ0.5 A4に1.5 | r0.5 G4し0.5 B4み0.5 B4る0.5 D5な0.5 B4ら1 r0.5 | r0.5 A4そ0.5 A4れ0.5 C5が0.5 D5あ1 C5さ0.5 A4だ0.5 | r0.5 E4む0.5 G4こ0.5 C5う0.5 D5で0.5 E5も1.5 | r0.5 D5さ0.5 D5け0.5 F5ん0.5 D5で0.5 C5る1.5 | E5い1 C5ま1 r0.5 C5た0.5 C5す0.5 D5け0.5 | B4に0.5 A4い0.5 G4く1",
    "五分おき": "r0.5 A4ね0.5 A4じ0.5 A4れ0.5 C5て0.5 r0.5 A4ま0.5 A4わ0.25 r0.25 | G4て0.5 r0.5 E4つ0.25 r0.25 A4か0.5 C5え0.5 A4て1 r0.5 | r0.5 C5か0.5 C5た0.5 C5か0.5 D5ら0.5 C5さ0.5 A4き0.5 G4に0.5 | r0.5 D5ぬ0.5 C5け0.5 D5る0.5 F5の0.5 D5か1 r0.5 | A4い0.25 r0.25 A4か0.5 A4い0.5 r0.5 C5ひ0.5 A4い0.5 G4て0.5 r0.5 | A4に0.5 C5か0.5 C5い0.5 r0.5 E5お0.5 D5す1 r0.5 | r0.5 Bb4こ0.5 Bb4の0.5 Bb4ほ0.5 D5し0.5 Bb4ご0.5 G4と0.5 r0.5 | A4ち0.5 A4ぢ0.5 C5ん0.5 D5で0.5 r0.5 F5く0.5 D5る1 | r0.5 C5こ0.5 C5こ0.5 A4ま0.5 C5で0.5 D5き0.5 C5た0.5 A4ら0.5 | r0.5 D5も0.5 D5ど0.5 B4れ0.5 D5な0.5 E5い1 r0.5 | r0.5 E5つ0.5 E5な0.5 C5の0.5 r0.5 D5な0.5 C5が0.5 A4さ0.5 | G4も0.5 r0.5 C5た0.5 C5り0.5 E5や0.5 D5し0.5 C5な0.5 D5い0.5 | r0.5 C5だ0.5 C5れ0.5 A4か0.5 C5が0.5 D5む0.5 C5こ0.5 A4う0.5 | B4で0.5 r0.5 D5な0.5 D5い0.5 E5て0.5 D5る1 r0.5 | r0.5 D5ど0.5 D5う0.5 F5し0.5 D5て1.5 r0.5 | r2",
    "門": "r4 | r4 | r4 | r4 | A4あ1.5 C5と2 r0.5 | D5す1.5 E5こ2 r0.5 | D5し3.5 r0.5 | r4 | r4 | r4 | r4 | r1",
    "水の底": "r1 C5こ0.5 C5こ0.5 A4を0.5 r0.5 C5お0.5 D5り0.5 | C5だ0.5 A4と1 r0.5 A4お0.5 C5も0.25 r0.25 C5て0.5 A4た0.5 | r0.5 G4は0.5 G4じ0.5 C5め0.5 G4て0.5 E4か0.5 G4べ0.5 G4を0.5 | r0.5 C5け0.25 r0.25 C5た0.5 E5よ1 D5る0.5 C5に1 | r0.5 A4あ0.5 D5な0.5 D5た0.5 C5わ0.5 A4い0.5 C5た0.5 A4が0.5 | F4る1 r0.5 F4か0.5 A4わ0.5 C5り0.5 A4に1 | r0.5 D5こ0.5 D5え0.5 F5を0.5 D5あ0.5 C5げ0.5 D5て1 | r0.5 A4わ0.5 C5ら0.25 r0.25 C5た0.5 D5ん0.5 A4だ1.5 | r4 | r4 | r0.5 D5い0.5 F5く1 E5よ2 | r1",
    "一分おき": "r0.5 A4も0.5 A4う0.5 r0.5 A4か0.5 C5ぞ0.5 C5え0.5 A4る0.5 | r0.5 B4ひ0.5 D5ま0.5 B4も0.5 G4な0.5 B4い1.5 | r0.5 C5い0.5 C5き0.5 A4を0.5 C5す0.5 D5う0.5 C5ば0.5 A4しょ0.5 | B4わ0.5 r0.5 D5す0.5 D5ぐ0.5 B4そ0.5 D5こ0.5 E5だ1 | r4 | r4 | r2.5 E4こ0.75 E4じ0.75",
    "サビ3": "C5あ1.5 B4け0.5 A4ろ1 E4せ0.5 E4か0.5 | D5い0.5 D5の0.5 C5つ0.5 B4ぎ0.5 G4め0.5 A4を0.5 E4は0.5 E4い0.5 | E5の1 D5う0.5 C5み0.5 C5を0.5 r0.5 D5ぜ0.5 D5ん0.5 | D5ぶ0.5 F5す0.5 D5て1 C5て1.5 r0.5 | E5ま0.5 E5ぶ0.5 D5し0.5 C5く0.5 G4て1 r1 | r0.5 A4な0.5 C5に0.5 D5も0.5 C5み0.5 A4え0.5 C5な0.5 D5い0.5 | r0.5 B4な0.5 D5ま0.5 D5え0.5 E5を1.5 r0.5 | r0.5 C5よ0.5 A4ば0.5 C5れ0.5 A4た1 E4か0.5 G4み0.5 | B4つ1 D5け1.5 r0.5 D5こ0.5 D5の0.5 | C5く0.5 E5う0.5 C5き1 D5に2 | r0.5 D5い0.5 D5た0.5 C5い0.5 D5の0.5 F5わ1 r0.5 | r0.5 E5そ0.5 E5と0.5 C5に0.5 D5で0.5 E5た0.5 D5か0.5 C5ら0.5 | r0.5 D4よ0.5 F4ん0.5 A4で0.5 D5い0.5 F5る1.5 | r0.5 E5こ0.5 E5え0.5 D5が0.5 C5す0.5 G4る1.5 | F5い1 C5ま1 r0.5 C5あ0.5 D5い0.5 E5に0.5 | D5い1 B4く2 r1 | r0.5 E5き0.5 E5こ0.5 C5え0.5 E5る1 C5か1 | r0.5 F5こ0.5 D5れ1 C5が2 | E5ぼ1 D5く1 E5の5.5 | r0.5 | r4",
    "産声": "A4あ0.5 C5ー1.5 A4ー1.5 r0.5 | A4あ0.5 C5ー1 G4ー2 r0.5 | A4あ0.5 D5ー1.5 A4ー1.5 r0.5 | A4あ0.5 E5ー1.5 C5ー0.75 r0.25 E4つ0.5 E4な0.5",
    "あの手": "C5が1.5 B4き0.5 A4れ1 E4る0.5 E4お0.5 | D5と1 C5が0.5 B4し0.5 G4て1 E4だ0.5 E4き0.5 | E5と1.5 D5め0.5 C5た1 A4て0.5 C5を0.5 | r0.5 D5し0.25 r0.25 D5て0.5 C5い0.5 G4る1 E4か0.5 E4べ0.5 | C5ご1.5 B4し0.5 A4に1 E4せ0.5 E4な0.5 | D5か1 C5を0.5 B4な0.5 A4ぞ0.25 r0.25 G4た0.5 E4あ0.5 E4の0.5 | F5か1 E5ん1 D5しゅ1 C5の1 | D5て1 F5だ2.5 r0.5",
    "はじめまして": "r1 C5さ0.5 C5き0.5 A4に1 r1 | r0.5 A4な0.5 C5い0.5 G4て0.5 G4い0.5 C5た0.5 D5の0.5 C5わ0.5 | r1 A4あ1 D5な1 D5た1 | C5だ0.75 r0.25 A4た2 r1 | r4 | r1 A4は0.5 A4じ0.5 C5め0.5 D5ま0.5 C5し0.5 A4て2.5 | r2 | r4"}
def sung(n, t):
    """小節をまたいでのばす音は、次の小節の頭に食いこむ。場面の最後の小節は、短いことがある"""
    o = []; q = 0.0; L = t.split("|"); assert len(L) == math.ceil(LEN[n]), (n, len(L))
    for i, bar in enumerate(L):
        for k in bar.split():
            if k[0] == "r": q += float(k[1:]); continue
            m = re.match(r"([A-G][#b]?\d)([ぁ-ゖー]+)([\d.]+)$", k); assert m, k; o.append((AT[n] * 4 + q, float(m[3]), n2m(m[1]), m[2])); q += float(m[3])
        e = min(LEN[n], i + 1) * 4; assert q >= e - 1e-6 and q < e + 3.6, (n, i + 1, q, bar)
    assert abs(q - LEN[n] * 4) < 1e-6, (n, q); return o
NOTES = sorted(e for n, t in SING.items() for e in sung(n, t))
def where(q):
    """拍 → (場面, 場面の中の拍)"""
    for n, _ in SC:
        if AT[n] * 4 - .01 <= q < FIN(n) - .01: return n, q - AT[n] * 4
    return SC[-1][0], 0.0
def tune(x):
    """1音ずつの歌い方。夜は低く、短く。サビは頭と跳ぶ音を強く。早口はまっすぐ。水の底は、話すように"""
    n, q = where(x["bar"] * 4 + x["pos"]); k = KIND.get(n, "verse"); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if n == "産声": return ("!" if x["kana"] == "あ" else "") + ("~" if L >= 1.4 else "")
    if k == "chorus":
        if x["head"] or L >= .9 or q % 2 < .01: mk += "!"
        if up and x["midi"] >= x["prev"] + 5 and L >= .9: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if n in ("五分おき", "十分おき", "一分おき"): return "!" if x["head"] or (up and x["midi"] >= x["prev"] + 3) else ""
    if n in ("門",): return "!~"
    if q % 1 > .01 and L <= .5: mk += "?"
    if up and x["midi"] >= x["prev"] + 5 and L >= .75: mk += "/"
    return mk + ("~" if L >= 1.4 else "")
def dynamics():
    base = {"二百八十の夜": (-.10, .06), "サビ1": (.10, .18), "看守の手": (-.16, -.10), "十分おき": (0, .16), "サビ2": (.15, .22), "五分おき": (.02, .14), "門": (.10, .20), "水の底": (-.22, -.12), "一分おき": (0, .14), "サビ3": (.20, .30), "産声": (.22, .28), "あの手": (.26, .32), "はじめまして": (-.22, -.22)}; o = []
    for n, (a, z) in base.items():
        for q in range(0, int(LEN[n]), 2): st = (AT[n] + q) * 4; c = a + (z - a) * q / max(1, LEN[n] - 2); o += [[st, c - .05], [st + 3, c + .05], [st + 7.5, c]]
    return sorted(o)
VIB = {"verse": 8, "chorus": 20, "pre": 9, "bridge": 11, "build": 10, "solo": 16, "outro": 10, "サビ3": 24, "産声": 26, "あの手": 26}
_i = [round(AT[n]) for n, _ in SC] + [int(BARS)]; ISC = [(n, _i[k + 1] - _i[k]) for k, (n, _) in enumerate(SC)]; IAT = {n: _i[k] for k, (n, _) in enumerate(SC)}
VX = songvoc.Vox(s, ISC, IAT, KIND); VX.N["voc"] = NOTES; z_ = lambda n, a=0, z=None: ((AT[n] + a) * 4, (AT[n] + (LEN[n] if z is None else z)) * 4)
UNDER = sorted(sum((VX.under(NOTES, PCS, *z_(*a)) for a in (("サビ1", 4), ("十分おき", 8), ("サビ2",), ("五分おき", 8), ("門",), ("サビ3",), ("あの手",))), [])); VX.N["voc2"] = UNDER
AH = {"サビ3": ("A4 B4 A4 A4 G4 A4 B4 A4 G4 A4 A4 G4 A4 G4 A4 B4 C5 D5 E5 E5", "C5 D5 C5 D5 C5 D5 D5 C5 B4 C5 D5 C5 D5 C5 C5 D5 E5 F5 G5 G5"), "産声": ("A4 G4 A4 A4", "C5 C5 D5 C5"), "あの手": ("A4 B4 A4 G4 A4 G4 A4 A4", "C5 D5 C5 C5 C5 C5 D5 D5")}
VX.N["cho"] = sorted((AT[n] * 4 + i * 4, 3.9 if not (n == "サビ3" and i == 19) else 3.4, n2m(p) - (12 if n2m(p) > 78 else 0), "あ") for n, (a, z) in AH.items() for i, p in enumerate(a.split())); VX.N["cho2"] = sorted((AT[n] * 4 + i * 4 + .02, 3.88 if not (n == "サビ3" and i == 19) else 3.38, n2m(p) - (12 if n2m(p) > 78 else 0), "あ") for n, (a, z) in AH.items() for i, p in enumerate(z.split()))
# かけ声（だせ・あけろ・まだだ・おせ）: リフの終わりの打つ所に、3人で
SHOUT = [("ひび", 1, 3, "だせ"), ("ひび", 3, 3, "だせ"), ("ひび", 5, 2.5, "あけろ"), ("十分おき", 1, 3, "だせ"), ("十分おき", 3, 3, "だせ"), ("十分おき", 5, 3, "だせ"), ("十分おき", 7, 2.5, "まだだ"), ("五分おき", 5, 3, "おせ"), ("五分おき", 15, 0, "おせおせ"), ("門", 3, .5, "あ"), ("門", 3, 1.5, "け"), ("門", 3, 2, "ろ"), ("門", 4, 0, "ひら"), ("門", 4, 1.5, "け"), ("門", 9, 1, "いけ"), ("門", 11, 0, "いけ"), ("一分おき", 4, 0, "おせ"), ("一分おき", 4, 2, "おせ"), ("一分おき", 5, 0, "おせ"), ("一分おき", 5, 1, "おせ"), ("一分おき", 5, 2, "おせおせ"), ("一分おき", 6, .5, "いけ"), ("一分おき", 6, 1.5, "いけ")]
def shouts(p0=0):
    o = []
    for n, b, q, w in SHOUT:
        for i, k in enumerate(w): L = .5 if len(w) > 1 else 1.4; o.append(((AT[n] + b) * 4 + q + i * .5, L * .92 if i < len(w) - 1 else L, (69 if n not in ("一分おき", "五分おき") else 72) + p0 - (2 if i % 2 else 0), k))
    return sorted(o)
CALL = [("壁ごし", 1, 1.5, 430, 0), ("看守の手", 8, .5, 800, 0), ("水の底", 8, 1, 1500, 0), ("はじめまして", 4, .5, 16000, 0)]      # 壁ごしの「おいで」（ラ・ド・ラ）。場面・小節・拍・こもり方（Hz）
VX.N["call"] = sorted((AT[n] * 4 + b * 4 + q + a, L, n2m(p), k) for n, b, q, _, _ in CALL for a, L, p, k in ((0, .5, "A4", "お"), (.5, .75, "C5", "い"), (1.25, 1.5, "A4", "で")))
def tvlp(x, fc, order=4):
    """時間で動く、こもらせるフィルター（fc: サンプルごとの高さ Hz）"""
    N, H = 2048, 512; w = np.sqrt(np.hanning(N + 1)[:N]).astype(np.float32); n = len(x); X = np.pad(x, ((N, N + H), (0, 0))); o = np.zeros_like(X); g = np.zeros(len(X), np.float32); f = np.fft.rfftfreq(N, 1 / SR); F = np.pad(fc, (N, N + H), mode="edge")
    for i in range(0, len(X) - N, H): h = 1 / np.sqrt(1 + (f / F[i + N // 2]) ** (2 * order)); o[i:i + N] += np.fft.irfft(np.fft.rfft(X[i:i + N] * w[:, None], axis=0) * h[:, None], N, axis=0).astype(np.float32) * w[:, None]; g[i:i + N] += w * w
    return (o / np.maximum(g, 1e-3)[:, None])[N:N + n]
def sing(only=()):
    """歌わせる。only（voc・voc2・cho・cho2・call・gang）を書くと、そこだけ"""
    W = lambda k: not only or k in only
    if W("voc"): VX.sing("voc", NOTES, "clear", tune, VIB, dynamics(), more=dict(consonant=2.0))
    if W("voc2"): VX.sing("voc2", UNDER, "clear", lambda x: "", {"chorus": 10, "pre": 6}, [], human=.3, more=dict(blend={"voice": "teto-soft", "amount": .45}, consonant=1.15, formant=1.04))
    for k, f in (("cho", 1.03), ("cho2", 1.09)):
        if W(k): VX.sing(k, VX.N[k], "clear", lambda x: "~", {"chorus": 14}, [], human=.6, more=dict(blend={"voice": "teto-soft", "amount": .6}, consonant=1.0, formant=f))
    if W("gang"):
        G_ = [("g1", 0, 1.0, 0.0, -.55), ("g2", -5, .95, .016, .6), ("g3", 0, 1.10, .028, .05), ("g4", -12, .90, .022, 0)]; y = 0      # 3人＋1オクターブ下
        for k, p, f, d, pan in G_:
            VX.sing(k, shouts(p), "clear", lambda x: "!\\" if x["tail"] else "!", {}, [], human=.2, ends=False, more=dict(consonant=2.2, formant=f))
            x = songvoc.treat(s.load(k), bright=.5).mean(1); x = np.concatenate([np.zeros(int(d * SR), np.float32), x])[:len(x)]; a = (pan + 1) * np.pi / 4; z = np.stack([x * np.cos(a), x * np.sin(a)], 1) * (.8 if k == "g4" else 1); y = z if isinstance(y, int) else y + z
        y = sat(y / np.abs(y).max() * 1.6, 1.4, .7, os_=4); sf.write(s.path("gang"), (y * .9 / np.abs(y).max()).astype(np.float32), SR, subtype="PCM_24"); open(s.path("gang") + ".key", "w").write("gang")
    if W("call"):
        VX.sing("call", VX.N["call"], "clear", lambda x: "~", {}, [], human=.4, more=dict(blend={"voice": "teto-soft", "amount": .5}, consonant=1.3, formant=.97)); c = songvoc.treat(s.load("call"), back=True); o = np.zeros_like(c)
        for n, b, q, hz, db_ in CALL: i, j = int((s.sec((AT[n] + b) * 4 + q) - .1) * SR), int((s.sec((AT[n] + b) * 4 + q + 2.9) + .2) * SR); o[i:j] += tvlp(c[i:j], np.full(j - i, float(hz), np.float32), 3) * (1.0 if hz > 9000 else 1.25)
        sf.write(s.path("moth"), (o * .9 / np.abs(o).max()).astype(np.float32), SR, subtype="PCM_24"); open(s.path("moth") + ".key", "w").write("moth")
for n in SING:                    # 歌なしの版だけ: 声のリードが、歌の1オクターブ上で歌う
    for b, d, p, k in NOTES:
        if AT[n] * 4 <= b < FIN(n): s.add("mel", b, d * .97, p + 12, 92 + (6 if b % 1 == 0 else 0))
# ============ 混ぜる ============
def fx():
    """低い一打・鉄の板・こまかく切った太鼓（上がっていく音は使わない）"""
    import sfx; o = np.zeros((int(s.dur * SR), 2), np.float32)
    def put(x, beat, lv, at=0.0):
        i = int((s.sec(beat) - at) * SR); j = max(0, -i); i = max(0, i); m = min(len(x) - j, len(o) - i); o[i:i + m] += x[j:j + m] * 10 ** (lv / 20)
    im = sfx.make("impact", 6.0, BPM); mt = sfx.make("metalhit", 5.0, BPM); sd = sfx.make("subdrop", 4.0, BPM); gt_ = sfx.make("glitch", 1.5, BPM); q = lambda n, b=0: (AT[n] + b) * 4
    for j, k in enumerate(KICKS_): put(im[:int(2.4 * SR)] * np.linspace(1, 0, int(2.4 * SR))[:, None].astype(np.float32) ** .5, k, -12 + j * .6)
    for n, v in (("ひび", -7), ("サビ1", -8), ("サビ2", -8), ("門", -6), ("サビ3", -6), ("産声", -4), ("一撃", -4)): put(im, q(n), v)
    for b, v in ((0, -12), (4, -13), (8, -12)): put(mt, q("門", b), v)
    for n, b, v in (("ひび", 0, -10), ("門", 0, -6), ("産声", 0, -8), ("一撃", 0, -9)): put(sd, q(n, b), v)
    for n, e in (("ひび", 2), ("二百八十の夜", 1), ("五分おき", 1)):      # 場面が切れる直前に、太鼓のかけら
        z = gt_[:int(e * s.b * SR)].copy(); z[-200:] *= np.linspace(1, 0, 200)[:, None]; put(z, FIN(n) - e, -15)
    return o
def POST(M, S):
    """前奏: 壁のむこうの音。けるたびに一気にひらいて、余韻のようにこもっていく。こもりの底は、ひびがふえるほど浅くなる"""
    a, z = M.smp(AT["壁ごし"] * 4), M.smp(FIN("壁ごし")); n0 = 0
    if M.seg and M.seg[0] >= FIN("壁ごし"): return S
    t = np.arange(z - n0) / SR; T0 = [(M.smp(k) - n0) / SR for k in KICKS_]; FL = [330, 400, 480, 580, 700, 860, 1050, 1300]; y = np.full(len(t), np.log2(FL[0]))
    for j, k in enumerate(T0): i = t >= k; dec = (.42, .40, .36, .32, .28, .22, .16)[j]; y[i] = np.log2(FL[j + 1]) + (np.log2(17000) - np.log2(FL[j + 1])) * np.exp(-np.maximum(0, t[i] - k - .10) / dec)
    y = np.convolve(np.pad(y, 220, mode="edge"), np.ones(441) / 441, "valid")[:len(t)]; W_ = tvlp(S[n0:z], (2.0 ** y).astype(np.float32)); G_ = 10 ** (4.5 * (1 - np.clip((y - 8.4) / 4.6, 0, 1)) / 20)      # こもっている間は、少し持ち上げる
    S = S.copy(); f = 60; W_ = W_ * G_[:, None].astype(np.float32); w = np.ones(len(t), np.float32); w[-f:] = np.linspace(1, 0, f); S[n0:z] = W_ * w[:, None] + S[n0:z] * (1 - w)[:, None]; return S
_t0 = AT["産声"] * 4; SHAPE = [(_t0 - 4.5 - .02, 0), (_t0 - 4.5 + .10, -26), (_t0 - 4.0, -70), (_t0 - .03, -70), (_t0 - .01, 0)]      # 「これが ぼくの」のあと、1小節の無音
LOUD = {"壁ごし": -14.5, "ひび": -11.8, "二百八十の夜": -13.4, "サビ1": -12.1, "看守の手": -17, "十分おき": -13, "サビ2": -11.7, "五分おき": -12.3, "門": -11.6, "水の底": -18, "一分おき": -13, "サビ3": -11.3, "産声": -11.4, "あの手": -11.1, "はじめまして": -18.4, "一撃": -12.5}
KTGT = [-5.0, 0, -2.5, -6.3, -7, -8, -9.3, -13.4, -19]; KICKS = ("dr", "hk"); BASSES = ("bs",); LEADS = {"*": ["hyp"]}; SKIP = ("mel", "stb", "seq"); FADE = 3.0; RAMP = .03; DESC = "仮（重音テトの、重いギター × 電子音のラウドメタル。打つ間が縮んでいくリフと、毎回早くなぐりこむ場面）"
def cfg(vocal=True):
    d = lambda **k: k; H = lambda f: ("hpf", f); vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    WV = {"サビ1": -3, "サビ2": -3.2, "サビ3": -3, "産声": -1, "あの手": -4.5, "五分おき": -2.4, "十分おき": -1.5, "二百八十の夜": -2, "ひび": 1.5, "門": 1.5} if vocal else {"ひび": 1.5, "門": 1.5}
    C = {
        "dr": d(lv=-18, rm=-30, pl=-32, au={"五分おき": -.5}), "hk": d(lv=-20, rm=-32, au={"一分おき": -3}), "brk": d(lv=-19.5, eq=[H(38)], rm=-28), "chl": d(lv=-23, rm=-24, pl=-26),
        "bs": d(lv=-17.2, eq=[H(30), ("pk", 230, -1.5, 1), ("pk", 900, 2, .8)], comp=(3, 2.4, 18, 150), duck=1.8, rm=-30), "ree": d(lv=-21.5, eq=[H(34), ("pk", 260, -2, 1)], w=.8, lo=140, duck=3, au={"二百八十の夜": 3, "壁ごし": 2, "ひび": -1}),
        "gro": d(lv=-23, eq=[H(60)], w=.7, lo=150, duck=2, rm=-28), "sub": d(lv=-23, eq=[H(26), ("lpf", 1200)], duck=2.5, au={"看守の手": -3, "水の底": -4}), "ana": d(lv=-20, eq=[H(34)], duck=3, au={"一分おき": -3}),
        "gl": d(lv=-19.2, eq=[H(62), ("pk", 300, -1.5, 1), ("pk", 620, 2, .8), ("pk", 1600, 1.5, .8)], pan=-.92, rm=-28, pl=-34, duck=.8, au={"一分おき": -3}, **vk(2400, 2)), "gr": d(lv=-19.2, eq=[H(62), ("pk", 300, -1.5, 1), ("pk", 620, 2, .8), ("pk", 1600, 1.5, .8)], pan=.92, rm=-28, pl=-34, duck=.8, au={"一分おき": -3}, **vk(2400, 2)),
        "ol": d(lv=-20.2, eq=[H(75), ("pk", 300, -1.5, 1)], pan=-.9, rm=-26, duck=.6, au=WV, **vk(2400, 5.5)), "orr": d(lv=-20.2, eq=[H(75), ("pk", 300, -1.5, 1)], pan=.9, rm=-26, duck=.6, au=WV, **vk(2400, 5.5)),
        "amb": d(lv=-24, eq=[H(140)], w=1.2, hl=-14), "ld": d(lv=-19, eq=[H(170), ("pk", 420, -1.5, 1), ("hs", 6500, -1.5)], comp=(4, 2.4, 12, 160), pan=.14, duck=.5, pl=-19, hl=-20, au={"サビ2": -5, "サビ3": -5, "あの手": -4, "十分おき": -5, "二百八十の夜": -3}, **vk(2300, 2)),
        "pno": d(lv=-19, eq=[H(70), ("pk", 300, -2, 1), ("pk", 3000, 1.2, 1)], comp=(4, 2.0, 14, 140), w=.95, duck=.6, rm=-24, pl=-22, hl=-20, au={"水の底": -.5, "はじめまして": -.5, "看守の手": -3, "壁ごし": -4, "ひび": -1, "門": -1}, **vk(2000, 2.5)),
        "deep": d(lv=-25, eq=[H(70)], w=.9, hl=-18), "air": d(lv=-29, eq=[H(240)], w=1.1, hl=-16),
        "saw": d(lv=-23, eq=[H(190), ("pk", 420, -1.5, 1), ("hs", 9000, -1.5)], w=1.15, duck=3.2, rm=-28, pl=-21, au={"門": -3, "ひび": -2, "一分おき": -3, "壁ごし": 2, "五分おき": -7}, **vk(2300, 4)), "stb": d(lv=-18, eq=[H(210), ("hs", 8500, -1.5)], w=1.1, duck=.8, rm=-24, pl=-19, au={"十分おき": -3.5}, **vk(2400, 3)),
        "hyp": d(lv=-19.5, eq=[H(230), ("pk", 3200, -1.5, 1), ("hs", 7500, -2)], w=.9, duck=1.5, pl=-18, hl=-21, au={"壁ごし": 2, "サビ1": -4, "五分おき": -3, "産声": -3, "あの手": -4}, **vk(2600, 3)), "seq": d(lv=-25.5, eq=[H(260), ("hs", 7000, -2)], w=.8, pan=.3, duck=2, rm=-26, pl=-20, **vk(2400, 3)),
        "oct": d(lv=-25, eq=[H(260), ("hs", 7000, -2)], w=.8, pan=-.35, duck=2, rm=-26, pl=-19, **vk(2400, 4)), "gat": d(lv=-25, eq=[H(220)], w=1.1, duck=2, pl=-20, **vk(2300, 3)),
        "fx": d(lv=-20.5, rm=-30), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)}
    if vocal: C["gang"] = d(lv=-19, eq=[H(160), ("pk", 320, -1.5, 1), ("pk", 1800, 1.5, .8)], comp=(2, 3, 4, 90), rm=-20, pl=-17, hl=-26); C["moth"] = d(lv=-23, eq=[H(140)], rm=-24, pl=-14, hl=-15)
    else: C["mel"] = d(lv=-17.5, eq=[H(180), ("pk", 2600, 1, 1)], comp=(4, 2.2, 12, 140), duck=.5, pl=-18, hl=-23)
    return C
_k = (AT["あの手"] + 6) * 4      # 「あの 看守の 手だ」の頭
VOX = dict(vx=VX, main="voc", hold=1.5, bright=-1.0, lift=[(FIN(n) - 1.5, FIN(n) - .05, 2) for n in ("二百八十の夜", "十分おき", "一分おき")] + [(_k - 1, _k + 6, 3)], eq={"産声": [("pk", 1200, -7, .9)]}, back=[("voc2", 7.5, .75), ("cho", 12, .9), ("cho2", 13, .9)], target={"*": -2.3, "二百八十の夜": -1.2, "サビ1": -1.9, "看守の手": -.8, "十分おき": -1.8, "サビ2": -1.8, "五分おき": -1.5, "門": -2.6, "水の底": -.4, "一分おき": -2.0, "サビ3": -1.9, "産声": -4.0, "あの手": -1.0, "はじめまして": -.3}, plate={"*": -18, "看守の手": -15, "水の底": -14, "はじめまして": -15, "産声": -15}, hall={"*": -25, "看守の手": -20, "水の底": -18, "産声": -19, "はじめまして": -21})
class _N: pass
def straight():
    """似た曲さがし用: 半ぱな場面を、まるの小節にそろえた楽譜"""
    at = {}; b = 0; sc = []
    for n, l in SC: at[n] = b; L = math.ceil(l); sc.append((n, L)); b += L
    mv = lambda q: (lambda w: at[w[0]] * 4 + w[1])(where(q)); t = Song(BPM, b, WORK); t.CH = {at[n] + i: ch(AT[n] + i) for n, L in sc for i in range(L)}
    for st in ("bs", "hyp"): t.use(st, 1); t.ev[st] = [(mv(e[0]), *e[1:]) for e in s.ev[st]]
    for st in KICKS: t.use(st, 1); t.ev[st] = [(mv(e[0]), *e[1:]) for e in s.ev[st]]
    v = _N(); v.N = {"voc": [(mv(q), d, p, k) for q, d, p, k in NOTES]}; g = dict(globals()); g.update(s=t, SC=sc, AT=at, VOX=dict(vx=v, main="voc")); return g
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "json":
    songrun.export(straight(), sys.argv[2]); json.dump([dict(t=round(songrun.span(globals(), n)[0] / SR, 3), name=n, kind=KIND.get(n, "verse")) for n, _ in SC], open(sys.argv[2] + ".secs", "w"), ensure_ascii=False); print("書いた", sys.argv[2]); sys.exit()
songrun.main(globals())
