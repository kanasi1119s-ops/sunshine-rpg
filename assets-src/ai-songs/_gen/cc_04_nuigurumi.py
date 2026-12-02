# CC 04「ぬいぐるみの夜会」（仮）The Plush Soirée — インスト。キュートコア × ワルツ。4分の3・174・ト長調。246小節・約4分14秒。
# 2026-12-02 人間「コアキュートで10曲作って」の2曲め。
# 混ぜるもの: ワルツ（1拍目が強い「ズン・チャッ・チャッ」）。ブレイクコアの細かい刻みを、3拍子の 12マスに作り直して重ねる
#   （4拍子のブレイクを3拍子に切り詰めると、つまずくように聞こえる＝ぬいぐるみの、ぎこちない踊り）。
#   ぶらんこ（vp25-19。168・3拍子の J-POP）と、テンポ・音色が重ならないようにした（174・電子の鍵盤とベル）。
# 形: くじ（form_dice.py --skeleton 5302 255 232 --min-chorus 2。3拍子なので、テンポを 4/3 倍にして小節の数を合わせた）。
#   始まりと終わりは見せた表のとおり: 始まり＝旋律1句だけ（ガラスのピアノが1人で）／終わり＝新しい旋律を1回だけ鳴らして終わる。
# 物語: 夜中の0時、子ども部屋のぬいぐるみたちが起きて、こっそり舞踏会を開く。夜明けの前に、みんな元の場所にもどる。
# この曲だけのもの: 「ねじまきの音」＝場面の頭で、ねじを巻くように同じ音が速くなっていく（8分→3連→16分）オルガン。
#   ねじが切れると、テンポを少し落として止まりかける（ぬいぐるみが止まりかける）→ また巻く。
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("99", "nuigurumi", "ぬいぐるみの夜会（仮）", "The Plush Soiree", 174, 3, "G", "major", "キュートコア × ワルツ（インスト・3拍子）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.12"
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); S.scene(name, n, kind, chs)
def rep(L, n): return (L * (n // len(L) + 1))[:n]
W1 = ["Gmaj9", "Gmaj9", "Em9", "Em9", "Cmaj7#11", "Cmaj7#11", "D6", "D7sus4"]
W2 = ["Bm7", "Bm7", "Em9", "Em9", "Am9", "Am9", "D7sus4", "D7sus4"]
SABI = ["Cmaj9", "Cmaj9", "D6", "D6", "Bm7", "Bm7", "Em9", "Em9", "Am9", "Am9", "Bbmaj7", "Bbmaj7", "Cmaj9", "D7sus4", "Gmaj9", "Gmaj9"]
HOOK = ["Gmaj9", "Ebmaj7", "Cmaj9", "D7sus4"]
QUIET = ["Em9", "Em9", "Cmaj7#11", "Cmaj7#11"]
NEWP = ["Am9", "Bm7", "Cmaj9", "D6", "Ebmaj7", "Fmaj7", "D7sus4", "D7sus4"]
scene("0時の鐘", 16, "intro", ["Gmaj9", "Gmaj9", "Em9", "D7sus4"] + rep(NEWP, 12))      # 1 新しい歌 4小節のばす（はじめの4小節はガラスのピアノだけ）
scene("起きあがる", 8, "chorus", SABI[:8])                                               # 2 サビ 連打→跳ぶ
scene("ねじまき", 12, "interlude", HOOK * 3)                                              # 3 旋律なしのフック
scene("クマのあいさつ", 8, "verse", NEWP)                                                 # 4 新しい歌 4小節のばす
scene("ねじを巻く", 8, "pre", ["Am9", "Am9", "Bm7", "Bm7", "Cmaj9", "Cmaj9", "D7sus4", "D7sus4"])  # 5 立ち上げ
scene("ドロップ1", 8, "drop", HOOK * 2)                                                   # 6
scene("ワルツ", 16, "chorus", SABI)                                                       # 7 サビ 2小節の句
scene("ウサギの影", 8, "bridge", ["Em9", "Em9", "Bm7", "Bm7", "Cmaj7#11", "Cmaj7#11", "Am9", "D7sus4"])  # 8 B 下りてくる
scene("窓の月", 10, "verse", NEWP + ["Gmaj9", "Gmaj9"])                                   # 9 新しい歌 低い→跳ぶ
scene("ひそひそ", 8, "break", QUIET * 2)                                                  # 10 静か たたみかけ
scene("足音？", 4, "bridge", ["Am9", "Bm7", "Cmaj9", "D7sus4"])                           # 11 B 食って入る
scene("止まる", 1, "break", ["D7sus4"])                                                   # 12 止まる
scene("気のせい", 16, "chorus", SABI)                                                     # 13 サビ 食って入る
scene("二人で", 8, "verse", W1)                                                           # 14 A 2小節の句
scene("ゆっくりのワルツ", 16, "chorus", SABI)                                             # 15 サビ（半分の速さ）3小節の句
scene("にせの立ち上げ", 6, "pre", ["Am9", "Bm7", "Cmaj9", "Cmaj9", "D7sus4", "D7sus4"])     # 16
scene("回る", 12, "bridge", W2 + ["Cmaj9", "Cmaj9", "D7sus4", "D7sus4"])                  # 17 B 低い→跳ぶ
scene("ねじが切れる", 6, "break", ["Em9", "Em9", "Cmaj7#11", "Cmaj7#11", "D7sus4", "D7sus4"])  # 18 静か 連打→跳ぶ（テンポが落ちかける）
scene("もう一度", 16, "verse", W1 * 2)                                                    # 19 A 4小節のばす
scene("空が白む", 12, "break", QUIET * 3)                                                 # 20 静か 休みから入ってのばす
scene("ドロップ2", 8, "drop", HOOK * 2)                                                   # 21
scene("元の場所へ", 10, "break", QUIET * 2 + ["D7sus4", "D7sus4"])                        # 22 静か 休みからのばす
scene("さいごのワルツ", 8, "chorus", SABI[8:])                                           # 23 サビ 4小節のばす
scene("おやすみの棚", 9, "outro", ["Cmaj9", "Cmaj9", "Am9", "Am9", "D7sus4", "D7sus4", "Gmaj9", "Gmaj9", "Gmaj9"])  # 24 新しい歌 → 新しい旋律1回で終わる
scene("朝", 12, "outro", rep(["Gmaj9", "Cmaj9", "Gmaj9", "Gmaj9"], 12))                   # 25 A 低い→跳ぶ（楽器が抜けていく）
SCL = {7, 9, 11, 0, 2, 4, 6}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "delay", "beats": beats, "mix": mix, "feedback": fb}
GLS = S.track("ガラスのピアノ（旋律）", "keys", patch="surgeKeysAliasGlassPiano2", volume=0.07, mono=True, pan=0.04, reverb=0.3, fx=[LP(7000), DL(1.5, 0.14, 0.22)])
BEL = S.track("ベルの鍵盤（もう1つの旋律）", "keys", patch="surgeFantasyBell", volume=0.05, mono=True, pan=-0.18, reverb=0.32, fx=[LP(7200), DL(0.75, 0.15, 0.25)])
ORG = S.track("ねじまきのオルガン", "lead", patch="kfbCharmOrgan", volume=0.042, mono=True, pan=0.22, reverb=0.22, fx=[LP(5600)])
EP = [S.track(f"エレピの和音{i + 1}（チャッ・チャッ）", "keys", patch="surgeKeysDxEp", volume=0.03, pan=(-0.25, 0.0, 0.25)[i], reverb=0.24, fx=[LP(6000)]) for i in range(3)]
PAD = [S.track(f"ベルのパッド{i + 1}", "pad", patch="surgePadBellPad", volume=0.02, pan=(-0.35, 0.35)[i], reverb=0.4, duck=0.25, fx=[LP(6400)]) for i in range(2)]
SAW = [S.track(f"スーパーソウ{i + 1}", "pad", patch="kfbSupersaw", volume=0.018, pan=(-0.45, 0.45)[i], reverb=0.3, duck=0.45, fx=[LP(5000)]) for i in range(2)]
BAS = S.track("ベース（ズン）", "bass", patch="surgeBassWarmSquare", volume=0.07, pan=0, duck=0.3, fx=[LP(3200)])
SUB = S.track("サブベース（ドロップだけ）", "bass", patch="kfbSub", volume=0.05, pan=0, duck=0.35)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.38), FXT("効果音2（きらめき・グリッチ）", 0.034, -0.1, 0.34)])

# ---- 3拍子の道具（12マス）----
def g(pat, pitch_of):
    out = []; i = 0; n = len(pat)
    while i < n:
        L = 1
        if pat[i] in "xX":
            while i + L < n and pat[i + L] == "-": L += 1
            out.append(f"{N(pitch_of(i))}:{L * 0.25:g}" + ("!" if pat[i] == "X" else "")); i += L
        else:
            while i + L < n and pat[i + L] not in "xX": L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)
def lr(b, lo=31): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def chords(tracks, b, pat, c=66): v = sorted(voice(S.chords[b], c, len(tracks)));  [t.bar(b, g(pat, lambda i, j=j: v[j % len(v)])) for j, t in enumerate(tracks)]
def waltz(b, k=0):                                       # ズン・チャッ・チャッ（ベースは1拍目、エレピは2・3拍目。ときどき裏にひっかけ）
    chords(EP, b, ("....x-..x-..", "....x-..x-.x", "....x.x.x-..", "......x-x-..")[k % 4], 67)
def bass(b, k=0, half=False):
    r = lr(b); fifth = r + 7 if r + 7 <= 50 else r - 5
    BAS.bar(b, g(("x-----------", "x-------x---", "x-----..x-x-", "x---..x-x---")[0 if half else k % 4], lambda i: r if i == 0 else (fifth if i in (8,) else r + 12 if i == 10 else fifth)))
def sub(b): SUB.bar(b, g("x-----------", lambda i: lr(b, 31)))
def pad(b, c=64): chords(PAD, b, "x-----------", c)
def saw(b, pat="x-----x-----"): chords(SAW, b, pat, 68)
def wind(b, step=0):                                     # ねじまき: 同じ音が 8分→3連→16分 と速くなる（step 0〜2）
    r = 79 + (lr(b) % 12) - 7 if (lr(b) % 12) < 7 else 72 + (lr(b) % 12) - 7
    if step == 0: ORG.bar(b, " ".join([f"{N(r)}:0.5"] * 6))
    elif step == 1: ORG.bar(b, " ".join([f"{N(r)}:0.333333"] * 9))
    else: ORG.bar(b, " ".join([f"{N(r + (0 if q % 4 else 7))}:0.25" for q in range(12)]))

# ---- 旋律（3拍子の句。サビの芯は手で書く）----
THEME = ["B5:1.5 A5:0.5 G5:1", "E6:2 D6:1", "C6:1 B5:0.5 A5:0.5 G5:1", "F#5:2 R:1",
         "A5:1.5 G5:0.5 F#5:1", "D6:2 C6:1", "D6:1 C6:0.5 Bb5:0.5 A5:1", "Bb5:2 R:1",
         "E6:1.5 D6:0.5 C6:1", "G6:2 F#6:1", "E6:1 D6:0.5 C6:0.5 B5:1", "A5:3",
         "C6:1 B5:1 A5:1", "D6:1.5 C6:0.5 A5:1", "G5:3", "R:3"]
def ladder(b, lo=67): return scale_ladder(S, b, lo, SCL)
def ph(b, pat, steps, lo=67, off=0, tr=GLS):
    L, z = ladder(b, lo); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    tr.bar(b, g(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91)))
ST = {
 "長い": [("x-----------", "2"), ("x-----x-----", "1 0"), ("x-----------", "-1"), ("x---x-x-x---", "0 1 2 4")],
 "連打": [("x.x.x.x-----", "1 1 1 5"), ("x---x-x-----", "4 3 2"), ("x.x.x.x-----", "0 0 0 4"), ("x-----x-x---", "3 2 1")],
 "2小節": [("x---x-x-x---", "0 1 2 4"), ("x-----x-----", "3 2"), ("x---x-x-x---", "1 2 3 5"), ("x-----------", "4")],
 "下りる": [("x---x-x-x---", "6 5 4 3"), ("x-----x---..", "2 1"), ("x---x-x-x---", "5 4 3 2"), ("x-----------", "0")],
 "跳ぶ": [("x-..x-------", "-3 3"), ("x---x-x-----", "2 1 0"), ("x-..x-------", "-2 4"), ("x---x-x-----", "3 2 1")],
 "たたみ": [("x.x.x-......", "0 1 2"), ("x.x.x-......", "2 1 0"), ("x.x.x-......", "1 2 4"), ("x.x.x-x-x---", "3 2 1 0 -1")],
 "食う": [("x---x-x-x-.x", "2 1 0 1 2"), ("--..x-x-----", "2 1 0"), ("x---x-x-x-.x", "3 2 1 2 3"), ("--..x-------", "4 3")],
 "3小節": [("x---x-x-x---", "0 1 2 3"), ("x-----x-----", "4 2"), ("x-----------", "1")],
 "休み": [("....x-x-x---", "0 1 2"), ("x-----------", "4"), ("....x-x-x---", "-1 0 2"), ("x-----------", "3")],
}
def line(b, kind, i, off=0, tr=GLS, lo=67):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, lo, off, tr)
def theme(b, k, tr=GLS, up=0):
    s = THEME[k % 16]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    tr.bar(b, s)

# ---- 3拍子のブレイク（12マス）: 4拍子の刻みを3拍子に切り詰めた、つまずく刻み ----
BK = [dict(k="x.....x.....", s="...X.o...X.o", h="x.x.x.x.x.x."), dict(k="x..x........", s="....X.o.X.oo", h="x.xxx.x.x.x."),
      dict(k="x.....x.x...", s="...X..o.X...", h="x.x.x.xxx.x."), dict(k="x.x.......x.", s="....X..oX.oX", h="x...x.x.x...")]
WZ = [dict(k="x...........", s="....x...x...", h="x...x...x..."), dict(k="x.......x...", s="....x...x..o", h="x.x.x.x.x.x.")]   # ワルツの基本（ブレイクなし）
def brk(b, k, cr=False, fill=False, ride=False):
    G_ = BK[k % 4]; h = G_["h"]
    if ride: h = "." * 12; D.R.bar(b, "D2:0.5 F2:0.5 D2:0.5 D2:0.5 F2:0.5 D2:0.5")
    D.set(b, G_["k"], G_["s"] if not fill else G_["s"][:6] + "X.XoXX", h if not fill else h[:6] + "......")
    if cr: D.cym(b, "C2:3")
def wz(b, k, cr=False):
    G_ = WZ[k % 2]; D.set(b, G_["k"], G_["s"], G_["h"])
    if cr: D.cym(b, "C2:3")

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "0時の鐘":                                     # 始まり: ガラスのピアノだけで1句 → 鐘とパッド → 新しい歌（4小節のばす）
        if i < 4: GLS.bar(b, ("D6:1.5 B5:0.5 G5:1", "A5:1 B5:1 D6:1", "E6:2 D6:1", "R:2 D6:0.5 C6:0.5")[i])
        else:
            pad(b); bass(b, half=True); line(b, "長い", i - 4)
            if i >= 8: wz(b, i, cr=i == 8); waltz(b, i)
            if i in (4, 6): BEL.bar(b, "G6:3" if i == 4 else "D6:3")
        if i == 3: FXB.add(b, 0, "riser", 3)
    elif n in ("起きあがる", "ワルツ", "気のせい", "さいごのワルツ"):   # サビ: 芯は THEME。後ろの句の性格は場面ごと
        brk(b, i % 4, cr=i % 4 == 0, ride=n == "気のせい" and i >= 8, fill=last); bass(b, i); waltz(b, i); pad(b)
        off = 8 if n == "さいごのワルツ" else 0
        if n == "起きあがる": (theme(b, i) if i < 4 else line(b, "連打", i, off=2))
        elif n == "ワルツ": theme(b, i); BEL.bar(b, g("......x-x-..", lambda q: tones(b, 79, 91)[q // 4 % 3]) if i % 2 else "R:3")
        elif n == "気のせい": (theme(b, i) if i < 8 else line(b, "食う", i, off=2)); saw(b) if i >= 8 else None
        else: theme(b, i + off, GLS, 12 if i >= 4 else 0); saw(b)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("ねじまき", "ねじを巻く"):                  # ねじまき: オルガンが同じ音で速くなる（8分→3連→16分）
        step = min(2, i // (4 if n == "ねじまき" else 3))
        wind(b, step); bass(b, i); pad(b, 62)
        if n == "ねじまき": wz(b, i, cr=i == 0); waltz(b, i + 1); BEL.bar(b, g("x-x-x-x-x-x-", lambda q: tones(b, 76, 93)[(q // 2 + i) % 5]))
        else: D.set(b, "x...x...x...", ("x.....x.....", "x...x...x...", "x.x.x.x.x.x.", "xxxxxxxxxxxx")[min(3, i // 2)], "." * 12)
        if n == "ねじを巻く" and i == 4: FXB.add(b, 0, "riser", 3)
        if last: FXB.add(b, 1, "rev", 2)
    elif n in ("クマのあいさつ", "窓の月"):
        wz(b, i, cr=i == 0); bass(b, i); waltz(b, i); line(b, "長い" if n == "クマのあいさつ" else "跳ぶ", i, off=1); pad(b, 64)
    elif n in ("ドロップ1", "ドロップ2"):                 # ドロップ: 3拍子のブレイクがいちばん細かく、ベース2本、スーパーソウ
        brk(b, (i + 1) % 4, cr=i % 4 == 0, fill=i % 4 == 3); bass(b, i); sub(b); saw(b, "x.xx.x.xx.x." if i % 2 else "x--x--x--x--")
        theme(b, i * 2 % 16, BEL, 12 if n == "ドロップ2" else 0); wind(b, 2) if i % 4 == 3 else None
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
    elif n == "ウサギの影":                                # B: 高い所から下りる。ブレイクは軽く
        wz(b, i, cr=i == 0); bass(b, i); waltz(b, i); line(b, "下りる", i, off=1); BEL.bar(b, "R:3") if i % 2 else None
    elif n in ("ひそひそ", "空が白む", "元の場所へ"):     # 静か: ドラムなし（ひそひそ）→ ほのかな刻み
        pad(b, 63); bass(b, half=True)
        line(b, {"ひそひそ": "たたみ", "空が白む": "休み", "元の場所へ": "休み"}[n], i, off=-1)
        if n != "ひそひそ": D.set(b, "x...........", "........x...", "x...x...x...")
        if i % 4 == 2: BEL.bar(b, g("x-----x-----", lambda q: tones(b, 79, 91)[q // 6]))
    elif n == "足音？":                                    # B: 食って入る。誰か来た？
        wz(b, 1); bass(b, i); line(b, "食う", i); FXB.add(b, 2, "glitch", 1) if i == 3 else None
    elif n == "止まる":                                    # 止まる: 全員が固まる（ベルの1音だけ）
        BEL.bar(b, "F#6:0.5 R:2.5"); FXB.add(b, 0, "down", 3)
    elif n == "二人で":
        brk(b, i % 4, cr=i == 0); bass(b, i); waltz(b, i); line(b, "2小節", i); pad(b, 64)
    elif n == "ゆっくりのワルツ":                          # サビ（半分の速さ）: 3小節の句。ドラムは小節の頭だけ
        D.set(b, "x...........", ".........." + ("..", "o.")[i % 2], "x.....x....."); bass(b, half=True); pad(b, 65); chords(EP, b, "x-----------", 66)
        line(b, "3小節", i, off=1)
        if i % 3 == 2: BEL.bar(b, g("....x-x-x-..", lambda q: tones(b, 79, 93)[(q - 4) // 2]))
    elif n == "にせの立ち上げ":
        wind(b, min(2, i // 2)); D.set(b, "x...x...x...", "x.x.x.x.x.x." if i < 4 else "............", "." * 12); bass(b, half=True)
        if i == 2: FXB.add(b, 0, "riser", 3)
        if i == 4: FXB.add(b, 0, "down", 3)
    elif n == "回る":                                      # B: 低い→跳ぶ。くるくる回る（エレピが3連で回る）
        brk(b, i % 4, cr=i % 4 == 0, fill=last); bass(b, i); line(b, "跳ぶ", i, off=1)
        ts = tones(b, 64, 84); [t.bar(b, "R:3") for t in EP[1:]]; EP[0].bar(b, " ".join(f"{N(ts[(q + i) % len(ts)])}:0.333333" for q in range(9)))
    elif n == "ねじが切れる":                              # 静か: 連打→跳ぶ。ねじが切れて止まりかける（テンポを落とす）
        pad(b, 63); bass(b, half=True); line(b, "連打", i)
        if i < 2: wind(b, 0)
    elif n == "もう一度":                                  # また巻いて、踊りなおす（4小節のばす）
        if i == 0: wind(b, 2)
        brk(b, i % 4, cr=i % 8 == 0) if i >= 8 else wz(b, i, cr=i == 0); bass(b, i); waltz(b, i); line(b, "長い", i, off=2); pad(b, 65)
    elif n == "おやすみの棚":                              # 新しい旋律を1回だけ鳴らして終わる（ベルが1人で）
        pad(b, 62) if i < 6 else None; bass(b, half=True) if i < 4 else None
        BEL.bar(b, ("B5:1 C6:1 D6:1", "G6:2 E6:1", "C6:1 A5:1 F#5:1", "A5:3", "D6:1.5 C6:0.5 A5:1", "F#5:3", "B5:1 A5:0.5 G5:0.5 D6:1", "G5:3", "R:3")[i])
    elif n == "朝":                                        # 朝: 楽器が1つずつ抜けて、ガラスのピアノだけが残る（くじの終わり方は、ここで使う）
        if i < 4: bass(b, half=True); pad(b, 62)
        if i < 8: chords(EP, b, "x-----------", 64)
        line(b, "跳ぶ", i, off=0) if i < 10 else GLS.bar(b, "G5:3" if i == 10 else "R:3")
FXB.write()
# ねじが切れる所で、テンポが落ちかけて戻る
_k = S.sc("ねじが切れる")[0]; _m = S.sc("もう一度")[0]
S.tempo = [{"bar": _k + 3, "bpm": 160}, {"bar": _k + 4, "bpm": 146}, {"bar": _k + 5, "bpm": 132}, {"bar": _k + 6, "bpm": 120}, {"bar": _m + 1, "bpm": 174}]
S.fade_out = 0
S.desc = ("仮: インスト。キュートコア × ワルツ（3拍子・174・ト長調・約4分14秒）。夜中の0時に、子ども部屋のぬいぐるみたちがこっそり舞踏会を開く物語。"
          "ガラスのピアノとベルの鍵盤、エレピの「チャッ・チャッ」、3拍子に切り詰めたブレイク。ねじまきのオルガンが速くなる音がこの曲だけの音。形はくじ（種 5302）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"0時の鐘": 3.0, "起きあがる": 1.5, "ワルツ": 2.0, "気のせい": 2.0, "さいごのワルツ": 2.5, "ドロップ1": 2.5, "ドロップ2": 3.0,
                                         "ねじまき": 1.5, "ねじを巻く": 1.5, "クマのあいさつ": 1.5, "窓の月": 1.5, "ウサギの影": 1.5, "二人で": 1.5, "回る": 2.0, "もう一度": 2.0,
                                         "ひそひそ": 3.5, "空が白む": 3.0, "元の場所へ": 3.0, "おやすみの棚": 2.5, "朝": 2.5, "ゆっくりのワルツ": 1.5, "ねじが切れる": 3.0, "止まる": 2.0, "足音？": 2.0, "にせの立ち上げ": 2.0}, swing=0.0, feel="pushed", human=0.33)

from cc_fix import fix as _fix
_fix(sys.argv[1])
