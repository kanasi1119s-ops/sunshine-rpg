# CC 03「シャボン玉の通学路」（仮）Bubble Route to School — インスト。キュートコア × ジャングル。4分の4・220・ホ長調。233小節・約4分14秒。
# 2026-12-02 人間「コアキュートで10曲作って」（CC03〜CC12 の1曲め。CC01＝ピアノだけ・CC02＝電子の音でドラムなし）
# ジャンルの見本（調べた）: キュートコア／ロリコアは、ブレイクコアの速く刻んだブレイクに、かわいい音（トイピアノ・ベル・プラック）を合わせる。
#   明るい長調・ベルのプラック・スーパーソウの重ね・刻んだドラム。今の世代は、ほかのジャンル（ジャージークラブ・シューゲイズ・ジャズ…）を混ぜる。
#   → この曲は「ジャングル」（ドラムンベースの前の、ブレイクを細かく切る形）を混ぜる。既存のブレイクの録音は使わず、生ドラム（Naked Drums）でオリジナルの刻みを打つ。
# 形: くじ（form_dice.py --skeleton 5301 260 220 --min-chorus 2）。始まりと終わりは、見せた表のとおり
#   始まり＝サビの旋律を、ポップコーンのプラックが1人で先に鳴らす／終わり＝最後の音でぴたっと終わる。
# 物語: 登校中、シャボン玉を見つけて追いかけてしまい、遅刻ぎりぎりで校門にすべりこむ。
# 完成は v2（7.34。v3 は 7.28 に下がった）。この台本は v3 の音色のまま。v2 にもどすときは、軽いエレピ→トイピアノ（surgeKeysGluckophone）、ベル LP 7200、泡 0.034。
# v3（2026-12-02）: v1 7.42・v2 7.34。ベル系の高い音が重なりすぎていた → トイピアノの和音を軽いエレピに替え、ベルの旋律の高い所を丸く、泡の音を下げた。
# この曲だけのもの: 「シャボン玉の音」＝和音の音を下から上へ、16分の3つ割りでふわっと昇っていくプラック（泡が上がる）と、
#   はじける所で鳴る小さな「ぽっ」。泡の数は場面が進むほど増え、最後の校門の場面で全部はじけて止まる。
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("99", "shabon", "シャボン玉の通学路（仮）", "Bubble Route to School", 220, 4, "E", "major", "キュートコア × ジャングル（インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.09"
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); S.scene(name, n, kind, chs)
A1 = ["Emaj9", "G#m7", "Amaj7#11", "B6"]; A2 = ["C#m9", "G#m7", "Amaj9", "B7sus4"]
SABI = ["Amaj9", "B6", "G#m7", "C#m9", "F#m9", "B7sus4", "Cmaj7", "D6"]
HOOK = ["Emaj9", "Cmaj7", "Amaj9", "B7sus4"]; QUIET = ["Amaj7#11", "G#m7", "F#m9", "Emaj9"]
NEW = ["F#m9", "G#m7", "Amaj7#11", "B6", "G#m7", "C#m9"]; DROP = ["C#m9", "Amaj7#11", "Emaj9", "B6"]
scene("玄関", 12, "intro", ["Amaj9", "B6", "G#m7", "C#m9"] + QUIET * 2)            # 1 静か（はじめの4小節はプラックだけでサビの旋律）
scene("ふくらむ", 8, "pre", ["F#m9", "G#m7", "Amaj9", "B6", "Cmaj7", "D6", "Amaj9", "B7sus4"])   # 2 にせの立ち上げ → 静かへ落とす
scene("歩き出す", 8, "verse", A1 * 2)                                              # 3 A たたみかけ
scene("シャボン玉", 8, "chorus", SABI)                                            # 4 サビ 2小節の句
scene("ふわり", 6, "verse", NEW)                                                  # 5 新しい歌 休みから入ってのばす
scene("曲がり角", 8, "verse", A2 * 2)                                             # 6 A 連打→跳ぶ
scene("ベルのソロ", 8, "solo", DROP * 2)                                          # 7 楽器のソロ
scene("公園のベンチ", 16, "break", QUIET * 4)                                      # 8 静か 3小節の句
scene("風に乗る", 12, "verse", NEW * 2)                                            # 9 新しい歌 低い→跳ぶ
scene("泡のフック", 6, "interlude", HOOK + ["Cmaj7", "B7sus4"])                    # 10 旋律なしのフック
scene("追いかける", 12, "chorus", SABI + ["Amaj9", "B6", "Cmaj7", "B7sus4"])        # 11 サビ 連打→跳ぶ
scene("見失う", 12, "break", QUIET * 3)                                           # 12 静か 3小節の句
scene("また見つけた", 12, "chorus", SABI + ["F#m9", "G#m7", "Amaj9", "B7sus4"])     # 13 サビ 食って入る
scene("泡のフック2", 12, "interlude", HOOK * 3)                                    # 14 フック
scene("チャイム", 4, "break", ["Cmaj7", "D6", "Cmaj7", "B7sus4"])                  # 15 静か 2小節の句
scene("全力", 16, "chorus", SABI * 2)                                             # 16 サビ 休みから入ってのばす
scene("坂道", 8, "verse", A1 * 2)                                                 # 17 A 2小節の句
scene("立ち上げ", 8, "pre", ["F#m9", "G#m7", "Amaj9", "B6", "Cmaj7", "D6", "Cmaj7", "B7sus4"])  # 18
scene("ドロップ1", 12, "drop", DROP * 3)                                           # 19
scene("信号", 8, "verse", ["Amaj9", "Amaj9", "B6", "B6", "G#m7", "G#m7", "C#m9", "B7sus4"])  # 20 A 4小節のばす
scene("早口", 16, "verse", A2 * 4)                                                # 21 語り・早口 連打→跳ぶ
scene("校門が見える", 8, "verse", A1 * 2)                                          # 22 A 食って入る
scene("ドロップ2", 8, "drop", DROP * 2)                                            # 23
scene("すべりこみ", 5, "outro", ["Amaj9", "B6", "Cmaj7", "B7sus4", "Emaj9"])        # 24 静か 連打→跳ぶ → 最後の音で終わる
SCL = {4, 6, 8, 9, 11, 1, 3}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "delay", "beats": beats, "mix": mix, "feedback": fb}
BELL = S.track("ベル（旋律）", "lead", patch="kfbGlocken", volume=0.058, mono=True, pan=0.06, reverb=0.28, fx=[LP(6000), DL(0.75, 0.16, 0.24)])
POP = S.track("ポップコーンのプラック（もう1つの旋律・はじめのサビ）", "lead", patch="surgePopcorn", volume=0.058, mono=True, pan=-0.12, reverb=0.22, fx=[LP(6800), DL(0.5, 0.14, 0.2)])
BUB = S.track("シャボン玉の音（昇っていく3つ割り）", "lead", patch="surgeBell1", volume=0.026, mono=True, pan=0.3, reverb=0.4, fx=[LP(7600), DL(1.5, 0.22, 0.3)])
TOY = [S.track(f"軽いエレピの和音{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.028, pan=(-0.28, 0.0, 0.28)[i], reverb=0.24, fx=[LP(6200)]) for i in range(3)]
SAW = [S.track(f"スーパーソウ{i + 1}", "pad", patch="kfbSupersawWide", volume=0.02, pan=(-0.45, 0.45, 0)[i], reverb=0.26, duck=0.45, fx=[LP(5200)]) for i in range(3)]
PAD = [S.track(f"きらきらのパッド{i + 1}", "pad", patch="surgePadSparkly", volume=0.022, pan=(-0.32, 0.32)[i], reverb=0.36, duck=0.25, fx=[LP(6500)]) for i in range(2)]
BAS = S.track("はずむベース", "bass", patch="surgeBassPop", volume=0.072, pan=0, duck=0.3, fx=[LP(3600)])
SUB = S.track("サブベース（ドロップだけ・2本め）", "bass", patch="kfbSub", volume=0.05, pan=0, duck=0.35)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.042, 0.1, 0.35), FXT("効果音2（泡がはじける・きらめき）", 0.036, -0.12, 0.32)])

def lr(b, lo=28): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def toy(b, pat, c=70): chord_tracks(S, TOY, b, pat, c)
def saw(b, pat="x-------x-------", c=68): chord_tracks(S, SAW, b, pat, c)
def pad(b, pat="x---------------", c=66): chord_tracks(S, PAD, b, pat, c)
# ベース: はずむ形（この曲だけの型。8分裏の小さな跳ね上がりと、16分のひっかけ）
BW = [("x-..x-.xx-..x-..", "0 4 5 0 2"), ("x-.x..x-x-.x..x-", "0 0 4 2 0 5"), ("x---x-.xx---..x-", "0 4 6 0 a"), ("x-..x-x-..x-x-..", "0 2 4 0 4 5")]
def bass(b, k=None, half=False):
    if half: BAS.bar(b, grid("x-------..x-----", lambda i: lr(b) + (7 if i else 0))); return
    p_, st = BW[(k if k is not None else b + b // 3) % len(BW)]; walk(S, BAS, b, p_, st, 28, SCL)
def sub(b): SUB.bar(b, grid("x-------x-------", lambda i: lr(b, 28)))

# ---- シャボン玉: 和音の音を 16分の3つ割りで昇る（n 個の泡）。最後の音がはじける ----
def bubbles(b, n=2, start=0, hi=91):
    ts = tones(b, 67, hi); out = []; t = 0.0
    for q in range(n):
        at = start + q * 1.5
        if at + 1.5 > 4 + 1e-6: break
        if at > t: out.append(f"R:{at - t:g}")
        st = (q * 2 + b) % max(1, len(ts) - 3); seq = ts[st:st + 4]
        out += [f"{N(seq[0])}:0.1666667", f"{N(seq[1])}:0.1666667", f"{N(seq[2])}:0.1666666", f"{N(seq[3])}:1"]; t = at + 1.5
    if t < 4: out.append(f"R:{4 - t:g}")
    BUB.bar(b, " ".join(out))
    if n >= 2: FXB.add(b, start + 1.0, "bubble", 0.5)

# ---- 旋律: サビの芯（シャボン玉が上がって、ふわっと浮く）は手で書く。ほかの句は、くじの「句の性格」に合わせた型で書く ----
THEME = ["C#6:0.5 B5:0.5 A5:0.5 B5:0.5 E6:1.5 R:0.5", "D#6:0.5 C#6:0.5 B5:1 R:0.5 F#5:0.5 G#5:0.5 B5:0.5",
         "B5:0.5 G#5:0.5 E5:0.5 G#5:0.5 D#6:1 C#6:1", "C#6:3 R:0.5 B5:0.5",
         "A5:0.5 G#5:0.5 F#5:0.5 A5:0.5 C#6:1.5 R:0.5", "B5:0.5 A5:0.5 F#5:1 R:0.5 D#5:0.5 E5:0.5 F#5:0.5",
         "G5:0.5 E5:0.5 C5:0.5 E5:0.5 B5:1 G5:1", "A5:2 F#5:1 R:1"]
def ladder(b, lo=66): return scale_ladder(S, b, lo, SCL)
def ph(b, pat, steps, lo=66, off=0):
    """型 pat（16マス）と、音階のはしごの上の段 steps で1小節。off は始まりの段"""
    L, z = ladder(b, lo); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    def p(i):
        k = max(0, min(len(L) - 1, z + off + next(it))); return min(L[k], 88)
    return grid(pat, p)
ST = {  # くじの「句の性格」→（型, 段）の並び（この曲だけの形）
 "跳ぶ": [("x-.x----x-x-x---", "-3 -2 3 2 1"), ("..x-x-x-x-------", "-1 0 1 4"), ("x-.x----x-.x--..", "-2 -1 4 3"), ("x---x-x-x-----..", "2 1 0 -1")],
 "たたみ": [("x.x.x-..x.x.x-..", "0 1 2 1 2 3"), ("x.x.x-..x.x.x-..", "2 1 0 1 0 -1"), ("x.x.x-..x.x.x-..", "0 2 4 3 2 1"), ("x.x.x-..xx..x---", "1 0 -1 0 2 3")],
 "2小節": [("x-x-x-.xx---..x-", "0 1 2 3 2 1"), ("x---x-x-x-------", "2 1 0 -1"), ("x-x-x-.xx---..x-", "1 2 3 4 3 2"), ("x---x-x-x---..x-", "3 2 1 0 1")],
 "のばす": [("....x-x-x-x-----", "0 1 2 4"), ("....x-x-x-------", "3 2 1"), ("....x-x-x-x-----", "-1 0 1 2"), ("....x-x-x-------", "4 3 2")],
 "連打": [("x.x.x.x.x-------", "0 0 0 0 5"), ("x.x.x.x-x---x---", "1 1 1 0 -1"), ("x.x.x.x.x-------", "-1 -1 -1 -1 4"), ("x.x.x.x-x---x---", "3 3 3 2 1")],
 "3小節": [("x--x--x-x-------", "0 1 2 4"), ("..x-x-x-x---x---", "3 2 1 0 -1"), ("x-------....x-x-", "0 1 2")],
 "食う": [("x---x-x-x-.x..x-", "2 1 0 1 2 3"), ("--..x-x-x---..x-", "1 2 1 2"), ("x---x-x-x-.x..x-", "3 2 1 2 3 4"), ("--..x-x-x-------", "2 1 0")],
 "長い": [("x---------------", "2"), ("x---------------", "1"), ("x-------x-------", "0 -1"), ("x---x---x-x-x---", "0 1 2 4 3")],
 "早口": [("x.x.x.x.x.x.x-..", "0 0 0 0 1 2 3"), ("x.x.x.x.x-x-x-..", "4 3 2 1 0 1 2"), ("x.x.x.x.x.x.x-..", "-1 -1 -1 -1 0 1 2"), ("x.x.x-x.x.x-x---", "3 2 1 0 1 2 4")],
}
def line(b, kind, i, lo=66, off=0, tr=BELL):
    P_ = ST[kind]; pat, st = P_[i % len(P_)]
    if pat.startswith("--"): pat = "x-" + pat[2:]                                  # 食って入る（前の小節の終わりから続く音）
    tr.bar(b, ph(b, pat, st, lo, off))
def theme(b, k, tr=BELL, up=0):
    s = THEME[k % 8]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    tr.bar(b, s)

# ---- ジャングルのブレイク（この曲のオリジナル。キックの後ろにゴーストのスネアが細かく入る）----
NO = "." * 16
JG = [dict(k="x.........x.x...", s="....X..o.o..X.o.", h="x.x.x.x.x.x.x.x."),
      dict(k="x.x.......x.....", s="....X.o..o.oX..o", h="x.x.xxx.x.x.xxx."),
      dict(k="x.........xx....", s="....X..oX.o.X...", h="x.x.x.x.x.xxx.x."),
      dict(k="x..x......x..x..", s="....X.o.o..oX.oo", h="x...x.x.x...x.x."),
      dict(k="x.....x.x.......", s="....X..o..o.X..X", h="x.xxx.x.x.xxx.x.")]
HALF = [dict(k="x.......x.......", s="........X.......", h="x...x...x...x..."), dict(k="x.....x.........", s="........X.....o.", h="x...x.x.x...x...")]
def brk(b, k, cr=False, fill=None, ride=False):
    g = JG[k % len(JG)]; h = g["h"]
    if ride: h = "." * 16; D.R.bar(b, "D2:0.5 D2:0.5 F2:0.5 D2:0.5 D2:0.5 D2:0.5 F2:0.5 D2:0.5")
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": h, "t": NO, "c": ("c" if cr else ".") + "." * 15})
    if fill == "chop": D.S[b] = D.S[b][:8] + "X.oXX.oX"; D.K[b] = D.K[b][:8] + "x..x...."; D.H[b] = D.H[b][:8] + "........"
    elif fill == "roll": D.S[b] = D.S[b][:12] + "oxXX"; D.H[b] = D.H[b][:12] + "...."
    elif fill == "toms": D.S[b] = D.S[b][:8] + "........"; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:2 C4:0.25 A3:0.25 C4:0.25 A3:0.25 F3:0.5 D3:0.5")
def half(b, k, cr=False): g = HALF[k % 2]; put_bar(D, b, {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": ("c" if cr else ".") + "." * 15})

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "玄関":                                        # 始まり: プラックだけでサビの旋律（4小節）→ 静かに歩き出す
        if i < 4: theme(b, i, POP)
        else:
            half(b, i, cr=i == 4); bass(b, half=True); pad(b); line(b, "跳ぶ", i - 4)
            if i % 2 == 0: bubbles(b, 1, 1.0)
        if i == 3: FXB.add(b, 2, "riser", 2)
    elif n == "ふくらむ":                                  # にせの立ち上げ: ふくらんで、静かに落とす
        if i < 6: brk(b, i % 2, cr=i == 0); bass(b); toy(b, "x.x.x.x.x.x.x.x." if i >= 4 else "x...x...x...x..."); bubbles(b, 1 + i // 2, 0.0)
        else: pad(b, "x---------------", 64); bass(b, half=True)
        if i == 5: FXB.add(b, 0, "riser", 4)
        if i == 6: FXB.add(b, 0, "down", 4)
    elif n == "歩き出す":
        brk(b, i % 3, cr=i == 0, fill="roll" if last else None); bass(b); line(b, "たたみ", i); toy(b, "x-.x..x-..x-.x..")
        if i % 4 == 3: bubbles(b, 1, 2.0)
    elif n in ("シャボン玉", "追いかける", "また見つけた", "全力"):   # サビ: 旋律の芯は THEME。場面ごとに後ろ半分の句の性格を変える
        brk(b, i % 5, cr=i % 4 == 0, ride=n in ("追いかける", "全力") and i % 8 >= 4, fill="chop" if last else None); bass(b); saw(b); pad(b)
        if i < 4 or n == "シャボン玉": theme(b, i, BELL, 12 if n == "全力" and i >= 8 else 0)
        else: line(b, {"追いかける": "連打", "また見つけた": "食う", "全力": "のばす"}[n], i, off=2)
        if n != "シャボン玉" and i >= 4: theme(b, i, POP, -12) if i % 2 == 0 else bubbles(b, 2, 0.5)
        if i % 4 == 2: bubbles(b, 2, 0.0)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "ふわり":
        half(b, i, cr=i == 0); bass(b, half=True); pad(b); line(b, "のばす", i, off=1); bubbles(b, 1, 0.5)
    elif n == "曲がり角":
        brk(b, (i + 2) % 5, cr=i == 0, fill="toms" if last else None); bass(b); line(b, "連打", i); toy(b, "x..x..x...x..x..")
    elif n == "ベルのソロ":                                # ソロ: ベルが細かく駆ける（3連のシャボン玉の形を旋律にして）
        brk(b, 4 - i % 2, cr=i == 0, fill="chop" if last else None); bass(b); sub(b)
        ts = tones(b, 71, 96); j = (i * 2) % max(1, len(ts) - 7)
        BELL.bar(b, " ".join(f"{N(ts[j + q])}:0.333333" for q in range(6)) + f" {N(ts[j + 5])}:1 {N(ts[j + 3])}:1" if i % 2 == 0 else
                 f"{N(ts[j + 6])}:0.5 {N(ts[j + 5])}:0.5 {N(ts[j + 4])}:0.5 {N(ts[j + 2])}:0.5 {N(ts[j + 3])}:2")
        if i % 2 == 1: FXB.add(b, 3, "glitch", 1)
    elif n in ("公園のベンチ", "見失う"):                  # 静か: 3小節の句、ドラムなし（ベンチ）／半分の速さ（見失う）
        pad(b, "x---------------", 64); bass(b, half=True)
        if n == "見失う": half(b, i % 2, cr=i == 0)
        else: toy(b, "x-----x-----x---", 72); half(b, i % 2, cr=i == 0) if i >= 4 else None   # v2: ベンチが小さすぎた（-23.5）ので、4小節めから半分の速さのドラムを入れる
        saw(b, "x---------------", 64) if n == "公園のベンチ" and i >= 8 else None
        line(b, "3小節", i % 3, off=-1)
        if i % 3 == 2: bubbles(b, 1, 2.0)
        if n == "公園のベンチ" and i == 0: FXB.add(b, 0, "down", 4)
    elif n == "風に乗る":
        brk(b, i % 2, cr=i % 6 == 0); bass(b); line(b, "跳ぶ", i, off=1); pad(b, "x-------x-------")
        if i % 3 == 1: bubbles(b, 2, 0.5)
    elif n in ("泡のフック", "泡のフック2"):              # 旋律なしのフック: 泡がいくつも昇る＋トイピアノの刻み
        brk(b, 3 + i % 2, cr=i % 4 == 0, fill="roll" if last else None); bass(b); bubbles(b, 2, 0.0); toy(b, "x.xx.x.x.xx.x.x.", 72)
        if n == "泡のフック2" and i >= 6: saw(b, "x..x..x.x..x..x.")
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "チャイム":                                  # 学校のチャイムが遠くで鳴る（ベルの4音）
        pad(b, "x---------------", 66); bass(b, half=True); toy(b, "x-------x-------", 70); half(b, i % 2, cr=i == 0)   # v2: チャイムが小さすぎた（-27.3）
        BELL.bar(b, ("E6:1 C6:1 D6:1 G5:1", "G5:1 D6:1 E6:1 C6:1", "E6:2 R:2", "R:2 D#6:0.5 E6:0.5 F#6:0.5 G#6:0.5")[i])
    elif n == "坂道":
        brk(b, i % 3, cr=i == 0); bass(b); line(b, "2小節", i); toy(b, "x-.x..x-..x-.x..")
    elif n == "立ち上げ":                                  # 立ち上げ: スネアの連打が細かくなる
        bass(b); pad(b, "x-------x-------", 66); bubbles(b, 2, 0.5)
        D.set(b, "x...x...x...x...", ("x...x...x...x...", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxx")[i // 2], "." * 16)
        if i == 4: FXB.add(b, 0, "riser", 4)
        if i == 6: FXB.add(b, 0, "riser", 4)
        if last: D.S[b] = "XXXXXXXX........"
    elif n in ("ドロップ1", "ドロップ2"):                  # ドロップ: ブレイクいちばん細かく、ベース2本、泡がいっせいに
        brk(b, i % 5, cr=i % 4 == 0, fill="chop" if i % 4 == 3 else None); bass(b, k=i); sub(b); saw(b, "x.xx.x.x.xx.x.x.", 70); bubbles(b, 2, 0.0)
        theme(b, (i // 2) * 2 + i % 2, POP, 12 if n == "ドロップ2" else 0)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
    elif n == "信号":                                      # 赤信号で止まる: 4小節のばす
        half(b, i % 2, cr=i % 4 == 0); bass(b, half=True); pad(b); line(b, "長い", i)
    elif n == "早口":                                      # 早口: 青になって一気に
        brk(b, i % 5, cr=i % 8 == 0, fill="roll" if i % 4 == 3 else None); bass(b); line(b, "早口", i); toy(b, "x..x..x...x..x..")
        if i % 4 == 1: bubbles(b, 1, 2.0)
    elif n == "校門が見える":
        brk(b, (i + 1) % 5, cr=i == 0, ride=True); bass(b); line(b, "食う", i, off=1); saw(b, "x-------x-------")
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "すべりこみ":                                # 静かな終わり: 連打→跳んで、最後の音でぴたっと止まる。泡が全部はじける
        pad(b, "x---------------", 64)
        if i < 4: bass(b, half=True); line(b, "連打", i, off=1); bubbles(b, 2, 0.5)
        else:
            BELL.bar(b, "E6:0.5 R:3.5"); POP.bar(b, "E5:0.5 R:3.5"); BAS.bar(b, f"{N(lr(b))}:0.5 R:3.5")
            for t_ in TOY: t_.bar(b, "R:4")
            for t_ in PAD: t_.bar(b, "R:4")
            D.set(b, "x...............", "X...............", "." * 16); D.cym(b, "C2:4"); FXB.add(b, 0, "kira", 1)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。キュートコア × ジャングル（220・ホ長調・約4分14秒）。登校中にシャボン玉を追いかけて、遅刻ぎりぎりで校門にすべりこむ物語。"
          "ベルとトイピアノとポップコーンのプラック、生ドラムのオリジナルのジャングルのブレイク。泡が昇る3つ割りのプラックがこの曲だけの音。形はくじ（種 5301）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"玄関": 1.5, "シャボン玉": 1.5, "追いかける": 2.0, "また見つけた": 2.0, "全力": 2.5, "ドロップ1": 2.5, "ドロップ2": 3.0,
                                         "公園のベンチ": 3.0, "見失う": 1.5, "チャイム": 3.0, "ベルのソロ": 1.5, "泡のフック2": 1.5, "風に乗る": 1.5, "坂道": 1.5, "信号": 1.5, "すべりこみ": 3.0, "早口": 1.0, "校門が見える": 1.5}, swing=0.0, feel="pushed", human=0.33)

from cc_fix import fix as _fix
_fix(sys.argv[1])
