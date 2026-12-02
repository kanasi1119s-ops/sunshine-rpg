# CC 04「ぬいぐるみの夜会」（決まりから作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（8分の12）。付点4分＝138・ト長調。約4分28秒。
# 2026-12-02 人間「全部、コアキュート決まりから作り直そう。kawaiifutureベース主体で。」→ docs/sound/cutecore-rules.md の決まりから作った。
# 拍子: 1小節＝8分音符12こ（付点4分が4つ）。作曲ソフトの拍は4分音符なので、1小節＝6拍・4分＝207 で書く（付点4分＝138）。
# 芯（決まりの1〜6）:
#   1 かわいい × 過激: ねじが切れると、オルゴールがひずんでこわれ（ビットクラッシュ＋グリッチ）、つぶれたドラムが崩れて、テープストップで止まる。
#   2 KFB のドロップ: 3つ割りの半分の速さ（キック1つめ・スネア3つめの付点4分）・7th/9th のスーパーソウ・浅いポンプ・ドロップの前は全員休み。
#   3 動く和音: 3つ割りの刻み（付点4分の中を 8分3つで、ヴァ・ヴァ・ヴァ）。ドロップ2では刻みが 16分に細かくなる。
#   4 声のチョップが旋律の相手: フックで、オルゴールが1つめ・2つめの付点4分をよびかけ → 声の「らん」が3つめ・4つめでこたえる。
#   5 甘い旋律: サビの Cmaj9 → B7 → Em9（Ⅳ→Ⅲ7→Ⅵm）、Cmaj9 → Cm6（Ⅳ→Ⅳm）でふっと夢の色。
#   6 この曲だけ: 「ねじを巻く」＝ 止まったあと、かわいいオルガンの同じ音が 8分 → 16分 と速くなって、また動き出す。
# 形: くじ（form_dice.py --skeleton 8402 262 138 --min-chorus 2）。始まり＝ドラムだけ（2小節を前に足した）／終わり＝始まりと同じ音（ドラムだけの2小節）にもどって、オルゴールの1音。
#   引き直し: ドロップ1のあとに「ねじが切れる」2小節を足し、立ち上げを「ねじを巻く」にした。
# 物語: 夜中の0時、子ども部屋のぬいぐるみたちがこっそり舞踏会を開く。ねじが切れて止まり、巻いてまた踊り、夜明け前に元の棚へもどる。
from cc3_lib import *
VOCAL = False

S = Song("99", "nuigurumi", "ぬいぐるみの夜会（仮）", "The Plush Soiree", 207, 6, "G", "major", "キュートコア × Kawaii future bass（8分の12・インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Cmaj9", "B7", "Em9", "Dsus4", "Cmaj9", "Cm6", "Bm7", "D7sus4"]                 # Ⅳ→Ⅲ7→Ⅵm、Ⅳ→Ⅳm
OTHER = ["Am9", "Abmaj7", "Gmaj9", "F#m7", "Fmaj7", "Em9", "Ebmaj7", "D7sus4"]         # 別の和音: 半音ずつ下がる
HOOK = ["Em9", "Cmaj9", "Am9", "B7"]; A = ["Gmaj9", "Bm7", "Cmaj7#11", "D6"]; NEW = ["Am9", "Bm7", "Cmaj9", "C#m7", "D7sus4", "D7sus4"]
QUIET = ["Em9", "Am9", "D6", "Gmaj9"]; B = ["Em9", "Bm7", "Cmaj9", "Am9", "Ebmaj7", "D7sus4"]
scene("0時の時計", 2, "intro", ["Gmaj9", "Gmaj9"])        # 0 ドラムだけ
scene("舞踏会", 8, "chorus", SABI)                        # 1 サビ 連打→跳ぶ
scene("くるくる", 8, "chorus", OTHER)                     # 2 サビ（別の和音）低い→跳ぶ
scene("ウサギのソロ", 8, "solo", HOOK)                    # 3 ソロ
scene("らんらん", 12, "interlude", HOOK)                  # 4 フック
scene("まどろみ", 8, "break", QUIET)                      # 5 静か 4小節のばす
scene("おどり明かす", 10, "drop", HOOK)                   # 6 ドロップ1
scene("ねじが切れる", 2, "break", ["B7", "B7"])           # 6.5 止まる（足した）
scene("窓の月", 8, "break", QUIET)                        # 7 静か 3小節の句
scene("ねじを巻く", 8, "pre", ["Am9", "Bm7", "Cmaj9", "D7sus4"])   # 8 立ち上げ（ねじまき）
scene("らんらん2", 4, "interlude", HOOK)                  # 9 フック
scene("舞踏会2", 12, "chorus", SABI + SABI[:4])           # 10 サビ 休みからのばす
scene("クマの影", 12, "bridge", B + B)                    # 11 B 2小節の句
scene("ひそひそ", 8, "verse", A)                          # 12 A 下りてくる
scene("舞踏会3", 12, "chorus", SABI + SABI[:4])           # 13 サビ 連打→跳ぶ
scene("らんらん3", 4, "interlude", HOOK)                  # 14 フック
scene("空が白む", 12, "verse", NEW + NEW)                 # 15 新しい歌 3小節の句
scene("くるくる2", 8, "chorus", OTHER)                    # 16 サビ（別の和音）低い→跳ぶ
scene("最後のワルツ", 9, "drop", HOOK + HOOK + ["D7sus4"])   # 17 ドロップ2（刻みが16分に）
scene("元の棚へ", 3, "outro", ["Gmaj9", "Gmaj9", "Gmaj9"]) # 18 始まりと同じドラム → オルゴールの1音
SCL = {7, 9, 11, 0, 2, 4, 6}; BT = 6; NS = 24
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_pluck, rack_bass
BOX = S.track("オルゴール（旋律・主役）", "lead", patch="kfbMusicBox", volume=0.08, mono=True, pan=0.04, reverb=0.26, fx=[LP(6000), {"type": "delay", "beats": 1.5, "mix": 0.14, "feedback": 0.22}])
BOXC = S.track("こわれたオルゴール（ひずみ・ビットクラッシュ）", "lead", patch="kfbMusicBox", volume=0.05, mono=True, pan=-0.1, reverb=0.18,
               fx=[{"type": "bitcrusher", "bits": 5}, {"type": "tubescreamer", "gain": 16}, LP(5200)])
ORG = S.track("かわいいオルガン（ねじまき）", "lead", patch="kfbCharmOrgan", volume=0.042, mono=True, pan=-0.22, reverb=0.2, fx=[LP(5200)])
PIRO = S.track("3つ割りのかけ上がり（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.036, mono=True, pan=0.24, reverb=0.18, fx=rack_pluck(1.5) + [LP(5600)])
SAW = [S.track(f"3つ割りで刻むスーパーソウ{i + 1}", "lead", patch="kfbSupersaw", volume=0.021, pan=0.0, reverb=0.14, duck=DUCK, fx=rack_supersaw(180, 4400)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
FMB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.034, pan=0, duck=0.3, fx=rack_bass() + [LP(2400)])
CK, CS = crush_tracks(S)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FX1 = FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.3); FX2 = FXT("効果音2（きらめき・グリッチ・ぴょん）", 0.038, -0.12, 0.26)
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
def lr(b, lo=31): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def chg(b): return b == 0 or S.chords[b] != S.chords[b - 1]
G3 = ["x-.x-.x-.x-.x-.x-.x-.x-.", "x---.x-.x-.x---.x-.x-.x-", "x-.x-.x-----x-.x-.x-----", "x-----x-.x-.x-----x-.x-."]   # 3つ割りの刻み（ヴァ・ヴァ・ヴァ）
G16 = "x.xx.xx.xx.xx.xx.xx.xx.x"                                                                                   # ドロップ2: 細かく
def saw(b, pat=None, k=0, lo=60):
    v = wide9(S.chords[b].split("|")[0], lo, len(SAW)); pat = pat or G3[k % 4]
    for j, t in enumerate(SAW):
        s = g(pat, lambda i, j=j: v[j]).split()
        if chg(b):
            for q, tok in enumerate(s):
                if not tok.startswith("R"): s[q] = tok + "/"; break
        t.bar(b, " ".join(s))
BP = [("x-----..x-----x-----x---", [0, 12, 7, 10]), ("x-----x-----..x---x-----", [0, 7, 12, 5]), ("x---..x-----x-----..x---", [0, 12, 10, 7]), ("x-----x-----x-----x-..x-", [0, 12, 7, 5, 7])]
def bass(b, long=False):
    if long: SUB.bar(b, g("x" + "-" * 23, lambda i: lr(b))); return
    p_, iv = BP[(b + b // 3) % 4]; SUB.bar(b, g("x-----------x-----------", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, g(p_, f))
def climb(b, at=3.0, k=0):
    ts = tones(b, 72, 96); st = k % max(1, len(ts) - 6); seq = ts[st:st + 6]
    PIRO.bar(b, f"R:{at:g} " + " ".join(f"{N(m)}:0.25" for m in seq[:-1]) + f" {N(seq[-1])}:{BT - at - 1.25:g}")
def wind(b, step=0):                                        # ねじまき: オルガンの同じ音が 8分 → 16分 と速くなる（5度上が混ざる）
    r = 72 + (lr(b) % 12)
    ORG.bar(b, " ".join([f"{N(r)}:0.5"] * 12) if step == 0 else " ".join(f"{N(r + (0 if q % 6 else 7))}:0.25" for q in range(24)))

THEME = ["E6:1 D6:0.5 B5:1 G5:0.5 C6:1.5 B5:0.5 D6:1", "D#6:1 F#6:0.5 B5:1.5 R:1 A5:0.5 B5:0.5 D#6:1",
         "G5:1 B5:0.5 F#6:1.5 E6:1 D6:0.5 B5:1.5", "A5:3 R:1.5 G5:0.5 A5:0.5 D6:0.5",
         "E6:1 G6:0.5 E6:1 D6:0.5 C6:1.5 B5:0.5 G5:1", "Eb6:1 C6:0.5 A5:1.5 G5:1 A5:0.5 C6:1.5",
         "D6:1 F#6:0.5 A5:1 B5:0.5 D6:1.5 F#5:0.5 A5:1", "G5:3 R:3"]
def theme(b, k, tr=None): (tr or BOX).bar(b, THEME[k % 8])
def ph(b, pat, steps, lo=67, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 6)
    (tr or BOX).bar(b, g(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91)))
ST = {   # 24マス（8分＝2マス）
 "跳ぶ": [("x---x-x-----x-x-x-------", "-3 -2 3 2 1"), ("....x-x-x-x-x-----------", "0 1 2 4"), ("x---x-x-----x-x-x-------", "-2 -1 4 3 2"), ("x-----------x-----......", "2 1")],
 "連打": [("x-x-x-x-x-------........", "1 1 1 1 5"), ("x-----x-x-x-------......", "4 3 2 1"), ("x-x-x-x-x-------........", "0 0 0 0 4"), ("x-----------x-----......", "3 2")],
 "長い": [("x-x-x-------------------", "0 1 2"), ("x-----------------------", "2"), ("......x-x-x-------------", "3 2 4"), ("x-----------------......", "3")],
 "3小節": [("x---x-x-----x-x-x-------", "0 1 2 1 2 4"), ("x-x-x-x-----x-----------", "3 2 1 0 1"), ("x-----------------......", "1")],
 "休み": [("......x-x-x-x-----------", "0 1 2 4"), ("......x-x-x-------------", "3 2 1"), ("......x-x-x-x-----------", "1 2 3 5"), ("......x-----------------", "4")],
 "2小節": [("x---x-x-----x---x-x-----", "0 1 2 3 2 1"), ("x-----------x-----......", "2 1")],
 "下りる": [("x-x-x-x-x-x-x-----------", "6 5 4 3 2 1 0"), ("x-----x-x-x-------......", "3 2 1 0"), ("x-x-x-x-x-x-x-----------", "5 4 3 2 1 0 -1"), ("x-----------x-----......", "1 0")],
}
def line(b, kind, i, off=0, tr=None): pat, st = ST[kind][i % len(ST[kind])]; ph(b, pat, st, 67, off, tr)
def call(b, i):                                            # よびかけ（オルゴール 付点4分×2）→ こたえ（声の「らん」付点4分×2）
    ts = tones(b, 71, 88); j = i % max(1, len(ts) - 3)
    BOX.bar(b, f"{N(ts[j + 2])}:1 {N(ts[j + 1])}:0.5 {N(ts[j + 3])}:1.5 R:3")
    vs = tones(b, 64, 79); CH[b] = f"R:3 {N(vs[-1])}:0.5:ら {N(vs[-2])}:0.5:ら {N(vs[-1])}:0.5:ら {N(vs[-3])}:1.5:らん"

# 3つ割りのドラム（24マス）
DK = ["x...........x...........", "x.......x...x...........", "x...........x.......x...", "x.....x.....x..........."]
HALF_S = ["............X...........", "............X.....o.....", "......o.....X...........", "............X.......o..."]
DH = ["x...x...x...x...x...x...", "x.x.x.x.x.x.x.x.x.x.x.x.", "x...x.x.x...x...x.x.x...", "x...x...x.x.x...x...x.x."]
def half3(b, k, cr=False): D.set(b, DK[k % 4], HALF_S[k % 4], DH[k % 4]); D.cym(b, "C2:6") if cr else None      # KFB の半分の速さ（3つ割り）
def four3(b, k=0, cr=False): D.set(b, "x.....x.....x.....x.....", ("......X...........X.....", "......X.....o.....X.....")[k % 2], "..x.....x.....x.....x..."); D.cym(b, "C2:6") if cr else None
def soft(b, cr=False): D.set(b, "x...........x...........", "............o...........", "x.....x.....x.....x....."); D.cym(b, "C2:6") if cr else None
def crumble(b): D.K[b] = D.K[b][:12] + "x..x..x.x..."; D.S[b] = D.S[b][:12] + "oXoXXoXXoXXX"; D.H[b] = D.H[b][:12] + "." * 12
INTRO_K, INTRO_S, INTRO_H = "x.....x.....x.....x.....", "......o...........o.....", "x.x.x.x.x.x.x.x.x.x.x.x."   # 0時の時計（始まりと終わりで同じ）
def broken(b, i):                                          # ねじが切れる: オルゴールがこわれ（グリッチ＋ビットクラッシュ）→ テープストップで全部止まる
    if i == 0:
        BOXC.bar(b, glitch("D6", 3, (4, 4, 8)) + " " + tape_stop("D6", 3, 12)); BOX.bar(b, "R:6")
        CK.bar(b, lane16("x..x..x.x..xx.x.x.......", 6)); CS.bar(b, lane16("..xx.xxx.xxxxxxx........", 6)); D.set(b, "." * NS, "." * NS, "." * NS)
        SUB.bar(b, tape_stop(N(lr(b)), 4, 7) + " R:2"); fx(b, 0, "glitch", 1, True); fx(b, 3, "down", 3)
        for t in SAW: t.bar(b, g("x-.x-.x-.x-.x-----......", lambda q, t=t: wide9(S.chords[b], 60, 5)[SAW.index(t)]))
    else:
        for t in SAW: t.bar(b, "R:6")
        D.set(b, "." * NS, "." * NS, "." * NS); wind(b, 0); CH[b] = "R:4.5 F#4:1.5:ん"

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "0時の時計":                                     # 始まり: ドラムだけ（時計のように）
        D.set(b, INTRO_K, INTRO_S, INTRO_H)
        if i == 1: fx(b, 4.5, "up", 1.5)
    elif n in ("舞踏会", "舞踏会2", "舞踏会3"):                # サビ: 3つ割りの4つ打ち、刻む和音、オルゴールの芯の旋律
        four3(b, i, cr=i % 4 == 0); bass(b); saw(b, k=i)
        kd = {"舞踏会": "連打", "舞踏会2": "休み", "舞踏会3": "連打"}[n]
        theme(b, i) if i < 8 else line(b, kd, i, off=2)
        if i % 4 == 3: climb(b, 3.0, i)
        if i == 0: fx(b, 0, "impact", 2)
        if last: crumble(b); fx(b, 4.5, "glitch", 1.5, True)
    elif n in ("くるくる", "くるくる2"):                       # サビ（別の和音）: オルガンがくるくる回る
        four3(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, k=i + 2); line(b, "跳ぶ", i, off=2)
        ts = tones(b, 67, 88); ORG.bar(b, " ".join(f"{N(ts[(q + i) % len(ts)])}:0.5" for q in range(12)))
        if last: crumble(b)
    elif n == "ウサギのソロ":                                 # ソロ: オルゴールが細かく、声がこたえる
        half3(b, i, cr=i % 4 == 0); bass(b); saw(b, "x-----x-----x-----x-----")
        ts = tones(b, 67, 91); j = (i * 2) % max(1, len(ts) - 6)
        BOX.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4)[q]])}:0.5" for q in range(6)) + f" {N(ts[j + 4])}:3")
        if i % 2 == 1: CH[b] = "R:3.5 " + f"{N(ts[j + 4] - 12)}:0.5:ら {N(ts[j + 3] - 12)}:2:らん"
        if last: crumble(b)
    elif n in ("らんらん", "らんらん2", "らんらん3"):           # フック: KFB の半分の速さ（3つ割り）、よびかけ↔こたえ
        half3(b, i, cr=i % 4 == 0); bass(b); saw(b, k=i + 1); call(b, i)
        if i % 4 == 3: climb(b, 3.0, i)
        if last: crumble(b)
    elif n in ("まどろみ", "窓の月"):                          # 静か: やわらかいドラム、和音はのばす
        soft(b, cr=i == 0); bass(b, long=True); saw(b, "x" + "-" * 23, lo=56); line(b, "長い" if n == "まどろみ" else "3小節", i, off=-1)
        if i % 4 == 3: fx(b, 3, "kira", 1, True)
        if last and n == "まどろみ": fx(b, 3, "up", 3)
    elif n in ("おどり明かす", "最後のワルツ"):                # ドロップ: 半分の速さ、刻む和音（ドロップ2は16分）、声の「らん」の連打
        half3(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, G16 if n == "最後のワルツ" else None, k=i)
        ts = tones(b, 67, 79)
        CH[b] = (stutter_chop(N(ts[-1]), "ら", 3, 0.5, (N(ts[-2]), 1.5, "らん")) + " R:3") if i % 2 == 0 else f"R:3 {N(ts[0])}:0.5:ら {N(ts[1])}:0.5:ら {N(ts[-1])}:2:らん"
        if i % 2 == 1: climb(b, 0.0, i)
        if n == "最後のワルツ" and i >= 4: theme(b, i - 4, BOX)
        if i == 0: fx(b, 0, "impact", 2); fx(b, 0, "subdrop", 2)
        if i % 4 == 3: CS.bar(b, "R:5.5 x:0.25 x:0.25")
        if last: crumble(b)
    elif n == "ねじが切れる":
        broken(b, i)
    elif n == "ねじを巻く":                                    # 立ち上げ: ねじまきが速くなり、スネアが詰まる。最後の1拍は全員休み
        bass(b); wind(b, 0 if i < L // 2 else 1); saw(b, "x-----x-----x-----x-----" if i < L // 2 else G16)
        D.set(b, "x.....x.....x.....x.....", ("......x...........x.....", "x.....x.....x.....x.....", "x..x..x..x..x..x..x..x..", "xxxxxxxxxxxxxxxxxx......")[min(3, i * 4 // L)], "." * NS)
        if i == L - 3: fx(b, 0, "up", 6)
        if last: SUB.bar(b, g("x-----------------......", lambda q: lr(b))); [t.bar(b, g("x-.x-.x-.x-.x-.x-.......", lambda q, t=t: wide9(S.chords[b], 60, 5)[SAW.index(t)])) for t in SAW]
    elif n == "クマの影":                                      # B: 2小節の句。影がのびる（低いオルガン）
        soft(b, cr=i == 0) if i < 6 else half3(b, i); bass(b); line(b, "2小節", i, off=1); saw(b, "x-----------x-----------", lo=58)
        if i % 4 == 2: ORG.bar(b, g("x-----------x-----------", lambda q: tones(b, 60, 72)[0]))
        if last: crumble(b); fx(b, 4.5, "kyu", 1.5, True)
    elif n == "ひそひそ":                                      # A: ひそひそ話（下りてくる句）
        four3(b, i, cr=i == 0); bass(b); line(b, "下りる", i, off=0)
        if i % 2 == 1: ORG.bar(b, g("......x-x-x-......x-x---", lambda q: tones(b, 72, 88)[(q // 2) % 3]))
        if last: crumble(b)
    elif n == "空が白む":                                      # 新しい歌: 3小節の句。夜明け前
        half3(b, i, cr=i % 6 == 0); bass(b); line(b, "3小節", i, off=1); saw(b, "x-----------x-----------", lo=58) if i % 2 == 0 else None
        if i % 3 == 2: fx(b, 3, "kira", 1, True)
        if last: crumble(b); fx(b, 3, "up", 3)
    elif n == "元の棚へ":                                      # 終わり: 始まりと同じ「0時の時計」のドラム → オルゴールの1音
        if i < 2: D.set(b, INTRO_K, INTRO_S, INTRO_H)
        else: BOX.bar(b, "G5:3 R:3"); D.set(b, "x" + "." * 23, "." * 24, "." * 24); fx(b, 0, "kira", 1, True); CH[b] = "R:1.5 D5:1.5:らん R:3"
for (b, two), hits in FXH.items():
    out, t = [], 0.0
    for at, name, L_ in sorted(hits):
        if at < t - 1e-6: continue
        if at - t > 1e-6: out.append(f"R:{at - t:g}")
        L_ = min(L_, BT - at); out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
    if BT - t > 1e-6: out.append(f"R:{BT - t:g}")
    (FX2 if two else FX1).bar(b, " ".join(out))
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（8分の12・付点4分＝138・ト長調・約4分28秒）。夜中の0時、ぬいぐるみたちの舞踏会の物語。"
          "オルゴールの旋律、3つ割りで刻むスーパーソウ（浅いポンプ）、声の「らん」がオルゴールにこたえる。ねじが切れるとオルゴールがひずんでこわれ、"
          "つぶれたドラムが崩れてテープストップで止まる。オルガンのねじまきでまた動き出す。ドラムだけで始まり、同じドラムにもどってオルゴールの1音で終わる。形はくじ（種 8402）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"0時の時計": 12.0, "舞踏会": 1.5, "くるくる": 1.5, "ウサギのソロ": 1.5, "らんらん": 1.5, "まどろみ": 2.3, "おどり明かす": 1.5, "ねじが切れる": 1.8,
                                         "窓の月": 2.3, "ねじを巻く": 1.6, "らんらん2": 1.5, "舞踏会2": 1.5, "クマの影": 1.6, "ひそひそ": 1.5, "舞踏会3": 1.5, "らんらん3": 1.5,
                                         "空が白む": 1.6, "くるくる2": 1.5, "最後のワルツ": 1.5, "元の棚へ": 8.0},
     swing=0.0, feel="tight", human=0.3)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.14)
from cc_fix import fix as _fix; _fix(sys.argv[1])
