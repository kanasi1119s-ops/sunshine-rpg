# CC 12「おやすみの手前」（作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（ツーステップ）。138・変ニ長調。約4分21秒。
# 2026-12-02 人間「kawaiifutureベースでキュートコア一から作り直して」→ 前の CC12 を捨てて、一から作った。
# 芯（cc2_lib から）: ふくらんで凹むスーパーソウ／オルゴール（主役の子守歌）とキラキラのパッド／ツーステップのドラム＋場面の終わりの崩し／
#   テトの声のチョップ（ウィスパー1種類。「ん」＝寝息）／テープストップ／かわいい効果音。
# 形: くじ（form_dice.py --skeleton 7210 262 138 --min-chorus 2）。
#   始まり: くじは「和音を1回鳴らしてすぐ歌」だが CC10 と同じになるので、「寝息の『ん』だけ」（2小節を前に足した）に変えた。
#   終わり: くじは「全員で1打して止まる」だが CC05 と同じになるので、「眠りに落ちる」＝ 子守歌の音が1つずつ抜けて、最後は寝息の「ん」とパッドだけ残る、に変えた。
#   リズム: くじの主はブレイクビートだが CC11 と同じで、子守歌にも合わないので、ツーステップ（twostep）に引き直した。静かな場面はドラムなし〜4つ打ちを弱く。
# 物語: 寝る前、ふとんの中。まぶたが重くなって、羊を数えて、夢の入口に立つ。子守歌がだんだんほどけて、眠りに落ちる。
# この曲だけのもの: 「ほどける子守歌」＝ オルゴールの子守歌（サビ）が、出てくるたびに音が抜けて（休みに変わって）、ほどけた音は1オクターブ下へ落ちる。
#   はじめのサビは全部の音があり、最後のサビでは、ほとんど寝息だけになる。
from cc2_lib import *
VOCAL = False

S = Song("99", "oyasumi", "おやすみの手前（仮）", "Just Before Goodnight", 138, 4, "Db", "major", "キュートコア × Kawaii future bass（ツーステップ・インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space hall --space-wet 0.14"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Gbmaj9", "Ab6", "Fm7", "Bbm9", "Ebm9", "Gbm6", "Dbmaj9", "Ab7sus4"]          # Gbm6（Ⅳの短和音）で、ねむい切なさ
QUIET = ["Gbmaj9", "Gbm6", "Dbmaj9", "Bbm9"]; A = ["Dbmaj9", "Ebm9", "Fm7", "Gbmaj7#11"]; NEW = ["Ebm9", "Fm7", "Gbmaj9", "Ab6", "Amaj7", "Ab7sus4"]
B = ["Bbm9", "Fm7", "Gbmaj9", "Ab7sus4"]; DROP = ["Bbm9", "Gbmaj9", "Dbmaj9", "Ab6"]
scene("寝息", 2, "intro", ["Dbmaj9", "Dbmaj9"])             # 0 寝息の「ん」だけ
scene("まぶたが重い", 12, "drop", DROP)                     # 1 ドロップ
scene("子守歌", 10, "chorus", SABI)                         # 2 サビ 食って入る（子守歌は全部の音）
scene("羊を数える", 8, "solo", DROP)                        # 3 ソロ
scene("毛布の中", 8, "verse", NEW + NEW[:2])                # 4 新しい歌 たたみかけ
scene("まどろみ", 6, "verse", A + A[:2])                    # 5 A まん中から
scene("子守歌2", 16, "chorus", SABI)                        # 6 サビ 4小節のばす（少しほどける）
scene("夢の入口", 4, "bridge", B)                           # 7 B 低い→跳ぶ
scene("まどろみ2", 8, "verse", A)                           # 8 A 食って入る
scene("ゆっくり子守歌", 10, "chorus", SABI + SABI[:2])      # 9 サビ（半分）5小節の句
scene("子守歌3", 8, "chorus", SABI)                         # 10 サビ 休みからのばす（もっとほどける）
scene("しずかな部屋", 12, "break", QUIET)                   # 11 静か 下りてくる
scene("夢の中", 16, "verse", A)                             # 12 A 低い→跳ぶ
scene("夢の続き", 10, "verse", NEW + NEW[:4])               # 13 新しい歌 食って入る
scene("まぶたが重い2", 4, "drop", DROP)                     # 14 ドロップ
scene("子守歌4", 16, "chorus", SABI + SABI[:6] + ["Dbmaj9", "Dbmaj9"])   # 15 サビ 3小節の句 → ほどけて眠りに落ちる
SCL = {1, 3, 5, 6, 8, 10, 0}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_bass
BOX = S.track("オルゴール（子守歌・主役）", "lead", patch="kfbMusicBox", volume=0.08, mono=True, pan=0.04, reverb=0.32, fx=[LP(5600), {"type": "delay", "beats": 1.0, "mix": 0.16, "feedback": 0.26}])
FALL = S.track("ほどけて落ちた音（1オクターブ下のオルゴール）", "lead", patch="kfbMusicBox", volume=0.04, mono=True, pan=-0.3, reverb=0.44, fx=[LP(4200), {"type": "delay", "beats": 1.5, "mix": 0.2, "feedback": 0.3}])
SAW = [S.track(f"広がって凹むスーパーソウ{i + 1}", "lead", patch="kfbSupersawWide", volume=0.018, pan=0.0, reverb=0.18, duck=0.58, fx=rack_supersaw(180, 3800)) for i in range(5)]
PAD = [S.track(f"キラキラのパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.022, pan=(-0.25, 0.25)[i], reverb=0.44, duck=0.25, fx=[LP(5600)]) for i in range(2)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.068, pan=0, duck=0.4)
GRB = S.track("やわらかいうなりのベース（中域）", "bass", patch="kfbGrowlBass", volume=0.024, pan=0, duck=0.4, fx=rack_bass() + [LP(1500)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.032, 0.1, 0.36), FXT("効果音2（きらめき・泡・ぴょん）", 0.032, -0.12, 0.38)])
CH = {}

def lr(b, lo=25): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def saw(b, pat="x-------x-------", lo=60): pump_chords(S, SAW, b, pat, lo)
def pad(b, c=65): v = sorted(voice(S.chords[b], c, 2)); [t.bar(b, grid("x---------------", lambda i, j=j: v[j])) for j, t in enumerate(PAD)]
BP = [("x-----------x-x-", [0, 7, 5]), ("x---..x-------x-", [0, 12, 10]), ("x-------------..", [0]), ("x---------..x---", [0, 12, 5])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x-------x-------", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    GRB.bar(b, grid(p_, f))
def breath(b, at=2.0, L=1.5, low=True):                    # 寝息: ウィスパーの「ん」
    m = tones(b, 56, 68)[0 if low else -1]; CH[b] = (f"R:{at:g} " if at else "") + f"{N(m)}:{L:g}:ん" + (f" R:{4 - at - L:g}" if 4 - at - L > 1e-6 else "")

THEME = ["Db6:1 Bb5:0.5 Ab5:0.5 F5:1 Ab5:0.5 Bb5:0.5", "C6:1.5 Eb6:0.5 F6:1 Eb6:1", "Ab5:1 C6:0.5 Eb6:0.5 F6:1 Eb6:0.5 C6:0.5", "Db6:3 R:1",
         "Gb6:1 F6:0.5 Eb6:0.5 Db6:1 Bb5:1", "A5:1.5 Db6:0.5 Eb6:1 Db6:1", "F6:1 Eb6:0.5 Db6:0.5 C6:1 Ab5:1", "Db6:2 R:2"]
def lullaby(b, k, lvl=0):                                 # ほどける子守歌: lvl が上がるほど音が抜け、抜けた音は1オクターブ下（FALL）へ落ちる
    toks = THEME[k % 8].split(); keep, fall, j = [], [], 0
    for t in toks:
        q = t.split(":")
        if q[0] == "R": keep.append(t); fall.append(t); continue
        out = lvl > 0 and (j + k) % max(1, 5 - lvl) == 0 or lvl >= 4
        keep.append(f"R:{q[1]}" if out else t); fall.append(f"{N(midi(q[0]) - 12)}:{q[1]}" if out else f"R:{q[1]}"); j += 1
    BOX.bar(b, " ".join(keep))
    if any(not x.startswith("R") for x in fall): FALL.bar(b, " ".join(fall))
def ph(b, pat, steps, lo=68, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    BOX.bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 92)))
ST = {
 "食う": [("x---x...x.x.x---", "2 1 0 1 2"), ("--..x.x.x-------", "2 1 0"), ("x---x...x.x.x---", "3 2 1 2 4"), ("--..x-----------", "3")],
 "たたみ": [("x.x.x-......x-..", "0 1 2 4"), ("x.x.x-..x.x.x---", "2 1 0 1 2 3")],
 "まん中": [("........x.x.x---", "0 1 2"), ("x-------x.x.x---", "3 2 1 2"), ("........x.x.x---", "1 2 4"), ("x-----------....", "3")],
 "長い": [("x.x.x-----------", "0 1 2"), ("x---------------", "2"), ("....x.x.x-------", "3 2 4"), ("x-----------....", "3")],
 "跳ぶ": [("x.x.....x-x-x---", "-3 -2 3 2 1"), ("..x.x...x-------", "0 1 3"), ("x.x.....x-x-x---", "-2 -1 4 3 2"), ("x-------....x...", "2 1")],
 "5小節": [("x.x.x---x-------", "0 1 2 4"), ("..x.x...x-------", "3 2 1"), ("x-------x-------", "1 0"), ("..x.x.x.x---x---", "2 3 4 5 4"), ("x-----------....", "3")],
 "休み": [("....x.x.x.x-----", "0 1 2 4"), ("....x.x.x-------", "3 2 1"), ("....x.x.x.x-----", "1 2 3 5"), ("....x-----------", "4")],
 "下りる": [("x.x.x.x.x---x---", "6 5 4 3 2 1"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x---x---", "5 4 3 2 1 0"), ("x-------x-......", "1 0")],
 "3小節": [("x.x.x---x.x.x---", "0 1 2 3 2 4"), ("x.x.x.x.x---x---", "5 4 3 2 1 2"), ("x-----------....", "0")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 68, off)

TWO = [dict(k="x.......x.x.....", s="....X.......X...", h="..x...x...x...x."), dict(k="x.....x...x.....", s="....X.......X..o", h="..x...x...x.x.x."),
       dict(k="x.......x.....x.", s="....X..o....X...", h="..x...x.x.x...x."), dict(k="x.....x.x.......", s="....X.......X...", h="..x.x.x...x...x.")]
def two(b, k, cr=False, soft=False):
    G_ = TWO[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"].replace("X", "o") if soft else G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
LVL = {"子守歌": 0, "子守歌2": 1, "子守歌3": 2, "子守歌4": 3}

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "寝息":                                         # 始まり: 寝息の「ん」だけ（2つめの小節からパッドがそっと）
        breath(b, 0.5, 2.5); pad(b, 63) if i == 1 else None
    elif n in ("まぶたが重い", "まぶたが重い2"):              # ドロップ: やさしいドロップ。凹む和音、寝息の「ん」の連打、オルゴールのきらめき
        two(b, i, cr=i % 4 == 0); bass(b); saw(b, "x---x.x.x---x.x." if n == "まぶたが重い2" else "x-------x-..x---"); pad(b) if i % 4 == 0 else None
        m = tones(b, 60, 72)[-1]; CH[b] = (stutter_chop(N(m), "ん", 3, 0.25, (N(tones(b, 56, 68)[0]), 1.25, "ん")) + " R:2") if i % 2 == 0 else "R:2.5 " + f"{N(m)}:1.5:ん"
        if i % 2 == 1: ts = tones(b, 74, 92); BOX.bar(b, "R:1 " + " ".join(f"{N(x)}:0.25" for x in ts[-5:][::-1]) + " R:1.75")
        if i == 0 and n == "まぶたが重い": FXB.add(b, 0, "kira", 2)
        if last: break_crumble(D, b, i) if n == "まぶたが重い2" else FXB.add(b, 2, "up", 2)
    elif n in ("子守歌", "子守歌2", "子守歌3", "子守歌4"):      # サビ: ほどける子守歌
        lv = LVL[n]
        if n == "子守歌4" and i >= L - 4:                    # 終わり: 眠りに落ちる（ドラムとシンセが抜け、子守歌がほどけきって、寝息とパッドだけ）
            pad(b, 63); bass(b, long=True) if i < L - 2 else None
            if i < L - 1: lullaby(b, i, 4 if i >= L - 2 else 3)
            breath(b, 1.0 if i < L - 1 else 0.5, 2.0 if i < L - 1 else 3.5); FXB.add(b, 2, "kira", 1) if i == L - 3 else None
            continue
        two(b, i + 1, cr=i % 4 == 0, soft=lv >= 2); bass(b); saw(b, "x-------x-------" if i % 2 == 0 else "x-------x-..x---"); pad(b) if i % 2 == 0 else None
        kd = {"子守歌": "食う", "子守歌2": "長い", "子守歌3": "休み", "子守歌4": "3小節"}[n]
        if i < 8: lullaby(b, i, lv)
        else: line(b, kd, i, off=2)
        if i % 4 == 3: breath(b, 2.5, 1.5)
        if i == 0: FXB.add(b, 0, "impact", 1.5)
        if last: break_crumble(D, b, i)
    elif n == "羊を数える":                                  # ソロ: オルゴールが羊を数えるように細かく、1匹ごとに「ん」
        two(b, i + 2, cr=i % 4 == 0); bass(b); saw(b, "x-------x-------"); pad(b) if i % 2 == 0 else None
        ts = tones(b, 68, 92); j = (i * 2) % max(1, len(ts) - 6)
        BOX.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4, 3, 5)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 4])}:2")
        if i % 2 == 1: breath(b, 2.5, 1.0, low=False); FXB.add(b, 2, "pyon", 0.5)
        if last: break_crumble(D, b, i)
    elif n in ("毛布の中", "まどろみ", "まどろみ2", "夢の中", "夢の続き", "夢の入口"):   # A・新しい歌・B: 4つ打ちを弱く〜ツーステップ
        kd = {"毛布の中": "たたみ", "まどろみ": "まん中", "まどろみ2": "食う", "夢の中": "跳ぶ", "夢の続き": "食う", "夢の入口": "跳ぶ"}[n]
        if n in ("まどろみ", "まどろみ2"): put_bar(D, b, {"k": "x...x...x...x...", "s": "....o.......o...", "h": "..x...x...x...x.", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        else: two(b, i + 3, cr=i % 8 == 0, soft=n == "夢の中" and i < 8)
        bass(b); line(b, kd, i, off=1); pad(b) if i % 2 == 0 else saw(b, "x-------........", 58)
        if i % 4 == 3: breath(b, 2.5, 1.5)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "awa", 1)
    elif n == "ゆっくり子守歌":                              # サビ（半分）: ドラムは頭だけ、和音はのばす、5小節の句
        put_bar(D, b, {"k": "x...............", "s": "........o.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        bass(b, long=True); saw(b, "x---------------", 58); pad(b, 66); line(b, "5小節", i, off=1)
        if i % 5 == 4: breath(b, 2.0, 2.0)
    elif n == "しずかな部屋":                                # 静か: ドラムなし。パッドと、ほどけた音（低いオルゴール）と寝息
        bass(b, long=True); pad(b, 63); line(b, "下りる", i, off=-1)
        if i % 3 == 2: breath(b, 2.0, 2.0)
        if i >= L - 4: put_bar(D, b, {"k": "x.......x.......", "s": "................", "h": "..x...x...x...x.", "t": "." * 16, "c": "." * 16})
        if last: FXB.add(b, 0, "up", 4)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ・ウィスパー）。キュートコア × Kawaii future bass（ツーステップ・138・変ニ長調・約4分21秒）。寝る前、ふとんの中で眠りに落ちるまでの物語。"
          "オルゴールの子守歌、ふくらんで凹むスーパーソウ、キラキラのパッド、寝息の「ん」。子守歌は出てくるたびに音が抜けてほどけ、ほどけた音は1オクターブ下へ落ちる。"
          "寝息だけで始まり、最後は子守歌がほどけきって寝息とパッドだけ残る。形はくじ（種 7210）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"寝息": 3.0, "まぶたが重い": 1.5, "子守歌": 1.5, "羊を数える": 1.5, "毛布の中": 1.5, "まどろみ": 1.8, "子守歌2": 1.5, "夢の入口": 1.5,
                                         "まどろみ2": 1.8, "ゆっくり子守歌": 2.0, "子守歌3": 1.6, "しずかな部屋": 2.5, "夢の中": 1.6, "夢の続き": 1.5, "まぶたが重い2": 1.5, "子守歌4": 1.8},
     swing=0.2, feel="laid", human=0.34)
chop_voice(sys.argv[1], S, CH, voice="whisper", vol=0.3, pan=-0.1)
from cc_fix import fix as _fix; _fix(sys.argv[1])
