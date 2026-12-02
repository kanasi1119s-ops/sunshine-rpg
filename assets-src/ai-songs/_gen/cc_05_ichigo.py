# CC 05「いちごミルク・ハイパー」（仮）Strawberry Milk Hyper — インスト。キュートコア × スピードコア（ハードコア）。4分の4・240・ヘ長調。約4分20秒。
# 2026-12-02 人間「コアキュートで10曲作って」の3曲め。
# 混ぜるもの: スピードコア／ハードコア（4つ打ちの硬いキック、200 をこえるテンポ）。ドロップとフックでは、ブレイクをやめて
#   硬いキックの4つ打ち（ハードコアの形）にする。ほかの場面はブレイクコアの刻み。
# 形: くじ（form_dice.py --skeleton 5303 262 240 --min-chorus 2）。始まりと終わりは見せた表のとおり:
#   始まり＝いきなり全員でフック（4小節を前に足した）／終わり＝全員で1打して止まる（最後のソロを 3小節に縮めた）。
# 物語: いちごミルクを3本飲んだら、甘さで体が止まらなくなる。走って、しゃべって、踊って、最後は急に電池が切れる。
# v2（2026-12-02）: 7.26。静かな場面が -20 より小さく（ドラムなし）、硬いキックの効果音とリードの高い所が強かった → 静かな場面に半分の速さのドラムとのばす和音、効果音2を下げ、リードの高い所を丸く。
# v3（2026-12-02）: v1 7.26・v2 7.20。ハードコアのリードとレイブのスタブを、あたたかいソーの重ねと、すっきりした和音の刻みに替えた。
# この曲だけのもの: 「甘さのメーター」＝フックが来るたびに、調が半音ずつ上がる（ヘ→嬰ヘ→ト）。上がるたびに、硬いキックの音も
#   1つずつ増える（1本→2本重ね）。最後の1打だけ、元の調にもどって止まる。
from kp10_lib import *
from vp25_lib import midi
from lm25_lib import tr_chord
VOCAL = False

S = Song("99", "ichigo", "いちごミルク・ハイパー（仮）", "Strawberry Milk Hyper", 240, 4, "F", "major", "キュートコア × スピードコア（インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.08"
def scene(name, n, kind, chs, up=0):
    chs = (chs * (n // len(chs) + 1))[:n]
    if up: chs = [tr_chord(c, up) for c in chs]
    S.scene(name, n, kind, chs)
A = ["Fmaj9", "Am7", "Bbmaj7#11", "C6"]; A2 = ["Dm9", "Am7", "Bbmaj9", "C7sus4"]
SABI = ["Bbmaj9", "C6", "Am7", "Dm9", "Gm9", "C7sus4", "Dbmaj7", "Eb6"]
SABI2 = ["Gm9", "Am7", "Bbmaj9", "Bmaj7", "Dbmaj7", "Eb6", "Bbmaj9", "C7sus4"]
HOOK = ["Fmaj9", "Dbmaj7", "Bbmaj9", "C7sus4"]; QUIET = ["Bbmaj7#11", "Am7", "Gm9", "Fmaj9"]; NEW = ["Gm9", "Am7", "Bbmaj7#11", "C6", "Dbmaj7", "C7sus4"]
scene("いきなり", 4, "intro", HOOK)                       # 0 始まり: 全員でフック
scene("一口め", 6, "verse", NEW)                          # 1 新しい歌 低い→跳ぶ
scene("しゃべる", 16, "verse", A2)                        # 2 早口 下りてくる
scene("甘さ1", 8, "interlude", HOOK)                      # 3 フック（ヘ長調）
scene("止まらない", 8, "chorus", SABI)                    # 4 サビ 連打→跳ぶ
scene("二口め", 8, "verse", NEW)                          # 5 新しい歌 3小節の句
scene("止まる", 1, "break", ["C7sus4"])                   # 6
scene("立ち上げ1", 6, "pre", ["Gm9", "Am7", "Bbmaj9", "C6", "Dbmaj7", "C7sus4"])   # 7
scene("走る", 4, "verse", NEW[:4])                        # 8 新しい歌 低い→跳ぶ
scene("廊下", 6, "verse", A)                              # 9 A 休みから入ってのばす
scene("にせ1", 8, "pre", ["Gm9", "Am7", "Bbmaj9", "C6", "Dbmaj7", "Eb6", "Bbmaj9", "C7sus4"])  # 10 にせの立ち上げ
scene("しゃべる2", 8, "verse", A2)                        # 11 早口 低い→跳ぶ
scene("ゆっくりサビ", 8, "chorus", SABI)                  # 12 サビ（半分の速さ）食って入る
scene("甘さ2", 8, "interlude", HOOK, up=1)                 # 13 フック（嬰ヘ長調）
scene("にせ2", 8, "pre", ["Gm9", "Am7", "Bbmaj9", "C6", "Dbmaj7", "Eb6", "Dbmaj7", "C7sus4"])  # 14
scene("階段", 12, "verse", A)                             # 15 A 食って入る
scene("ひと息", 6, "break", QUIET)                         # 16 静か 下りてくる
scene("ドロップ1", 10, "drop", HOOK, up=1)                 # 17 ドロップ（嬰ヘ長調）
scene("ゆらゆら", 10, "break", QUIET)                      # 18 静か たたみかけ
scene("踊る", 16, "verse", A)                              # 19 A 下りてくる
scene("しゃべる3", 12, "verse", A2)                        # 20 早口 低い→跳ぶ
scene("三口め", 8, "verse", NEW)                           # 21 新しい歌 3小節の句
scene("たたみ", 6, "verse", A2)                            # 22 A たたみかけ
scene("止まらない2", 8, "chorus", SABI)                    # 23 サビ 休みからのばす
scene("ちがう甘さ", 8, "chorus", SABI2)                    # 24 サビ（別の和音）4小節のばす
scene("立ち上げ2", 8, "pre", ["Gm9", "Am7", "Bbmaj9", "C6", "Dbmaj7", "Eb6", "Dbmaj7", "C7sus4"])  # 25
scene("甘さ3", 8, "interlude", HOOK, up=2)                 # 26 フック（ト長調）
scene("しゃべる4", 8, "verse", A2, up=2)                   # 27 早口 連打→跳ぶ（ト長調のまま）
scene("ゆっくりサビ2", 8, "chorus", SABI, up=2)            # 28 サビ（半分）下りてくる
scene("ストローのソロ", 10, "solo", HOOK, up=2)            # 29 楽器のソロ
scene("電池", 12, "break", QUIET, up=2)                    # 30 静か 食って入る（楽器が抜けていく）
scene("最後の1打", 3, "outro", ["D7sus4", "D7sus4", "Fmaj9"])  # 31 ソロ → 全員で1打（元の調）
SCL0 = {5, 7, 9, 10, 0, 2, 4}
def scl(b): up = 2 if b >= S.sc("甘さ3")[0] and b < S.sc("最後の1打")[0] else 1 if S.scene_of(b)[0] in ("甘さ2", "ドロップ1") else 0; return {(x + up) % 12 for x in SCL0}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "delay", "beats": beats, "mix": mix, "feedback": fb}
LEAD = S.track("あたたかいソーの重ね（旋律）", "lead", patch="surgeHappySaws", volume=0.052, mono=True, pan=0.0, reverb=0.22, fx=[LP(5000), DL(0.75, 0.12, 0.2)])
BELL = S.track("明るいベル（もう1つの旋律・早口）", "lead", patch="kfbBrightBells", volume=0.05, mono=True, pan=-0.15, reverb=0.24, fx=[LP(7000), DL(0.5, 0.14, 0.22)])
STB = [S.track(f"すっきりした和音の刻み{i + 1}（甘さのメーター）", "keys", patch="surgeChordReset", volume=0.024, pan=(-0.3, 0.0, 0.3)[i], reverb=0.2, fx=[LP(5400)]) for i in range(3)]
SAW = [S.track(f"スーパーソウ{i + 1}", "pad", patch="kfbSupersaw", volume=0.021, pan=(-0.45, 0.45, 0)[i], reverb=0.26, duck=0.5, fx=[LP(5200)]) for i in range(3)]
PAD = [S.track(f"きらきらのパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.02, pan=(-0.3, 0.3)[i], reverb=0.36, duck=0.3, fx=[LP(6400)]) for i in range(2)]
BAS = S.track("FMのベース", "bass", patch="kfbFmBass", volume=0.066, pan=0, duck=0.35, fx=[LP(3400)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.055, pan=0, duck=0.4)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.042, 0.1, 0.32), FXT("効果音2（硬いキック・きらめき・グリッチ）", 0.034, -0.06, 0.18)])

def lr(b, lo=29): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def stab(b, pat, c=70): chord_tracks(S, STB, b, pat, c)
def saw(b, pat="x-------x-------", c=68): chord_tracks(S, SAW, b, pat, c)
def pad(b, c=65): chord_tracks(S, PAD, b, "x---------------", c)
BW = [("x.x.x.x.x.x.x.x.", "0 0 4 0 0 5 4 2"), ("x-.xx-.xx-.xx-.x", "0 4 0 5 0 4 2 0"), ("x...x.x.x...x.x.", "0 4 5 0 2 4"), ("xx..xx..x.x.xx..", "0 0 4 4 0 5 2 2")]
def bass(b, k=None, half=False):
    if half: BAS.bar(b, grid("x-------x-------", lambda i: lr(b))); return
    p_, st = BW[(k if k is not None else b) % 4]; walk(S, BAS, b, p_, st, 29, scl(b))
def sub(b, pat="x---x---x---x---"): SUB.bar(b, grid(pat, lambda i: lr(b, 29)))

THEME = ["C6:0.5 C6:0.5 A5:0.5 C6:0.5 F6:1 E6:1", "D6:0.5 C6:0.5 A5:1 R:0.5 G5:0.5 A5:0.5 C6:0.5",
         "D6:0.5 D6:0.5 C6:0.5 A5:0.5 G5:1 R:1", "E6:0.5 F6:0.5 G6:1 F6:0.5 E6:0.5 C6:1",
         "Bb5:0.5 Bb5:0.5 G5:0.5 Bb5:0.5 Eb6:1 D6:1", "C6:0.5 Bb5:0.5 G5:1 R:0.5 F5:0.5 G5:0.5 Bb5:0.5",
         "Db6:0.5 C6:0.5 Ab5:0.5 F5:0.5 Ab5:1 Db6:1", "Eb6:2 C6:1 R:1"]
def ph(b, pat, steps, lo=67, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, scl(b)); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    (tr or LEAD).bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 89)))
ST = {
 "跳ぶ": [("x.x.x---x-x-x---", "-3 -3 -2 3 2 1"), ("x-.x.x.xx-------", "0 1 0 -1 4"), ("x.x.x---x-x-x---", "-2 -2 -1 4 3 2"), ("x-.x.x.xx-------", "1 2 1 0 5")],
 "下りる": [("x.x.x.x.x-x-x---", "6 5 4 3 2 1 0"), ("x-x-x-..x-x-x---", "5 4 3 2 1 0"), ("x.x.x.x.x-x-x---", "7 6 5 4 3 2 1"), ("x---x---x-------", "3 2 0")],
 "連打": [("x.x.x.x.x.x.x---", "0 0 0 0 0 0 5"), ("x.x.x.x.x-x-x---", "4 4 4 4 3 2 1"), ("x.x.x.x.x.x.x---", "1 1 1 1 1 1 6"), ("x-x-x-x-x-------", "5 4 3 2 1")],
 "3小節": [("x.x.x-x.x.x-x---", "0 1 2 1 2 3 4"), ("x-x-x-x-x-------", "5 4 3 2 1"), ("x---------......", "0")],
 "休み": [("....x.x.x-x-x---", "0 1 2 3 4"), ("....x.x.x-------", "4 3 2"), ("....x.x.x-x-x---", "1 2 3 4 5"), ("....x.x.x-------", "5 4 6")],
 "食う": [("x.x.x.x.x---..x-", "1 2 3 4 5 3"), ("--..x.x.x-x-..x-", "2 1 0 1 2"), ("x.x.x.x.x---..x-", "2 3 4 5 6 4"), ("--..x.x.x-------", "3 2 1")],
 "たたみ": [("x.x.x-..x.x.x-..", "0 1 2 2 3 4"), ("x.x.x-..x.x.x-..", "4 3 2 2 1 0"), ("x.x.x-..x.x.x-..", "1 2 4 3 4 5"), ("xxx.x-..xxx.x-..", "2 2 3 4 4 4 5 6")],
 "長い": [("x---------------", "3"), ("x-------x-------", "2 1"), ("x---------------", "0"), ("x---x---x-x-x---", "0 1 2 4 3")],
 "早口": [("xxxxx.x.xxxxx.x.", "0 1 2 1 0 2 4 3 2 1 0 2"), ("x.x.x.x.x.x.x.x.", "4 3 2 1 2 3 4 5"), ("xxxxx.x.xxxxx.x.", "2 3 4 3 2 4 6 5 4 3 2 4"), ("x.x.x.x.x-x-x---", "5 4 3 2 1 0 1")],
}
def line(b, kind, i, off=0, tr=None, lo=67):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, lo, off, tr)
def theme(b, k, tr=None, up=0):
    s = THEME[k % 8]; up += 2 if b >= S.sc("甘さ3")[0] and b < S.sc("最後の1打")[0] else 1 if S.scene_of(b)[0] in ("甘さ2", "ドロップ1") else 0
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    (tr or LEAD).bar(b, s)

NO = "." * 16
BK = [dict(k="x.........x.....", s="....X..o.o..X..o", h="x.xxx.x.x.xxx.x."), dict(k="x.x.......x..x..", s="....X.o...o.X.oo", h="x.x.x.x.x.x.x.x."),
      dict(k="x......x..x.....", s="....X..oX..o..X.", h="xxx.x.x.xxx.x.x."), dict(k="x.........xx....", s="....X.o.X.o.X.X.", h="x.x.xxx.x.x.xxx.")]
def brk(b, k, cr=False, fill=None):
    G_ = BK[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": NO, "c": ("c" if cr else ".") + "." * 15})
    if fill == "chop": D.S[b] = D.S[b][:8] + "XoXXoXXX"; D.H[b] = D.H[b][:8] + "........"
    elif fill == "roll": D.S[b] = D.S[b][:12] + "xxXX"; D.H[b] = D.H[b][:12] + "...."
def four(b, cr=False, layers=1, off_hat=True):              # ハードコアの4つ打ち（硬いキック）。甘さが上がるほど重ねる
    D.set(b, "x...x...x...x...", "." * 16, "..x...x...x...x." if off_hat else "." * 16)
    if cr: D.cym(b, "C2:4")
    for q in range(4): FXB.add(b, q, "hardkick", 1)
    if layers >= 2: sub(b)
def half(b, k=0, cr=False): put_bar(D, b, {"k": ("x.......x.......", "x.....x.........")[k % 2], "s": "........X.......", "h": "x...x...x...x...", "t": NO, "c": ("c" if cr else ".") + "." * 15})

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "いきなり":
        four(b, cr=i == 0); bass(b, i); stab(b, "x..x..x...x..x.."); saw(b, "x-------x-------"); theme(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("甘さ1", "甘さ2", "甘さ3"):                  # フック: 甘さのメーター（調が半音ずつ上がり、硬いキックが重なる）
        lay = {"甘さ1": 1, "甘さ2": 2, "甘さ3": 2}[n]; four(b, cr=i % 4 == 0, layers=lay); bass(b, i); stab(b, ("x..x..x...x..x..", "x.xx.x..x.xx.x..")[i % 2])
        theme(b, i, BELL, 12 if n == "甘さ3" else 0)
        if n == "甘さ3": saw(b, "x.xx.x.xx.xx.x.x")
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("止まらない", "止まらない2", "ちがう甘さ"):
        brk(b, i % 4, cr=i % 4 == 0, fill="chop" if last else None); bass(b, i); saw(b); pad(b)
        if i < 4 and n != "ちがう甘さ": theme(b, i)
        else: line(b, {"止まらない": "連打", "止まらない2": "休み", "ちがう甘さ": "長い"}[n], i, off=2)
        if n == "ちがう甘さ": stab(b, "x-------........")
    elif n in ("ゆっくりサビ", "ゆっくりサビ2"):            # サビ（半分の速さ）
        half(b, i, cr=i == 0); bass(b, half=True); pad(b); line(b, "食う" if n == "ゆっくりサビ" else "下りる", i, off=1); stab(b, "x-------........", 68)
    elif n in ("しゃべる", "しゃべる2", "しゃべる3", "しゃべる4"):   # 早口: ベルが細かくしゃべる
        brk(b, (i + 1) % 4, cr=i % 8 == 0, fill="roll" if i % 4 == 3 else None); bass(b, i)
        line(b, "早口" if i % 2 == 0 else {"しゃべる": "下りる", "しゃべる2": "跳ぶ", "しゃべる3": "跳ぶ", "しゃべる4": "連打"}[n], i, tr=BELL, lo=72)
        if i % 4 == 2: stab(b, "....x.......x...")
    elif n in ("一口め", "二口め", "三口め", "走る"):
        brk(b, i % 4, cr=i == 0); bass(b, i); line(b, "跳ぶ" if n in ("一口め", "走る") else "3小節", i, off=1); pad(b, 64)
    elif n in ("廊下", "階段", "踊る", "たたみ"):
        brk(b, (i + 2) % 4, cr=i % 8 == 0, fill="roll" if last else None); bass(b, i)
        line(b, {"廊下": "休み", "階段": "食う", "踊る": "下りる", "たたみ": "たたみ"}[n], i); stab(b, "....x.......x...")
        if n == "踊る" and i >= 8: saw(b, "....x-......x-..")
    elif n == "止まる":
        LEAD.bar(b, "C6:0.25 R:3.75"); FXB.add(b, 0, "down", 4); pad(b, 64)
    elif n in ("立ち上げ1", "立ち上げ2"):
        bass(b, i); pad(b); D.set(b, "x...x...x...x...", ("x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx")[0 if i < L // 2 else 1], "." * 16)
        if i == L - 4: FXB.add(b, 0, "riser", 4)
        if last: D.S[b] = "XXXXXXXXXXXX...."
    elif n in ("にせ1", "にせ2"):                           # にせの立ち上げ: ふくらんで、静かに落とす
        if i < 6: D.set(b, "x...x...x...x...", "x.x.x.x.x.x.x.x." if i >= 3 else "....x.......x...", "." * 16); bass(b, i); stab(b, "x.x.x.x.x.x.x.x.")
        else: pad(b, 63); bass(b, half=True)
        if i == 3: FXB.add(b, 0, "riser", 4)
        if i == 6: FXB.add(b, 0, "down", 4)
    elif n in ("ひと息", "ゆらゆら", "電池"):               # 静か: 半分の速さのドラム（v2: ドラムなしだと -20 より小さかった）／電池は楽器が1つずつ抜けていく
        pad(b, 63) if not (n == "電池" and i >= 8) else None
        if not (n == "電池" and i >= 6): half(b, i, cr=i == 0); saw(b, "x---------------", 64)
        if not (n == "電池" and i >= 4): bass(b, half=True)
        line(b, {"ひと息": "下りる", "ゆらゆら": "たたみ", "電池": "食う"}[n], i, off=-1, tr=BELL if n == "ゆらゆら" else None)
        if n == "電池" and i < 6: stab(b, "x---------------", 66)
    elif n == "ドロップ1":                                   # ドロップ: 4つ打ちの硬いキック＋スーパーソウの刻み
        four(b, cr=i % 4 == 0, layers=2); bass(b, i); saw(b, "x.xx.x.xx.xx.x.x", 70); theme(b, i, BELL, 12)
        if i == 0: FXB.add(b, 0, "subdrop", 2)
    elif n == "ストローのソロ":                             # ソロ: リードがストローを吸うように、細かく上がって下がる
        brk(b, i % 4, cr=i % 4 == 0, fill="chop" if i % 4 == 3 else None); bass(b, i); sub(b, "x-------x-------")
        ts = tones(b, 67, 91); j = (i * 3) % max(1, len(ts) - 6)
        LEAD.bar(b, " ".join(f"{N(ts[j + (0, 1, 2, 3, 4, 3, 2, 1)[q % 8]])}:0.25" for q in range(12)) + f" {N(ts[j + 5])}:1")
        if i % 2 == 1: FXB.add(b, 3, "glitch", 1)
    elif n == "最後の1打":                                  # 全員で1打して止まる（元の調にもどる）
        if i < 2: D.set(b, "x...x...x...x...", "xxxxxxxxxxxxxxxx", "." * 16); stab(b, "x.x.x.x.x.x.x.x."); FXB.add(b, 0, "riser", 4) if i == 0 else None
        else:
            D.set(b, "x...............", "X...............", "." * 16); D.cym(b, "C2:4"); stab(b, "x---............"); BAS.bar(b, f"{N(lr(b))}:1 R:3")
            LEAD.bar(b, "F6:1 R:3"); FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "hardkick", 1)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。キュートコア × スピードコア（240・ヘ長調から半音ずつ上がる・約4分20秒）。いちごミルクを3本飲んで、甘さで止まらなくなる物語。"
          "あたたかいソーの重ねのリード、明るいベル、和音の刻み、硬いキックの4つ打ち。フックのたびに調が半音上がる「甘さのメーター」がこの曲だけの形。形はくじ（種 5303）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"いきなり": 2.5, "甘さ1": 2.0, "甘さ2": 2.5, "甘さ3": 3.0, "止まらない": 2.0, "止まらない2": 2.0, "ちがう甘さ": 2.5, "ドロップ1": 3.0,
                                         "ストローのソロ": 2.5, "最後の1打": 3.0, "しゃべる": 1.5, "しゃべる2": 1.5, "しゃべる3": 1.5, "しゃべる4": 2.0, "一口め": 1.5, "二口め": 1.5, "三口め": 1.5,
                                         "走る": 1.5, "廊下": 1.5, "階段": 1.5, "踊る": 1.5, "たたみ": 1.5, "ゆっくりサビ": 1.0, "ゆっくりサビ2": 1.5, "ひと息": 3.5, "ゆらゆら": 3.5, "電池": 3.0,
                                         "立ち上げ1": 1.5, "立ち上げ2": 2.0, "にせ1": 1.5, "にせ2": 1.5, "止まる": 2.0}, swing=0.0, feel="pushed", human=0.3)
