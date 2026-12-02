# CC 04「ぬいぐるみの夜会」（作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（8分の12＝ゆれる3つ割り）。付点4分＝138・ト長調。約4分20秒。
# 2026-12-02 人間「kawaiifutureベースでキュートコア一から作り直して」→ 前の CC04（ワルツ×ブレイク）を捨てて、一から作った。
# 拍子: 1小節＝8分音符12こ（付点4分が4つ）。作曲ソフトの拍は4分音符なので、1小節＝6拍・4分＝207 で書く（付点4分＝138）。
# 芯（cc2_lib から）: 3つ割りでポンプするスーパーソウ（付点4分ごとに凹む）／半分の速さのドラム（3つ割り）＋場面の終わりの崩し／
#   テトの声のチョップ（キュート。「らん・らん」）／オルゴール（主役の旋律）とかわいいオルガン／テープストップ／かわいい効果音。
# 形: くじ（form_dice.py --skeleton 6402 258 138 --min-chorus 2）。始まり＝いきなり旋律（オルゴールが1人で1句）／終わり＝旋律の最後の音で、後奏なしに終わる。
# 物語: 夜中の0時、子ども部屋のぬいぐるみたちが起きて、こっそり舞踏会を開く。ねじが切れると止まり、また巻いて踊る。夜明けに元の棚へもどる。
# この曲だけのもの: 「ねじが切れる」＝ 止まる場面の前で、全員がテープストップで落ちて止まる → オルゴールのねじを巻く音（同じ音が速くなる）で、また動き出す。
from cc2_lib import *
VOCAL = False

S = Song("99", "nuigurumi", "ぬいぐるみの夜会（仮）", "The Plush Soiree", 207, 6, "G", "major", "キュートコア × Kawaii future bass（8分の12・インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Cmaj9", "D6", "Bm7", "Em9", "Am9", "Abmaj7", "Gmaj9", "G7"]                  # ♭VI（Abmaj7）でふっと夢の色
OTHER = ["Em9", "Ebmaj7", "Dsus4", "D", "Cmaj9", "Cm6", "Bm7", "Bbmaj7"]               # 別の和音: 半音ずつ下がる
NEW = ["Am9", "Bm7", "Cmaj7#11", "D6", "Ebmaj7", "D7sus4"]; QUIET = ["Cmaj7#11", "Bm7", "Am9", "Gmaj9"]; A = ["Gmaj9", "Em9", "Cmaj9", "D7sus4"]
B = ["Em9", "Bm7", "Cmaj9", "Am9", "Ebmaj7", "D7sus4"]
scene("0時", 8, "intro", QUIET)                  # 1 静か 低い→跳ぶ（はじめの1小節はオルゴールだけ）
scene("起きる", 10, "verse", NEW)                 # 2 新しい歌 たたみかけ
scene("舞踏会", 8, "chorus", SABI)               # 3 サビ 2小節の句
scene("くるくる", 8, "chorus", OTHER)            # 4 サビ（別の和音）休みからのばす
scene("ウサギの影", 8, "bridge", B)              # 5 B 3小節の句
scene("ゆっくり踊る", 8, "chorus", SABI)         # 6 サビ（半分）低い→跳ぶ
scene("窓の月", 10, "verse", NEW)                # 7 新しい歌 休みからのばす
scene("ドロップ", 12, "drop", SABI[:4] * 3)      # 8 ドロップ
scene("ひそひそ1", 12, "verse", A)               # 9 早口 連打→跳ぶ
scene("舞踏会2", 8, "chorus", SABI)              # 10 サビ 下りてくる
scene("まどろみ", 12, "break", QUIET)            # 11 静か 低い→跳ぶ
scene("ねじが切れる1", 2, "break", ["D7sus4", "D7sus4"])   # 12 止まる
scene("ひそひそ2", 4, "verse", A)                # 13 早口 食って入る
scene("ねじが切れる2", 2, "break", ["D7sus4", "D7sus4"])   # 14 止まる
scene("ひそひそ3", 10, "verse", A)               # 15 早口 下りてくる
scene("空が白む", 6, "break", QUIET)             # 16 静か 食って入る
scene("くるくる2", 10, "chorus", OTHER + ["Cmaj9", "D7sus4"])   # 17 サビ（別の和音）低い→跳ぶ
scene("元の棚へ", 10, "verse", A + A + ["Cmaj9", "Gmaj9"])      # 18 A 食って入る → 最後の音で終わる
SCL = {7, 9, 11, 0, 2, 4, 6}; BT = 6
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_pluck, rack_bass
BOX = S.track("オルゴール（旋律・主役）", "lead", patch="kfbMusicBox", volume=0.08, mono=True, pan=0.04, reverb=0.26, fx=[LP(6200), {"type": "delay", "beats": 1.5, "mix": 0.14, "feedback": 0.22}])
ORG = S.track("かわいいオルガン（もう1つの旋律・ねじまき）", "lead", patch="kfbCharmOrgan", volume=0.042, mono=True, pan=-0.2, reverb=0.2, fx=[LP(5200)])
PIRO = S.track("3つ割りのかけ上がり（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.036, mono=True, pan=0.24, reverb=0.18, fx=rack_pluck(1.5) + [LP(5600)])
SAW = [S.track(f"ポンプするスーパーソウ{i + 1}", "lead", patch="kfbSupersaw", volume=0.02, pan=0.0, reverb=0.14, duck=0.62, fx=rack_supersaw(180, 4400)) for i in range(5)]
PAD = [S.track(f"きらきらのパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.018, pan=0.0, reverb=0.36, duck=0.3, fx=[LP(6000)]) for i in range(2)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.4)
FMB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.036, pan=0, duck=0.4, fx=rack_bass() + [LP(2400)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FX1 = FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.3); FX2 = FXT("効果音2（きらめき・ぴょん・グリッチ）", 0.038, -0.12, 0.26)
FXH = {}; CH = {}
def fx(b, at, name, L, two=False): FXH.setdefault((b, two), []).append((at, name, L))

def g(pat, pitch_of):
    out = []; i = 0; n = len(pat)
    while i < n:
        L = 1
        if pat[i] in "xX":
            while i + L < n and pat[i + L] == "-": L += 1
            out.append(f"{N(pitch_of(i))}:{L * 0.25:g}"); i += L
        else:
            while i + L < n and pat[i + L] not in "xX": L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)
def lr(b, lo=31): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
P3 = ["x-----x-----x-----x-----", "x-----x-----x---..x-----", "x-----x---..x-----x-----", "x---..x-----x-----x-----"]   # 付点4分ごとに凹む（3つ割りのポンプ）
def saw(b, pat=None, k=0, lo=60):
    v = wide9(S.chords[b].split("|")[0], lo, len(SAW)); pat = pat or P3[k % 4]
    for j, t in enumerate(SAW): t.bar(b, g(pat, lambda i, j=j: v[j]))
def pad(b, c=64): v = sorted(voice(S.chords[b], c, 2)); [t.bar(b, g("x" + "-" * 23, lambda i, j=j: v[j])) for j, t in enumerate(PAD)]
BP = [("x-----..x-----x-----x---", [0, 12, 7, 0]), ("x-----x-----..x---x-----", [0, 0, 7, 12]), ("x---..x-----x-----..x---", [0, 7, 12, 10]), ("x-----x-----x-----x-..x-", [0, 0, 12, 7, 5])]
def bass(b, long=False):
    if long: SUB.bar(b, g("x" + "-" * 23, lambda i: lr(b))); return
    p_, iv = BP[(b + b // 3) % 4]; SUB.bar(b, g(p_, lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, g(p_, f))
def climb(b, at=3.0, k=0):                                  # 3つ割りのかけ上がり（8分の3連のように、和音の音を6つ上がって最後をのばす）
    ts = tones(b, 72, 96); st = k % max(1, len(ts) - 6); seq = ts[st:st + 6]
    PIRO.bar(b, f"R:{at:g} " + " ".join(f"{N(m)}:0.25" for m in seq[:-1]) + f" {N(seq[-1])}:{BT - at - 1.25:g}")
def wind(b, step=0):                                        # ねじまき: オルガンの同じ音が 8分 → 16分 と速くなる
    r = 79 + (lr(b) % 12) - 7 if (lr(b) % 12) < 7 else 72 + (lr(b) % 12) - 7
    ORG.bar(b, " ".join([f"{N(r)}:0.5"] * 12) if step == 0 else " ".join(f"{N(r + (0 if q % 6 else 7))}:0.25" for q in range(24)))

THEME = ["B5:1 A5:0.5 G5:1 B5:0.5 D6:1.5 C6:0.5 B5:1", "A5:3 R:1.5 D5:0.5 E5:0.5 F#5:0.5",
         "G5:1 F#5:0.5 E5:1 G5:0.5 C6:1.5 B5:0.5 A5:1", "G5:3 R:3",
         "E6:1 D6:0.5 C6:1 E6:0.5 G6:1.5 F#6:0.5 E6:1", "D6:3 R:1.5 G5:0.5 A5:0.5 B5:0.5",
         "C6:1 B5:0.5 Ab5:1 C6:0.5 Eb6:1.5 D6:0.5 C6:1", "B5:3 R:3"]
def ph(b, pat, steps, lo=67, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 6)
    (tr or BOX).bar(b, g(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91)))
ST = {   # 24マス（8分＝2マス）。3つ割りの句
 "跳ぶ": [("x---x-x-----x-x-x-------", "-3 -2 3 2 1"), ("....x-x-x-x-x-----------", "0 1 2 4"), ("x---x-x-----x-x-x-------", "-2 -1 4 3 2"), ("x-----------x-----......", "2 1")],
 "たたみ": [("x-x-x-......x-x-x-......", "0 1 2 1 2 3"), ("x-x-x-......x-----......", "2 1 0 1"), ("x-x-x-......x-x-x-......", "1 2 4 3 4 5"), ("x-----------......", "3")],
 "2小節": [("x---x-x-----x---x-x-----", "0 1 2 3 2 1"), ("x-----------x-----......", "2 1"), ("x---x-x-----x---x-x-----", "2 3 4 5 4 3"), ("x-----------------......", "4")],
 "休み": [("......x-x-x-x-----------", "0 1 2 4"), ("......x-x-x-------------", "3 2 1"), ("......x-x-x-x-----------", "1 2 3 5"), ("......x-----------------", "4")],
 "3小節": [("x---x-x-----x-x-x-------", "0 1 2 1 2 4"), ("x-x-x-x-----x-----------", "3 2 1 0 1"), ("x-----------------......", "1")],
 "連打": [("x-x-x-x-x-------........", "1 1 1 1 5"), ("x-----x-x-x-------......", "4 3 2 1"), ("x-x-x-x-x-------........", "0 0 0 0 4"), ("x-----------x-----......", "3 2")],
 "下りる": [("x-x-x-x-x-x-x-----------", "6 5 4 3 2 1 0"), ("x-----x-x-x-------......", "3 2 1 0"), ("x-x-x-x-x-x-x-----------", "5 4 3 2 1 0 -1"), ("x-----------x-----......", "1 0")],
 "食う": [("x-----x-x-x-------..x---", "2 1 0 1 2"), ("--....x-x-x-------......", "2 1 0"), ("x-----x-x-x-------..x---", "3 2 1 2 3"), ("--....x-----------......", "4")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    pat = (pat + "." * 24)[:24]; ph(b, pat, st, 67, off, tr)
def theme(b, k, tr=None, up=0):
    s = THEME[k % 8]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    (tr or BOX).bar(b, s)

# 3つ割りのドラム（24マス）
DK = ["x...........x...........", "x.......x...x...........", "x...........x.......x...", "x.....x.....x..........."]
DS = ["......X...........X.....", "......X.....o.....X.....", "......X...........X...o.", "....o.X...........X....."]
DH = ["x...x...x...x...x...x...", "x.x.x.x.x.x.x.x.x.x.x.x.", "x...x.x.x...x...x.x.x...", "x...x...x.x.x...x...x.x."]
def dr(b, k, cr=False, crumble=False):
    D.set(b, DK[k % 4], DS[k % 4], DH[k % 4])
    if cr: D.cym(b, "C2:6")
    if crumble: D.K[b] = D.K[b][:12] + "x..x..x.x..."; D.S[b] = D.S[b][:12] + "oXoXXoXXoXXX"; D.H[b] = D.H[b][:12] + "." * 12
def four3(b, cr=False): D.set(b, "x.....x.....x.....x.....", "......X...........X.....", "..x.....x.....x.....x..."); D.cym(b, "C2:6") if cr else None
def soft(b, cr=False): D.set(b, "x...........x...........", "............o...........", "x.....x.....x.....x....."); D.cym(b, "C2:6") if cr else None
def stopall(b):                                            # ねじが切れる: 全員がテープストップで落ちる（1小節目）→ 何も鳴らない（2小節目）
    for t in SAW: t.bar(b, "R:6")
    BOX.bar(b, tape_stop("D6", 3, 12) + " R:3"); SUB.bar(b, tape_stop(N(lr(b)), 3, 7) + " R:3"); fx(b, 0, "down", 3); D.set(b, "x" + "." * 23, "X" + "." * 23, "." * 24)

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "0時":                                          # 始まり: オルゴールだけで1句 → 静かに
        if i == 0: BOX.bar(b, "D6:1 B5:0.5 G5:1 B5:0.5 D6:1 E6:1 D6:1")
        else: pad(b); bass(b, long=True); line(b, "跳ぶ", i); soft(b, cr=i == 1) if i >= 4 else None
        if i == 3: CH[b] = "R:3 B5:1.5:らん R:1.5"
        if last: fx(b, 3, "up", 3)
    elif n in ("起きる", "窓の月"):
        dr(b, i, cr=i == 0); bass(b); saw(b, "x-----------x-----------", lo=58); line(b, "たたみ" if n == "起きる" else "休み", i, off=1)
        if i % 3 == 2: climb(b, 3.0, i)
        if last: D.K[b] = D.K[b][:12] + "x..x..x.x..."; fx(b, 3, "kyu", 1, True)
    elif n in ("舞踏会", "舞踏会2"):                        # サビ: 3つ割りの4つ打ち＋ポンプ。オルゴールの芯の旋律、声の「らん・らん」
        four3(b, cr=i % 4 == 0); bass(b); saw(b, k=i); pad(b, 66)
        theme(b, i) if (i < 4 or n == "舞踏会") else line(b, "下りる", i, off=2)
        if i % 2 == 1: CH[b] = "R:3 D6:0.5:ら D6:0.5:ら B5:1:らん R:1"
        if i == 0: fx(b, 0, "impact", 2)
        if last: dr(b, i, crumble=True)
    elif n in ("くるくる", "くるくる2"):                    # サビ（別の和音）: くるくる回る（オルガンが細かく回る）
        dr(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, k=i + 2); line(b, "休み" if n == "くるくる" else "跳ぶ", i, off=2)
        ts = tones(b, 67, 88); ORG.bar(b, " ".join(f"{N(ts[(q + i) % len(ts)])}:0.5" for q in range(12)))
        if last: dr(b, i, crumble=True); fx(b, 4.5, "glitch", 1.5, True)
    elif n == "ウサギの影":
        dr(b, i, cr=i == 0); bass(b); line(b, "3小節", i, off=1); saw(b, "x-----------............", lo=58)
    elif n == "ゆっくり踊る":                              # サビ（半分）: ドラムは小節の頭だけ、和音はのばす
        soft(b, cr=i == 0); bass(b, long=True); pad(b, 66); saw(b, "x-----------------------", lo=58); line(b, "跳ぶ", i, off=1)
        if i % 4 == 3: CH[b] = "R:4.5 G5:1.5:ん"
    elif n == "ドロップ":                                   # ドロップ: 旋律はなし、和音のポンプと声のチョップと、かけ上がり
        four3(b, cr=i % 4 == 0); bass(b); saw(b, k=i)
        CH[b] = (stutter_chop("D6", "ら", 3, 0.5, ("B5", 1.5, "らん")) + " R:3") if i % 2 == 0 else "R:3 G5:0.5:ら A5:0.5:ら B5:2:ら"
        if i % 2 == 1: climb(b, 0.0, i)
        if i == 0: fx(b, 0, "impact", 2); fx(b, 0, "kira", 1, True)
        if last: dr(b, i, crumble=True)
    elif n in ("ひそひそ1", "ひそひそ2", "ひそひそ3"):        # 早口: 旋律は短く刻む。オルガンがひそひそ答える
        dr(b, i + 2, cr=i % 6 == 0); bass(b); line(b, {"ひそひそ1": "連打", "ひそひそ2": "食う", "ひそひそ3": "下りる"}[n], i)
        if i % 2 == 1: ORG.bar(b, g("......x-x-x-......x-x---", lambda q: tones(b, 72, 88)[(q // 2) % 3]))
        if n == "ひそひそ2" and i == 0: wind(b, 1)
        if n == "ひそひそ3" and i == 0: wind(b, 1)
    elif n in ("まどろみ", "空が白む"):                    # 静か: やわらかいドラム、パッド、オルゴール
        soft(b, cr=i == 0); bass(b, long=True); pad(b, 63); saw(b, "x-----------------------", lo=56); line(b, "跳ぶ" if n == "まどろみ" else "食う", i, off=-1)
        if i % 4 == 3: fx(b, 3, "kira", 1, True)
    elif n in ("ねじが切れる1", "ねじが切れる2"):           # 止まる: テープストップ → 静けさの中でねじを巻く
        if i == 0: stopall(b)
        else: wind(b, 0); D.set(b, "." * 24, "." * 24, "." * 24); fx(b, 3, "up", 3)
    elif n == "元の棚へ":                                   # 終わり: A 食って入る → 旋律の最後の音で、後奏なしに終わる
        if i < L - 1: dr(b, i, cr=i % 4 == 0) if i < 6 else soft(b); bass(b) if i < 6 else bass(b, long=True); line(b, "食う", i, off=1); pad(b, 64) if i >= 6 else None
        else:
            BOX.bar(b, "G5:1.5 R:4.5"); D.set(b, "x" + "." * 23, "X" + "." * 23, "." * 24); D.cym(b, "C2:6"); SUB.bar(b, f"{N(lr(b))}:1.5 R:4.5"); fx(b, 0, "kira", 1, True)
for (b, two), hits in FXH.items():
    out, t = [], 0.0
    for at, name, L_ in sorted(hits):
        if at < t - 1e-6: continue
        if at - t > 1e-6: out.append(f"R:{at - t:g}")
        L_ = min(L_, BT - at); out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
    if BT - t > 1e-6: out.append(f"R:{BT - t:g}")
    (FX2 if two else FX1).bar(b, " ".join(out))
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（8分の12・付点4分＝138・ト長調・約4分20秒）。夜中の0時、ぬいぐるみたちの舞踏会の物語。"
          "オルゴールの旋律、3つ割りでポンプするスーパーソウ、かわいいオルガン、声の「らん・らん」。ねじが切れると全員がテープストップで止まり、ねじを巻いてまた動き出す。形はくじ（種 6402）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"0時": 3.0, "起きる": 1.5, "舞踏会": 1.5, "くるくる": 1.5, "ウサギの影": 1.5, "ゆっくり踊る": 2.0, "窓の月": 1.5, "ドロップ": 1.5, "ひそひそ1": 1.5,
                                         "舞踏会2": 1.5, "まどろみ": 2.5, "ねじが切れる1": 2.0, "ひそひそ2": 1.5, "ねじが切れる2": 2.0, "ひそひそ3": 1.5, "空が白む": 2.5, "くるくる2": 2.0, "元の棚へ": 2.0},
     swing=0.0, feel="tight", human=0.3)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.32, pan=-0.14)
from cc_fix import fix as _fix; _fix(sys.argv[1])
