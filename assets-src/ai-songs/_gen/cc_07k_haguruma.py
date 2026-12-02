# CC 07「キャンディの歯車」（作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（4分の7＝2・2・3 で回る）。160・変ロ長調。約4分28秒。
# 2026-12-02 人間「kawaiifutureベースでキュートコア一から作り直して」→ 前の CC07（4拍子の上で7つ割りが回るプログレ）を捨てて、一から作った。
# 拍子: 1小節＝4分音符7つ（2＋2＋3 で回る）。16分のマスは1小節 28マス。
# 芯（cc2_lib から）: キックで凹むソウのスタブ（2・2・3 で凹む）／矩形波のプラック（主役の旋律）／4つ打ち（7つ打ち）のドラム＋場面の終わりの崩し／
#   テトの声のチョップ（キュート。「か・ち」）／グリッチ／テープストップ／かわいい効果音。
# 形: くじ（form_dice.py --skeleton 6705 262 160 --min-chorus 2）を、4分の7の小節の長さに直した（小節の数 ×4/7）。始まり＝ドラムだけ／終わり＝テンポを落として終わる。
# 物語: 夜のお菓子工場。飴でできた時計の歯車が回っている。でも歯が1本欠けていて、1周ごとに「カチン」とつまずく。最後は飴がとけて、ゆっくり止まる。
# この曲だけのもの: 「欠けた歯」＝ 歯車の歯（高いプラックの刻み）は小節の6拍だけ鳴り、7拍めは歯がない → そこでグリッチの「カチン」と声の「ち」が鳴る。
from cc2_lib import *
VOCAL = False

S = Song("99", "haguruma", "キャンディの歯車（仮）", "Candy Gears", 160, 7, "Bb", "major", "キュートコア × Kawaii future bass（4分の7・インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
HOOK = ["Bbmaj9", "Ebmaj9", "Cm9", "F7sus4"]
SABI = ["Bbmaj9", "Ebmaj9", "Cm9", "F7sus4", "Gm9", "Gbmaj7", "Ebmaj7#11", "F7sus4"]     # ♭VI（Gbmaj7）でふっと暗く
OTHER = ["Gm9", "Gbmaj7", "Fm9", "Emaj7", "Ebmaj9", "Dm7", "Dbmaj7", "F7sus4"]          # 別の和音: 半音ずつ下がる
A = ["Gm9", "Ebmaj7#11", "Bbmaj9", "Dm7"]; NEW = ["Cm9", "Dm7", "Ebmaj7#11", "Emaj7", "F7sus4"]; QUIET = ["Ebmaj7#11", "Dm7", "Cm9", "Bbmaj9"]
B = ["Gm9", "Dm7", "Ebmaj9", "Cm9", "Gbmaj7", "F7sus4"]
scene("ねじを巻く", 2, "intro", ["Bbmaj9", "Bbmaj9"])     # 0 ドラムだけ
scene("工場のひみつ", 5, "verse", A)                       # 1 早口 下りてくる
scene("飴の歯車", 5, "verse", A)                           # 2 A 4小節のばす
scene("しずかな作業場", 7, "break", QUIET)                 # 3 静か まん中から
scene("にせ1", 4, "pre", ["Cm9", "Dm7", "Emaj7", "F7sus4"])   # 4 にせの立ち上げ
scene("砂糖の雨", 5, "verse", NEW)                         # 5 新しい歌 たたみかけ
scene("カチン", 6, "drop", HOOK)                           # 6 ドロップ
scene("止まる", 1, "break", ["F7sus4"])                    # 7
scene("こぼれた飴", 3, "bridge", B)                        # 8 B 休みからのばす
scene("冷えるまで", 3, "break", QUIET)                     # 9 静か 食って入る
scene("ゆっくり回る", 7, "chorus", SABI)                   # 10 サビ（半分）低い→跳ぶ
scene("工場のひみつ2", 5, "verse", A)                      # 11 早口 2小節の句
scene("飴の歯車2", 5, "verse", A)                          # 12 A 3小節の句
scene("夜の作業場", 9, "break", QUIET)                     # 13 静か まん中から
scene("まわれまわれ", 5, "chorus", OTHER)                  # 14 サビ（別の和音）4小節のばす
scene("カチン2", 4, "drop", HOOK)                          # 15 ドロップ
scene("欠けた歯", 2, "bridge", ["Gbmaj7", "F7sus4"])       # 16 B 休みからのばす
scene("キャンディの歯車", 5, "chorus", SABI)               # 17 サビ まん中から
scene("カチン3", 7, "drop", HOOK)                          # 18 ドロップ
scene("とける", 8, "break", QUIET)                         # 19 静か 3小節の句
scene("おやすみの歯車", 6, "chorus", SABI[:4] + ["Ebmaj7#11", "Bbmaj9"])   # 20 サビ（半分）連打→跳ぶ → テンポを落として終わる
SCL = {10, 0, 2, 3, 5, 7, 9}; BT = 7; NS = 28
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_pluck, rack_bass
PL = S.track("矩形波のプラック（旋律・主役）", "lead", patch="kfbSquarePluck", volume=0.07, mono=True, pan=0.04, reverb=0.22, fx=rack_pluck(0.75) + [LP(5600)])
TOOTH = S.track("歯車の歯（高いプラックの刻み）", "lead", patch="kfbSquarePluck", volume=0.03, mono=True, pan=0.3, reverb=0.16, fx=[LP(6000), {"type": "delay", "beats": 0.5, "mix": 0.12, "feedback": 0.2}])
SINE = S.track("やわらかい正弦波（のばす句）", "lead", patch="kfbSineLead", volume=0.05, mono=True, pan=-0.12, reverb=0.3, fx=[LP(5000), {"type": "delay", "beats": 1.0, "mix": 0.14, "feedback": 0.22}])
STAB = [S.track(f"凹むスーパーソウ{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.022, pan=0.0, reverb=0.14, duck=0.6, fx=rack_supersaw(180, 4200)) for i in range(4)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.4)
FMB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.034, pan=0, duck=0.4, fx=rack_bass() + [LP(2300)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FX1 = FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.3); FX2 = FXT("効果音2（カチン・きらめき・ぴょん）", 0.038, -0.12, 0.24)
FXH = {}; CH = {}
def fx(b, at, name, L, two=False): FXH.setdefault((b, two), []).append((at, name, L))

def g(pat, pitch_of):
    pat = (pat + "." * NS)[:NS]; out = []; i = 0
    while i < NS:
        L = 1
        if pat[i] in "xX":
            while i + L < NS and pat[i + L] == "-": L += 1
            out.append(f"{N(pitch_of(i))}:{L * 0.25:g}"); i += L
        else:
            while i + L < NS and pat[i + L] not in "xX": L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)
def lr(b, lo=29): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
P7 = ["x-------x-------x-----------", "x-------x-------x-------x---", "x-------x---..x-x-----------", "x---..x-x-------x-----..x---"]   # 2・2・3 で凹む
def stab(b, pat=None, k=0, lo=60):
    v = wide9(S.chords[b].split("|")[0], lo, len(STAB)); pat = pat or P7[k % 4]
    for j, t in enumerate(STAB): t.bar(b, g(pat, lambda i, j=j: v[j]))
BP = [("x-------x-------x-----x-----", [0, 12, 7, 10]), ("x-----..x-------x---..x-----", [0, 7, 12, 5]), ("x-------x---..x-x-------x---", [0, 12, 0, 7, 12]), ("x---..x-x-------x-----..x---", [0, 10, 12, 7, 0])]
def bass(b, long=False):
    if long: SUB.bar(b, g("x" + "-" * 27, lambda i: lr(b))); return
    p_, iv = BP[(b + b // 3) % 4]; SUB.bar(b, g("x---------------x-----------", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, g(p_, f))
def teeth(b, k=0, chop=False):                             # 欠けた歯: 6拍だけ刻んで、7拍めは歯がない → カチン
    ts = tones(b, 79, 94); TOOTH.bar(b, " ".join(f"{N(ts[(k + q) % len(ts)])}:0.25 R:0.75" for q in range(6)) + " R:1")
    fx(b, 6.0, "glitch", 0.5, True)
    if chop: CH[b] = "R:6.25 " + f"{N(ts[k % len(ts)] - 12)}:0.25:ち R:0.5"
def climb(b, at=4.0, k=0, n=7):                            # ピロピロ: 和音の音を16分でかけ上がって、最後をのばす
    ts = tones(b, 72, 96); st = k % max(1, len(ts) - n); seq = ts[st:st + n]
    PL.bar(b, (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:0.25" for m in seq[:-1]) + f" {N(seq[-1])}:{BT - at - 0.25 * (len(seq) - 1):g}")

THEME = ["F5:0.5 Bb5:0.5 D6:0.5 C6:0.5 Bb5:1 R:0.5 G5:0.5 A5:0.5 Bb5:0.5 C6:1.5 R:0.5",
         "Eb6:1 D6:0.5 C6:0.5 Bb5:0.5 A5:1 R:0.5 F5:0.5 G5:0.5 A5:2",
         "D6:0.5 F6:0.5 Eb6:0.5 D6:0.5 C6:1 R:0.5 Bb5:0.5 C6:0.5 D6:0.5 G6:1.5",
         "F6:0.5 Eb6:0.5 D6:0.5 C6:0.5 Bb5:3 R:2"]
def theme(b, k, tr=None): (tr or PL).bar(b, THEME[k % 4])
def ph(b, pat, steps, lo=67, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 6)
    (tr or PL).bar(b, g(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91)))
ST = {   # 28マス（16分）
 "下りる": [("x.x.x.x.x.x.x---....x.x.x---", "7 6 5 4 3 2 1 2 1 0"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x.x.x---....x.x.x---", "6 5 4 3 2 1 0 1 0 -1"), ("x-------x-----------", "1 0")],
 "長い": [("x.x.x-----------------------", "0 1 2"), ("x---------------------------", "2"), ("............x.x.x-----------", "3 2 4"), ("x-------------------", "3")],
 "まん中": [("..............x.x.x-----", "0 1 2"), ("x-----------..x.x.x-----", "3 2 1 2"), ("..............x.x.x.x-------", "1 2 4 3"), ("x-------------------", "2")],
 "たたみ": [("x.x.x-......x.x.x-......x-", "0 1 2 1 2 3 4"), ("x.x.x-......x.x.x-", "2 1 0 1 2 3"), ("x.x.x-......x.x.x-......x-", "1 2 4 3 4 5 6"), ("x-----------x-------", "3 2")],
 "休み": [("........x.x.x.x-------------", "0 1 2 4"), ("........x.x.x---------------", "3 2 1"), ("........x.x.x.x-------------", "1 2 3 5"), ("........x-------------------", "4")],
 "食う": [("x---x.x.x-----------..x-----", "2 1 0 1 2"), ("--..x.x.x-------------", "2 1 0"), ("x---x.x.x-----------..x-----", "3 2 1 2 3")],
 "跳ぶ": [("x.x.........x-x-x-----------", "-3 -2 3 2 1"), ("....x.x.x.x-----------", "0 1 2 4"), ("x.x.........x-x-x-----------", "-2 -1 4 3 2"), ("x-------x-------", "2 1")],
 "2小節": [("x...x.x.x.......x.x.x-------", "0 1 2 3 2 1 2"), ("x-------------------", "1"), ("x...x.x.x.......x.x.x-------", "2 3 4 5 4 3 4"), ("x-------------------", "3")],
 "3小節": [("x.x.x---x.x.x-------", "0 1 2 3 2 4"), ("x.x.x.x.x-------x-----", "5 4 3 2 1 2"), ("x---------------------", "0")],
 "連打": [("x.x.x.x.x-----------", "1 1 1 1 5"), ("x---x.x.x-----------", "4 3 2 1"), ("x.x.x.x.x-----------", "0 0 0 0 4"), ("x-------x---x-------", "3 2 1")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 67, off, tr)

# 4分の7のドラム（28マス）
F7 = [("x...x...x...x...x...x...x...", "....X.......X.......X.......", "..x...x...x...x...x...x...x."),
      ("x...x...x...x...x...x...x...", "....X.......X.....o.X.......", "..x...x...x...x.x.x...x...xx"),
      ("x...x...x...x...x...x...x...", "....X..o....X.......X...o...", "..x...x.x.x...x...x...x...x."),
      ("x...x...x...x...x...x...x.x.", "....X.......X.......X.......", "..x...x...x...x...x.x.x...x.")]
DV = [("x.....x...x.....x.....x.....", "....X.......X.......X.......", "x.x.x.x.x.x.x.x.x.x.x.x.x.x."),
      ("x.....x.x.......x...x.......", "....X.......X..o....X...o...", "x.x.x.x.x.x.x.x.x.x.x.x.x.xx"),
      ("x.......x.x.....x.....x.x...", "....X.......X.......X....o..", "x.x.xxx.x.x.x.x.x.x.xxx.x.x."),
      ("x.....x...x...x.......x.....", "....X..o....X.......X.......", "x.x.x.x.x.xxx.x.x.x.x.x.x.x.")]
def four7(b, k, cr=False): D.set(b, *F7[k % 4]); D.cym(b, "C2:7") if cr else None
def drive(b, k, cr=False): D.set(b, *DV[k % 4]); D.cym(b, "C2:7") if cr else None
def soft(b, cr=False, ride=True):
    D.set(b, "x...........x...............", "............o...............", "." * NS)
    if ride: D.R.bar(b, " ".join(["D2:1"] * 7))
    if cr: D.cym(b, "C2:7")
def half7(b, cr=False): D.set(b, "x.......x...............x...", "................X...........", "x...x...x...x...x...x...x..."); D.cym(b, "C2:7") if cr else None
def crumble(b, k=0):                                       # 場面の終わり: 後ろの3拍をブレイクコアの細かい刻みで崩す
    D.K[b] = D.K[b][:16] + ("x..x..x.x...", "x.x...xx..x.", "xx..x.x...x.")[k % 3]
    D.S[b] = D.S[b][:16] + ("oXoXXoXXoXXX", "XXoXoXXXoXoX", "XoXXXXoXXXXX")[k % 3]
    D.H[b] = D.H[b][:16] + "." * 12
def stopall(b):                                            # 止まる: 全員がテープストップで落ちる
    for t in STAB: t.bar(b, "R:7")
    PL.bar(b, tape_stop("C6", 3, 12) + " R:4"); SUB.bar(b, tape_stop(N(lr(b)), 3, 7) + " R:4"); fx(b, 0, "down", 3); D.set(b, "x" + "." * 27, "X" + "." * 27, "." * NS)

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "ねじを巻く":                                   # 始まり: ドラムだけ（7つ打ち）
        four7(b, i); fx(b, 6.0, "glitch", 0.5, True) if i == 1 else None
        if i == 1: fx(b, 4, "up", 3)
    elif n in ("工場のひみつ", "工場のひみつ2"):           # 早口: 細かい旋律と、声の「か・ち」がしゃべるように
        drive(b, i, cr=i == 0); bass(b); line(b, "下りる" if n == "工場のひみつ" else "2小節", i)
        stab(b, "x-------........x-----------", lo=58); teeth(b, i, chop=i % 2 == 1)
        if i % 2 == 0: CH[b] = "R:4 " + " ".join(f"{N(m)}:0.25:{'か' if q % 2 == 0 else 'ち'}" for q, m in enumerate([70, 70, 74, 72])) + " R:2"
        if last: crumble(b, i); fx(b, 5, "kyu", 1)
    elif n in ("飴の歯車", "飴の歯車2"):                   # A: 正弦波がのばす句、プラックはお休み、歯車の歯だけ回る
        drive(b, i + 1, cr=i == 0); bass(b); line(b, "長い" if n == "飴の歯車" else "3小節", i, tr=SINE); teeth(b, i)
        stab(b, "x---------------x-----------", lo=58) if i % 2 == 0 else None
        if i == L - 2: climb(b, 4.0, i, 6)
        if last: crumble(b, i)
    elif n in ("しずかな作業場", "夜の作業場", "冷えるまで", "とける"):   # 静か: 歯車は止まる。ライドと正弦波とプラック
        soft(b, cr=i == 0); bass(b, long=True); stab(b, "x" + "-" * 27, lo=56)
        kd = {"しずかな作業場": "まん中", "夜の作業場": "まん中", "冷えるまで": "食う", "とける": "3小節"}[n]
        line(b, kd, i, off=-1, tr=SINE if n in ("夜の作業場", "とける") and i % 2 == 0 else PL)
        if i % 3 == 2: fx(b, 5, "kira", 1, True)
        if n == "とける" and i >= L - 3: D.R.bar(b, "R:7")
        if last and n != "とける": fx(b, 4, "up", 3)
    elif n == "にせ1":                                      # にせの立ち上げ: スネアが詰まって → 静かな所へ落とす
        bass(b); stab(b, "x.x.x.x.x.x.x.x.x.x.x.x.x.x."[:NS] if i < 3 else "x" + "-" * 27)
        if i < 3: D.set(b, "x...x...x...x...x...x...x...", ("x...x...x...x...x...x...x...", "x.x.x.x.x.x.x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxxxxxxxxxxxxxx")[i], "." * NS)
        if i == 1: fx(b, 0, "up", 7)
        if i == 3: PL.bar(b, tape_stop("D6", 2, 12) + " R:5"); fx(b, 0, "down", 4)
    elif n == "砂糖の雨":                                   # 新しい歌: 短い句をたたみかける。ピロピロが雨のように
        four7(b, i, cr=i == 0); bass(b); stab(b, k=i); line(b, "たたみ", i, off=1); teeth(b, i)
        if i % 2 == 1: fx(b, 5.5, "pyon", 0.5, True)
        if last: crumble(b, i)
    elif n in ("カチン", "カチン2", "カチン3"):              # ドロップ: 旋律なし。2・2・3 で凹む和音、声の「か・ち」の連打、カチン
        four7(b, i, cr=i % 4 == 0); bass(b); stab(b, "x.xx.x.xx.x.xx.x.xx.x.x.x..."); teeth(b, i)
        CH[b] = (stutter_chop("F5", "か", 4, 0.25, ("Bb5", 1.0, "ち")) + " R:5") if i % 2 == 0 else "R:3.5 D6:0.25:か R:0.25 C6:0.25:か R:0.25 Bb5:1:ち R:1.5"
        if i % 2 == 1: climb(b, 0.0, i)
        if i == 0: fx(b, 0, "impact", 2); fx(b, 0, "subdrop", 2)
        if n == "カチン3" and i >= 4: theme(b, i - 4)
        if last: crumble(b, i)
    elif n == "止まる":
        stopall(b)
    elif n in ("こぼれた飴", "欠けた歯"):                   # B: 休みから入って、最後をのばす
        drive(b, i + 2, cr=i == 0); bass(b); line(b, "休み", i, off=1, tr=SINE); stab(b, "x-------........x-----------", lo=58)
        if last: fx(b, 4, "up", 3)
    elif n in ("ゆっくり回る", "おやすみの歯車"):           # サビ（半分）: ドラムは頭とまん中だけ、和音はのばす
        half7(b, cr=i == 0); bass(b, long=True); stab(b, "x---------------x-----------", lo=58)
        if n == "ゆっくり回る": theme(b, i) if i < 4 else line(b, "跳ぶ", i, off=1)
        else: theme(b, i) if 2 <= i < L - 1 else (line(b, "連打", i, off=1) if i < 2 else PL.bar(b, "Bb5:7"))
        if i % 3 == 2: teeth(b, i, chop=True)
        if n == "おやすみの歯車" and last:
            for t in STAB: t.bar(b, g("x" + "-" * 27, lambda q, t=t: wide9("Bbmaj9", 58, 4)[STAB.index(t)]))
            D.set(b, "x" + "." * 27, "." * NS, "." * NS); D.cym(b, "C2:7"); CH[b] = "R:2 Bb5:0.5:か R:1 F5:1:ち R:2.5"; fx(b, 0, "kira", 1, True)
    elif n == "まわれまわれ":                                # サビ（別の和音）: 正弦波が4小節のばす、プラックは歯車
        four7(b, i + 1, cr=i == 0); bass(b); stab(b, k=i + 1); line(b, "長い", i, off=2, tr=SINE); teeth(b, i, chop=True)
        if i % 2 == 1: climb(b, 4.0, i, 6)
        if last: crumble(b, i)
    elif n == "キャンディの歯車":                            # サビ: 7つ打ち＋凹む和音、プラックの芯の旋律
        four7(b, i, cr=i % 4 == 0); bass(b); stab(b, k=i + 2); theme(b, i) if i < 4 else line(b, "まん中", i, off=2); teeth(b, i, chop=i % 2 == 0)
        if i == 0: fx(b, 0, "impact", 2)
        if last: crumble(b, i); fx(b, 4, "up", 3)
for (b, two), hits in FXH.items():
    out, t = [], 0.0
    for at, name, L_ in sorted(hits):
        if at < t - 1e-6: continue
        if at - t > 1e-6: out.append(f"R:{at - t:g}")
        L_ = min(L_, BT - at); out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
    if BT - t > 1e-6: out.append(f"R:{BT - t:g}")
    (FX2 if two else FX1).bar(b, " ".join(out))
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（4分の7・160・変ロ長調・約4分28秒）。夜のお菓子工場、歯が1本欠けた飴の歯車の物語。"
          "矩形波のプラックの旋律、2・2・3 で凹むスーパーソウ、7つ打ち、声の「か・ち」。7拍めは歯がなく「カチン」とつまずく。最後は飴がとけて、テンポが落ちて止まる。形はくじ（種 6705）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ねじを巻く": 2.5, "工場のひみつ": 1.5, "飴の歯車": 1.5, "しずかな作業場": 2.5, "にせ1": 1.5, "砂糖の雨": 1.5, "カチン": 1.5, "止まる": 2.0,
                                         "こぼれた飴": 1.5, "冷えるまで": 2.5, "ゆっくり回る": 2.0, "工場のひみつ2": 1.5, "飴の歯車2": 1.5, "夜の作業場": 2.5, "まわれまわれ": 1.5,
                                         "カチン2": 1.5, "欠けた歯": 1.5, "キャンディの歯車": 1.5, "カチン3": 1.5, "とける": 2.5, "おやすみの歯車": 2.0},
     swing=0.0, feel="tight", human=0.3)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.14)
from cc_fix import fix as _fix; _fix(sys.argv[1])
from vt3x_lib import load, save
_js = load(sys.argv[1]); _js["rit"] = {"bar": S.nb - 2, "bars": 3, "to": 0.7}; save(sys.argv[1], _js)   # 終わり: テンポを落として止まる
