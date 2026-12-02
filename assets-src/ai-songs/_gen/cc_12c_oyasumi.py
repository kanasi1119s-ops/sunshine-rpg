# CC 12「おやすみの手前」（決まりから作り直し・仮）— インスト（声のチョップだけ・ウィスパー）。キュートコア × Kawaii future bass（あと乗りの半分）。138・変ニ長調。約4分31秒。
# 2026-12-02 人間「全部、コアキュート決まりから作り直そう。kawaiifutureベース主体で。」→ docs/sound/cutecore-rules.md の決まりから作った。
# 芯（決まりの1〜6）:
#   1 かわいい × 過激: 始まりは、こわれたオルゴールのグリッチ。まん中に「悪夢」の2小節＝ 子守歌がひずんだオルゴール（ビットクラッシュ）で鳴り、つぶれたドラムが崩れる。そのあと子守歌にもどる。
#   2 KFB のドロップ: 半分の速さ・7th/9th のスーパーソウ・浅いポンプ・ドロップの1拍前は全員休み（くじの「歌なしのフック」をドロップにし、もう1つ足した）。
#   3 動く和音: ゆっくり開くフィルター＝ スーパーソウに 2小節で1回開け閉めするフィルター（まぶたが開いたり閉じたり）。
#   4 声のチョップが旋律の相手: 正弦波のリードの句のあとに、ウィスパーの「ん」（寝息）がこたえる。
#   5 甘い旋律: サビの Gbmaj9 → Gbm6（Ⅳ → Ⅳm）で、ねむい切なさ。
#   6 この曲だけ: 「ほどける子守歌」＝ 子守歌（サビ）が出てくるたびに音が抜け、抜けた音は1オクターブ下へ落ちる。最後はほとんど寝息だけ。
# 形: くじ（form_dice.py --skeleton 9210 262 138 --min-chorus 2）。ドロップがなかったので、フックをドロップにし、ドロップ2と悪夢の2小節を足した。
#   始まり＝こわれたオルゴールのグリッチ（くじは「立ち上げから」）／終わり＝楽器が1つずつ抜けて、寝息の「ん」だけ残る（くじは「始まりと同じ音」だが CC04 と同じ）。
# 物語: 寝る前、ふとんの中。羊を数え、夢の入口に立つ。いちど悪夢を見て目がさめかけるが、子守歌がほどけていくうちに、眠りに落ちる。
from cc3_lib import *
VOCAL = False

S = Song("99", "oyasumi", "おやすみの手前（仮）", "Just Before Goodnight", 138, 4, "Db", "major", "キュートコア × Kawaii future bass（あと乗りの半分・インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space hall --space-wet 0.14"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Gbmaj9", "Gbm6", "Fm7", "Bbm9", "Ebm9", "Ab6", "Dbmaj9", "Ab7sus4"]           # Ⅳ → Ⅳm
OTHER = ["Ebm9", "Dmaj7", "Dbmaj9", "Bbm9", "Gbmaj9", "Gbm6", "Fm7", "Ab7sus4"]
DROP = ["Bbm9", "Gbmaj9", "Dbmaj9", "Ab6"]; QUIET = ["Bbm9", "Gbmaj9", "Ebm9", "Ab7sus4"]; A = ["Dbmaj9", "Ebm9", "Fm7", "Gbmaj7#11"]
NEW = ["Ebm9", "Fm7", "Gbmaj9", "Ab6", "Amaj7", "Ab7sus4"]; B = ["Bbm9", "Fm7", "Gbmaj9", "Ab7sus4"]
scene("こわれたオルゴール", 2, "intro", ["Dbmaj9", "Ab7sus4"])   # こわれたオルゴールのグリッチ
scene("羊を数える", 8, "solo", DROP)                       # 1 ソロ
scene("まぶたが重い", 10, "drop", DROP + DROP + DROP[:2])  # 2 フック → ドロップ1
scene("子守歌", 8, "chorus", SABI)                         # 3 サビ たたみかけ（子守歌は全部の音）
scene("毛布の中", 16, "chorus", OTHER + OTHER)             # 4 サビ（別の和音）低い→跳ぶ
scene("まどろみ", 16, "verse", A)                          # 5 A 低い→跳ぶ
scene("夢の入口", 6, "bridge", B + B[:2])                  # 6 B 連打→跳ぶ
scene("夢の続き", 10, "verse", NEW + NEW[:4])              # 7 新しい歌 4小節のばす
scene("しずかな部屋", 8, "break", QUIET + QUIET)           # 8 静か 下りてくる
scene("子守歌2", 8, "chorus", SABI)                        # 9 サビ（少しほどける）
scene("月あかり", 8, "break", QUIET + QUIET)               # 10 静か 食って入る
scene("夢の中", 8, "verse", A)                             # 11 A 2小節の句
scene("悪夢", 2, "break", ["Gbm6", "Ab7sus4"])             # 12 止まる → 悪夢（ひずんだ子守歌）
scene("目がさめかける", 4, "break", QUIET)                 # 13 静か たたみかけ
scene("子守歌3", 10, "chorus", SABI + SABI[:2])            # 14 サビ（もっとほどける）3小節の句
scene("まぶたが重い2", 8, "drop", DROP + DROP)             # 15 ドロップ2
scene("子守歌4", 14, "chorus", SABI + SABI[:4] + ["Dbmaj9", "Dbmaj9"])   # 16 サビ（ほとんどほどける）→ 寝息だけ残る
SCL = {1, 3, 5, 6, 8, 10, 0}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_bass
SINE = S.track("正弦波のリード（子守歌・主役）", "lead", patch="kfbSineLead", volume=0.07, mono=True, pan=0.04, reverb=0.32, fx=[LP(5200), {"type": "delay", "beats": 1.0, "mix": 0.16, "feedback": 0.26}])
FALL = S.track("ほどけて落ちた音（1オクターブ下の正弦波）", "lead", patch="kfbSineLead", volume=0.04, mono=True, pan=-0.3, reverb=0.44, fx=[LP(4000), {"type": "delay", "beats": 1.5, "mix": 0.2, "feedback": 0.3}])
BOXC = S.track("こわれたオルゴール（ビットクラッシュ・悪夢）", "lead", patch="kfbMusicBox", volume=0.05, mono=True, pan=0.18, reverb=0.3,
               fx=[{"type": "bitcrusher", "bits": 5}, {"type": "tubescreamer", "gain": 14}, LP(5000)])
SAW = [S.track(f"ゆっくり開くスーパーソウ{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.019, pan=0.0, reverb=0.18, duck=DUCK,
               fx=rack_supersaw(180, 4000) + [{"type": "syncfilter", "beats": 8, "depth": 0.75, "freq": 1100}]) for i in range(5)]
PAD = [S.track(f"キラキラのパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.022, pan=(-0.25, 0.25)[i], reverb=0.44, duck=0.25, fx=[LP(5600)]) for i in range(2)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.068, pan=0, duck=0.3)
GRB = S.track("やわらかいうなりのベース（中域）", "bass", patch="kfbGrowlBass", volume=0.024, pan=0, duck=0.3, fx=rack_bass() + [LP(1500)])
CK, CS = crush_tracks(S, 0.09, 0.08, bits=5)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.032, 0.1, 0.36), FXT("効果音2（きらめき・泡・グリッチ）", 0.032, -0.12, 0.38)])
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

THEME = ["Db6:1 Bb5:0.5 Ab5:0.5 F5:1 Ab5:0.5 Bb5:0.5", "A5:1.5 Db6:0.5 Eb6:1 Db6:1", "Ab5:1 C6:0.5 Eb6:0.5 F6:1 Eb6:0.5 C6:0.5", "Db6:3 R:1",
         "Gb6:1 F6:0.5 Eb6:0.5 Db6:1 Bb5:1", "C6:1.5 Eb6:0.5 F6:1 Eb6:1", "F6:1 Eb6:0.5 Db6:0.5 C6:1 Ab5:1", "Db6:2 R:2"]
def lullaby(b, k, lvl=0, tr=None):                         # ほどける子守歌: lvl が上がるほど音が抜け、抜けた音は1オクターブ下（FALL）へ落ちる
    toks = THEME[k % 8].split(); keep, fall, j = [], [], 0
    for t in toks:
        q = t.split(":")
        if q[0] == "R": keep.append(t); fall.append(t); continue
        out = lvl > 0 and (j + k) % max(1, 5 - lvl) == 0 or lvl >= 4
        keep.append(f"R:{q[1]}" if out else t); fall.append(f"{N(midi(q[0]) - 12)}:{q[1]}" if out else f"R:{q[1]}"); j += 1
    (tr or SINE).bar(b, " ".join(keep))
    if tr is None and any(not x.startswith("R") for x in fall): FALL.bar(b, " ".join(fall))
def ph(b, pat, steps_, lo=68, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    SINE.bar(b, grid(pat, lambda i: max(62, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 92))))
ST = {   # この曲の句のリズム（ゆったり、のばす音が多い）
 "たたみ": [("x--x-.......x--.", "0 1 2"), ("x--x-...x--x----", "2 1 0 1")],
 "跳ぶ": [("x--x........x---", "-3 3 2"), ("....x--x--------", "0 2"), ("x--x........x---", "-2 4 3"), ("x-----------....", "2")],
 "連打": [("x.x.x.......x---", "1 1 1 5"), ("x---x--x--------", "4 3 2"), ("x.x.x.......x---", "0 0 0 4"), ("x-------x-------", "3 2")],
 "長い": [("x--x------------", "0 2"), ("x---------------", "2"), ("........x--x----", "3 4"), ("x-----------....", "3")],
 "下りる": [("x--x--x---x-----", "5 4 3 2"), ("x---x--x--------", "3 2 1"), ("x--x--x---x-----", "4 3 2 1"), ("x-------x-......", "1 0")],
 "食う": [("x-------x--x--..", "2 1 0 1"), ("--..x--x--------", "2 1"), ("x-------x--x--..", "3 2 1 2"), ("--..x-----------", "3")],
 "2小節": [("x--x--x.........", "0 1 2"), ("x--x------------", "3 2")],
 "3小節": [("x--x--x---------", "0 1 2"), ("x--x--x-x-------", "3 2 1 2"), ("x-----------....", "0")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 68, off)
def call_n(b):                                             # 句のあとに、寝息の「ん」がこたえる
    m = tones(b, 58, 70); CH[b] = f"R:2.5 {N(m[-1])}:0.5:ん {N(m[0])}:1:ん"

LAID = [dict(k="x.........x.....", s="........X.......", h="x...x...x...x..."), dict(k="x.....x...x.....", s="........X.....o.", h="x...x.x.x...x..."),
        dict(k="x.........x..x..", s="........X.......", h="x...x...x.x.x..."), dict(k="x..x......x.....", s="........X...o...", h="x...x...x...x.x.")]
def laid(b, k, cr=False, soft=False):
    G_ = LAID[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"].replace("X", "o") if soft else G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
LVL = {"子守歌": 0, "子守歌2": 1, "子守歌3": 2, "子守歌4": 3}

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "こわれたオルゴール":                            # 始まり: こわれたオルゴールのグリッチ → 寝息
        BOXC.bar(b, glitch("Db6", 2, (4, 4, 8)) + " " + tape_stop("Ab5", 2, 12) if i == 0 else "F5:0.5 R:0.25 F5:0.25 R:3")
        if i == 0: CS.bar(b, "R:1 x:0.125 x:0.125 x:0.125 x:0.125 R:2.5"); FXB.add(b, 0, "glitch", 1)
        else: breath(b, 1.0, 2.5); pad(b, 63)
    elif n == "羊を数える":                                   # ソロ: 正弦波が羊を数えるように、1匹ごとに「ん」
        laid(b, i, cr=i == 0, soft=i < 4); bass(b); saw(b, "x-------x-------"); pad(b) if i % 2 == 0 else None
        ts = tones(b, 68, 92); j = (i * 2) % max(1, len(ts) - 6)
        SINE.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3)[q]])}:0.5" for q in range(4)) + f" {N(ts[j + 4])}:2")
        if i % 2 == 1: breath(b, 2.5, 1.0, low=False)
        if last: FXB.add(b, 2, "up", 2)
    elif n in ("まぶたが重い", "まぶたが重い2"):               # ドロップ: やさしいドロップ。ゆっくり開く和音、寝息の「ん」
        laid(b, i, cr=i % 4 == 0); bass(b); saw(b, "x-------x-..x---" if n == "まぶたが重い2" else "x-------x-------"); pad(b) if i % 4 == 0 else None
        m = tones(b, 60, 72); CH[b] = f"{N(m[-1])}:0.75:ん R:0.75 {N(m[-2])}:0.5:ん R:2" if i % 2 == 0 else f"R:1 {N(m[0])}:0.25:ん {N(m[0])}:0.25:ん R:0.5 {N(m[-1])}:1.5:ん R:0.5"
        if i % 2 == 1: ts = tones(b, 74, 92); SINE.bar(b, "R:1 " + " ".join(f"{N(x)}:0.25" for x in ts[-5:][::-1]) + " R:1.75")
        if i == 0: FXB.add(b, 0, "impact", 1.5); FXB.add(b, 0, "kira", 1)
        if last: break_crumble(D, b, i)
    elif n in ("子守歌", "子守歌2", "子守歌3", "子守歌4"):     # サビ: ほどける子守歌
        lv = LVL[n]
        if n == "子守歌4" and i >= L - 4:                    # 終わり: 楽器が1つずつ抜け、最後は寝息だけ
            if i < L - 1: pad(b, 63); lullaby(b, i, 4)
            if i < L - 2: bass(b, long=True)
            breath(b, 1.0 if i < L - 1 else 0.5, 2.0 if i < L - 1 else 3.0)
            if i == L - 4: FXB.add(b, 2, "kira", 1)
            continue
        laid(b, i + 1, cr=i % 4 == 0, soft=lv >= 2); bass(b); saw(b); pad(b) if i % 2 == 0 else None
        if i < 8: lullaby(b, i, lv)
        else: line(b, "3小節", i, off=2)
        if i % 4 == 3: call_n(b)
        if i == 0: FXB.add(b, 0, "impact", 1.5)
        if last: break_crumble(D, b, i)
    elif n == "毛布の中":                                     # サビ（別の和音）: 低い→跳ぶ
        laid(b, i + 2, cr=i % 4 == 0); bass(b); saw(b, "x-------x-..x---"); line(b, "跳ぶ", i, off=2)
        if i % 4 == 3: call_n(b)
        if last: break_crumble(D, b, i)
    elif n in ("まどろみ", "夢の入口", "夢の続き", "夢の中"):   # A・B・新しい歌: 4つ打ちを弱く〜あと乗り
        kd = {"まどろみ": "跳ぶ", "夢の入口": "連打", "夢の続き": "長い", "夢の中": "2小節"}[n]
        if n == "まどろみ" and i < 8: put_bar(D, b, {"k": "x...x...x...x...", "s": "....o.......o...", "h": "..x...x...x...x.", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        else: laid(b, i + 3, cr=i % 8 == 0, soft=True)
        bass(b); line(b, kd, i, off=1); pad(b) if i % 2 == 0 else saw(b, "x-------........", 58)
        if i % 4 == 3: call_n(b)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "awa", 1)
    elif n in ("しずかな部屋", "月あかり", "目がさめかける"):   # 静か: ドラムなし〜弱く。パッドと寝息
        bass(b, long=True); pad(b, 63); line(b, {"しずかな部屋": "下りる", "月あかり": "食う", "目がさめかける": "たたみ"}[n], i, off=-1)
        if i % 3 == 2: breath(b, 2.0, 2.0)
        if n == "月あかり" and i >= 4: put_bar(D, b, {"k": "x.......x.......", "s": "................", "h": "..x...x...x...x.", "t": "." * 16, "c": "." * 16})
        if last and n != "目がさめかける": FXB.add(b, 0, "up", 4)
    elif n == "悪夢":                                         # かわいい × 過激: 子守歌がひずんだオルゴールになり、つぶれたドラムが崩れる
        lullaby(b, i, 0, tr=BOXC); burst(CK, CS, D, b, i); bass(b)
        CH[b] = stutter_chop(N(tones(b, 60, 72)[-1]), "ん", 8, 0.125, None) + " R:3" if i == 0 else "R:4"
        FXB.add(b, 0, "glitch", 1) if i == 0 else FXB.add(b, 2, "down", 2)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ・ウィスパー）。キュートコア × Kawaii future bass（あと乗りの半分・138・変ニ長調・約4分31秒）。寝る前、ふとんの中で眠りに落ちるまでの物語。"
          "正弦波のリードの子守歌、ゆっくり開くスーパーソウ（浅いポンプ）、キラキラのパッド、寝息の「ん」。子守歌は出てくるたびに音が抜けてほどけ、ほどけた音は1オクターブ下へ落ちる。"
          "こわれたオルゴールのグリッチで始まり、まん中に悪夢の2小節（ひずんだ子守歌）。最後は楽器が抜けて寝息だけ残る。形はくじ（種 9210）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"こわれたオルゴール": 3.0, "羊を数える": 1.6, "まぶたが重い": 1.5, "子守歌": 1.5, "毛布の中": 1.5, "まどろみ": 1.7, "夢の入口": 1.6, "夢の続き": 1.6,
                                         "しずかな部屋": 2.6, "子守歌2": 1.5, "月あかり": 2.4, "夢の中": 1.6, "悪夢": 0.95, "目がさめかける": 2.6, "子守歌3": 1.6, "まぶたが重い2": 1.5, "子守歌4": 1.8},
     swing=0.2, feel="laid", human=0.34)
chop_voice(sys.argv[1], S, CH, voice="whisper", vol=0.3, pan=-0.1)
from cc_fix import fix as _fix; _fix(sys.argv[1])
