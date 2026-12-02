# CC 07「キャンディの歯車」（3回め・下書きの音が土台・仮）— インスト（声なし）。キュートコア × Kawaii future bass（4分の7＝2・2・3 で回る）。150・変ロ長調。約4分31秒。
# 2026-12-02 人間「もう一度1から作り直しましょう。参考の音に下書きを使いましょう。」→「音色と鳴らし方を土台に」／「ボカロは入れないで」。土台は cc4_lib.py。
# 拍子: 1小節＝4分音符7つ（2＋2＋3）。16分のマスは1小節 28マス。
# 主役: 矩形波の点滅（下書きの高い音の16分の連打）＝ 歯車の歯。旋律はまるい音のシンセ。その曲だけの音: 歯車の「カチン」（グリッチ）。
# 芯: かわいい × 過激＝ 欠けた歯（7拍め）で毎回グリッチ＋つぶれたスネア。最後は歯車がこわれて（ブレイクコアの爆発）、テンポが落ちて止まる。
#     KFB のドロップ＝ 4分の7の半分の速さ（キック1拍め・スネア5拍め）、DX の切り和音を 2・2・3 で、うすいスーパーソウ、浅いポンプ。
#     フックは Cm9 → Bm7 → Bbm9 → F7sus4（半音下り）。こたえる音＝ FM の電子ピアノが、まるいシンセにこたえる（2＋2拍 → 3拍）。
# 形: くじ（form_dice.py --skeleton 10705 262 150 --min-chorus 2）を 4分の7 の小節に直した（×4/7）。
#   始まり＝和音を1回鳴らして、すぐ旋律（1小節を前に足した）／終わり＝こわれて、テンポが落ちて止まる（くじは「始まりと同じ音」だが CC04 と同じ）。
# 物語: 夜のお菓子工場。飴でできた時計の歯車が回る。でも歯が1本欠けていて、1周ごとに「カチン」とつまずく。最後はこわれて止まる。
from cc4_lib import *
VOCAL = False

S = Song("99", "haguruma", "キャンディの歯車（仮）", "Candy Gears", 150, 7, "Bb", "major", "キュートコア × Kawaii future bass（4分の7・下書きの音・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.22; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Ebmaj9", "D7", "Gm9", "Bb7", "Ebmaj9", "Ebm6", "Dm7", "G7"]
HOOK = ["Cm9", "Bm7", "Bbm9", "F7sus4"]; A = ["Bbmaj9", "Gm9", "Ebmaj7#11", "F6"]; QUIET = ["Ebmaj9", "Dm7", "Gm9", "F6"]
scene("始業ベル", 1, "intro", ["F7sus4"])                  # 和音を1回 → すぐ旋律
scene("歯車のフック", 5, "interlude", HOOK)                # 1 フック
scene("工場のひみつ", 6, "verse", A)                       # 2 A 下りてくる
scene("ぜんまい", 5, "pre", ["Cm9", "Dm7", "Ebmaj9", "F6", "F7sus4"])   # 3 立ち上げ
scene("カチン", 5, "drop", HOOK)                           # 4 ドロップ1
scene("ひそひそ", 5, "verse", A)                           # 5 早口 4小節のばす
scene("ゆっくり回る", 7, "chorus", SABI)                   # 6 サビ（半分）5小節の句
scene("ベルトコンベア", 9, "verse", A)                     # 7 A まん中から
scene("カチン2", 7, "drop", HOOK)                          # 8 ドロップ2
scene("飴の歯車", 5, "chorus", SABI)                       # 9 サビ まん中から（芯の旋律）
scene("ひそひそ2", 5, "verse", A)                          # 10 早口 低い→跳ぶ
scene("夜の作業場", 5, "verse", A)                         # 11 A 2小節の句
scene("ゆっくり回る2", 9, "chorus", SABI)                  # 12 サビ（半分）低い→跳ぶ
scene("カチン3", 5, "drop", HOOK)                          # 13 ドロップ3
scene("飴の歯車2", 5, "chorus", SABI)                      # 14 サビ 食って入る
scene("にせ", 3, "pre", ["Cm9", "Dm7", "F7sus4"])           # 15 にせの立ち上げ
scene("冷えるまで", 5, "verse", A)                         # 16 A 4小節のばす
scene("こわれる", 5, "break", QUIET[:3] + ["F7sus4", "Bbmaj9"])   # 17 静か まん中から → こわれて止まる
SCL = {10, 0, 2, 3, 5, 7, 9}; BT = 7; NS = 28
D = S.drumkit(); LY = Lyrics(S)
BS = Base(S, use=("epr", "epl", "cut", "lead", "blink", "pad", "bass", "saw"))
ANS = answer_track(S, "こたえる音（FM の電子ピアノ）", "surgeKeysFmEPiano135", 0.055, -0.22, 0.22, [LP(5600), DL(0.5, 0.12, 0.2)])
CK, CS = crush_tracks(S, 0.09, 0.085)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FX1 = FXT("効果音1（上がる・当たる・下がる）", 0.045, 0.1, 0.3); FX2 = FXT("効果音2（カチン・きらめき・ぴょん）", 0.04, -0.15, 0.26)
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
def cut(b, pat, c=70): v = sorted(voice(S.chords[b], c, 3)); [t.bar(b, g(pat, lambda i, j=j: v[j])) for j, t in enumerate(BS.CUT)]
def saw(b, pat="x-------x-------x-----------"): v = wide9(S.chords[b], 60, 5); [t.bar(b, g(pat, lambda i, j=j: v[j])) for j, t in enumerate(BS.SAW)]
def pad(b): v = sorted(voice(S.chords[b], 64, 3)); [t.bar(b, g("x" + "-" * 27, lambda i, j=j: v[j])) for j, t in enumerate(BS.PAD)]
def lh(b, k=0):
    r = lr(b, 40); v = sorted(voice(S.chords[b], 55, 2))
    BS.EPL[0].bar(b, (f"{N(r)}:1 {N(r + 7)}:1 {N(v[0])}:1 {N(v[1])}:1 {N(r)}:1.5 {N(r + 7)}:1.5", f"{N(r)}:2 {N(v[1])}:2 {N(r)}:1 {N(r + 7)}:1 {N(v[0])}:1")[k % 2])
def sub(b, pat="x" + "-" * 27): r = low_root(S.chords[b], 28); BS.SUB.bar(b, g(pat, lambda i: r))
BW = [("x---x-x-x---x---x-x---x-----", [0, 7, 12, 10, 7, 0, 5]), ("x-------x---x---x-----x-x---", [0, 12, 7, 0, 10, 12]), ("x---x---x-x-----x---x---x---", [0, 7, 5, 7, 0, 12, 10]), ("x-x-----x-------x-x-x-------", [0, 0, 12, 7, 5, 7])]
def bass(b, k):                                           # この曲のベース（2・2・3 を歩く）
    p_, iv = BW[k % 4]; c = [0]
    def f(i): v = lr(b, 29) + 12 + iv[c[0] % len(iv)]; c[0] += 1; return v
    BS.BASS.bar(b, g(p_, f))
def teeth(b, k=0):                                        # 欠けた歯: 点滅が6拍だけ刻み、7拍めは歯がない → カチン
    ts = tones(b, 79, 94); BS.BLINK.bar(b, " ".join(f"{N(ts[(k + q) % len(ts)])}:0.25 {N(ts[(k + q) % len(ts)])}:0.25 R:0.5" for q in range(6)) + " R:1")
    fx(b, 6.0, "glitch", 0.5, True); CS.bar(b, "R:6 x:0.125 x:0.125 R:0.75")
THEME = ["G5:0.5 Bb5:0.5 D6:1 F6:0.5 Eb6:0.5 R:0.5 D6:0.5 Bb5:1.5 R:1.5", "F#5:0.5 A5:0.5 C6:1 D6:0.5 C6:0.5 R:0.5 A5:0.5 F#5:2 R:1",
         "Bb5:0.5 D6:0.5 F6:1 A6:0.5 G6:0.5 R:0.5 F6:0.5 D6:1.5 R:1.5", "Ab6:1 F6:1 D6:1 Bb5:3 R:1",
         "Bb5:0.5 G5:0.5 Eb5:1 F5:0.5 G5:0.5 R:0.5 Bb5:0.5 D6:1.5 R:1.5", "Gb5:0.5 Bb5:0.5 C6:1 Eb6:0.5 C6:0.5 R:0.5 Bb5:0.5 Gb5:2 R:1",
         "F5:0.5 A5:0.5 C6:1 D6:0.5 F6:0.5 R:0.5 A5:0.5 F5:1.5 R:1.5", "B5:1 D6:1 F6:1 G6:3 R:1"]
def theme(b, k): BS.LEAD.bar(b, THEME[k % 8])
def ph(b, pat, steps_, lo=67, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 6)
    BS.LEAD.bar(b, g(pat, lambda i: max(62, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91))))
ST = {   # 28マス（16分）。2・2・3 の切れ目に句を合わせる
 "下りる": [("x.x.x.x.x.x.x---....x.x.x---", "7 6 5 4 3 2 1 2 1 0"), ("x---x.x.x-------", "4 3 2 1")],
 "長い": [("x.x.x-----------------------", "0 1 2"), ("x---------------------------", "2"), ("............x.x.x-----------", "3 2 4"), ("x-------------------", "3")],
 "5小節": [("x.x.x---x.......x-----------", "0 1 2 4 3"), ("..x.x.x-x-------", "3 2 1 0"), ("x-------x-------", "1 0"), ("..x.x.x.x---x---", "2 3 4 5 4"), ("x-------------------", "3")],
 "まん中": [("................x.x.x-------", "0 1 2"), ("x---------------x.x.x-------", "3 2 1 2"), ("................x.x.x.x-----", "1 2 4 3"), ("x-------------------", "3")],
 "跳ぶ": [("x.x.............x-x-x-------", "-3 -2 3 2 1"), ("....x.x.x.x-----------", "0 1 2 4")],
 "2小節": [("x...x.x.x.......x.x.x-------", "0 1 2 3 2 1 2"), ("x-------------------", "1")],
 "食う": [("x---x.x.x-----------..x-----", "2 1 0 1 2"), ("--..x.x.x-------------", "2 1 0")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 67, off)
def call(b, i):                                           # よびかけ（まるいシンセ 2＋2拍）→ こたえ（FM の電子ピアノ 3拍）
    ts = tones(b, 70, 89); j = i % max(1, len(ts) - 4)
    BS.LEAD.bar(b, f"{N(ts[j + 3])}:0.5 {N(ts[j + 2])}:0.5 {N(ts[j])}:1 {N(ts[j + 1])}:0.5 {N(ts[j + 4])}:1.5 R:3")
    vs = tones(b, 67, 84); CH[b] = f"R:4 {N(vs[-1])}:0.5 {N(vs[-2])}:0.5 {N(vs[-1])}:0.5 {N(vs[-3])}:1.5" if i % 2 == 0 else f"R:4.5 {N(vs[-2])}:1 {N(vs[-1])}:1.5"

F7 = [("x...x...x...x...x...x...x...", "....X.......X.......X.......", "..x...x...x...x...x...x...x."), ("x...x...x...x...x...x...x.x.", "....X..o....X.......X...o...", "..x...x.x.x...x...x...x...x.")]
HALF7 = [("x.......x.......x...........", "................X...........", "x.x.x.x.x.x.x.x.x.x.x.x.x.x."), ("x.....x.........x.....x.....", "................X.......o...", "x.x.x.xxx.x.x.x.x.x.x.xxx.x.")]
BNC7 = [("x.....x...x.....x.....x.....", "....X.......X.......X...o...", "x.x.x.x.x.x.x.x.x.x.x.x.x.x."), ("x.....x.x.......x...x.......", "....X..o....X.......X.....o.", "x.x.xxx.x.x.x.x.x.x.x.x.xxx.")]
def drum(b, kind, k, cr=False): D.set(b, *{"four": F7, "half": HALF7, "bnc": BNC7}[kind][k % 2]); D.cym(b, "C2:7") if cr else None
def soft(b, cr=False): D.set(b, "x...........x...............", "............o...............", "x...x...x...x...x...x...x..."); D.cym(b, "C2:7") if cr else None
def crumble(b, k=0):
    D.K[b] = D.K[b][:16] + "." * 12; D.S[b] = D.S[b][:16] + "." * 12; D.H[b] = D.H[b][:16] + "." * 12
    CK.bar(b, "R:4 " + lane16(("x..x..x.x...", "x.x...xx..x.")[k % 2], 3)); CS.bar(b, "R:4 " + lane16(("..xx.xxx.xxx", "xx.x.xx.xxxx")[k % 2], 3))
P7 = ["x.......x.......x...........", "x.......x.......x.......x...", "x.......x...x.x.x...........", "x...x.x.x.......x.....x.x..."]

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "始業ベル":                                      # 始まり: 和音を1回 → すぐ旋律が回りはじめる
        cut(b, "x" + "-" * 27); sub(b, "x-------" + "." * 20); D.set(b, "X" + "." * 27, "X" + "." * 27, "." * NS); D.cym(b, "C2:7")
        BS.LEAD.bar(b, "R:3 F5:0.5 G5:0.5 Bb5:0.5 D6:0.5 F6:1"); fx(b, 0, "impact", 1)
    elif n in ("歯車のフック",):                              # フック: 点滅の歯車と、まるいシンセ↔電子ピアノのかけ合い
        drum(b, "bnc", i, cr=i == 0); bass(b, i); sub(b, "x---------------x-----------"); lh(b, i); teeth(b, i); call(b, i)
        if last: crumble(b, i)
    elif n in ("カチン", "カチン2", "カチン3"):                # ドロップ（KFB）: 半分の速さ、2・2・3 の切り和音、うすいスーパーソウ、歯車
        drum(b, "half", i, cr=i % 4 == 0); bass(b, i + 1); sub(b, "x-------x-------x-----------"); saw(b); lh(b, i)
        cut(b, ("x.xx.xx.x.xx.xx.x.xx.x.x.xx." if n == "カチン3" else P7[i % 4].replace("-", ".")))
        teeth(b, i)
        if i % 2 == 1: call(b, i)
        else: BS.dyads(b, "x..x..x.x..x..x.x..x..x.x..x", 64, 84, k=i)
        if i == 0: fx(b, 0, "impact", 2); fx(b, 0, "subdrop", 2)
        if last: crumble(b, i)
    elif n in ("工場のひみつ", "ベルトコンベア", "夜の作業場", "冷えるまで", "ひそひそ", "ひそひそ2"):   # A・早口
        drum(b, "four" if n in ("工場のひみつ", "ベルトコンベア") else "bnc", i, cr=i == 0); bass(b, i); sub(b); lh(b, i)
        line(b, {"工場のひみつ": "下りる", "ベルトコンベア": "まん中", "夜の作業場": "2小節", "冷えるまで": "長い", "ひそひそ": "長い", "ひそひそ2": "跳ぶ"}[n], i)
        teeth(b, i) if i % 2 == 0 else BS.dyads(b, "....x..x........x..x.x......", 64, 84, k=i)
        if last: crumble(b, i); fx(b, 5, "kyu", 1)
    elif n in ("ゆっくり回る", "ゆっくり回る2"):                # サビ（半分）: ドラムは頭と5拍め、電子ピアノの重ね音、まるいシンセ
        D.set(b, "x" + "." * 27, "................o...........", "x...x...x...x...x...x...x..."); sub(b); lh(b, i); pad(b) if i % 2 == 0 else None
        line(b, "5小節" if n == "ゆっくり回る" else "跳ぶ", i, off=1)
        if i % 3 == 2: teeth(b, i)
    elif n in ("飴の歯車", "飴の歯車2"):                       # サビ: 7つ打ち、まるいシンセの芯の旋律、切り和音
        drum(b, "four", i, cr=i % 4 == 0); bass(b, i); sub(b, "x---------------x-----------"); lh(b, i); cut(b, P7[i % 4].replace("-", "."))
        theme(b, i) if n == "飴の歯車" or i < 4 else line(b, "食う", i, off=2)
        if i % 2 == 1: teeth(b, i)
        if i == 0: fx(b, 0, "impact", 2); pad(b)
        if last: crumble(b, i)
    elif n in ("ぜんまい", "にせ"):                             # 立ち上げ（にせはテープストップで落とす）
        sub(b); cut(b, ("x.......x.......x...........", "x...x...x...x...x...x...x...", "x.x.x.x.x.x.x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxxxxxxxxxxxxxx")[min(3, i * 4 // L)])
        D.set(b, "x...x...x...x...x...x...x...", ("x...x...x...x...x...x...x...", "x.x.x.x.x.x.x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxxxxxxxxxxxxxx")[min(2, i * 3 // L)], "." * NS)
        if i == L - 2: fx(b, 0, "up", 7)
        if last and n == "にせ": BS.LEAD.bar(b, tape_stop("D6", 3, 12) + " R:4"); fx(b, 0, "down", 3)
    elif n == "こわれる":                                       # 終わり: 静か → 歯車がこわれる（ブレイクコアの爆発）→ テンポが落ちて止まる
        if i < 2: soft(b, cr=i == 0); sub(b); lh(b, i); pad(b); line(b, "まん中", i, off=-1)
        elif i == 2: burst(CK, CS, D, b, 0, 7); sub(b, "x-..x-..x-..x-..x-..x-..x-.."); glitch_bar(BS.BLINK, "F6", b, 7, (8, 8, 16)); fx(b, 0, "glitch", 1, True)
        elif i == 3: line(b, "2小節", 0, off=0); sub(b); lh(b, i); cut(b, "x" + "-" * 27); soft(b)
        else:
            BS.LEAD.bar(b, "Bb5:3 R:4"); BS.SUB.bar(b, f"{N(lr(b, 28))}:3 R:4"); D.set(b, "x" + "." * 27, "." * NS, "." * NS); D.cym(b, "C2:7")
            for t, m in zip(BS.CUT, sorted(voice("Bbmaj9", 70, 3))): t.bar(b, f"{N(m)}:3 R:4")
            fx(b, 0, "kira", 1, True); CH[b] = "R:1 F5:1 R:1 Bb4:1 R:3"
for (b, two), hits in FXH.items():
    out, t = [], 0.0
    for at, name, L_ in sorted(hits):
        if at < t - 1e-6: continue
        if at - t > 1e-6: out.append(f"R:{at - t:g}")
        L_ = min(L_, BT - at); out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
    if BT - t > 1e-6: out.append(f"R:{BT - t:g}")
    (FX2 if two else FX1).bar(b, " ".join(out))
S.fade_out = 0
S.desc = ("仮: インスト（声なし）。キュートコア × Kawaii future bass（4分の7・150・変ロ長調・約4分31秒）。下書きのままの音（矩形波の点滅・まるい音のシンセ・FM と DX の電子ピアノ・Naked のドラム）が土台。"
          "夜のお菓子工場、歯が1本欠けた飴の歯車の物語。点滅が歯車の歯になり、7拍めは歯がなくグリッチで「カチン」。まるいシンセの旋律に FM の電子ピアノがこたえ、DX の切り和音は 2・2・3。"
          "和音を1回鳴らしてすぐ旋律で始まり、最後は歯車がこわれて、テンポが落ちて止まる。形はくじ（種 10705）")
put_answers(ANS, CH)
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"カチン": 1.25, "カチン2": 1.25, "カチン3": 1.3, "ゆっくり回る": 1.4, "ゆっくり回る2": 1.4, "こわれる": 1.5, "始業ベル": 3.2}, swing=0.1, feel="laidback", human=0.32)
from cc_fix import fix as _fix; _fix(sys.argv[1])
from vt3x_lib import load, save
_js = load(sys.argv[1]); _js["rit"] = {"bar": S.nb - 1, "bars": 2, "to": 0.6}; save(sys.argv[1], _js)
