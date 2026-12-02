# CC 06「雨の日の金魚」（仮）Goldfish on a Rainy Day — インスト。キュートコア × ドラムンベース（リキッド）。4分の4・160・変イ長調。188小節・約4分40秒。
# 2026-12-02 人間「コアキュートで10曲作って」の4曲め。
# 混ぜるもの: リキッド・ドラムンベース（160 前後・半分の速さに聞こえる「ドッ……タン」の2ステップ、ローズの和音、のびるサブベース）。
#   キュートコアの速い刻みは、ハイハットとゴーストのスネアの細かさだけに残し、全体は雨のようにしっとり流す。
# 形: くじ（form_dice.py --skeleton 5304 265 160 --min-chorus 2）。始まりと終わりは見せた表のとおり:
#   始まり＝和音を1回鳴らしてすぐ旋律／終わり＝フェードアウト（くじの「全員で1打」は、表に合わせてやめた）。
# 物語: 雨の日、窓辺の金魚鉢をながめている。金魚がはねるたびに、水の輪が広がる。雨がやむと、金魚鉢に日が差す。
# この曲だけのもの: 「水の輪」＝金魚がはねる所で、1つの音が 3連・付点8分のやまびこで、輪のように広がって消える（音はだんだん下がる）。
#   雨の音はうすく、音楽の下にだけ敷く（雨の音だけの時間は作らない）。最後のサビで雨がやみ、和音が長調の明るい形に開く。
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("99", "kingyo", "雨の日の金魚（仮）", "Goldfish on a Rainy Day", 160, 4, "Ab", "major", "キュートコア × リキッド・ドラムンベース（インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space hall --space-wet 0.14"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
A = ["Abmaj9", "Fm9", "Dbmaj9", "Eb6"]; A2 = ["Cm7", "Fm9", "Bbm9", "Eb7sus4"]
B = ["Dbmaj7#11", "Cm7", "Bbm9", "Abmaj9", "Gm7b5", "C7sus4"]; SABI = ["Dbmaj9", "Eb6", "Cm7", "Fm9", "Bbm9", "Eb7sus4", "Emaj7", "Eb7sus4"]
DROP = ["Fm9", "Dbmaj9", "Abmaj9", "Eb6"]; QUIET = ["Dbmaj9", "Cm7", "Bbm9", "Abmaj9"]; NEW = ["Bbm9", "Cm7", "Dbmaj7#11", "Eb6", "Emaj7", "Eb7sus4"]
scene("窓辺", 12, "verse", A)             # 1 A 4小節のばす（はじめに和音1回→すぐ旋律）
scene("雨つぶ", 12, "bridge", B)          # 2 B 5小節の句
scene("金魚鉢", 8, "chorus", SABI)        # 3 サビ 休みからのばす
scene("はねる1", 8, "drop", DROP)         # 4 ドロップ
scene("ぶくぶく", 8, "verse", A2)         # 5 早口 下りてくる
scene("立ち上げ", 4, "pre", ["Bbm9", "Cm7", "Dbmaj9", "Eb7sus4"])  # 6
scene("はねる2", 8, "drop", DROP)         # 7 ドロップ
scene("尾びれ", 12, "verse", A)           # 8 A 5小節の句
scene("水草", 8, "chorus", SABI)          # 9 サビ 連打→跳ぶ
scene("あまだれ", 16, "verse", A2)        # 10 A 2小節の句
scene("にせ1", 6, "pre", ["Bbm9", "Cm7", "Dbmaj9", "Dbmaj9", "Eb7sus4", "Eb7sus4"])  # 11 にせの立ち上げ
scene("しずく", 8, "break", QUIET)        # 12 静か 下りてくる
scene("水の輪", 10, "chorus", SABI + ["Dbmaj9", "Eb7sus4"])  # 13 サビ たたみかけ
scene("ガラスの向こう", 16, "verse", A)   # 14 A 小節のまん中から
scene("くもり空", 16, "bridge", B + B + ["Dbmaj9", "Eb7sus4", "Fm9", "Eb7sus4"])  # 15 B 2小節の句
scene("にせ2", 8, "pre", ["Bbm9", "Cm7", "Dbmaj9", "Eb6", "Emaj7", "Emaj7", "Eb7sus4", "Eb7sus4"])  # 16
scene("雨あがり", 12, "chorus", ["Dbmaj9", "Eb6", "Cm7", "Fm9", "Dbmaj9", "Eb6", "Abmaj9", "Abmaj9", "Dbmaj9", "Eb6", "Emaj7", "Eb7sus4"])  # 17 新しい歌 連打→跳ぶ（雨がやむ）
scene("日が差す", 16, "outro", ["Abmaj9", "Dbmaj9", "Abmaj9", "Dbmaj9", "Fm9", "Dbmaj9", "Eb6", "Abmaj9"])   # 18 A 3小節の句 → フェードアウト
SCL = {8, 10, 0, 1, 3, 5, 7}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "delay", "beats": beats, "mix": mix, "feedback": fb}
LEAD = S.track("粒の広がる電子鍵盤（旋律）", "keys", patch="surgeKeysNanowaveWithNimbus", volume=0.066, mono=True, pan=0.05, reverb=0.32, fx=[LP(6600), DL(0.75, 0.16, 0.28)])
RING = S.track("水の輪（3連のやまびこで広がる）", "lead", patch="kfbGlassEp", volume=0.044, mono=True, pan=-0.2, reverb=0.42, fx=[LP(7000), DL(0.333333, 0.38, 0.55)])
RH = [S.track(f"ローズの和音{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.03, pan=(-0.22, 0.0, 0.22)[i], reverb=0.3, fx=[LP(5600)]) for i in range(3)]
PLK = S.track("水っぽいプラック（はねる）", "lead", patch="surgeWaveguide", volume=0.04, mono=True, pan=0.26, reverb=0.3, fx=[LP(6400), DL(0.75, 0.2, 0.3)])
PAD = [S.track(f"広がるパッド{i + 1}", "pad", patch="surgePadNeverending", volume=0.02, pan=(-0.35, 0.35)[i], reverb=0.42, duck=0.25, fx=[LP(6000)]) for i in range(2)]
SUB = S.track("のびるサブベース", "bass", patch="kfbSub", volume=0.075, pan=0, duck=0.3)
RBS = S.track("うなるベース（ドロップだけ・2本め）", "bass", patch="reeseBass", volume=0.04, pan=0, duck=0.3, fx=[LP(1800)])
RAIN = S.track("雨（音楽の下にうすく）", "keys", patch="seasonFx", volume=0.012, pan=0, reverb=0.2, modulate=False)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.038, 0.1, 0.4), FXT("効果音2（しずく・きらめき）", 0.032, -0.1, 0.38)])

def lr(b, lo=29): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def rh(b, pat, c=64): chord_tracks(S, RH, b, pat, c)
def pad(b, c=66): chord_tracks(S, PAD, b, "x---------------", c)
SB = [("x-------------x-", "0 4"), ("x---------x-----", "0 2"), ("x-----------x-x-", "0 4 5"), ("x-------x-------", "0 a")]
def sub(b, k=0, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, st = SB[k % 4]; walk(S, SUB, b, p_, st, 29, SCL)
def reese(b): RBS.bar(b, grid("x-------x-----x-", lambda i: lr(b, 29) + (12 if i == 14 else 0)))
def rain(b): RAIN.bar(b, "E4:4")
def ripple(b, at=0.0, hi=88):                               # 水の輪: 1つの音が3連のやまびこで広がる（2音め・3音めは下がる）
    ts = tones(b, 72, hi); a = ts[-1]; c_ = ts[-3] if len(ts) >= 3 else a - 5
    s = (f"R:{at:g} " if at else "") + f"{N(a)}:0.333333 {N(c_)}:0.333333 {N(ts[-2] if len(ts) >= 2 else a)}:{4 - at - 0.666666:g}"
    RING.bar(b, s); FXB.add(b, at, "bubble", 0.5)
def flick(b, k):                                            # 金魚がはねる: 水っぽいプラックが、下から上へ跳ねる
    ts = tones(b, 60, 84); j = k % max(1, len(ts) - 3)
    PLK.bar(b, f"R:1.5 {N(ts[j])}:0.25 {N(ts[j + 2])}:0.25 {N(ts[j + 3])}:2")

THEME = ["R:1 C6:0.75 Bb5:0.25 Ab5:1.5 Eb6:0.5", "Db6:1.75 C6:0.25 Bb5:2", "R:0.5 Bb5:0.75 Ab5:0.25 G5:1.5 C6:1", "Ab5:2.5 R:1.5",
         "R:1 Ab5:0.75 Bb5:0.25 C6:1.5 F6:0.5", "Eb6:1.75 Db6:0.25 C6:2", "R:0.5 E6:0.75 D#6:0.25 B5:1.5 G#5:1", "G5:2.5 R:1.5"]
def ph(b, pat, steps, lo=66, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    (tr or LEAD).bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 87)))
ST = {
 "長い": [("x---------------", "3"), ("x-----------x---", "2 1"), ("x---------------", "0"), ("x---x---x-----..", "1 2 4")],
 "5小節": [("x---x-x-x-------", "0 1 2 4"), ("..x-x-x---------", "3 2 1"), ("x-------x-------", "0 -1"), ("..x-x-x-x-------", "1 2 3 5"), ("x---------------", "4")],
 "休み": [("....x-x-x-------", "0 1 2"), ("....x-x-x-x-----", "3 2 1 2"), ("....x-x-x-------", "1 2 4"), ("....x-----x-----", "3 2")],
 "下りる": [("x.x.x.x.x---x---", "6 5 4 3 2 1"), ("x---x-x-x-------", "4 3 2 1"), ("x.x.x.x.x---x---", "5 4 3 2 1 0"), ("x-------x-------", "1 0")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x---x-x-x-------", "4 3 2 1"), ("x.x.x.x.x-------", "0 0 0 0 4"), ("x-------x---x---", "3 2 1")],
 "2小節": [("x---x-x-x---x---", "0 1 2 3 2"), ("x-------x-------", "1 0"), ("x---x-x-x---x---", "2 3 4 5 4"), ("x---------------", "3")],
 "たたみ": [("x.x.x---........", "0 1 2"), ("x.x.x---........", "2 1 0"), ("x.x.x---x.x.x---", "1 2 3 2 3 4"), ("x---------------", "2")],
 "まん中": [("........x-x-x---", "0 1 2"), ("x-------x-x-x---", "3 2 1 2"), ("........x-x-x---", "1 2 4"), ("x-------------..", "3")],
 "早口": [("x.x.x.x.x.x.x---", "4 4 3 2 1 0 1"), ("x.x.x.x.x-x-x---", "3 2 1 0 1 2 3"), ("x.x.x.x.x.x.x---", "5 5 4 3 2 1 2"), ("x---x---x-------", "2 1 0")],
 "3小節": [("x---x-x-x-------", "0 1 2 3"), ("..x-x-x---------", "4 3 2"), ("x---------------", "1")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]; ph(b, pat, st, 66, off, tr)
def theme(b, k, tr=None, up=0):
    s = THEME[k % 8]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    (tr or LEAD).bar(b, s)

NO = "." * 16
DNB = [dict(k="x.........x.....", s="....X.......X..o", h="x.x.x.x.x.x.x.x."), dict(k="x.........x..x..", s="....X..o....X...", h="x.xxx.x.x.x.xxx."),
       dict(k="x.x.......x.....", s="....X.o.....X.o.", h="x.x.x.x.x.xxx.x."), dict(k="x.........xx....", s="....X......oX...", h="x...x.x.x...x.x.")]
LIQ = [dict(k="x.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="x.......x.x.....", s="........X.....o.", h="x.x.x.xxx.x.x.x.")]
def dnb(b, k, cr=False, fill=None, ride=False):
    G_ = DNB[k % 4]; h = G_["h"]
    if ride: h = "." * 16; D.R.bar(b, "D2:0.5 D2:0.5 D2:0.5 F2:0.5 D2:0.5 D2:0.5 D2:0.5 F2:0.5")
    put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": h, "t": NO, "c": ("c" if cr else ".") + "." * 15})
    if fill == "roll": D.S[b] = D.S[b][:12] + "oXoX"; D.H[b] = D.H[b][:12] + "...."
    elif fill == "toms": D.S[b] = D.S[b][:8] + "........"; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:2 C4:0.5 A3:0.5 F3:0.5 D3:0.5")
def liq(b, k, cr=False): G_ = LIQ[k % 2]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": NO, "c": ("c" if cr else ".") + "." * 15})

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    rained = b < S.sc("雨あがり")[0]
    if rained and n not in ("はねる1", "はねる2"): rain(b)
    if n == "窓辺":                                       # 和音を1回（ローズ）→ すぐ旋律（4小節のばす）
        rh(b, "x---------------" if i == 0 else "x-----x-----x---"); line(b, "長い", i, off=1); sub(b, long=True) if i >= 4 else None
        if i >= 4: liq(b, i, cr=i == 4)
        if i % 4 == 3: ripple(b, 1.0)
    elif n == "雨つぶ":
        liq(b, i, cr=i == 0); sub(b, i); rh(b, "x-----x-----x---"); line(b, "5小節", i); pad(b, 64)
        if i % 5 == 4: ripple(b, 2.0)
    elif n in ("金魚鉢", "水草", "水の輪"):               # サビ: 芯は THEME。後ろ半分の句は場面ごと
        dnb(b, i % 4, cr=i % 4 == 0, fill="roll" if last else None, ride=n == "水の輪" and i >= 4); sub(b, i); rh(b, "x-----x---x-----"); pad(b)
        if n == "金魚鉢" or i < 4: theme(b, i)
        else: line(b, {"水草": "連打", "水の輪": "たたみ"}[n], i, off=2)
        if i % 4 == 2: flick(b, i)
        if n == "水の輪" and i % 2 == 1: ripple(b, 2.5)
    elif n in ("はねる1", "はねる2"):                     # ドロップ: 金魚がはねる。ベース2本、水の輪がいくつも
        dnb(b, (i + 1) % 4, cr=i % 4 == 0, fill="toms" if last else None); sub(b, i); reese(b); flick(b, i); ripple(b, 0.0 if i % 2 == 0 else 2.0)
        theme(b, i, LEAD, 12 if n == "はねる2" else 0) if i % 4 < 2 else None
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "ぶくぶく":                                  # 早口: 泡のように、細かく下りる
        dnb(b, i % 4, cr=i == 0); sub(b, i); line(b, "早口" if i % 2 == 0 else "下りる", i, tr=PLK); rh(b, "x-------x-------")
    elif n == "立ち上げ":
        sub(b, long=True); pad(b); D.set(b, "x.......x.......", ("....x.......x...", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx", "XXXXXXXX........")[i], "." * 16)
        if i == 0: FXB.add(b, 0, "riser", 4)
    elif n in ("尾びれ", "あまだれ", "ガラスの向こう"):
        liq(b, i, cr=i % 8 == 0) if n != "あまだれ" else dnb(b, i % 4, cr=i % 8 == 0, fill="roll" if i % 8 == 7 else None)
        sub(b, i); rh(b, ("x-----x-----x---", "x---x-----x-----")[i % 2]); line(b, {"尾びれ": "5小節", "あまだれ": "2小節", "ガラスの向こう": "まん中"}[n], i)
        if i % 4 == 3: ripple(b, 2.0)
    elif n in ("にせ1", "にせ2"):
        if i < L - 2: dnb(b, i % 4); sub(b, i); rh(b, "x.x.x.x.x.x.x.x.")
        else: pad(b, 63); sub(b, long=True)
        if i == L - 4: FXB.add(b, 0, "riser", 4)
        if i == L - 2: FXB.add(b, 0, "down", 4)
    elif n == "しずく":                                    # 静か: ドラムなし、ローズとパッド、しずく
        pad(b, 63); sub(b, long=True); line(b, "下りる", i, off=-1); rh(b, "x---------------", 62)
        if i % 2 == 1: ripple(b, 1.0)
    elif n == "くもり空":                                  # B: 2小節の句。ライドで刻む
        dnb(b, i % 4, cr=i % 8 == 0, ride=True); sub(b, i); rh(b, "x-----x-----x---"); line(b, "2小節", i, off=1); pad(b, 64)
    elif n == "雨あがり":                                  # 雨がやむ: 雨の音が止まり、和音が開く（新しい歌・連打→跳ぶ）
        dnb(b, i % 4, cr=i % 4 == 0); sub(b, i); rh(b, "x-----x---x-----", 66); pad(b, 68); line(b, "連打", i, off=2)
        if i == 0: FXB.add(b, 0, "kira", 1)
        if i % 4 == 3: flick(b, i)
    elif n == "日が差す":                                  # 終わり: 3小節の句、フェードアウト
        liq(b, i, cr=i == 0) if i < 12 else None; sub(b, long=True); rh(b, "x---------------", 64); pad(b, 66); line(b, "3小節", i)
        if i % 3 == 2: ripple(b, 2.0)
FXB.write()
S.fade_out = 14
S.desc = ("仮: インスト。キュートコア × リキッド・ドラムンベース（160・変イ長調・約4分40秒）。雨の日、窓辺の金魚鉢をながめる物語。"
          "粒の広がる電子鍵盤とローズ、水っぽいプラック、のびるサブベース。金魚がはねると3連のやまびこで広がる「水の輪」がこの曲だけの音。形はくじ（種 5304）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"窓辺": 3.0, "雨つぶ": 1.5, "金魚鉢": 2.0, "水草": 2.0, "水の輪": 2.5, "はねる1": 2.5, "はねる2": 3.0, "ぶくぶく": 1.5, "立ち上げ": 1.5,
                                         "尾びれ": 1.5, "あまだれ": 1.5, "ガラスの向こう": 1.5, "にせ1": 1.5, "にせ2": 1.5, "しずく": 3.5, "くもり空": 1.5, "雨あがり": 3.0, "日が差す": 2.5},
     swing=0.08, feel="laid", human=0.36)

from cc_fix import fix as _fix
_fix(sys.argv[1])
