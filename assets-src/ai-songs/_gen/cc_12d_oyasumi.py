# CC 12「おやすみの手前」（3回め・下書きの音が土台・仮）— インスト（声なし）。キュートコア × Kawaii future bass（あと乗りの半分）。98・変ニ長調。約4分22秒。
# 2026-12-02 人間「もう一度1から作り直しましょう。参考の音に下書きを使いましょう。」→「音色と鳴らし方を土台に」／「ボカロは入れないで」。土台は cc4_lib.py。
# 主役: FM の電子ピアノ（下書きの主題の音）の子守歌。その曲だけの音: 正弦波（こたえる音・ほどけて落ちた音）、こわれたオルゴール。
# 芯: かわいい × 過激＝ 始まりは、こわれたオルゴールのグリッチ。まん中に「悪夢」の2小節＝ 子守歌がひずんだオルゴールで鳴り、つぶれたドラムが崩れる。
#     KFB のドロップ＝ 半分の速さ、DX の切り和音＋ゆっくり開くスーパーソウ（2小節で1回開け閉め）、浅いポンプ。フックは Ebm9 → Dm7 → Dbm9 → Ab7sus4（半音下り）。
#     こたえる音＝ 正弦波が、電子ピアノの句にこたえる。サビは Gbmaj9 → Gbm6（Ⅳ → Ⅳm）。
#     この曲だけ＝ 「ほどける子守歌」: 子守歌が出てくるたびに音が抜け、抜けた音は正弦波で1オクターブ下へ落ちる。
# 形: くじ（form_dice.py --skeleton 11210 262 98 --min-chorus 2）。フック2つを KFB のドロップに、悪夢の2小節を足した。サビが5つあったので1つを「別の和音」にした。
#   始まり＝こわれたオルゴールのグリッチ（くじは「いきなり1句」）／終わり＝楽器が1つずつ抜けて、パッドだけ残って消える（くじは「全員で1打」だが CC10 と同じ）。
# 物語: 寝る前、ふとんの中。羊を数え、夢の入口に立つ。いちど悪夢を見て目がさめかけるが、子守歌がほどけていくうちに、眠りに落ちる。
from cc4_lib import *
VOCAL = False

S = Song("99", "oyasumi", "おやすみの手前（仮）", "Just Before Goodnight", 98, 4, "Db", "major", "キュートコア × Kawaii future bass（あと乗りの半分・下書きの音・インスト）")
S.no_depth = True; S.kit = "naked"; S.open_hat_vol = 0.2; S.flags = S.flags + " --space hall --space-wet 0.14"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Gbmaj9", "Gbm6", "Fm7", "Bbm9", "Ebm9", "Ab6", "Dbmaj9", "Ab7sus4"]
OTHER = ["Ebm9", "Dmaj7", "Dbmaj9", "Bbm9", "Gbmaj9", "Gbm6", "Fm7", "Ab7sus4"]
HOOK = ["Ebm9", "Dm7", "Dbm9", "Ab7sus4"]; QUIET = ["Bbm9", "Gbmaj9", "Ebm9", "Ab7sus4"]; TALK = ["Dbmaj9", "Ebm9", "Fm7", "Gbmaj7#11"]
scene("こわれたオルゴール", 2, "intro", ["Dbmaj9", "Ab7sus4"])   # こわれたオルゴールのグリッチ
scene("子守歌", 8, "chorus", SABI)                         # 1 サビ まん中から（子守歌は全部の音）
scene("まぶたが重い", 8, "drop", HOOK)                     # 2 フック → ドロップ1
scene("子守歌2", 12, "chorus", SABI + SABI[:4])            # 3 サビ 下りてくる（少しほどける）
scene("羊を数える", 12, "verse", TALK)                     # 4 早口 3小節の句
scene("夢の入口", 12, "chorus", OTHER + OTHER[:4])         # 5 サビ（別の和音）食って入る
scene("しずかな部屋", 8, "break", QUIET)                   # 6 静か 低い→跳ぶ
scene("悪夢", 2, "break", ["Gbm6", "Ab7sus4"])             # 悪夢（足した）
scene("夢のソロ", 6, "solo", HOOK + HOOK[:2])              # 7 ソロ
scene("目がさめかける", 8, "pre", ["Ebm9", "Fm7", "Gbmaj9", "Ab6", "Amaj7", "Ab7sus4", "Ab7sus4", "Ab7sus4"])   # 8 立ち上げ
scene("子守歌3", 16, "chorus", SABI)                       # 9 サビ 下りてくる（もっとほどける）
scene("まぶたが重い2", 7, "drop", HOOK + HOOK[:3])         # 10 フック → ドロップ2
scene("おやすみ", 6, "outro", SABI[:4] + ["Dbmaj9", "Dbmaj9"])   # 子守歌がほどけきって、パッドだけ残る
SCL = {1, 3, 5, 6, 8, 10, 0}
D = S.drumkit(); LY = Lyrics(S)
BS = Base(S, use=("epr", "epl", "cut", "pad", "bass", "saw"), saw_patch="kfbSupersawSwell")
for t in BS.SAW: t.spec["fx"] = t.spec.get("fx", []) + [{"type": "syncfilter", "beats": 8, "depth": 0.75, "freq": 1100}]   # ゆっくり開く（まぶた）
FALL = S.track("ほどけて落ちた音（正弦波・1オクターブ下）", "lead", patch="kfbSineLead", volume=0.045, mono=True, pan=-0.3, reverb=0.44, fx=[LP(4000), DL(1.5, 0.2, 0.3)])
ANS = answer_track(S, "こたえる音（正弦波）", "kfbSineLead", 0.05, 0.26, 0.32, [LP(5000), DL(1.0, 0.16, 0.26)])
BOXC = S.track("こわれたオルゴール（ビットクラッシュ）", "lead", patch="kfbMusicBox", volume=0.05, mono=True, pan=0.18, reverb=0.3, fx=[{"type": "bitcrusher", "bits": 5}, {"type": "tubescreamer", "gain": 14}, LP(5000)])
CK, CS = crush_tracks(S, 0.08, 0.075, bits=5)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.036, 0.1, 0.36), FXT("効果音2（きらめき・泡・グリッチ）", 0.034, -0.15, 0.38)])
CH = {}

def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
BWALK = (("x-----------x-x-", "0 7 5"), ("x---..x-------x-", "0 4 7"), ("x-------x-------", "0 7"), ("x---------..x---", "0 4 a"))   # この曲のベース（ゆったり）
def bass(b, k): BS.bass(b, *BWALK[k % 4], SCL)
THEME = ["Db5:1 Bb4:0.5 Ab4:0.5 F4:1 Ab4:0.5 Bb4:0.5", "A4:1.5 Db5:0.5 Eb5:1 Db5:1", "Ab4:1 C5:0.5 Eb5:0.5 F5:1 Eb5:0.5 C5:0.5", "Db5:3 R:1",
         "Gb5:1 F5:0.5 Eb5:0.5 Db5:1 Bb4:1", "C5:1.5 Eb5:0.5 F5:1 Eb5:1", "F5:1 Eb5:0.5 Db5:0.5 C5:1 Ab4:1", "Db5:2 R:2"]
def lullaby(b, k, lvl=0, tr=None):                       # ほどける子守歌
    toks = THEME[k % 8].split(); keep, fall, j = [], [], 0
    for t in toks:
        q = t.split(":")
        if q[0] == "R": keep.append(t); fall.append(t); continue
        out = lvl > 0 and (j + k) % max(1, 5 - lvl) == 0 or lvl >= 4
        keep.append(f"R:{q[1]}" if out else t); fall.append(f"{N(max(60, midi(q[0]) - 12))}:{q[1]}" if out else f"R:{q[1]}"); j += 1
    (tr or BS.EPR[0]).bar(b, " ".join(keep))
    if tr is None and any(not x.startswith("R") for x in fall): FALL.bar(b, " ".join(fall))
def ph(b, pat, steps_, lo=62, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    BS.EPR[0].bar(b, grid(pat, lambda i: max(58, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 84))))
ST = {   # この曲の句（ゆったり、のばす）
 "まん中": [("........x--x----", "0 1"), ("x-------x--x----", "3 2 1"), ("........x--x--x-", "1 2 4"), ("x-----------....", "3")],
 "下りる": [("x--x--x---x-----", "5 4 3 2"), ("x---x--x--------", "3 2 1"), ("x--x--x---x-----", "4 3 2 1"), ("x-------x-......", "1 0")],
 "3小節": [("x--x--x---------", "0 1 2"), ("x--x--x-x-------", "3 2 1 2"), ("x-----------....", "0")],
 "食う": [("x-------x--x--..", "2 1 0 1"), ("--..x--x--------", "2 1"), ("x-------x--x--..", "3 2 1 2"), ("--..x-----------", "3")],
 "跳ぶ": [("x--x........x---", "-3 3 2"), ("....x--x--------", "0 2"), ("x--x........x---", "-2 4 3"), ("x-----------....", "2")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 62, off)
def answer(b, i):                                         # 正弦波がこたえる
    vs = tones(b, 72, 88); CH[b] = f"R:2.5 {N(vs[-1])}:0.5 {N(vs[-2])}:1" if i % 2 == 0 else f"R:3 {N(vs[-3])}:1"
LVL = {"子守歌": 0, "子守歌2": 1, "子守歌3": 2, "おやすみ": 3}

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "こわれたオルゴール":                            # 始まり: こわれたオルゴールのグリッチ → パッド
        BOXC.bar(b, glitch("Db6", 2, (4, 4, 8)) + " " + tape_stop("Ab5", 2, 12) if i == 0 else "F5:0.5 R:0.25 F5:0.25 R:3")
        if i == 0: CS.bar(b, "R:1 x:0.125 x:0.125 x:0.125 x:0.125 R:2.5"); FXB.add(b, 0, "glitch", 1)
        else: BS.pad(b, 63); BS.sub(b)
    elif n in ("子守歌", "子守歌2", "子守歌3"):               # サビ: あと乗りの半分、ほどける子守歌、正弦波のこたえ
        lv = LVL[n]; dr(D, b, "half" if lv < 2 else "soft", i, crash_=i % 4 == 0, fill="short" if last else None); bass(b, i); BS.sub(b, "x-------x-------"); BS.lh(b, i)
        BS.pad(b, 64) if i % 2 == 0 else BS.cut(b, "x.....x.....x...", 68)
        if i < 8: lullaby(b, i, lv)
        else: line(b, {"子守歌": "まん中", "子守歌2": "下りる", "子守歌3": "下りる"}[n], i, off=1)
        if i % 4 == 3: answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 1.2)
    elif n in ("まぶたが重い", "まぶたが重い2"):               # ドロップ（KFB）: 半分の速さ、DX の切り和音＋ゆっくり開くスーパーソウ、電子ピアノの重ね音
        dr(D, b, "half", i + 1, crash_=i % 4 == 0, fill="toms" if last and n == "まぶたが重い" else None); bass(b, i + 1); BS.sub(b, "X-..X-..X-..X-.."); BS.lh(b, i)
        BS.cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 68); BS.saw(b, "x-------x-------")
        BS.dyads(b, ("x..x..x...x.xx..", "x.x...x..x..x.x.")[i % 2], 62, 84, k=i) if i % 2 == 0 else answer(b, i)
        if i == 0: FXB.add(b, 0, "impact", 1.5); FXB.add(b, 0, "kira", 1)
    elif n == "羊を数える":                                     # 早口: 電子ピアノが羊を数えるように、1匹ごとに正弦波
        dr(D, b, "bounce", i, crash_=i % 8 == 0); bass(b, i); BS.sub(b); BS.lh(b, i); line(b, "3小節", i)
        if i % 2 == 1: answer(b, i); FXB.add(b, 2, "pyon", 0.5)
        if last: break_crumble(D, b, i)
    elif n == "夢の入口":                                       # サビ（別の和音）
        dr(D, b, "half", i, crash_=i % 4 == 0); bass(b, i + 2); BS.sub(b, "x-------x-------"); BS.lh(b, i); BS.cut(b, "x.....x.....x...", 68); line(b, "食う", i, off=1)
        if i % 4 == 3: answer(b, i)
        if last: break_crumble(D, b, i)
    elif n == "しずかな部屋":                                   # 静か: ドラムなし〜弱く。パッドと電子ピアノ
        BS.sub(b); BS.pad(b, 63); BS.lh(b, i); line(b, "跳ぶ", i, off=-1)
        if i >= 4: dr(D, b, "soft", i)
        if i % 3 == 2: answer(b, i)
        if last: FXB.add(b, 0, "up", 4)
    elif n == "悪夢":                                           # かわいい × 過激: 子守歌がひずんだオルゴールになり、つぶれたドラムが崩れる
        lullaby(b, i, 0, tr=BOXC); burst(CK, CS, D, b, i); BS.sub(b); BS.pad(b, 63)
        FXB.add(b, 0, "glitch", 1) if i == 0 else FXB.add(b, 2, "down", 2)
    elif n == "夢のソロ":                                       # ソロ: 電子ピアノの重ね音が細かく
        dr(D, b, "half", i, crash_=i == 0); bass(b, i); BS.sub(b, "x-------x-------"); BS.saw(b, "x---------------")
        BS.dyads(b, "x.xx.xx.xx.x" + ("x.xx" if i % 2 else "x..."), 62, 84, k=i)
        if i % 2 == 1: answer(b, i)
    elif n == "目がさめかける":                                 # 立ち上げ: 切り和音が細かく、スネアが詰まる。最後の1拍は休み
        BS.sub(b) if i < L - 1 else BS.SUB.bar(b, "Ab1:3 R:1"); BS.cut(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxx....")[min(3, i * 4 // L)], 68)
        D.set(b, "X...X...X...X...", ("....X.......X...", "x.x.x.x.x.x.x.x.", "xxxxxxxxXXXXXXXX", "xxxxxxxxXXXX....")[min(3, i * 4 // L)], NO)
        if i == L - 3: FXB.add(b, 0, "up", 8)
    elif n == "おやすみ":                                       # 終わり: 子守歌がほどけきり、楽器が1つずつ抜けて、パッドだけ残って消える
        BS.pad(b, 63)
        if i < 4: lullaby(b, i, 3 + (i >= 2)); BS.lh(b, i)
        if i < 2: BS.sub(b); dr(D, b, "soft", i)
        if i == 3: FXB.add(b, 2, "kira", 1)
FXB.write()
S.fade_out = 6
S.desc = ("仮: インスト（声なし）。キュートコア × Kawaii future bass（あと乗りの半分・98・変ニ長調・約4分22秒）。下書きのままの音（FM と DX の電子ピアノ・クリスタルのパッド・Naked のドラム）が土台。"
          "寝る前、ふとんの中で眠りに落ちるまでの物語。FM の電子ピアノの子守歌に正弦波がこたえ、子守歌は出てくるたびに音が抜けてほどけ、ほどけた音は1オクターブ下へ落ちる。"
          "こわれたオルゴールのグリッチで始まり、まん中に悪夢の2小節。最後は楽器が抜けて、パッドだけ残って消える。形はくじ（種 11210）")
put_answers(ANS, CH)
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"こわれたオルゴール": 3.0, "まぶたが重い": 1.2, "まぶたが重い2": 1.25, "しずかな部屋": 1.8, "悪夢": 0.9, "おやすみ": 2.0}, swing=0.2, feel="laidback", human=0.36)
from cc_fix import fix as _fix; _fix(sys.argv[1])
