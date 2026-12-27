#!/usr/bin/env python3
# U17-57「眠れない辞書（ポップロック版）」（仮）— 重音テト（キュート）のポップロック。4分の4・120・ホ長調（最後のサビから嬰ヘ長調）。132小節・約4分24秒。
# 2026-12-27 人間「透過率100%と愛してるゲームの最新版、眠れない辞書のポップロック版も作りましょう」
#   もとの曲は U15-02（u15_02_0302a.py。人間「めちゃくちゃ好き」と言った曲）。歌詞・歌の旋律・歌う所の和音の並びは同じ。テンポ 100 → 120、調は半音上（ホ長調＝ギターの開いた弦が、いちばんよく鳴る調）。
# 物語: 夜中の3時、眠れずに考えていたことを、朝までにひとつの言葉にする。
# この版だけのもの:
#   ① 時計: テンポ120は、1拍が半秒。だから秒針「カチ・コチ」が、ちょうど1秒に1回、曲のリズムと重なる。静かな場面（A・落ち）でだけ聞こえ、サビでは忘れている。朝になると、もう鳴らない
#   ② 前奏: 柱時計が夜中の3時を打つ。1つめは時計とベース、2つめは左右のギターが加わり、3つめで全員。打ち終わるとリフが走り出す
#   ③ 終わりは、朝の6時。歌の最後の言葉「おはよ」のあと、6回打つ。1回ごとに和音が明るくのぼっていく
#   ④ 時計だけの4秒では、リフの形を1秒に1音で弾く。リフは、サビの頭の「ミ・ソ♯・ミ・ド♯・ミ・レ♯・ミ」の形。前奏で先に聞いた形を、サビで言葉といっしょに思い出す
#   ⑤ 「はりのおと」（A1 の14小節め）では、歌詞のとおり、針の音だけが残る
# 辞書らしさ（もとの曲から）: 左右の澄んだギター・丸いシンセの合いの手・7度と9度の和音・♭Ⅶの長7度（レ長7）・付点8分と16分の食い・4度で跳ねる線・同じドラム（Naked Drums）
# ポップロックにした所: サビで左右の「走る壁」（人間が決めた歪み95）・歌うリードのソロ・8分で走るベース・コードを弾くピアノとやわらかいオルガン
# 使わないもの: クラップ・上がっていく効果音・オーケストラの楽器・歌をなぞるリード・ブリッジミュートの刻み・ギターのビブラート
# 使い方: python3 u17_57_jisho.py sing | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); sys.path[:0] = [ROOT + "/tools/prosound", ROOT + "/tools/composer"]
from songkit import *; import songrun, songvoc; from song1_expr import chord as pc_chord
TITLE = "眠れない辞書（ポップロック版）（仮）"; BPM = 120; WORK = os.environ.get("WORK", "/tmp/song57")
SC = [("時計", 2), ("三時", 10), ("A1", 16), ("B1", 8), ("サビ1", 12), ("間奏", 8), ("A2", 8), ("B2", 8), ("サビ2", 12), ("ソロ", 12), ("落ち", 8), ("登る", 4), ("サビ3", 12), ("六時", 4), ("朝", 8)]
KIND = {"時計": "intro", "三時": "intro", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "B2": "pre", "サビ2": "chorus", "ソロ": "solo", "落ち": "bridge", "登る": "build", "サビ3": "chorus", "六時": "outro", "朝": "outro"}
AT = {}; _b = 0
for _n, _l in SC: AT[_n] = _b; _b += _l
BARS = _b
s = Song(BPM, BARS, WORK, swing=.0, pre=1, tail=6.0, seed=57); s.rit = ((AT["朝"] + 6) * 4, (AT["朝"] + 7) * 4 + 2, .70)
for n, p in dict(tk=123, bel=123, dr="naked", bs="bassband", wl="wallL", wr="wallR", st="strumL", ld="leadR", gl=42, gr=42, amb=53, pno=62, org=76, syn=89, spk=82, air=84, deep=85, sub=36, mel=88).items(): s.use(n, p)
KEY_E = [4, 6, 8, 9, 11, 1, 3]
VA = "Emaj9 F#m9 F#m9 C#m9 Bsus4 Emaj9 F#m9 B7sus4 G#m7 C#m9 Amaj9 B7sus4 Emaj9 F#m9 Dmaj7 B7sus4".split(); VB = "C#m7 Amaj9 B7sus4 G#m7 C#m7 Amaj9 F#m9 B7sus4".split(); CHO = "Emaj9 Amaj9 B7sus4 Amaj9 C#m7 Amaj9 Dmaj7 B7sus4 Amaj9 B7sus4 C#m7 Emaj9".split(); RIF = "B Emaj9 Bsus4 G#m7".split(); CH3 = "F#maj9 Bmaj9 C#7sus4 Bmaj9 D#m7 Bmaj9 Emaj7 C#7sus4 Bmaj9 C#7sus4 D#m7 F#maj9".split()
for n, c in {"時計": "E E", "三時": ["E", "E"] + RIF * 2, "A1": VA, "B1": VB, "サビ1": CHO, "間奏": "Emaj9 F#m9 Amaj9 B7sus4 Emaj9 F#m9 Amaj9 B7sus4", "A2": VA[:4] + VA[12:], "B2": VB, "サビ2": CHO, "ソロ": "C#m7 Amaj9 B7sus4 G#m7 C#m7 Amaj9 F#m9 B7sus4 Amaj9 B7sus4 C#m7 B", "落ち": "Emaj9 B7sus4 Emaj9 B7sus4 Emaj9 Amaj9 Emaj9 F#m9", "登る": "C#m7 Amaj9 F#m9 B7sus4", "サビ3": CH3,
             "六時": "F# B C#7sus4 F#", "朝": "C# F#maj9 C#sus4 A#m7 Bmaj9 C#7sus4 F#add9 F#add9"}.items(): s.chords(AT[n], c)
CH = s.CH; PCS = lambda b, d=0: pc_chord(CH[min(BARS - 1, int((b + min(d, 1) * .5) // 4))].replace("maj9", "add9").replace("m9", "m7"))[1]
# 和音の置き方。歌の音のとなり（半音）を、和音の中の高い所に置かない
MID = {"E": "G#3,B3,E4", "Emaj9": "F#3,B3,D#4,G#4", "F#m9": "A3,C#4,E4,G#4", "C#m9": "B3,D#4,E4,G#4", "Bsus4": "F#3,B3,E4", "B": "F#3,B3,D#4", "B7sus4": "F#3,A3,B3,E4", "G#m7": "F#3,B3,D#4,G#4", "Amaj9": "G#3,B3,C#4,E4", "Dmaj7": "F#3,A3,C#4,E4", "F#": "A#3,C#4,F#4", "C#": "G#3,C#4,F4"}
MID.update({"C#m9": "G#3,B3,D#4,G#4", "C#m7": "G#3,B3,E4,G#4", "Amaj9": "A3,C#4,E4,B4", "F#m9": "A3,C#4,E4,A4"})      # C#m9 は、歌がレ♯をのばす小節だけ（ミは弾かない）。ほかは C#m7（レ♯は弾かない）
HI = {"E": "E4,G#4,B4", "Emaj9": "E4,G#4,B4", "F#m9": "C#4,E4,A4", "C#m9": "D#4,G#4,B4", "C#m7": "E4,G#4,B4", "Bsus4": "E4,F#4,B4", "B": "D#4,F#4,B4", "B7sus4": "E4,A4,B4", "G#m7": "D#4,F#4,B4", "Amaj9": "C#4,E4,B4", "Dmaj7": "C#4,F#4,A4", "F#": "F#4,A#4,C#5", "C#": "F4,G#4,C#5"}
PAD = {"E": "E3,B3,G#4", "Emaj9": "G#3,B3,F#4", "F#m9": "A3,C#4,E4", "C#m9": "G#3,B3,D#4", "C#m7": "G#3,B3,E4", "Bsus4": "F#3,B3,E4", "B": "F#3,B3,D#4", "B7sus4": "F#3,A3,E4", "G#m7": "G#3,B3,D#4", "Amaj9": "A3,C#4,E4", "Dmaj7": "F#3,A3,E4", "F#": "F#3,A#3,C#4", "C#": "G#3,C#4,F4"}
UPT = {"F#maj9": "Emaj9", "Bmaj9": "Amaj9", "C#7sus4": "B7sus4", "D#m7": "C#m7", "Emaj7": "Dmaj7", "C#sus4": "Bsus4", "A#m7": "G#m7", "F#add9": "Emaj9"}      # 嬰ヘ長調の和音 → 1音下の形
def tr2(x): return ",".join((lambda p: NMS[p % 12] + str(p // 12 - 1))(n2m(q) + 2) for q in x.split(","))
NMS = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
for V_ in (MID, HI, PAD): V_.update({k: tr2(V_[v]) for k, v in UPT.items()})
# ギター: 澄んだ音は、開いた弦を鳴らす形。壁の左は 根音・5度・オクターブ、右は 根音・5度・9度
SHP = {"E": "0-2-2-1-0-0", "Emaj9": "0-2-2-1-0-2", "F#m9": "2-4-2-2-2-2", "C#m9": "x-4-6-4-4-4", "C#m7": "x-4-6-4-5-4", "Bsus4": "x-2-4-4-0-0", "B": "x-2-4-4-4-2", "B7sus4": "x-2-4-2-0-0", "G#m7": "4-6-4-4-4-4", "Amaj9": "x-0-2-4-2-0", "Dmaj7": "x-x-0-2-2-2", "F#": "2-4-4-3-2-2", "C#": "x-4-6-6-6-4"}
WL = {"E": "0-2-2-x-x-x", "Emaj9": "0-2-2-x-x-x", "F#m9": "2-4-4-x-x-x", "C#m9": "x-4-6-6-x-x", "C#m7": "x-4-6-6-x-x", "Bsus4": "x-2-4-4-x-x", "B": "x-2-4-4-x-x", "B7sus4": "x-2-4-4-x-x", "G#m7": "4-6-6-x-x-x", "Amaj9": "x-0-2-2-x-x", "Dmaj7": "x-5-7-x-x-x", "F#": "2-4-4-x-x-x", "C#": "x-4-6-6-x-x"}
WR = {"E": "x-7-9-9-x-x", "Emaj9": "x-7-9-11-x-x", "F#m9": "2-4-4-x-x-x", "C#m9": "x-4-6-8-x-x", "C#m7": "x-4-6-4-x-x", "Bsus4": "x-2-4-4-x-x", "B": "x-2-4-6-x-x", "B7sus4": "x-2-4-2-x-x", "G#m7": "4-6-4-x-x-x", "Amaj9": "x-0-2-4-x-x", "Dmaj7": "x-5-7-9-x-x", "F#": "2-4-4-x-x-x", "C#": "x-4-6-6-x-x"}
cap = lambda sh, k=2: "-".join(q if q == "x" else str(int(q) + k) for q in sh.split("-"))
for V_ in (SHP, WL, WR): V_.update({k: cap(V_[v]) for k, v in UPT.items()})
RT = {"E": 28, "F#": 30, "G#": 32, "A": 33, "B": 35, "C#": 37, "D": 38, "D#": 39, "A#": 34}
root = lambda c: RT[re.match(r"[A-G]#?", c)[0]]
keyof = lambda b: [(q + 2) % 12 for q in KEY_E] if b >= AT["サビ3"] else KEY_E
def comp(st, b, pat, V=MID, v=92, **k): s.comp(st, b, V[CH[b]], pat, v=v, **k)
def bl(b, pat, v=96, st="bs", up=0, gate=.985):
    """ベース。r 根音・3・5・7・R 1オクターブ上・9・- のばす・. 休む・i＝次の根音の半音下／音階のとなり"""
    c = CH[b]; r = root(c); q = {x % 12 for x in pc_chord(c)[1]}; bs = r % 12; K = keyof(b); ok = lambda i: (bs + i) % 12 in q; t3 = next((i for i in (4, 3, 5, 2) if ok(i)), 7); f5 = next((i for i in (7, 8, 9, 5, 6) if ok(i)), 7); s7 = next((i for i in (10, 11, 9) if ok(i)), 12); off = {"r": 0, "3": t3, "5": f5, "7": s7, "R": 12, "9": 14 if ok(14) else 12, "4": 5}; i = 0; R = s.R(st, b, pat); nr = root(CH.get(b + 1, c))
    while i < len(pat):
        L = 1
        while i + L < len(pat) and pat[i + L] == "-": L += 1
        if pat[i] != ".":
            p = r + off[pat[i]] if pat[i] in off else next(nr + j for j in (-1, 2, 1, -2) if (nr + j) % 12 in K); s.add(st, b * 4 + i / 4 + R.normal(0, .003), L / 4 * gate, p + up, v + (8 if i == 0 else 3 if i % 8 == 0 else -4) + (4 if pat[i] in "R9" else 0) + R.normal(0, 2))
        i += L
gl = s.gtr("gl", 31); gr = s.gtr("gr", 32); gm = s.gtr("amb", 33); wl = s.gtr("wl", 34); wr = s.gtr("wr", 35); gs = s.gtr("st", 36); gd = s.gtr("ld", 37)
def arp(g, b, order, v=84, shp=None):
    F = g.fr(shp or ("0-2-1-1-0-2" if CH[b] == "Emaj9" and b < AT["サビ1"] else SHP[CH[b]])); n = len(order); st_ = 4 / 16; I = [(i, int(c)) for i, c in enumerate(order) if c != "." and int(c) in F]
    for k, (i, c) in enumerate(I): nx = next((j for j, d in I[k + 1:] if d == c), n); g.note(b * 4 + i * st_, max(.2, (nx - i) * st_ * .98), c, F[c], v + (6 if i % 4 == 0 else 0) + (4 if c == 1 else 0))
def line(g, b, txt, v=96, tr=0, oc=False, beat=0.0):
    """1音ずつのギター。音/何半音下からすべる（チョーキング・すべりこみ）:長さ"""
    t = beat
    for k in txt.replace("|", " ").split():
        n, L = k.rsplit(":", 1); mk = "".join(c for c in L if c in "+-!~"); L = float(L.rstrip("+-!~")); q = n.split("/"); sl = float(q[1]) if len(q) > 1 else 0
        if n != "r":
            p = n2m(q[0]) + tr; st_ = 1 if p >= 71 else 2 if p >= 66 else 3 if p >= 61 else 4 if p >= 56 else 5; vv = float(np.clip(v + (10 if "+" in mk else 18 if "!" in mk else -10 if "-" in mk else 0) + g.R.normal(0, 2), 30, 124)); g.S[st_].append([b * 4 + t + g.R.normal(0, .005), L * (1.0 if "~" in mk else .97), p, vv, sl, min(L * .6, .10 + .035 * sl), False])
            if oc: g.S[min(6, st_ + 2)].append([b * 4 + t + .006, L * .97, p - 12, vv - 8, sl, min(L * .6, .10 + .035 * sl), False])
        t += L
    assert beat or abs(t / 4 - round(t / 4)) < 1e-6, (b, t, txt)
def wall(b, pl, pr=None, v=100, clean=True):
    """左右の壁（左と右は、別の弾き方・別の押さえ方）。clean＝左に、澄んだ和音を重ねる"""
    wl.pat(b, WL[CH[b]], pl, v, .97, .010); wr.pat(b, WR[CH[b]], pr or pl, v - 2, .97, .012); clean and gs.pat(b, SHP[CH[b]], pl, v - 6, .97, .016)
def ring(b, d=3.9, beat=0.0, v=104, clean=True):
    """1回だけ、大きく鳴らす"""
    wl.strum(b * 4 + beat, d, WL[CH[b]], "D", v, .012); wr.strum(b * 4 + beat + .01, d, WR[CH[b]], "D", v - 2, .014); clean and gs.strum(b * 4 + beat, d, SHP[CH[b]], "D", v - 6, .022)
def tick(b, v=100, beats=(0, 2)):
    for q in beats: s.add("tk", b * 4 + q, .1, 36 if (q % 4) < 2 else 37, v)
def dr(b, v=1.0, **k): s.dr("dr", b, v=v, **k)
def fill(b, kind, v=1.0):
    F = {"tom": dict(S="........o.o.....", T1="...........xo...", T3=".............xo.", T4="..............oo"), "flam": dict(S="............-O.-"), "sn": dict(S="........x-xxooOO"), "sync": dict(S="......o..o..o...", T4="........o..o..oo"), "down": dict(T1="........oo......", T2="..........oo....", T4="............oooo"), "stop": dict(S="........o.......", K="........o......."), "one": dict(S="............o.oo"), "gho": dict(S=".........-.-x-xo")}[kind]; dr(b, v=v, **F)
MOT = {"B": "r:.5 F#5:.5 B5:.5 F#5:.5 D#5:.25 F#5:.5 E5:.5 F#5:.75", "Emaj9": "r:.5 E5:.5+ G#5:.5 E5:.5 C#5:.25 E5:.5 D#5:.5 E5:.75+", "Bsus4": "r:.5 E5:.5 F#5:.5 E5:.5 B4:.25 C#5:.5 E5:.5 F#5:.75+", "G#m7": "G#5:1.5+ F#5:.5 D#5:1 B4:1"}
# ============ 1. 時計 ============
B = AT["時計"]
for i in range(2): tick(B + i, 118)
line(gl, B, "E4:2~ G#4:2~ E4:2~ C#4:2~", 104, oc=True); s.mel("spk", B, "E5:2 G#5:2 E5:2 C#5:2", v=92, metric=False); s.mel("air", B, "E4,B4:8~", v=50, metric=False); s.mel("deep", B, "E3,B3:8~", v=72, metric=False)      # リフの形を、秒針の速さで（1秒に1音）。眠れない頭の中で、同じ言葉が回っている
# ============ 2. 三時 ============
B = AT["三時"]
for k, (q, p) in enumerate(((0, "E3"), (2, "E3"), (4, "E3"))):                                                        # 時計が3回打つ。1回ごとに、人がふえる
    s.add("bel", B * 4 + q, 1.8, n2m(p), 112); s.add("bs", B * 4 + q, 1.75 if k < 2 else 2.6, 28, 108); s.hit("dr", B * 4 + q, "K", 116); s.hit("dr", B * 4 + q, "T4" if k < 2 else "C1", 108)
    if k >= 1:
        for g, W_, o in ((wl, WL, 0), (wr, WR, .01), (gs, SHP, 0)): g.strum(B * 4 + q + o, 1.8 if k < 2 else 2.6, W_["E"], "D", 104 + k * 4, .014)
        s.hit("dr", B * 4 + q, "S", 112)
    if k == 2: [s.add(st, B * 4 + q, 2.6, n2m(p_), v) for st, v, P_ in (("pno", 112, ("E2", "B3", "E4", "G#4", "B4")), ("syn", 104, ("B5",)), ("org", 98, ("E3", "B3", "G#4"))) for p_ in P_]; s.hit("dr", B * 4 + q, "C2", 104)
tick(B, 112); tick(B + 1, 112); s.dr("dr", B + 1, S="..........-.x-oo", T4="............o...")
def riff(B, L=8, v=0, tr=0, ch=None, half=False, top=True, drums=True, low=True):
    """サビの頭の形のリフ。リードギターは下、丸いシンセは1オクターブ上"""
    for i in range(L):
        b = B + i; c = ch[i] if ch else RIF[i % 4]; m = MOT[c] if not (i == 7 and L == 8) else "G#5:1+ B5:1+ C#6:.5 B5:1.5+"; line(gd, b, m, 104 + v, tr - 12); top and s.mel("syn", b, m, v=98 + v, tr=tr)
        wall(b, ("D...d.d.D.d.d.d.", "D.d...d.D.d.d.du")[i % 2], ("D.....d.D...d.d.", "D...d...D.d.d.d.")[i % 2], 102 + v); bl(b, ("r-r-r-r-r-r-R-5-", "r-r-r-R-r-r-5-i-", "r-r-r-r-r-5-R-5-", "r-r-5-R-r-r-R-i-")[i % 4], 102 + v)
        if drums: dr(b, v=1.0, K=("o.....o.x.o.....", "o..x..o.o.....x.", "o.....o.x.o..x..", "o..x..o.o.x.....")[i % 4], S=("....o.......o...", "....o..-....o..-", "....o.......o.-.", "....o..-.-..o...")[i % 4], O="x.x.x.x.x.x.x.x." if not half else "................", **({"C1": "o..............."} if i % 4 == 0 else {}), **({"RD": "x.x.x.x.x.x.x.x."} if half else {}))
riff(B + 2, 8); fill(B + 5, "flam"); fill(B + 9, "tom"); comp("org", B + 2, "O_______________", V=PAD, v=88); [comp("org", B + 2 + i, "O_______________", V=PAD, v=88) for i in range(1, 8)]
for i in range(8): comp("pno", B + 2 + i, ("O_____O___O_o_o_", "O___o_O_____O_o_")[i % 2], V=HI, v=96)
# ============ 3. A1 ============
B = AT["A1"]; AL = ("5...3.2...1.3...", "5...3.2.1...2...", "6...4.3...2.1...", "5...4.3.2...1...", "5...3.2...1.2...", "6...4.3.2.1.....", "6...4.3...2.1...", "5...3.2...1.2...")
for i in range(16):
    b = B + i; h = i >= 8; tick(b, 96 if i < 13 else 116)
    if i == 13: gl.strum(b * 4, 3.9, SHP[CH[b]], "D", 92, .05); gr.strum(b * 4 + .03, 3.9, SHP[CH[b]], "D", 86, .05); s.add("bs", b * 4, 3.8, root(CH[b]), 92); continue      # 「はりのおと」: 1回だけ鳴らして、のびている間に、針の音だけが残る
    if i == 14: arp(gl, b, "4...3...2...1...", 88); arp(gr, b, "..4...3...2...1.", 80); s.mel("syn", b, "r:2 A5:.5 C#6:.5 E6:1-", v=78); continue      # 「ひびいて」
    arp(gl, b, AL[i % 8], 84 + h * 4); bl(b, ("r-----r---5-----", "r-----r-----5-R-", "r-----r---5---3-", "r-----r-----i---")[i % 4] if not h else ("r-----r---5-R-5-", "r---r-r-----5-R-", "r-----r-5-r---R-", "r---r-r-----i---")[i % 4], 90 + h * 5)
    if i < 4: dr(b, v=.86, K="o.......o.o.....", HC="x.x.x.x.x.x.x.x.", SS="....x.......x..." if i else "............x...")
    elif i < 12: dr(b, v=.92, K=("o.....o...o.....", "o.....o.o.....x.")[i % 2], HC=("x.x.x.x.x.x.x.x.", "x.x-x.x.x.x.x-x.")[i % 2], S=("....o.......o..-", "....o..-....o...")[i % 2] if h else "................", SS="....x.......x..." if not h else "................")
    if i >= 4: gr.strum(b * 4 + (1.5 if i % 2 else .5), 2.2, SHP[CH[b]], "U" if i % 2 else "D", 78 + h * 4, .03, only=(1, 2, 3))
    if h and i < 12: comp("pno", b, ("O_______O_____o_", "O_____O___o_____")[i % 2], V=MID, v=84); comp("org", b, "O_______________", V=PAD, v=74)
b = B + 12; dr(b, v=.92, K="o.....o...o.....", HC="x.x.x.x.x.x.x...", S="....o.......o..."); bl(B + 15, "r-----r-R-5-i---", 98); arp(gl, B + 15, "5.3.2.1.2.3.1.2.", 92); dr(B + 15, v=.95, K="o.....o.........", S="....o...", HC="x.x.x.x."); fill(B + 15, "sn", v=.92)
for b_, t in ((3, "r:2 E5:.5 D#5:.5 B4:1"), (7, "r:2 F#5:.5 E5:.5 B4:1"), (11, "r:2 B4:.5 E5:.5 F#5:1")): s.mel("spk", B + b_, t, v=88)
# ============ 4. B1（歩き出す: 低いタムと8分のベース） ============
def bmel(B, k=0):
    for i in range(8):
        b = B + i; h = i >= 4; bl(b, ("r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-5-i-", "r-r-r-r-5-r-r-r-", "r-r-r-r-R-r-5-i-")[i % 4], 94 + i * 1.5); arp(gl, b, ("5.3.4.2.5.3.4.1.", "5.4.3.2.5.3.4.2.")[i % 2] if k == 0 else ("5.3.2.3.4.3.2.1.", "5.4.3.2.3.4.2.3.")[i % 2], 86 + i)
        if k == 0: dr(b, v=.90 + i * .015, K=("o...o...o...o...", "o...o...o...o.x.")[i % 2], T4=("..x...x...x...x.", "..x...x...x.x.x.")[i % 2], S="....o.......o..." if h else "............o...", **({"C2": "x..............."} if i == 4 else {}))
        else: dr(b, v=.94 + i * .012, K=("o..x..o...o.....", "o..x..o...o..x..")[i % 2], RD="x.x.x.x.x.x.x.x.", S=("....o..-....o...", "....o.......o..-")[i % 2], **({"C2": "x..............."} if i == 4 else {}))
        if h: wr.strum(b * 4, 3.9, WR[CH[b]], "D", 90 + i * 2, .02); gr.strum(b * 4, 3.9, SHP[CH[b]], "D", 84, .03)
        else: gr.strum(b * 4 + 2, 1.9, SHP[CH[b]], "D", 78, .03, only=(1, 2, 3, 4))
        comp("pno", b, "O___o___O___o___" if not h else "O___O___O___O_O_", V=HI, v=84 + i * 2); h and comp("org", b, "O_______________", V=PAD, v=80 + i)
B = AT["B1"]; bmel(B)
for q in ("bs", "dr", "pno", "org"): s.ev[q] = [e for e in s.ev[q] if not (B + 7) * 4 + 2.95 <= e[0] < (B + 8) * 4 - .05]
s.dr("dr", B + 7, S="..........x.xxoO", T4="............o.oo"); s.mel("syn", B + 3, "r:2 B4:.25 E5:.5 B4:.25 F#5:1-", v=84)
# ============ 5. サビ ============
PW = ("D.d.d.d.D.d.d.d.", "D.d.d.D.d.d.D.d.", "D.d.d.d.D.d.D.d.", "D.d.d.D.d.d.d.du"); PV = ("D...d.d.D...d.d.", "D...d.D.d...D.d.", "D...d.d.D.d.D...", "D...d.D.d...d.d.")
QW = ("D.....d.D...d...", "D...d...d.D.....", "D.....d.D...d.d.", "D...d...d.D.d..."); QV = ("D.........D.d...", "D.....D.........", "D.........D...d.", "D.....D.....d.d.")      # サビ1・2: 和音をのばして、歌の言葉を聞かせる
def chorus(B, L=12, v=0, k=0, mode=1, tr=0, syn=True):
    """mode 1＝壁をのばす・ライドは4分、2＝ライドは8分・後半は左の壁が走る、3＝左右とも8分で走る・ライドの鈴。開いたハットの8分は、歌の言葉とぶつかって点が下がった（7.3 → 8.0）"""
    ride = mode == 3
    for i in range(L):
        b = B + i; j = i + k; run2 = mode == 3 or (mode == 2 and i >= 8); wall(b, (PW if run2 else QW)[j % 4], (PV if mode == 3 else QV)[j % 4], 100 + v); bl(b, ("r-r-r-r-r-r-R-5-", "r-r-r-R-r-r-5-i-", "r-r-r-r-R-r-5-r-", "r-r-5-R-r-5-r-i-")[j % 4], 102 + v)
        dr(b, v=1.0 + v * .008, K=("o.....o.o.......", "o..x..o...o...x.", "o.....o.o....x..", "o..x..o.o.x.....")[j % 4], S=("....o.......o...", "....o..-....o..-", "....o.......o.-.", "....o..-.-..o...")[j % 4], **({"RD": "x.x.x.x.x.x.x.x.", "RB": "....x.......x..."} if ride or (mode == 2 and i >= 8) else {"RD": "x...x...x...x...", "P": "..x...x...x...x."} if mode == 1 else {"RD": "x.x.x.x.x.x.x.x."}), **({"C1": "o..............."} if i % 8 == 0 else {"C2": "o..............."} if i % 8 == 4 else {}))
        comp("pno", b, ("O_____O___O_o_o_", "O___o_O_____O___", "O_____O___O_o_o_", "O___O___o_O___o_")[j % 4], V=HI, v=96 + v); comp("org", b, "O_______________", V=PAD, v=88 + v)
    if syn:
        for i, t in ((3, "r:2.5 B4:.25 E5:.5 G#5:.75+"), (5, "r:3.5 E5:.25 G#5:.25+"), (7, "r:2 B4:.25 E5:.5 B4:.25 F#5:1+"), (11, "r:2 B4:.25 E5:.5 D#5:.25 E5:1+")): s.mel("syn", B + i, t, v=92, tr=tr)
B = AT["サビ1"]; chorus(B); [arp(gl, B + i, ("5.3.2.1.3.2.1.2.", "5.3.1.2.3.1.2.3.")[i % 2], 84) for i in range(12)]; fill(B + 3, "flam"); fill(B + 7, "gho"); s.dr("dr", B + 11, S="........o..o..oo", T1=".........x......", T4="...............o")
# ============ 6. 間奏（ピアノとシンセが話して、リフがもどる） ============
B = AT["間奏"]
for i, src in enumerate(((2, 6), (5, 2))): s.s1("pno", B + i * 2, src, [CH[B + i * 2 + k].replace("maj9", "maj7").replace("m9", "m7") for k in (0, 1)], KEY_E, "R", .92, 6, 60, 84)
for i in range(8):
    b = B + i
    if i < 4: bl(b, ("r-----r-R---5-R-", "r-----r-5-R-5-i-")[i % 2], 98); dr(b, v=.96, K=("o.....o...o.....", "o..x..o...x...x.")[i % 2], S=("....o..-....o..-", "....o..-.-..o...")[i % 2], RD="x.x.x.x.x.x.x.x.", **({"C1": "o..............."} if i == 0 else {})); arp(gl, b, ("5.3.2.1.3.2.1.2.", "6.4.3.2.1.2.3.1.")[i % 2], 88); gr.strum(b * 4, 3.9, SHP[CH[b]], "D", 84, .03); comp("org", b, "O_______________", V=PAD, v=80)
for i, t in ((1, "r:1.5 E5:.5 G#5:.5 A5:.5 G#5:.5 E5:.5"), (3, "r:1.5 F#5:.5 A5:.5 B5:.75 A5:.25 F#5:.5")): s.mel("syn", B + i, t, v=94)
RI2 = ("r:.5 E5:.5+ G#5:.5 E5:.5 C#5:.25 E5:.5 D#5:.5 E5:.75+", "r:.5 E5:.5 A5:.5 E5:.5 C#5:.25 E5:.5 F#5:.5 A5:.75+", "r:.5 E5:.5+ B5:.5 E5:.5 C#5:.25 E5:.5 G#5:.5 B5:.75+", "A5:1.5+ F#5:.5 E5:.5 B4:.5 r:1")
for i in range(4):
    b = B + 4 + i; line(gd, b, RI2[i], 106, -12); s.mel("syn", b, RI2[i], v=98); wall(b, ("D...d.d.D.d.d.d.", "D.d...d.D.d.d.du")[i % 2], ("D.....d.D...d.d.", "D...d...D.d.d.d.")[i % 2], 102); bl(b, ("r-r-r-r-r-r-R-5-", "r-r-r-R-r-r-5-i-")[i % 2], 102); comp("org", b, "O_______________", V=PAD, v=88); comp("pno", b, ("O_____O___O_o_o_", "O___o_O_____O___")[i % 2], V=HI, v=94)
    dr(b, v=1.0, K=("o.....o.x.o.....", "o..x..o.o.....x.")[i % 2], S=("....o.......o...", "....o..-....o..-")[i % 2], O="x.x.x.x.x.x.x.x." if i < 3 else "x.x.x.x.........", **({"C2": "o..............."} if i == 0 else {}))
s.ev["dr"] = [e for e in s.ev["dr"] if not (B + 7) * 4 + 1.95 <= e[0] < (B + 8) * 4 - .05]; fill(B + 7, "down", v=.95)
# ============ 7. A2（A1とは、弾き方を変える: ライドとピアノ） ============
B = AT["A2"]
for i in range(8):
    b = B + i; tick(b, 92); dr(b, v=.90, K=("o.....o.....o...", "o..x..o...x.....")[i % 2], SS="....x.......x..." if i < 4 else "................", S="................" if i < 4 else ("....o..-....o...", "....o.......o..-")[i % 2], RD="x...x.x.x...x.x." if i % 2 == 0 else "x.x...x.x.x...x."); bl(b, ("r-----5-R---5-r-", "r---5-R-----5-i-", "r-----5-R-5-r---", "r---R-5---r-i---")[i % 4], 94)
    arp(gr, b, ("4.3.2.1.2.3.2.1.", "3.2.1.2.4.2.1.3.")[i % 2], 82); i % 2 == 0 and gl.strum(b * 4, 7.6 if CH[b] == CH[b + 1] else 3.9, SHP[CH[b]], "D", 82, .04); i % 2 == 1 and gl.strum(b * 4, 3.9, SHP[CH[b]], "D", 78, .04)
for i, src in enumerate(((23, 6), (2, 5), (5, 23))): s.s1("pno", B + i * 2, src, [CH[B + i * 2 + k].replace("maj9", "maj7").replace("m9", "m7") for k in (0, 1)], KEY_E, "R", .74, 2, 54, 76)
comp("pno", B + 6, "O_______O_______", v=84); comp("pno", B + 7, "O_____O___O_____", v=88); s.mel("spk", B + 3, "r:2 E5:.5 D#5:.5 B4:1", v=86); [comp("org", B + i, "O_______________", V=PAD, v=74 + i) for i in range(4, 8)]; fill(B + 7, "one", v=.9)
# ============ 8. B2 ============
B = AT["B2"]; bmel(B, 1); s.mel("syn", B + 3, "r:2 B4:.25 E5:.5 B4:.25 F#5:1-", v=84)
for q in ("bs", "dr", "pno", "org"): s.ev[q] = [e for e in s.ev[q] if not (B + 7) * 4 + 1.45 <= e[0] < (B + 8) * 4 - .05]
for g in (wr, gr, gl):
    for q in g.S: g.S[q] = [[n[0], min(n[1], (B + 7) * 4 + 1.4 - n[0]), *n[2:]] if (B + 7) * 4 <= n[0] < (B + 7) * 4 + 1.45 else n for n in g.S[q] if not (B + 7) * 4 + 1.45 <= n[0] < (B + 8) * 4 - .05]
for q in (1.5, 2.25, 3): ring(B + 7, .6 if q < 3 else .9, q, 108); s.add("bs", (B + 7) * 4 + q, .6, 35, 110); s.hit("dr", (B + 7) * 4 + q, "K", 116); s.hit("dr", (B + 7) * 4 + q, "S", 112); s.hit("dr", (B + 7) * 4 + q, "C1" if q == 1.5 else "C2" if q == 3 else "O", 100); comp("pno", B + 7, "......O__O__O___", V=HI, v=100) if q == 3 else None      # 3回、全員で打つ（三時のこだま）
s.dr("dr", B + 7, S="..............oo")
# ============ 9. サビ2 ============
B = AT["サビ2"]; chorus(B, v=2, k=1, mode=2); fill(B + 3, "gho"); fill(B + 7, "tom"); fill(B + 11, "sync")
for i in range(12): arp(gl, B + i, ("5.3.2.1.3.2.1.2.", "..1..2..1..3..2.")[i % 2], 86)
for i, t in ((1, "E4:2 F#4:2"), (3, "E4:4"), (5, "G#4:4"), (6, "A4:2 F#4:2"), (8, "G#4:2 B4:2"), (10, "G#4:4")): line(gd, B + i, t, 86)      # のばす音で、下から支える
# ============ 10. ソロ ============
B = AT["ソロ"]
SOLO = ["r:.5 G#4/2:1+ B4:.5 C#5:.5 E5/2:1.5+", "D#5:.5 C#5:.5 B4:1 G#4:.5 B4:.5 C#5/2:1", "r:.5 F#4:.5 B4:.5 F#4:.5 C#5:.25 B4:.5 F#4:.5 B4:.75", "D#5/2:2+~ B4:.5 G#4:.5 F#4:1", "r:.5 E5:.5 G#5/2:1+ E5:.5 D#5:.5 C#5:1", "E5:.5 C#5:.5 B4:.5 C#5:.5 E5:.5 G#5/2:1.5+", "A5/2:1+ G#5:.5 F#5:.5 E5:.5 C#5:.5 A4:1", "B4:.5 C#5:.5 E5:.5 F#5/2:2.5+~", "G#5/2:.75+ E5:.75 C#5:.5 B4:1 C#5:1", "F#5/2:.75+ E5:.75 B4:.5 A4:1 B4:1", "E5:.5 G#5:.5 B5/2:2+~ G#5:.5 E5:.5", "F#5:1+ D#5:1 B4:1.5~ r:.5"]
for i, t in enumerate(SOLO): line(gd, B + i, t, 108)
for i in range(12):
    b = B + i; bl(b, ("r-r-r-r-r-r-R-5-", "r-r-5-R-r-r-5-i-", "r-r-r-r-R-r-5-r-", "r-r-r-R-5-R-r-i-")[i % 4], 104); comp("org", b, "O_______________", V=PAD, v=92); comp("pno", b, ("O_____O___O_o_o_", "O___o_O_____O___")[i % 2], V=HI, v=92)
    if i < 4: ring(b, 3.9, 0, 102); dr(b, v=1.0, K=("o.........o.....", "o.....x...o.....")[i % 2], S="........o.......", RD="x...x...x...x...", **({"C1": "o..............."} if i % 2 == 0 else {}))      # はじめは半分の速さで、大きく
    else: wall(b, PW[i % 4], PV[i % 4], 102); dr(b, v=1.02, K=("o.....o.o.......", "o..x..o...o...x.")[i % 2], S=("....o.......o...", "....o..-....o..-")[i % 2], RD="x.x.x.x.x.x.x.x.", RB="x...x...x...x...", **({"C1": "o..............."} if i in (4, 8) else {}))
fill(B + 3, "sync"); fill(B + 7, "flam")
for q in ("bs", "dr", "pno", "org"): s.ev[q] = [e for e in s.ev[q] if not (B + 11) * 4 + 1.95 <= e[0] < (B + 12) * 4 - .05]
for g in (wl, wr, gs):
    for q in g.S: g.S[q] = [[n[0], min(n[1], 2.0), *n[2:]] if (B + 11) * 4 - .05 <= n[0] < (B + 11) * 4 + 1.95 else n for n in g.S[q] if not (B + 11) * 4 + 1.95 <= n[0] < (B + 12) * 4 - .05]
# ============ 11. 落ち（また、針の音） ============
B = AT["落ち"]
MO = ["E4:1 C#4:.25 D#4:.5 E4:.5 B3:.75 B3:.75 B3:.25", "B3:.5 G#3:.5 C#4:.75 B3:.75 B3:.75 r:.75", "r:1 C#4:.25 D#4:.5 E4:.75 B3:1.25 B3:.25", "B3:.5 G#3:.5 B3:.25 C#4:.5 B3:.75 B3:.75 A3:.25 G#3:.25 r:.25", "r:1 C#4:.25 r:.5 G#4:.5 A3:.25 B3:1.5", "B3:.5 G#3:.25 C#4:.25 E4:.25 C#4:.5 E4:.25 B3:.25 r:.25 B3:.5 D#4:.25 B3:.25 r:.5", "r:1.25 D#4:.5 E4:.5 B4:.25 B3:1.5", "r:.5 G#3:.5 C#4:1 F#4:.25 E4:1 D#4:.75"]
for i, t in enumerate(MO): line(gl, B + i, t, 96); tick(B + i, 108)
for i in range(8):
    b = B + i; i % 2 == 0 and gm.strum(b * 4, 3.8, SHP[CH[b]], "D", 82, .06); i >= 2 and s.mel("deep", b, f"{PAD[CH[b]]}:4~", v=70 + i, metric=False); i >= 4 and bl(b, ("r---------------", "r-------5-------")[i % 2], 78 + i * 2); i >= 6 and arp(gr, b, "....2...1...3...", 74)
s.mel("air", B, "B4,F#5:8~ B4,F#5:8~ B4,E5:8~ B4,F#5:4~ | A4,E5:4~".replace("8~ B4,F#5:4~ |", "8~ | B4,F#5:4~ |"), v=62, metric=False); s.dr("dr", B + 7, v=.8, HC="........x.x.x.x.", K="............o...")
# ============ 12. 登る ============
B = AT["登る"]
for i, t in enumerate(("r:.5 E4:.5 G#4:.5 E4:.5 B4:.75 G#4:.25 F#4:.5 E4:.5", "E4:.5 C#4:.5 E4:.5 G#4:1 F#4:.5 E4:.5 r:.5", "A4:.75 G#4:.25 F#4:.5 E4:.5 C#4:1 r:.5 C#4:.25 D#4:.25", "E4:.5 F#4:.5 A4:.5 B4:.5+ C#5:1+ F#5:1!")): line(gd, B + i, t, 98 + i * 3); s.mel("syn", B + i, t, v=84 + i * 4, tr=12 if i < 3 else 0)
for i in range(4):
    b = B + i; bl(b, ("r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-5-i-", "r-r-r-r-r-r-r-r-", "r-r-r-r-")[i][:16].ljust(16, "."), 94 + i * 4); arp(gl, b, "5.3.4.2.5.3.4.1." if i < 3 else "5.3.4.2.", 88 + i * 2); comp("pno", b, ("O___o___O___o___", "O___O___O___O___", "O_o_O_o_O_o_O_o_", "O_o_O_o_........")[i], V=HI, v=86 + i * 4); comp("org", b, "O_______________" if i < 3 else "O_______........", V=PAD, v=80 + i * 5); i >= 1 and wr.strum(b * 4, 3.9 if i < 3 else 1.9, WR[CH[b]], "D", 92 + i * 4, .02); i >= 2 and wl.strum(b * 4, 3.9 if i < 3 else 1.9, WL[CH[b]], "D", 94 + i * 4, .02)
    dr(b, v=.9 + i * .05, K=("o...o...o...o...", "o...o...o...o...", "o.o.o.o.o.o.o.o.", "o.o.o.o.o...o...")[i], S=("............o...", "....o.......o...", "....x..x..x.x.x.", "x.x.x.x.xxxxoooO")[i], T4=("..x...x...x...x.", "..x...x...x...x.", "................", "............o.o.")[i])
q = (B + 3) * 4 + 2      # 次の調（嬰ヘ長調）へ: 最後の2拍だけ、嬰ハの sus4
for g, sh in ((wl, "x-4-6-6-x-x"), (wr, "x-4-6-4-x-x"), (gs, "x-4-6-4-2-2")): g.strum(q, 1.9, sh, "D", 108, .014)
[s.add("bs", q + i * .5, .49, 37, 106 + i) for i in range(4)]; [s.add(st, q, 1.9, n2m(p), v) for st, v, P_ in (("pno", 104, ("G#3", "B3", "C#4", "F#4", "C#5")), ("org", 96, ("G#3", "C#4", "F#4"))) for p in P_]
# ============ 13. サビ3（1音上へ） ============
B = AT["サビ3"]; chorus(B, v=5, k=2, mode=3, tr=2); fill(B + 3, "tom"); fill(B + 7, "sync"); s.dr("dr", B + 11, S="............o.oo", T4="..............oo")
for i in (0, 1, 2, 4, 6, 8, 9, 10): arp(gl, B + i, ("..1..2..1..3..2.", "..2..1..2..3..1.")[i % 2], 92); 
for i, t in ((0, "F#4:4"), (2, "G#4:4"), (4, "A#4:4"), (6, "B4:2 G#4:2"), (8, "A#4:2 C#5:2"), (10, "A#4:4")): line(gd, B + i, t, 88)      # リードは、のばす音で下から支える（歌をなぞらない）
# ============ 14. 六時（6回打つ） ============
B = AT["六時"]; SIX = (("F#", 30, "F#3", "A#4", "C#5"), ("D#m7", 39, "F#3", "C#5", "F#5"), ("B", 35, "F#3", "D#5", "F#5"), ("C#", 37, "G#3", "F5", "G#5"), ("D#m7", 39, "A#3", "F#5", "A#5"), ("C#", 41, "G#3", "G#5", "C#6"))
SHX = {"F#": ("2-4-4-x-x-x", "2-4-4-x-x-x", "2-4-4-3-2-2"), "D#m7": ("x-6-8-8-x-x", "x-6-8-6-x-x", "x-6-8-6-7-6"), "B": ("x-2-4-4-x-x", "x-2-4-6-x-x", "x-2-4-4-4-2"), "C#": ("x-4-6-6-x-x", "x-4-6-6-x-x", "x-4-6-6-6-4")}
for k, (c, r, a, m, t) in enumerate(SIX):
    q = B * 4 + k * 2; s.add("bel", q, 1.9, n2m("C#4"), 106 + k * 2); s.add("bs", q, 1.9, r, 104 + k * 2); s.hit("dr", q, "K", 116); s.hit("dr", q, "S", 108 + k * 2); s.hit("dr", q, ("C1", "O", "C2", "O", "C1", "C2")[k], 102 + k * 2); s.hit("dr", q + 1, "K" if k % 2 else "T4", 84 + k * 3); s.hit("dr", q + 1.5, "S", 60 + k * 6)
    for g, sh in zip((wl, wr, gs), SHX[c]): g.strum(q, 1.9, sh, "D", 104 + k * 2, .014)
    for st, v, P_ in (("pno", 104 + k * 2, (a, m, t)), ("org", 94 + k, (a, m)), ("syn", 92 + k * 2, (t,))): [s.add(st, q, 1.9, n2m(p), v) for p in P_]
q = B * 4 + 12; [s.add("bs", q + i * .5, .49, 37, 106) for i in range(8)]; s.dr("dr", B + 3, K="o.......o...o...", S="....x.x.x.xxoooO", T4="..x...x.....o.o.", C1="o..............."); s.CH[B] = "F#"; s.CH[B + 1] = "B"; s.CH[B + 2] = "C#"; s.CH[B + 3] = "C#"
for g, sh in zip((wl, wr, gs), SHX["C#"]): g.strum(q, 3.9, sh, "D", 110, .014)
[s.add(st, q, 3.9, n2m(p), v) for st, v, P_ in (("pno", 108, ("C#3", "G#3", "F4", "G#4")), ("org", 98, ("G#3", "C#4", "F4"))) for p in P_]; s.mel("syn", B + 3, "G#5:1+ C#6:1+ D#6:.5 C#6:1.5+", v=98)
# ============ 15. 朝（もう、針の音は聞こえない） ============
B = AT["朝"]; MA = ["r:.5 G#5:.5 C#6:.5 G#5:.5 F5:.25 G#5:.5 F#5:.5 G#5:.75", "r:.5 F#5:.5+ A#5:.5 F#5:.5 D#5:.25 F#5:.5 F5:.5 F#5:.75+", "r:.5 F#5:.5 G#5:.5 F#5:.5 C#5:.25 D#5:.5 F#5:.5 G#5:.75+", "A#5:1.5+ G#5:.5 F5:1 C#5:1"]
for i in range(4):
    b = B + i; line(gd, b, MA[i], 104, -12); s.mel("syn", b, MA[i], v=98); wall(b, ("D...d.d.D.d.d.d.", "D.d...d.D.d.d.du")[i % 2], ("D.....d.D...d.d.", "D...d...D.d.d.d.")[i % 2], 102); bl(b, ("r-r-r-r-r-r-R-5-", "r-r-r-R-r-r-5-i-", "r-r-r-r-r-5-R-5-", "r-r-5-R-r-r-R-i-")[i], 102); comp("org", b, "O_______________", V=PAD, v=88); comp("pno", b, ("O_____O___O_o_o_", "O___o_O_____O_o_")[i % 2], V=HI, v=96)
    dr(b, v=1.0, K=("o.....o.x.o.....", "o..x..o.o.....x.", "o.....o.x.o..x..", "o..x..o.o.x.....")[i], S=("....o.......o...", "....o..-....o..-", "....o.......o.-.", "....o..-.-..o...")[i], RD="x.x.x.x.x.x.x.x.", **({"C1": "o..............."} if i == 0 else {}))
for i, o in ((4, "5.3.2.1.3.2.1.2."), (5, "5...3.2...1.2..."), (6, "6...4...3...2...")): arp(gl, B + i, o, 92 - (i - 4) * 5); arp(gr, B + i, ("..4...2...1...3.", "....3...2...1...", "........4...3...")[i - 4], 84 - (i - 4) * 5)
bl(B + 4, "r-------5---R---", 90); bl(B + 5, "r-------r-------", 84); s.add("bs", (B + 6) * 4, 7.5, 30, 82); s.dr("dr", B + 4, v=.9, C1="x...............", K="o...............", RD="....x...x...x..."); s.dr("dr", B + 5, v=.82, RD="x...x...x.......", K="o...............")
s.mel("syn", B + 4, "r:1 D#5:.5 F#5:.5 A#5:2- | r:1 C#5:.5 F#5:.5 G#5:2-", v=78); comp("pno", B + 4, "O_______________", v=84); comp("pno", B + 5, "O_______________", v=78); s.mel("pno", B + 6, "F#2,C#3,A#3,C#4,G#4:7.6 r:.4", v=78, roll=.07, gate=1.0, metric=False)
s.mel("syn", B + 7, "F#4:.5- A#4:.5- F#4:.5- D#4:.25- F#4:.5- F4:.5- F#4:1.25-".replace("F#4:.5- F4:.5- F#4:1.25-", "F#4:.5- F4:.5- F#4:1.25-"), v=62, tr=12, metric=False); s.mel("air", B + 4, "A#4,D#5:4~ | G#4,C#5:4~ | A#4,C#5:7~ r:1", v=62, metric=False); gm.strum((B + 6) * 4, 8.0, SHP["F#add9"], "D", 82, .08)
# ============ 歌（もとの曲の旋律と歌詞を、半音上で。最後のサビは、さらに1音上。助詞の「は」は「わ」と歌う） ============
SING = {
    "A1": "F#4ま0.25 G#4よ0.75 A4な0.75 F#4か2 | r0.25 E4さ0.75 F#4ん1.25 G#4じ0.5 E4の2 | r2 E4あ1 F#4お0.5 D#4い0.5 | D#4ま2 r1 C#4ど0.25 D#4べ0.75 | D#4ね0.25 E4む0.75 B3れ2 r0.5 B3ず0.5 | F#4か0.25 G#4ぞ0.75 A4え0.75 B4て0.75 G#4る1.5 | r0.5 E4ほ0.75 F#4し1.25 G#4く0.5 A4ず2 | r1.5 F#4み0.5 E4た1 D#4い0.5 E4な0.5 | r0.25 D#4こ1.75 C#4と0.25 r0.25 D#4ば0.5 E4た0.25 D#4ち0.75 | D#4ひ1.5 r0.5 G#4ろ0.5 C#4い0.5 D#4あ0.5 E4げ0.5 | C#4な1 B3ら0.5 C#4べ0.5 E4て1 G#4も1 | F#4か2 r1 E4た0.5 F#4ち0.5 | G#4に0.75 F#4な0.25 E4ら0.5 B3な1.5 r0.5 B3い0.5 | A4は0.75 G#4り0.25 F#4の0.5 C#4お1.5 r0.5 C#4と0.5 | F#4ひ0.75 E4び0.25 D4い0.5 A4て2 | E4い1 F#4る1 A4よ1.9",
    "B1": "r0.75 A4い0.25 E4え0.5 r0.5 B3な0.5 F#4い0.25 E4ま0.5 B3ま0.5 | r0.5 B3し0.5 E4ず0.5 E4め0.75 B3た0.5 F#4お0.25 G#4も0.5 E4い0.5 | E4そ0.25 B3こ0.75 E4に0.5 r0.5 E4ゆ0.75 B3れ0.5 F#4て0.25 E4る0.5 | D#4よ0.75 B3う0.25 D#4に2 | r0.5 E4ひ0.5 G#4と0.5 E4こ0.5 B4と0.75 G#4で0.25 F#4い0.5 E4い0.5 | E4よ0.5 C#4あ0.5 E4け0.5 G#4ま1 F#4で0.5 E4に0.5 | A4こ0.75 G#4の0.25 F#4て0.5 E4で0.5 C#4す1 r0.5 C#4く0.25 D#4う0.25 | E4あ0.5 F#4さ0.5 A4ひ0.5 B4を2.5",
    "サビ1": "r0.5 E4し0.5 G#4ら0.5 E4み0.5 C#4だ0.25 E4す0.5 D#4そ0.5 E4ら0.75 | E4し0.5 r0.5 G#4わ0.5 E4だ0.5 C#4ら0.25 E4け0.5 B4の1.25 | A4ほ0.5 G#4ど0.5 F#4い0.5 E4た0.5 F#4こ0.75 A4と0.25 G#4ば1 | E4ひ2.5 r1 E4と0.25 G#4つ0.25 | B4が0.5 G#4ら0.5 E4す0.5 C#4に0.25 E4か0.5 D#4ざ0.5 E4し0.75 G#4て0.5 | A4ゆ0.5 r0.5 G#4ら0.5 E4り0.5 C#5と1.5 | C#5ひ0.5 A4か0.5 F#4り0.5 D4が0.5 F#4さ1 A4す1 | F#4よ1.5 E4う0.5 E4に2 | r0.5 E4つ0.5 G#4た0.5 E4え0.5 C#4た0.25 E4い0.5 D#4の0.5 E4わ0.75 | F#4な1 G#4が0.25 r0.25 G#4い0.5 C#4て0.5 D#4が0.75 r0.5 E4み0.25 | E4よ0.25 E4り0.75 G#4も0.5 E4ち0.25 C#4い0.5 E4さ1.5 E4な0.25 | E4ね3",
    "A2": "F#4あ0.25 G#4し0.75 A4た0.75 F#4に2 | r0.25 E4ま0.75 F#4に1.25 G#4あ0.5 E4う2 | r2 E4よ1 F#4う0.5 D#4に0.5 | D#4あ2 r1 C#4わ0.25 D#4く0.75 | G#4あ0.75 F#4か0.25 E4り0.5 B3け1.5 r0.5 B3す0.5 | A4ゆ0.75 G#4び0.25 F#4さ0.5 C#4き1.5 r0.5 C#4に0.5 | F#4ち0.75 E4い0.25 D4さ0.5 A4な2 | E4ひ1 F#4か1 A4り2",
    "B2": "r0.75 A4ま0.25 E4く0.5 r0.5 B3ら0.5 F#4も0.25 E4と0.5 B3で0.5 | r0.5 B3こ0.5 E4ろ0.5 E4が0.75 B3す0.5 F#4こ0.25 G#4と0.5 E4ば0.5 | E4ま0.25 B3る0.75 E4く0.5 r0.5 E4な0.75 B3り0.5 F#4す0.25 E4ぎ0.5 | D#4た0.75 B3か0.25 D#4な2 | r0.5 E4そ0.5 G#4れ0.5 E4で0.5 B4も0.75 G#4い0.25 F#4い0.5 E4よ0.5 | E4ふ0.5 C#4る0.5 E4え0.5 G#4た1 F#4こ0.5 E4え0.5 | A4そ0.75 G#4の0.25 F#4ま0.5 E4ま0.5 C#4と1 r0.5 C#4ど0.25 D#4け0.25 | E4あ0.5 F#4さ0.5 A4へ0.5 B4と2.5",
    "サビ2": "r0.5 E4か0.5 G#4ぞ0.5 E4え0.5 C#4た0.25 E4ほ0.5 D#4し0.5 E4が0.75 | E4ひ0.5 r0.5 G#4と0.5 E4つ0.5 C#4き0.25 E4え0.5 B4て1.25 | A4か0.5 G#4わ0.5 F#4り0.5 E4に0.5 F#4あ0.75 A4さ0.25 G#4が1 | E4く2.5 r1 E4る0.25 G#4の0.25 | B4か0.5 G#4す0.5 E4れ0.5 C#4ご0.25 E4え0.5 D#4で0.5 E4い0.75 G#4い0.5 | A4い0.5 r0.5 G#4ま0.5 E4こ0.5 C#5そ1.5 | C#5ま0.5 A4ど0.5 F#4を0.5 D4あ0.5 F#4け1 A4て1 | F#4か1.5 E4ぜ0.5 E4に2 | r0.5 E4と0.5 G#4ど0.5 E4け0.5 C#4た0.25 E4い0.5 D#4の0.5 E4わ0.75 | F#4き1 G#4れ0.25 r0.25 G#4い0.5 C#4な0.5 D#4う0.75 r0.5 E4た0.25 | E4よ0.25 E4り0.75 G#4ほ0.5 E4ん0.25 C#4と0.5 E4う1.5 E4の0.25 | E4ね3",
    "サビ3": "r0.5 F#4し0.5 A#4ら0.5 F#4み0.5 D#4だ0.25 F#4す0.5 F4そ0.5 F#4ら0.75 | F#4し0.5 r0.5 A#4わ0.5 F#4だ0.5 D#4ら0.25 F#4け0.5 C#5の1.25 | B4ほ0.5 A#4ど0.5 G#4い0.5 F#4た0.5 G#4こ0.75 B4と0.25 A#4ば1 | F#4ひ2.5 r1 F#4と0.25 A#4つ0.25 | C#5が0.5 A#4ら0.5 F#4す0.5 D#4に0.25 F#4か0.5 F4ざ0.5 F#4し0.75 A#4て0.5 | B4ゆ0.5 r0.5 A#4ら0.5 F#4り0.5 D#5と1.5 | D#5ひ0.5 B4か0.5 G#4り0.5 E4が0.5 G#4さ1 B4す1 | G#4よ1.5 F#4う0.5 F#4に2 | r0.5 F#4つ0.5 A#4た0.5 F#4え0.5 D#4た0.25 F#4い0.5 F4の0.5 F#4わ0.75 | G#4な1 A#4が0.25 r0.25 A#4い0.5 D#4て0.5 F4が0.75 r0.5 F#4み0.25 | F#4よ0.25 F#4り0.75 A#4も0.5 F#4ち0.25 D#4い0.5 F#4さ1.5 F#4な0.25 | F#4お1 A#4は1 C#5よ1.9"}
def sung(t, b0):
    o = []
    for i, bar in enumerate(t.split("|")):
        q = 0.0
        for k in bar.split():
            if k == "-": continue
            if k[0] == "r": q += float(k[1:]); continue
            m = re.match(r"([A-G]#?\d)([ぁ-ゖー]+)([\d.]+)$", k); assert m, k; o.append(((b0 + i) * 4 + q, float(m[3]), n2m(m[1]), m[2])); q += float(m[3])
        assert q <= 5.01, (b0 + i, bar)
    return o
for n, t in SING.items(): assert len(t.split("|")) == dict(SC)[n], (n, len(t.split("|")))
NOTES = [e for n, t in SING.items() for e in sung(t, AT[n])]
def tune(x):
    """1音ずつの歌い方: Aは話すように軽く、Bは後半を強く、サビは頭と跳ぶ音を強く"""
    mk = ""; k, sc, L, up = x["kind"], x["scene"], x["len"], x["prev"] is not None and x["midi"] > x["prev"]
    if k == "chorus":
        if x["head"] or (x["pos"] % 2 == 0 and L >= .5): mk += "!"
        if up and x["midi"] >= x["prev"] + 4 and L >= .9: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if x["pos"] % 1 and L <= .5: mk += "?"
    elif x["head"] and L >= .5: mk += "!" if k == "pre" else ""
    if up and x["midi"] >= x["prev"] + 5 and L >= .75: mk += "/"
    return mk + ("~" if L >= 1.5 else "")
def dynamics():
    base = {"A1": (-.16, -.04), "B1": (-.08, .12), "サビ1": (.10, .16), "A2": (-.12, -.02), "B2": (-.06, .14), "サビ2": (.13, .20), "サビ3": (.18, .28)}; o = []
    for n, (a, z) in base.items():
        l = dict(SC)[n]
        for q in range(0, l, 2): st = (AT[n] + q) * 4; c = a + (z - a) * q / max(1, l - 2); o += [[st, c - .05], [st + 3, c + .05], [st + 7.5, c]]
    return o
VIB = {"verse": 9, "chorus": 19, "pre": 13, "サビ3": 23}
VX = songvoc.Vox(s, SC, AT, KIND); VX.N["voc"] = sorted(NOTES); z_ = lambda n, a=0, z=None: ((AT[n] + a) * 4, (AT[n] + (dict(SC)[n] if z is None else z)) * 4)
UNDER = sorted(VX.under(NOTES, PCS, *z_("B1", 4)) + VX.under(NOTES, PCS, *z_("サビ1", 8)) + VX.under(NOTES, PCS, *z_("B2", 4)) + VX.under(NOTES, PCS, *z_("サビ2")) + VX.under(NOTES, PCS, *z_("サビ3"))); VX.N["voc2"] = UNDER
def sing():
    VX.sing("voc", NOTES, "cute", tune, VIB, dynamics()); VX.sing("voc2", UNDER, "cute", lambda x: "", {"chorus": 10, "pre": 6}, [], human=.3, more=dict(blend={"voice": "teto-soft", "amount": .45}, consonant=1.15, formant=1.10))
for n in SING:                    # 歌なしの版だけ: もとの曲の主役と同じ高さ（歌の1オクターブ上）で、声のリードが歌う
    for b, d, p, k in NOTES:
        if AT[n] * 4 <= b < (AT[n] + dict(SC)[n]) * 4: s.add("mel", b, d * .97, p + 12, 92 + (6 if b % 1 == 0 else 0))
# ============ 混ぜる ============
def fx():
    """逆回しのシンバル（最初の「3時」へ）と、サビ・六時の頭の低い一打だけ"""
    import sfx; o = np.zeros((int(s.dur * SR), 2), np.float32)
    def put(x, beat, lv, at=0.0):
        i = int((s.sec(beat) - at) * SR); j = max(0, -i); i = max(0, i); m = min(len(x) - j, len(o) - i); o[i:i + m] += x[j:j + m] * 10 ** (lv / 20)
    im = sfx.make("impact", 6.0, BPM); rv = sfx.make("revcym", 2.0, BPM)
    put(im, AT["三時"] * 4 + 4, -8); put(im, AT["サビ3"] * 4, -8); put(im, AT["六時"] * 4, -9); put(im, AT["六時"] * 4 + 12, -8); put(rv, AT["三時"] * 4, -8, 2.0); put(rv, AT["サビ3"] * 4, -10, 2.0); return o
LOUD = {"時計": -18, "三時": -12.6, "A1": -15.4, "B1": -14, "サビ1": -12.4, "間奏": -12.9, "A2": -14.8, "B2": -13.8, "サビ2": -12.1, "ソロ": -12, "落ち": -16.4, "登る": -13.6, "サビ3": -11.6, "六時": -11.6, "朝": -13}
KTGT = [-6.5, 0, -2.4, -6.4, -7, -8.4, -10, -14, -19]; KICKS = ("dr",); BASSES = ("bs",); LEADS = {"*": ["syn"], "三時": ["ld"], "間奏": ["ld"], "ソロ": ["ld"], "登る": ["ld"], "朝": ["ld"]}; SKIP = ("mel", "tk"); FADE = 2.0; RAMP = .05; DESC = "仮（U15-02 眠れない辞書 のポップロック版。歌と旋律は同じ、音はプロ音源、編曲は新しい）"
def cfg(vocal=True):
    d = lambda **k: k; H = lambda f: ("hpf", f); vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    WV = {"サビ1": -3, "サビ2": -3, "サビ3": -2.5, "B1": -2, "B2": -2} if vocal else {}
    C = {
        "dr": d(lv=-18.5, rm=-30, pl=-32, au={"A1": -1.5, "A2": -1.5}), "sub": d(lv=-26, eq=[H(26), ("lpf", 1500)]),
        "bs": d(lv=-18, eq=[H(34), ("pk", 230, -1.5, 1), ("pk", 900, 2, .8)], comp=(3, 2.4, 18, 150), duck=1.5, rm=-30, au={"A1": -.5, "落ち": -1}),
        "wl": d(lv=-20, eq=[H(85), ("pk", 300, -1.5, 1)], pan=-.92, rm=-26, duck=.6, au=WV, **vk(2400, 2.5)), "wr": d(lv=-20, eq=[H(85), ("pk", 300, -1.5, 1)], pan=.92, rm=-26, duck=.6, au=WV, **vk(2400, 2.5)), "st": d(lv=-24, eq=[H(150)], pan=-.55, rm=-24, duck=.6, au=WV, **vk(2600, 2)),
        "gl": d(lv=-19.5, eq=[H(130), ("pk", 240, -2, 1), ("pk", 2700, 1.2, 1)], w=.5, pan=-.62, rm=-20, pl=-23, hl=-26, duck=.6, au={"サビ1": -2.5, "サビ2": -3, "サビ3": -4, "落ち": 3, "A1": .5, "A2": -2.5, "時計": 1, "B1": -2}, **vk(2600, 2)), "gr": d(lv=-20, eq=[H(130), ("pk", 240, -2, 1), ("pk", 2500, 1.2, 1)], w=.5, pan=.62, rm=-20, pl=-23, hl=-26, duck=.6, **vk(2600, 2)), "amb": d(lv=-24, eq=[H(140)], w=1.2, hl=-16),
        "ld": d(lv=-17.5, eq=[H(170), ("pk", 420, -1.5, 1), ("pk", 2300, 1, .9), ("hs", 6500, -1.5)], comp=(4, 2.4, 12, 160), pan=.08, duck=.5, pl=-19, hl=-22, au={"ソロ": 1.5, "サビ2": -6, "サビ3": -5, "登る": -1}, **vk(2300, 2)),
        "pno": d(lv=-21.5, eq=[H(100), ("pk", 300, -2.5, 1), ("pk", 3000, 1.5, 1)], comp=(4, 2.2, 12, 130), w=.95, duck=.6, rm=-22, pl=-24, au={"間奏": 2, "A1": -1, "朝": 1}, **vk(2000, 2.5)), "org": d(lv=-26, eq=[H(160), ("pk", 2400, -2, .8)], w=1.15, duck=1, hl=-24, **vk(1600, 2)),
        "syn": d(lv=-21, eq=[H(220), ("pk", 2600, -1, 1), ("hs", 7000, -1)], pan=-.12, duck=.5, pl=-18, hl=-22, au={"三時": -2, "登る": -3}, **vk(2600, 2)), "spk": d(lv=-24, eq=[H(250)], pan=.3, pl=-19, hl=-20),
        "deep": d(lv=-26, eq=[H(80)], w=.8, hl=-18, au={"時計": 3}), "air": d(lv=-28, eq=[H(240)], w=1.1, hl=-18, au={"落ち": -5, "時計": -3}),
        "tk": d(lv=-24, peak=16, pan=.12, rm=-24, hl=-26, au={"時計": 4, "三時": 1, "A1": 0, "A2": -2, "落ち": 2}), "bel": d(lv=-20, eq=[H(110)], w=1.1, hl=-18, au={"六時": -1.5}), "fx": d(lv=-23, rm=-30), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)}
    if not vocal: C["mel"] = d(lv=-17.5, eq=[H(180), ("pk", 2600, 1, 1)], comp=(4, 2.2, 12, 140), duck=.5, pl=-18, hl=-23, au={"A1": -1.5, "A2": -1.5})
    return C
VOX = dict(vx=VX, main="voc", hold=1.5, back=[("voc2", 7.5, .75)], target={"*": -3.0, "A1": -1.8, "B1": -2.6, "サビ1": -3.1, "A2": -1.9, "B2": -2.6, "サビ2": -3.3, "サビ3": -3.4}, plate={"*": -17, "A1": -18, "A2": -18}, hall={"*": -23, "サビ3": -21})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(); sys.exit()
songrun.main(globals())
