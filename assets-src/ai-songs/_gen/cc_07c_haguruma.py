# CC 07「キャンディの歯車」（決まりから作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（4分の7＝2・2・3 で回る）。160・変ロ長調。約4分33秒。
# 2026-12-02 人間「全部、コアキュート決まりから作り直そう。kawaiifutureベース主体で。」→ docs/sound/cutecore-rules.md の決まりから作った。
# 拍子: 1小節＝4分音符7つ（2＋2＋3 で回る）。16分のマスは1小節 28マス。
# 芯（決まりの1〜6）:
#   1 かわいい × 過激: 欠けた歯の所で毎回グリッチ。場面の終わりは、つぶれたドラムが細かく崩れる。最後は歯車がこわれて（ブレイクコアの爆発）から、テンポが落ちて止まる。
#   2 KFB のドロップ: 4分の7の半分の速さ（キック1拍め・スネア5拍め＝3のかたまりの頭）・7th/9th のスーパーソウ・浅いポンプ・ドロップの前は全員休み。
#   3 動く和音: 2・2・3 で刻む和音。ドロップ2では刻みが 16分の 2・2・3 に細かくなる。
#   4 声のチョップが旋律の相手: プラックが4拍（2＋2）よびかけ → 声の「か・ち」が3拍（3のかたまり）でこたえる。
#   5 甘い旋律: サビは Gbmaj7（♭Ⅵ）でふっと暗くなり、Ebmaj7#11 → F7sus4 で明るくもどる。
#   6 この曲だけ: 「欠けた歯」＝ 歯車の歯（高いプラックの刻み）は6拍だけ鳴り、7拍めは歯がない → グリッチの「カチン」と声の「ち」。
# 形: くじ（form_dice.py --skeleton 8705 262 160 --min-chorus 2）を、4分の7の小節の長さに直した（小節の数 ×4/7）。
#   始まり＝シンセ（プラック）のソロ（2小節を前に足した）／終わり＝歯車がこわれて、テンポが落ちて止まる（くじは「全員で1打」だが CC10 と同じ）。
#   ノリ: 7つ打ち（4つ打ちの7拍子）と、2・2・3 のブレイクビーツ。
# 物語: 夜のお菓子工場。飴でできた時計の歯車が回る。でも歯が1本欠けていて、1周ごとに「カチン」とつまずく。最後は飴がとけて、こわれて、止まる。
from cc3_lib import *
VOCAL = False

S = Song("99", "haguruma", "キャンディの歯車（仮）", "Candy Gears", 160, 7, "Bb", "major", "キュートコア × Kawaii future bass（4分の7・インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
HOOK = ["Gm9", "Ebmaj9", "Cm9", "F7sus4"]
SABI = ["Ebmaj9", "F6", "Dm7", "Gm9", "Cm9", "Gbmaj7", "Ebmaj7#11", "F7sus4"]           # ♭Ⅵ（Gbmaj7）
OTHER = ["Gm9", "Gbmaj7", "Fm9", "Emaj7", "Ebmaj9", "Dm7", "Dbmaj7", "F7sus4"]
A = ["Bbmaj9", "Dm7", "Ebmaj7#11", "F6"]; NEW = ["Cm9", "Dm7", "Ebmaj9", "Emaj7", "F7sus4"]; QUIET = ["Gm9", "Cm9", "F6", "Bbmaj9"]
B = ["Gm9", "Dm7", "Ebmaj9", "Cm9", "Gbmaj7", "F7sus4"]
scene("試運転", 2, "intro", ["Bbmaj9", "F7sus4"])           # シンセのソロ
scene("工場のひみつ", 3, "verse", A)                         # 1 A たたみかけ
scene("飴の歯車", 9, "chorus", SABI)                         # 2 サビ 5小節の句
scene("にせ", 5, "pre", ["Cm9", "Dm7", "Ebmaj9", "Emaj7", "F7sus4"])   # 3 にせの立ち上げ
scene("砂糖の雨", 5, "verse", NEW)                           # 4 新しい歌 たたみかけ
scene("まわれまわれ", 5, "chorus", OTHER)                    # 5 サビ（別の和音）低い→跳ぶ
scene("ベルトコンベア", 2, "verse", A)                       # 6 A 食って入る
scene("こぼれた飴", 5, "bridge", B)                          # 7 B 下りてくる
scene("カチン", 7, "drop", HOOK)                             # 8 ドロップ1
scene("冷えるまで", 7, "break", QUIET)                       # 9 静か 低い→跳ぶ
scene("まわれまわれ2", 9, "chorus", OTHER)                   # 10 サビ（別の和音）連打→跳ぶ
scene("止まる", 1, "break", ["F7sus4"])                      # 11
scene("工場のひみつ2", 6, "verse", A)                        # 12 早口 たたみかけ
scene("飴の歯車2", 9, "chorus", SABI)                        # 13 サビ 休みからのばす
scene("止まる2", 1, "break", ["F7sus4"])                     # 14
scene("飴の歯車3", 5, "chorus", SABI)                        # 15 サビ 4小節のばす
scene("夜の作業場", 9, "verse", A)                           # 16 A 2小節の句
scene("カチン2", 5, "drop", HOOK)                            # 17 ドロップ2（16分の 2・2・3）
scene("欠けた歯", 6, "bridge", B)                            # 18 B 5小節の句
scene("こわれる", 3, "break", ["Gbmaj7", "F7sus4", "Bbmaj9"])   # 19 早口 2小節の句 → こわれて、テンポが落ちて止まる
SCL = {10, 0, 2, 3, 5, 7, 9}; BT = 7; NS = 28
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_pluck, rack_bass
PL = S.track("ピロピロの矩形波プラック（旋律・主役）", "lead", patch="kfbSquarePluck", volume=0.07, mono=True, pan=0.04, reverb=0.22, fx=rack_pluck(0.75) + [LP(5600)])
TOOTH = S.track("歯車の歯（高いプラックの刻み）", "lead", patch="kfbSquarePluck", volume=0.03, mono=True, pan=0.3, reverb=0.16, fx=[LP(6000), {"type": "delay", "beats": 0.5, "mix": 0.12, "feedback": 0.2}])
SINE = S.track("やわらかい正弦波（のばす句）", "lead", patch="kfbSineLead", volume=0.05, mono=True, pan=-0.12, reverb=0.3, fx=[LP(5000), {"type": "delay", "beats": 1.0, "mix": 0.14, "feedback": 0.22}])
SAW = [S.track(f"2・2・3 で刻むスーパーソウ{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.021, pan=0.0, reverb=0.14, duck=DUCK, fx=rack_supersaw(180, 4200)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
FMB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.032, pan=0, duck=0.3, fx=rack_bass() + [LP(2300)])
CK, CS = crush_tracks(S)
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
P7 = ["x-------x-------x-----------", "x-------x-------x-------x---", "x-------x---..x-x-----------", "x---..x-x-------x-----..x---"]   # 2・2・3 で刻む
P7F = "x.xxx.xxx.xxx.xxx.xxx.xxx.x."                                                                                             # ドロップ2: 16分の 2・2・3
def stab(b, pat=None, k=0, lo=60):
    v = wide9(S.chords[b].split("|")[0], lo, len(SAW)); pat = pat or P7[k % 4]
    for j, t in enumerate(SAW): t.bar(b, g(pat, lambda i, j=j: v[j]))
BP = [("x-------x-------x---..x-----", [0, 12, 7, 10]), ("x-----..x-------x-----x-----", [0, 7, 12, 5]), ("x-------x---..x-x-----..x---", [0, 12, 0, 7, 10]), ("x---..x-x-------x-------x---", [0, 10, 12, 7])]
def bass(b, long=False):
    if long: SUB.bar(b, g("x" + "-" * 27, lambda i: lr(b))); return
    p_, iv = BP[(b + b // 3) % 4]; SUB.bar(b, g("x---------------x-----------", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, g(p_, f))
def teeth(b, k=0, chop=False):                             # 欠けた歯: 6拍だけ刻んで、7拍めは歯がない → カチン
    ts = tones(b, 79, 94); TOOTH.bar(b, " ".join(f"{N(ts[(k + q) % len(ts)])}:0.25 R:0.75" for q in range(6)) + " R:1")
    fx(b, 6.0, "glitch", 0.5, True); CS.bar(b, "R:6 x:0.125 x:0.125 R:0.75")
    if chop: CH[b] = "R:6.25 " + f"{N(ts[k % len(ts)] - 12)}:0.25:ち R:0.5"
def climb(b, at=4.0, k=0, n=7):                            # ピロピロ
    ts = tones(b, 72, 96); st = k % max(1, len(ts) - n); seq = ts[st:st + n]
    PL.bar(b, (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:0.25" for m in seq[:-1]) + f" {N(seq[-1])}:{BT - at - 0.25 * (len(seq) - 1):g}")
def call(b, i):                                            # よびかけ（プラック 2＋2拍）→ こたえ（声の「か・ち」3拍）
    ts = tones(b, 70, 89); j = i % max(1, len(ts) - 4)
    PL.bar(b, f"{N(ts[j + 3])}:0.5 {N(ts[j + 2])}:0.5 {N(ts[j])}:0.5 {N(ts[j + 1])}:0.5 R:0.5 {N(ts[j + 4])}:1.5 R:3")
    vs = tones(b, 64, 79); CH[b] = f"R:4 {N(vs[-1])}:0.5:か {N(vs[-2])}:0.25:ち R:0.25 {N(vs[-1])}:0.5:か {N(vs[-3])}:1.5:ち"

THEME = ["F5:0.5 Bb5:0.5 D6:0.5 C6:0.5 Bb5:1 R:0.5 G5:0.5 A5:0.5 Bb5:0.5 C6:1.5 R:0.5",
         "Eb6:1 D6:0.5 C6:0.5 Bb5:0.5 A5:1 R:0.5 F5:0.5 G5:0.5 A5:2",
         "D6:0.5 F6:0.5 Eb6:0.5 D6:0.5 C6:1 R:0.5 Bb5:0.5 C6:0.5 D6:0.5 G6:1.5",
         "F6:0.5 Eb6:0.5 D6:0.5 C6:0.5 Bb5:3 R:2"]
def theme(b, k, tr=None): (tr or PL).bar(b, THEME[k % 4])
def ph(b, pat, steps, lo=67, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 6)
    (tr or PL).bar(b, g(pat, lambda i: max(62, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91))))
ST = {   # 28マス（16分）。2・2・3 の切れ目に句を合わせる
 "たたみ": [("x.x.x-..x.x.x-..x.x.x-......", "0 1 2 1 2 3 2 3 4"), ("x.x.x-..x.x.x-..x-----------", "2 1 0 1 2 3 2")],
 "5小節": [("x.x.x---x.......x-----------", "0 1 2 4 3"), ("..x.x.x-x-------", "3 2 1 0"), ("x-------x-------", "1 0"), ("..x.x.x.x---x---", "2 3 4 5 4"), ("x-------------------", "3")],
 "跳ぶ": [("x.x.............x-x-x-------", "-3 -2 3 2 1"), ("....x.x.x.x-----------", "0 1 2 4"), ("x.x.............x-x-x-------", "-2 -1 4 3 2"), ("x-------x-------", "2 1")],
 "食う": [("x---x.x.x-----------..x-----", "2 1 0 1 2"), ("--..x.x.x-------------", "2 1 0")],
 "下りる": [("x.x.x.x.x.x.x---....x.x.x---", "7 6 5 4 3 2 1 2 1 0"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x.x.x---....x.x.x---", "6 5 4 3 2 1 0 1 0 -1"), ("x-------x-----------", "1 0")],
 "連打": [("x.x.x.x.x-------x.x.x.x-----", "1 1 1 1 5 0 0 0 4"), ("x---x.x.x-----------", "4 3 2 1")],
 "休み": [("........x.x.x.x-------------", "0 1 2 4"), ("........x.x.x---------------", "3 2 1"), ("........x.x.x.x-------------", "1 2 3 5"), ("........x-------------------", "4")],
 "長い": [("x.x.x-----------------------", "0 1 2"), ("x---------------------------", "2"), ("............x.x.x-----------", "3 2 4"), ("x-------------------", "3")],
 "2小節": [("x...x.x.x.......x.x.x-------", "0 1 2 3 2 1 2"), ("x-------------------", "1")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 67, off, tr)

F7 = [("x...x...x...x...x...x...x...", "....X.......X.......X.......", "..x...x...x...x...x...x...x."),
      ("x...x...x...x...x...x...x...", "....X.......X.....o.X.......", "..x...x...x...x.x.x...x...xx"),
      ("x...x...x...x...x...x...x.x.", "....X..o....X.......X...o...", "..x...x.x.x...x...x...x...x.")]
HALF7 = [("x.......x.......x...........", "................X...........", "x.x.x.x.x.x.x.x.x.x.x.x.x.x."),
         ("x.....x.........x.....x.....", "................X.......o...", "x.x.x.xxx.x.x.x.x.x.x.xxx.x."),
         ("x.........x.....x...........", "........o.......X...........", "x.x.x.x.x.x.xxx.x.x.x.x.x.x.")]
BRK7 = [("x.....x...x.....x.....x.....", "....X.......X.......X...o...", "x.x.x.x.x.x.x.x.x.x.x.x.x.x."), ("x.....x.x.......x...x.......", "....X..o....X.......X.....o.", "x.x.xxx.x.x.x.x.x.x.x.x.xxx.")]
def four7(b, k, cr=False): D.set(b, *F7[k % 3]); D.cym(b, "C2:7") if cr else None
def half7(b, k, cr=False): D.set(b, *HALF7[k % 3]); D.cym(b, "C2:7") if cr else None
def brk7(b, k, cr=False): D.set(b, *BRK7[k % 2]); D.cym(b, "C2:7") if cr else None
def soft(b, cr=False): D.set(b, "x...........x...............", "............o...............", "." * NS); D.R.bar(b, " ".join(["D2:1"] * 7)); D.cym(b, "C2:7") if cr else None
def crumble(b, k=0):                                       # 場面の終わり: 後ろの3拍を、つぶれたドラムで細かく崩す
    D.K[b] = D.K[b][:16] + "." * 12; D.S[b] = D.S[b][:16] + "." * 12; D.H[b] = D.H[b][:16] + "." * 12
    CK.bar(b, "R:4 " + lane16(("x..x..x.x...", "x.x...xx..x.", "xx..x.x...x.")[k % 3], 3)); CS.bar(b, "R:4 " + lane16(("..xx.xxx.xxx", "xx.x.xx.xxxx", ".xxx.xxxxxxx")[k % 3], 3))

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "試運転":                                       # 始まり: シンセ（プラック）のソロ。歯車が回りはじめる
        ts = tones(b, 70, 94); PL.bar(b, " ".join(f"{N(ts[(q * 2 + i) % len(ts)])}:0.25" for q in range(16)) + f" {N(ts[-1])}:3" if i == 0 else
                                     " ".join(f"{N(ts[(len(ts) - 1 - q) % len(ts)])}:0.25" for q in range(12)) + " " + f"{N(ts[2])}:2 R:2")
        if i == 1: fx(b, 6.0, "glitch", 0.5, True); fx(b, 4, "up", 3)
    elif n in ("工場のひみつ", "工場のひみつ2", "ベルトコンベア"):   # A・早口: 7つ打ち、たたみかける句、歯車の歯
        four7(b, i, cr=i == 0); bass(b); line(b, "たたみ" if n != "ベルトコンベア" else "食う", i); teeth(b, i, chop=i % 2 == 1)
        stab(b, "x-------........x-----------", lo=58) if i % 2 == 0 else None
        if last: crumble(b, i); fx(b, 5, "kyu", 1)
    elif n in ("飴の歯車", "飴の歯車2", "飴の歯車3"):          # サビ: 7つ打ち＋2・2・3 の刻み、芯の旋律、よびかけ↔こたえ
        four7(b, i, cr=i % 4 == 0); bass(b); stab(b, k=i)
        kd = {"飴の歯車": "5小節", "飴の歯車2": "休み", "飴の歯車3": "長い"}[n]
        if i < 4 and n != "飴の歯車3": theme(b, i)
        elif i % 2 == 0 and n == "飴の歯車2": call(b, i)
        else: line(b, kd, i, off=2, tr=SINE if kd == "長い" else None)
        if i % 3 == 2: teeth(b, i)
        if i == 0: fx(b, 0, "impact", 2)
        if last: crumble(b, i); fx(b, 4, "up", 3)
    elif n in ("まわれまわれ", "まわれまわれ2"):               # サビ（別の和音）: 半音ずつ下がる、正弦波とプラックのかけ合い
        brk7(b, i, cr=i % 4 == 0); bass(b); stab(b, k=i + 1)
        call(b, i) if i % 2 == 0 else line(b, "跳ぶ" if n == "まわれまわれ" else "連打", i, off=2)
        if i % 2 == 1: climb(b, 4.0, i, 6)
        if last: crumble(b, i)
    elif n == "にせ":                                         # にせの立ち上げ → テープストップで静かへ
        bass(b); stab(b, "x.x.x.x.x.x.x.x.x.x.x.x.x.x." if i < 3 else "x" + "-" * 27)
        if i < 3: D.set(b, "x...x...x...x...x...x...x...", ("x...x...x...x...x...x...x...", "x.x.x.x.x.x.x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxxxxxxxxxxxxxx")[i], "." * NS)
        if i == 1: fx(b, 0, "up", 7)
        if i == 3: PL.bar(b, tape_stop("D6", 2, 12) + " R:5"); fx(b, 0, "down", 4)
    elif n == "砂糖の雨":                                     # 新しい歌: 短い句をたたみかける
        four7(b, i, cr=i == 0); bass(b); stab(b, k=i); line(b, "たたみ", i, off=1); teeth(b, i)
        if last: crumble(b, i)
    elif n in ("カチン", "カチン2"):                           # ドロップ: 半分の速さ、2・2・3 の刻み（ドロップ2は16分）、声の「か・ち」
        half7(b, i, cr=i % 4 == 0); bass(b); stab(b, P7F if n == "カチン2" else "x-------x---..x-x-----..x---"); teeth(b, i)
        ts = tones(b, 67, 79)
        CH[b] = f"{N(ts[-1])}:0.5:か {N(ts[-1])}:0.5:ち {N(ts[-2])}:0.25:か R:0.75 {N(ts[-3])}:1:ち R:4" if i % 2 == 0 else f"R:2 {N(ts[0])}:0.25:か {N(ts[1])}:0.25:か {N(ts[2])}:0.5:ち R:1 {N(ts[-1])}:1:か R:2"
        if i % 2 == 1: climb(b, 0.0, i)
        if i == 0: fx(b, 0, "impact", 2); fx(b, 0, "subdrop", 2)
        if last: crumble(b, i)
    elif n == "冷えるまで":                                   # 静か: ライド、正弦波がのばす
        soft(b, cr=i == 0); bass(b, long=True); stab(b, "x" + "-" * 27, lo=56); line(b, "跳ぶ", i, off=-1, tr=SINE)
        if i % 3 == 2: fx(b, 5, "kira", 1, True)
        if last: fx(b, 4, "up", 3)
    elif n in ("止まる", "止まる2"):                           # 止まる: 全員テープストップ
        for t in SAW: t.bar(b, "R:7")
        PL.bar(b, tape_stop("C6", 3, 12) + " R:4"); SUB.bar(b, tape_stop(N(lr(b)), 3, 7) + " R:4"); fx(b, 0, "down", 3); D.set(b, "x" + "." * 27, "X" + "." * 27, "." * NS)
        CH[b] = "R:4.5 C5:0.5:か R:2"
    elif n == "夜の作業場":                                   # A: 2小節の句、正弦波とプラック
        brk7(b, i, cr=i == 0) if i >= 3 else soft(b, cr=i == 0); bass(b); line(b, "2小節", i, tr=SINE if i % 2 == 0 else None); teeth(b, i, chop=i % 3 == 1)
        if last: crumble(b, i)
    elif n in ("こぼれた飴", "欠けた歯"):                      # B
        brk7(b, i + 1, cr=i == 0); bass(b); line(b, "下りる" if n == "こぼれた飴" else "5小節", i, off=1, tr=SINE); stab(b, "x-------........x-----------", lo=58)
        if last: crumble(b, i); fx(b, 4, "up", 3)
    elif n == "こわれる":                                     # 終わり: 歯車がこわれる（ブレイクコアの爆発）→ テンポが落ちて止まる
        if i == 0:
            burst(CK, CS, D, b, 0, 7); bass(b); glitch_bar(PL, "D6", b, 7, (8, 8, 16)); fx(b, 0, "glitch", 1, True)
            CH[b] = stutter_chop("F5", "か", 8, 0.125, None) + " R:3" + " " + stutter_chop("D5", "ち", 8, 0.125, None) + " R:2"
        elif i == 1:
            line(b, "2小節", 0, off=0); bass(b, long=True); stab(b, "x" + "-" * 27, lo=58); soft(b)
        else:
            PL.bar(b, "Bb5:3 R:4"); SUB.bar(b, f"{N(lr(b))}:3 R:4"); D.set(b, "x" + "." * 27, "." * NS, "." * NS); D.cym(b, "C2:7")
            for t, m in zip(SAW, wide9("Bbmaj9", 60, 5)): t.bar(b, f"{N(m)}:3 R:4")
            CH[b] = "R:1 Bb4:0.5:か R:1 F4:1:ち R:3.5"; fx(b, 0, "kira", 1, True)
for (b, two), hits in FXH.items():
    out, t = [], 0.0
    for at, name, L_ in sorted(hits):
        if at < t - 1e-6: continue
        if at - t > 1e-6: out.append(f"R:{at - t:g}")
        L_ = min(L_, BT - at); out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
    if BT - t > 1e-6: out.append(f"R:{BT - t:g}")
    (FX2 if two else FX1).bar(b, " ".join(out))
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（4分の7・160・変ロ長調・約4分33秒）。夜のお菓子工場、歯が1本欠けた飴の歯車の物語。"
          "ピロピロの矩形波プラックの旋律、2・2・3 で刻むスーパーソウ（浅いポンプ）、声の「か・ち」がプラックにこたえる。7拍めは歯がなく、グリッチで「カチン」。"
          "場面の終わりはつぶれたドラムが崩れ、最後は歯車がこわれてテンポが落ちて止まる。シンセのソロで始まる。形はくじ（種 8705）")
S.fix_avoid(PL); S.fix_avoid(SINE)
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"試運転": 5.5, "工場のひみつ": 1.5, "飴の歯車": 1.5, "にせ": 1.5, "砂糖の雨": 1.5, "まわれまわれ": 1.5, "ベルトコンベア": 1.5, "こぼれた飴": 1.5,
                                         "カチン": 1.5, "冷えるまで": 3.0, "まわれまわれ2": 1.5, "止まる": 1.8, "工場のひみつ2": 1.5, "飴の歯車2": 1.5, "止まる2": 1.8, "飴の歯車3": 1.5,
                                         "夜の作業場": 1.6, "カチン2": 1.5, "欠けた歯": 1.5, "こわれる": 1.8},
     swing=0.0, feel="tight", human=0.3)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.14)
from cc_fix import fix as _fix; _fix(sys.argv[1])
from vt3x_lib import load, save
_js = load(sys.argv[1]); _js["rit"] = {"bar": S.nb - 1, "bars": 2, "to": 0.62}; save(sys.argv[1], _js)   # 終わり: こわれたあと、テンポが落ちて止まる
