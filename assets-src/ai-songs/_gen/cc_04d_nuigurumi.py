# CC 04「ぬいぐるみの夜会」（3回め・下書きの音が土台・仮）— インスト（声なし）。キュートコア × Kawaii future bass（8分の12）。付点4分＝96・ト長調。約4分22秒。
# 2026-12-02 人間「もう一度1から作り直しましょう。参考の音に下書きを使いましょう。」→「音色と鳴らし方を土台に」／「ボカロは入れないで」。土台は cc4_lib.py。
# 拍子: 1小節＝8分音符12こ（付点4分が4つ）。作曲ソフトの拍は4分音符なので、1小節＝6拍・4分＝144 で書く（付点4分＝96）。
# 主役: FM の電子ピアノの右手（下書きの主題の音）。その曲だけの音: オルゴール（こたえる音・最後の1音）。
# 芯: かわいい × 過激＝ ねじが切れると、電子ピアノがひずんでこわれ（ビットクラッシュ＋グリッチ）、つぶれたドラムが崩れて、テープストップで止まる。
#     KFB のドロップ＝ 3つ割りの半分の速さ、DX の電子ピアノの3つ割りの切り和音＋うすいスーパーソウ、浅いポンプ。フックは Am9 → Abm7 → Gm9 → D7sus4（半音下り）。
#     こたえる音＝ 電子ピアノが付点4分2つよびかけ → オルゴールが付点4分2つこたえる。
# 形: くじ（form_dice.py --skeleton 10402 262 144 --min-chorus 2）を 8分の12 の小節に直した（×2/3）。サビが6つあったので、2つを「別の和音」と「半分」に、フック2つをドロップにした。
#   始まり＝ベースだけ（2小節を前に足した）／終わり＝始まりと同じベースの2小節にもどって、オルゴールの1音（くじは「全員で1打」だが、CC10 と同じになる）。
# 物語: 夜中の0時、子ども部屋のぬいぐるみたちがこっそり舞踏会を開く。ねじが切れて止まり、巻いてまた踊り、夜明け前に元の棚へもどる。
from cc4_lib import *
VOCAL = False

S = Song("99", "nuigurumi", "ぬいぐるみの夜会（仮）", "The Plush Soiree", 144, 6, "G", "major", "キュートコア × Kawaii future bass（8分の12・下書きの音・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.22; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Em9", "Cmaj9", "Am9", "D6", "Bm7", "Bbmaj7", "Am9", "D7sus4"]
OTHER = ["Cmaj9", "Cm6", "Gmaj9", "E7", "Am9", "Abmaj7", "Gmaj9", "D7sus4"]
HOOK = ["Am9", "Abm7", "Gm9", "D7sus4"]                                                 # Ⅱm → ♭Ⅱm → Ⅰm → Ⅴ
A = ["Gmaj9", "Em9", "Cmaj7#11", "D6"]; NEW = ["Am9", "Bm7", "Cmaj9", "C#m7", "D7sus4"]; QUIET = ["Cmaj9", "Am9", "Em9", "D6"]
scene("0時", 2, "intro", ["Gmaj9", "Em9"])                 # ベースだけ
scene("舞踏会", 5, "chorus", SABI)                         # 1 サビ たたみかけ
scene("ひそひそ", 5, "verse", A)                           # 2 早口 下りてくる
scene("おどり明かす", 5, "drop", HOOK)                     # 3 フック → ドロップ1
scene("舞踏会2", 8, "chorus", SABI)                        # 4 サビ 4小節のばす
scene("まどろみ", 3, "break", QUIET)                       # 5 静か 連打→跳ぶ
scene("ウサギのソロ", 8, "solo", HOOK)                     # 6 ソロ
scene("ねじが切れる", 2, "break", ["D7sus4", "D7sus4"])    # 7 止まる → こわれる＋ねじまき
scene("くるくる", 11, "chorus", OTHER)                     # 8 サビ（別の和音）4小節のばす
scene("最後のワルツ", 5, "drop", HOOK)                     # 9 フック → ドロップ2
scene("舞踏会3", 11, "chorus", SABI)                       # 10 サビ まん中から
scene("ゆっくり踊る", 11, "chorus", SABI)                  # 11 サビ（半分）4小節のばす
scene("クマの影", 5, "verse", A)                           # 12 A 連打→跳ぶ
scene("窓の月", 5, "break", QUIET)                         # 13 静か 3小節の句
scene("ネコのソロ", 5, "solo", HOOK)                       # 14 ソロ
scene("にせ", 4, "pre", ["Am9", "Bm7", "C#m7", "D7sus4"])  # 15 にせの立ち上げ
scene("空が白む", 5, "verse", NEW)                         # 16 新しい歌 休みからのばす
scene("元の棚へ", 8, "verse", A + A[:2] + ["Gmaj9", "Em9"])   # 17 A 4小節のばす → 始まりと同じベース → オルゴールの1音
SCL = {7, 9, 11, 0, 2, 4, 6}; BT = 6; NS = 24
D = S.drumkit(); LY = Lyrics(S)
BS = Base(S, use=("epr", "epl", "cut", "pad", "bass", "saw"))
EPC = S.track("こわれた電子ピアノ（ビットクラッシュ）", "keys", patch="surgeKeysFmEPiano135", volume=0.05, mono=True, pan=-0.2, reverb=0.16, fx=[{"type": "bitcrusher", "bits": 5}, {"type": "tubescreamer", "gain": 14}, LP(5200)])
BOX = answer_track(S, "オルゴール（こたえる音）", "kfbMusicBox", 0.06, -0.22, 0.3, [LP(6000), DL(0.75, 0.16, 0.24)])
WIND = S.track("ねじまき（矩形波の点滅）", "lead", patch="kfbSquarePluck", volume=0.04, mono=True, pan=0.3, reverb=0.2, fx=[LP(5800)])
CK, CS = crush_tracks(S, 0.09, 0.085)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FX1 = FXT("効果音1（上がる・当たる・下がる）", 0.045, 0.1, 0.3); FX2 = FXT("効果音2（きらめき・グリッチ・ぴょん）", 0.04, -0.15, 0.3)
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
def cut(b, pat, c=70):
    v = sorted(voice(S.chords[b], c, 3)); [t.bar(b, g(pat, lambda i, j=j: v[j])) for j, t in enumerate(BS.CUT)]
def saw(b, pat="x-----------x-----------"):
    v = wide9(S.chords[b], 60, 5); [t.bar(b, g(pat, lambda i, j=j: v[j])) for j, t in enumerate(BS.SAW)]
def pad(b): v = sorted(voice(S.chords[b], 64, 3)); [t.bar(b, g("x" + "-" * 23, lambda i, j=j: v[j])) for j, t in enumerate(BS.PAD)]
def lh(b, k=0):                                            # 左手: 付点4分ごとに 根音 → 5度 → 和音の音 → 5度
    r = lr(b, 40); v = sorted(voice(S.chords[b], 55, 2))
    BS.EPL[0].bar(b, (f"{N(r)}:1.5 {N(r + 7)}:1.5 {N(v[1])}:1.5 {N(r + 7)}:1.5", f"{N(r)}:2.5 {N(r)}:0.5 {N(v[0])}:1.5 {N(v[1])}:1.5")[k % 2])
def sub(b, pat="x" + "-" * 23): r = low_root(S.chords[b], 28); BS.SUB.bar(b, g(pat, lambda i: r))
BW = [("x-----..x-----x---..x---", [0, 7, 12, 10]), ("x---..x-----x-----x-..x-", [0, 12, 7, 5, 7]), ("x-----x---..x-----..x---", [0, 10, 12, 7]), ("x---..x-----..x---x-----", [0, 7, 0, 12])]
def bass(b, k):                                            # この曲のベース（3つ割りにゆれる）
    p_, iv = BW[k % 4]; c = [0]
    def f(i): v = lr(b, 31) + 12 + iv[c[0] % len(iv)]; c[0] += 1; return v
    BS.BASS.bar(b, g(p_, f))
INTRO_B = ["G2:1.5 D3:1 B2:0.5 G2:1.5 A2:1.5", "E2:1.5 B2:1 G2:0.5 E2:1 F#2:0.5 D3:1.5"]          # 始まりと終わりのベースだけの2小節
THEME = ["B5:1 A5:0.5 G5:1 E5:0.5 F#5:1.5 G5:0.5 B5:1", "C6:1 B5:0.5 G5:1.5 R:1 E5:0.5 G5:0.5 B5:1", "A5:1 C6:0.5 B5:1 G5:0.5 E5:1.5 G5:0.5 A5:1", "F#5:3 R:1.5 D5:0.5 F#5:0.5 A5:0.5",
         "B5:1 A5:0.5 F#5:1 D5:0.5 A5:1.5 F#5:0.5 D5:1", "Bb5:1 A5:0.5 F5:1 D5:0.5 F5:1.5 A5:0.5 Bb5:1", "C6:1 B5:0.5 A5:1 G5:0.5 E5:1.5 C5:0.5 E5:1", "G5:3 R:3"]
def theme(b, k): BS.EPR[0].bar(b, THEME[k % 8])
def ph(b, pat, steps_, lo=64, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 6)
    BS.EPR[0].bar(b, g(pat, lambda i: max(60, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 84))))
ST = {   # 24マス（8分＝2マス）
 "たたみ": [("x-x-x-......x-x-x-......", "0 1 2 1 2 3"), ("x-x-x-......x-----......", "2 1 0 1")],
 "下りる": [("x-x-x-x-x-x-x-----------", "6 5 4 3 2 1 0"), ("x-----x-x-x-------......", "3 2 1 0")],
 "長い": [("x-x-x-------------------", "0 1 2"), ("x-----------------------", "2"), ("......x-x-x-------------", "3 2 4"), ("x-----------------......", "3")],
 "連打": [("x-x-x-x-x-------........", "1 1 1 1 5"), ("x-----x-x-x-------......", "4 3 2 1")],
 "まん中": [("............x-x-x-------", "0 1 2"), ("x-----------x-x-x-------", "3 2 1 2")],
 "3小節": [("x---x-x-----x-x-x-------", "0 1 2 1 2 4"), ("x-x-x-x-----x-----------", "3 2 1 0 1"), ("x-----------------......", "1")],
 "休み": [("......x-x-x-x-----------", "0 1 2 4"), ("......x-x-x-------------", "3 2 1")],
}
def line(b, kind, i, off=0): pat, st = ST[kind][i % len(ST[kind])]; ph(b, pat, st, 64, off)
def call(b, i):                                            # よびかけ（電子ピアノ 付点4分×2）→ こたえ（オルゴール 付点4分×2）
    ts = tones(b, 67, 84); j = i % max(1, len(ts) - 3)
    BS.EPR[0].bar(b, f"{N(ts[j + 2])}:1 {N(ts[j + 1])}:0.5 {N(ts[j + 3])}:1.5 R:3")
    vs = tones(b, 72, 88); CH[b] = f"R:3 {N(vs[-1])}:0.5 {N(vs[-2])}:1 {N(vs[-3])}:1.5" if i % 2 == 0 else f"R:3.5 {N(vs[-2])}:0.5 {N(vs[-1])}:2"
def wind(b, step=0):                                       # ねじまき: 矩形波の同じ音が 8分 → 16分 と速くなる
    r = 79 + (lr(b) % 12) - 7
    WIND.bar(b, " ".join([f"{N(r)}:0.5"] * 12) if step == 0 else " ".join(f"{N(r + (0 if q % 6 else 7))}:0.25" for q in range(24)))

DK = ["x...........x...........", "x.......x...x...........", "x...........x.......x...", "x.....x.....x..........."]
HALF_S = ["............X...........", "............X.....o.....", "......o.....X...........", "............X.......o..."]
DH = ["x...x...x...x...x...x...", "x.x.x.x.x.x.x.x.x.x.x.x.", "x...x.x.x...x...x.x.x...", "x...x...x.x.x...x...x.x."]
def half3(b, k, cr=False): D.set(b, DK[k % 4], HALF_S[k % 4], DH[k % 4]); D.cym(b, "C2:6") if cr else None
def four3(b, k=0, cr=False): D.set(b, "x.....x.....x.....x.....", ("......X...........X.....", "......X.....o.....X.....")[k % 2], "..x.....x.....x.....x..."); D.cym(b, "C2:6") if cr else None
def soft(b, cr=False): D.set(b, "x...........x...........", "............o...........", "x.....x.....x.....x....."); D.cym(b, "C2:6") if cr else None
def crumble(b): D.K[b] = D.K[b][:12] + "x..x..x.x..."; D.S[b] = D.S[b][:12] + "oXoXXoXXoXXX"; D.H[b] = D.H[b][:12] + "." * 12
G3 = ["x-.x-.x-.x-.x-.x-.x-.x-.", "x---.x-.x-.x---.x-.x-.x-", "x-.x-.x-----x-.x-.x-----", "x-----x-.x-.x-----x-.x-."]

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "0時":                                          # 始まり: ベースだけ
        BS.BASS.bar(b, INTRO_B[i]); sub(b)
        if i == 1: fx(b, 4.5, "up", 1.5)
    elif n in ("舞踏会", "舞踏会2", "舞踏会3", "くるくる"):     # サビ: 3つ割りの4つ打ち、FM の電子ピアノの芯の旋律、3つ割りの切り和音
        four3(b, i, cr=i % 4 == 0); bass(b, i); sub(b, "x-----------x-----------"); lh(b, i); cut(b, G3[i % 4].replace("-", "."))
        kd = {"舞踏会": "たたみ", "舞踏会2": "長い", "舞踏会3": "まん中", "くるくる": "長い"}[n]
        if n != "くるくる" and i < 8: theme(b, i)
        else: line(b, kd, i, off=2)
        if i % 4 == 3: call(b, i)
        if i == 0: fx(b, 0, "impact", 2); pad(b)
        if last: crumble(b); fx(b, 4.5, "glitch", 1.5, True)
    elif n in ("おどり明かす", "最後のワルツ"):                # ドロップ（KFB）: 3つ割りの半分の速さ、切り和音＋うすいスーパーソウ、オルゴールのこたえ
        half3(b, i, cr=i % 4 == 0); bass(b, i + 1); sub(b, "x-----x-----x-----x-----"); saw(b)
        cut(b, "x.xx.xx.xx.xx.xx.xx.xx.x" if n == "最後のワルツ" else G3[i % 4].replace("-", "."))
        call(b, i) if i % 2 == 1 else BS.dyads(b, "x..x..x.xx..x..x..x.xx..", 64, 84, k=i)
        if i == 0: fx(b, 0, "impact", 2); fx(b, 0, "subdrop", 2)
        if last: crumble(b)
    elif n == "ひそひそ" or n == "クマの影":                  # 早口・A: ひそひそ話
        four3(b, i + 1, cr=i == 0); bass(b, i); sub(b); lh(b, i); line(b, "下りる" if n == "ひそひそ" else "連打", i, off=0)
        if i % 2 == 1: BS.dyads(b, "......x..x........x..x..", 64, 84, k=i)
        if last: crumble(b); fx(b, 4.5, "kyu", 1.5, True)
    elif n in ("まどろみ", "窓の月"):                          # 静か: やわらかいドラム、パッド、電子ピアノ
        soft(b, cr=i == 0); sub(b); lh(b, i); pad(b); line(b, "連打" if n == "まどろみ" else "3小節", i, off=-1)
        if last: fx(b, 3, "up", 3)
    elif n in ("ウサギのソロ", "ネコのソロ"):                  # ソロ: 電子ピアノの重ね音が細かく、オルゴールがこたえる
        half3(b, i, cr=i % 4 == 0); bass(b, i); sub(b, "x-----------x-----------"); saw(b, "x-----x-----x-----x-----")
        BS.dyads(b, "x.xx.xx.xx.x" + ("x.xx.x......" if i % 2 else "x..x..x..x.."), 64, 84, k=i)
        if i % 2 == 1: CH[b] = "R:4.5 " + f"{N(tones(b, 76, 88)[-1])}:0.5 {N(tones(b, 76, 88)[-2])}:1"
        if last: crumble(b)
    elif n == "ねじが切れる":                                   # かわいい × 過激: 電子ピアノがこわれ、つぶれたドラムが崩れ、テープストップ → ねじまき
        if i == 0:
            EPC.bar(b, glitch("B5", 3, (4, 4, 8)) + " " + tape_stop("A5", 3, 12)); CK.bar(b, lane16("x..x..x.x..xx.x.x.......", 6)); CS.bar(b, lane16("..xx.xxx.xxxxxxx........", 6))
            D.set(b, "." * NS, "." * NS, "." * NS); BS.SUB.bar(b, tape_stop(N(lr(b)), 4, 7) + " R:2"); fx(b, 0, "glitch", 1, True); fx(b, 3, "down", 3)
        else: wind(b, 0); D.set(b, "." * NS, "." * NS, "." * NS); fx(b, 4.5, "up", 1.5)
    elif n == "ゆっくり踊る":                                   # サビ（半分）: ドラムは頭だけ、電子ピアノがのばす
        D.set(b, "x" + "." * 23, "............o...........", "x.....x.....x.....x....."); sub(b); lh(b, i); pad(b); line(b, "長い", i, off=1)
        if i % 4 == 2: wind(b, 0)
    elif n == "にせ":                                          # にせの立ち上げ: ねじまきが速くなって、テープストップで落ちる
        sub(b); wind(b, 0 if i < 2 else 1); cut(b, "x-x-x-x-x-x-x-x-x-x-x-x-".replace("-", ".") if i >= 2 else "x.....x.....x.....x.....")
        D.set(b, "x.....x.....x.....x.....", ("......x...........x.....", "x.....x.....x.....x.....", "x..x..x..x..x..x..x..x..", "." * 24)[i], "." * NS)
        if i == 3: BS.EPR[0].bar(b, tape_stop("B5", 3, 12) + " R:3"); fx(b, 0, "down", 3)
    elif n == "空が白む":                                       # 新しい歌: 休みから入る
        half3(b, i, cr=i == 0); bass(b, i); sub(b); lh(b, i); line(b, "休み", i, off=1)
        if last: crumble(b); fx(b, 3, "up", 3)
    elif n == "元の棚へ":                                       # 終わり: A → 始まりと同じベースの2小節 → オルゴールの1音
        if i < L - 3: four3(b, i, cr=i == 0); bass(b, i); sub(b); lh(b, i); line(b, "長い", i, off=0); pad(b) if i == 0 else None
        elif i < L - 1: BS.BASS.bar(b, INTRO_B[i - (L - 3)]); sub(b)
        else: BOX.bar(b, "G5:3 R:3"); fx(b, 0, "kira", 1, True)
for (b, two), hits in FXH.items():
    out, t = [], 0.0
    for at, name, L_ in sorted(hits):
        if at < t - 1e-6: continue
        if at - t > 1e-6: out.append(f"R:{at - t:g}")
        L_ = min(L_, BT - at); out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
    if BT - t > 1e-6: out.append(f"R:{BT - t:g}")
    (FX2 if two else FX1).bar(b, " ".join(out))
S.fade_out = 0
S.desc = ("仮: インスト（声なし）。キュートコア × Kawaii future bass（8分の12・付点4分＝96・ト長調・約4分22秒）。下書きのままの音（FM と DX の電子ピアノ・Naked のドラム）が土台。"
          "夜中の0時、ぬいぐるみたちの舞踏会の物語。FM の電子ピアノの旋律にオルゴールがこたえ、3つ割りの切り和音とうすいスーパーソウ。ねじが切れると電子ピアノがひずんでこわれ、"
          "つぶれたドラムが崩れてテープストップで止まり、ねじまきでまた動き出す。ベースだけで始まり、同じベースにもどってオルゴールの1音で終わる。形はくじ（種 10402）")
put_answers(BOX, CH)
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"0時": 4.0, "まどろみ": 2.0, "窓の月": 2.0, "ゆっくり踊る": 1.8, "ねじが切れる": 0.9, "元の棚へ": 1.6}, swing=0.0, feel="laidback", human=0.34)
from cc_fix import fix as _fix; _fix(sys.argv[1])
