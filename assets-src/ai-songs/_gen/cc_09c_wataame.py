# CC 09「わたあめ流星群」（決まりから作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（2ステップ）。165・イ長調。約4分27秒。
# 2026-12-02 人間「全部、コアキュート決まりから作り直そう。kawaiifutureベース主体で。」→ docs/sound/cutecore-rules.md の決まりから作った。
# 芯（決まりの1〜6）:
#   1 かわいい × 過激: 大きな流れ星が落ちる所で、ひずんだ（ビットクラッシュの）キックの衝撃と、サブドロップと、グリッチ。
#   2 KFB のドロップ: 半分の速さ・7th/9th のスーパーソウ・浅いポンプ・ドロップの1拍前は全員休み（くじの「歌なしのフック」2つとA1つをドロップにした）。
#   3 動く和音: ピッチが曲がって落ちる和音＝ ドロップの和音の終わりが、流れ星のように下へすべる（フォール）。
#   4 声のチョップが旋律の相手: 夢のリードの句のあとに、声の「き・ら」が高い所から降ってこたえる。
#   5 甘い旋律: サビの Bm9 → Bbm7 → Am9 → E7sus4（Ⅱm → ♭Ⅱm → Ⅰm → Ⅴ）を、同じ形の節が半音ずつ追いかける。
#   6 この曲だけ: 「流れ星」＝ 句の終わりで、夢のリードの最後の音が1オクターブすべり落ち、グロッケンと声の「き・ら」が高い所から降ってくる。
# 形: くじ（form_dice.py --skeleton 8907 262 165 --min-chorus 2）。にせの立ち上げが4つ・ドロップなしだったので、ドロップ3つ・立ち上げ1つに引き直した。
#   始まり＝最後のサビの旋律を、グロッケンが先に1人で（4小節を前に足した）／終わり＝それまで1度も出てこない旋律を、最後に1回だけ鳴らして終わる。
#   ノリ: 2ステップ（くじは2ビートだが CC10 と同じ）。静かな場面はブレイクビーツを弱く。
# 物語: 夏祭りの帰り道、わたあめみたいな雲から流れ星がたくさん降ってくる。大きな星が落ちてきて、願いごとを数えるうちに朝になる。
from cc3_lib import *
VOCAL = False

S = Song("99", "wataame", "わたあめ流星群（仮）", "Cotton Candy Meteor Shower", 165, 4, "A", "major", "キュートコア × Kawaii future bass（インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space hall --space-wet 0.12"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Dmaj9", "E6", "C#m7", "F#m9", "Bm9", "Bbm7", "Am9", "E7sus4"]               # Ⅱm → ♭Ⅱm → Ⅰm → Ⅴ
OTHER = ["F#m9", "Fmaj7", "Emaj9", "Ebmaj7", "Dmaj9", "Dm6", "C#m7", "C7"]
DROP = ["F#m9", "Dmaj9", "Bm9", "E7sus4"]; A = ["Amaj9", "Gmaj7", "F#m9", "Dmaj7#11"]; NEW = ["Bm9", "C#m7", "Dmaj7#11", "E6", "Fmaj7", "E7sus4"]
QUIET = ["Dmaj9", "Amaj9", "Bm9", "E6"]
scene("綿あめの雲", 4, "intro", SABI[:4])                # 最後のサビの旋律をグロッケンが先に
scene("流れ星ドロップ", 8, "drop", DROP)                 # 1 フック → ドロップ1
scene("見上げる", 2, "break", ["E7sus4", "E7sus4"])      # 2 止まる
scene("流れ星", 12, "chorus", SABI + SABI[:4])           # 3 サビ 2小節の句
scene("夢のソロ", 8, "solo", DROP)                       # 4 ソロ
scene("ひそひそ", 8, "verse", A)                         # 5 早口 下りてくる
scene("夜店のあかり", 10, "verse", A + A + A[:2])        # 6 A 3小節の句
scene("願いごと", 8, "verse", NEW + NEW[:2])             # 7 新しい歌 2小節の句
scene("流れ星2", 10, "chorus", OTHER + OTHER[:2])        # 8 サビ（別の和音）5小節の句
scene("にせ", 8, "pre", ["Bm9", "C#m7", "Dmaj7#11", "E6", "Fmaj7", "Fmaj7", "E7sus4", "E7sus4"])   # 9 にせの立ち上げ
scene("雲の上", 12, "verse", A)                          # 10 A 4小節のばす
scene("星くずドロップ", 10, "drop", DROP + DROP[:2])     # 11 フック → ドロップ2
scene("にせ2", 8, "pre", ["Bm9", "C#m7", "Dmaj7#11", "E6", "Fmaj7", "Fmaj7", "E7sus4", "E7sus4"])  # 12 にせの立ち上げ
scene("夜明け前", 8, "verse", NEW + NEW[:2])             # 13 新しい歌 3小節の句
scene("流れ星3", 10, "chorus", OTHER + OTHER[:2])        # 14 サビ（別の和音）連打→跳ぶ
scene("星が近づく", 6, "pre", ["Bm9", "C#m7", "Dmaj9", "E6", "E7sus4", "E7sus4"])   # 15 立ち上げ
scene("大流星", 10, "drop", DROP + DROP[:2])             # 16 ドロップ3（大きな流れ星が落ちる）
scene("ひとつ星", 4, "solo", DROP)                       # 17 ソロ
scene("帰り道", 8, "verse", A)                           # 18 A まん中から
scene("流れ星4", 8, "chorus", SABI)                      # 19 サビ 食って入る
scene("にせ3", 4, "pre", ["Bm9", "C#m7", "E7sus4", "E7sus4"])   # 20 にせの立ち上げ
scene("しずかな丘", 4, "break", QUIET)                   # 21 静か たたみかけ
scene("朝", 8, "outro", ["Dmaj9", "E6", "C#m7", "F#m9", "Dmaj9", "E7sus4", "Amaj9", "Amaj9"])   # 22 ソロ → 新しい旋律を1回だけ
SCL = {9, 11, 1, 2, 4, 6, 8}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_bass
DR = S.track("夢のリード（旋律・主役）", "lead", patch="kfbDreamLead", volume=0.07, mono=True, pan=0.04, reverb=0.3, fx=[LP(5600), {"type": "delay", "beats": 0.75, "mix": 0.16, "feedback": 0.26}])
GLK = S.track("グロッケン（星・はじめの旋律）", "lead", patch="kfbGlocken", volume=0.05, mono=True, pan=-0.24, reverb=0.36, fx=[LP(6400), {"type": "delay", "beats": 0.5, "mix": 0.2, "feedback": 0.3}])
SAW = [S.track(f"すべり落ちるスーパーソウ{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.02, pan=0.0, reverb=0.16, duck=DUCK, fx=rack_supersaw(180, 4200)) for i in range(5)]
PAD = [S.track(f"きらきらのパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.018, pan=0.0, reverb=0.4, duck=0.25, fx=[LP(6000)]) for i in range(2)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
FMB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.03, pan=0, duck=0.3, fx=rack_bass() + [LP(2200)])
CK, CS = crush_tracks(S, 0.13, 0.08, bits=5)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.038, 0.1, 0.34), FXT("効果音2（きらめき・レーザー・ぴょん）", 0.034, -0.12, 0.34)])
CH = {}

def lr(b, lo=28): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def saw(b, pat="x-------x-------", lo=60, fall=False):         # fall=True: 和音の最後の音が下へすべり落ちる
    v = wide9(S.chords[b].split("|")[0], lo, len(SAW))
    for j, t in enumerate(SAW):
        s = grid(pat, lambda i, j=j: v[j]).split()
        if fall:
            for k in range(len(s) - 1, -1, -1):
                if not s[k].startswith("R"): s[k] = s[k] + "\\"; break
        t.bar(b, " ".join(s))
def pad(b, c=66): v = sorted(voice(S.chords[b], c, 2)); [t.bar(b, grid("x---------------", lambda i, j=j: v[j])) for j, t in enumerate(PAD)]
BP = [("x-------..x--x--", [0, 12, 7]), ("x--x------x-----", [0, 12, 7]), ("x-------x--x..x-", [0, 7, 12, 10]), ("x-----x---x--x--", [0, 10, 12, 7])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x---------x-----", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, grid(p_, f))
def star(b, at=2.0, k=0, chop=True):                       # 流れ星: 高い所から、グロッケンと声の「き・ら」が降ってくる
    ts = tones(b, 72, 96); top = len(ts) - 1 - (k % 3); seq = [ts[max(0, top - q)] for q in range(5)]
    GLK.bar(b, f"R:{at:g} " + " ".join(f"{N(m)}:0.25" for m in seq[:-1]) + f" {N(seq[-1])}:{4 - at - 1:g}")
    if chop and at + 2.0 <= 4:
        vs = [m - 12 for m in seq[1:5]]; CH[b] = f"R:{at + 0.5:g} {N(vs[0])}:0.5:き {N(vs[1])}:0.25:ら R:0.25 {N(vs[3])}:{4 - at - 1.5:g}:ら"
    FXB.add(b, at, "kira", 1)
def meteor(b, at=0.0):                                     # 大きな流れ星が落ちる: ひずんだキックの衝撃・サブドロップ・グリッチ
    CK.bar(b, (f"R:{at:g} " if at else "") + f"x:1 x:0.25 x:0.25" + (f" R:{4 - at - 1.5:g}" if 4 - at - 1.5 > 1e-6 else ""))
    CS.bar(b, (f"R:{at + 1:g} " if at + 1 else "") + "x:0.125 x:0.125 x:0.125 x:0.125" + (f" R:{4 - at - 1.5:g}" if 4 - at - 1.5 > 1e-6 else ""))
    FXB.add(b, at, "subdrop", 2); FXB.add(b, at + 1, "glitch", 1)
def tail(b, pitch, at=2.0, beats=1.5): DR.bar(b, f"R:{at:g} " + tape_stop(pitch, beats, 12) + (f" R:{4 - at - beats:g}" if 4 - at - beats > 1e-6 else ""))

THEME = ["E6:0.5 R:0.25 C#6:0.25 A5:0.5 F#6:1 R:0.5 E6:0.5 C#6:0.5", "B5:0.75 C#6:0.25 E6:1 R:0.5 G#5:0.5 B5:1",
         "C#6:0.5 R:0.25 E6:0.25 G#6:0.5 E6:1 R:0.5 C#6:0.5 B5:0.5", "A5:2.5 R:0.5 C#6:0.25 E6:0.25 A6:0.5",
         "D6:0.5 R:0.25 B5:0.25 F#5:0.5 D6:1 R:0.5 C#6:0.5 B5:0.5", "Db6:0.5 R:0.25 Bb5:0.25 F5:0.5 Db6:1 R:0.5 C6:0.5 Bb5:0.5",
         "C6:0.5 R:0.25 A5:0.25 E5:0.5 C6:1 R:0.5 B5:0.5 A5:0.5", "B5:2 R:1 E6:0.5 D6:0.5"]
def theme(b, k, tr=None): (tr or DR).bar(b, THEME[k % 8])
def ph(b, pat, steps_, lo=69, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    DR.bar(b, grid(pat, lambda i: max(62, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 93))))
ST = {   # この曲の句のリズム（2ステップに合わせて、2拍めのウラを空ける）
 "2小節": [("x.x...x.x.......", "0 1 2 3"), ("x--.x.x-x-------", "4 3 2 3")],
 "下りる": [("x.x.x...x.x.x---", "6 5 4 3 2 1"), ("x---x...x-------", "4 3 1"), ("x.x.x...x.x.x---", "5 4 3 2 1 0"), ("x-------x-......", "1 0")],
 "3小節": [("x.x...x-x.x-----", "0 1 2 1 3"), ("x...x.x.x-------", "4 3 2 3"), ("x-----------....", "1")],
 "5小節": [("x.x.x---x-------", "0 1 2 4"), ("..x.x...x-------", "3 2 1"), ("x-------x-------", "1 0"), ("..x.x.x.x---x---", "2 3 4 5 4"), ("x-----------....", "3")],
 "長い": [("x.x.x-----------", "0 1 2"), ("x---------------", "2"), ("....x.x.x-------", "3 2 4"), ("x-----------....", "3")],
 "連打": [("x.x.x.x...x-----", "1 1 1 1 5"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x...x-----", "0 0 0 0 4"), ("x-------x...x...", "3 2 1")],
 "まん中": [("........x.x...x-", "0 1 2"), ("x-------x.x...x-", "3 2 1 2"), ("........x.x...x-", "1 2 4"), ("x-----------....", "3")],
 "食う": [("x---x...x.x.x---", "2 1 0 1 2"), ("--..x.x.x-------", "2 1 0"), ("x---x...x.x.x---", "3 2 1 2 4"), ("--..x-----------", "3")],
 "たたみ": [("x.x.x-......x-..", "0 1 2 4"), ("x.x.x-..x.x.x---", "2 1 0 1 2 3")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 69, off)
LASTMEL = {4: "F#5:1 A5:0.5 B5:0.5 E6:2", 5: "D6:1 B5:0.5 A5:0.5 E5:2", 6: "A5:0.5 C#6:0.5 E6:1 C#6:2", 7: "A5:4"}   # 最後に1回だけの新しい旋律

TWO = [dict(k="x.......x.x.....", s="....X.......X...", h="..x...x...x...x."), dict(k="x.....x...x.....", s="....X.......X..o", h="..x...x...x.x.x."),
       dict(k="x.......x.....x.", s="....X..o....X...", h="..x...x.x.x...x."), dict(k="x.....x.x.......", s="....X.......X...", h="..x.x.x...x...x.")]
def two(b, k, cr=False): G_ = TWO[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def brk_soft(b, k, cr=False): put_bar(D, b, {"k": ("x.........x.....", "x.....x...x.....")[k % 2], "s": ("....o.......o...", "....o..o....o...")[k % 2], "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
CHD = ["{a}:0.25:き {a}:0.25:ら R:0.5 {b}:0.25:き {c}:0.75:ら R:2", "R:1.5 {c}:0.25:き R:0.25 {b}:0.25:ら {a}:0.25:き {c}:1:ら R:0.5"]

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "綿あめの雲":                                     # 始まり: 最後のサビの旋律を、グロッケンが1人で（パッドだけ添える）
        theme(b, i, GLK); pad(b)
        if i == 3: FXB.add(b, 2, "up", 2)
    elif n in ("流れ星ドロップ", "星くずドロップ", "大流星"):   # ドロップ: 半分の速さ、すべり落ちる和音、声の「き・ら」、星
        kfb_half(D, b, i, cr=i % 4 == 0); bass(b); saw(b, "x-------x-..x---" if i % 2 else "x-------x-------", fall=i % 2 == 1)
        ts = tones(b, 67, 79); CH[b] = CHD[i % 2].format(a=N(ts[-1]), b=N(ts[-2]), c=N(ts[0]))
        if i % 2 == 1: star(b, 2.0, i, chop=False)
        if n == "大流星" and i in (0, 4, 8): meteor(b, 0.0)
        if n == "星くずドロップ" and i == 6: meteor(b, 2.0)
        if n == "大流星" and i >= 6: theme(b, i - 6)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: break_crumble(D, b, i)
    elif n == "見上げる":                                      # 止まる: 何も鳴らさず、星が1つ
        if i == 0: star(b, 1.0, 0)
        else: FXB.add(b, 2, "up", 2)
    elif n in ("流れ星", "流れ星4"):                           # サビ: 2ステップ＋浅いポンプ、夢のリードの芯の旋律、流れ星
        two(b, i, cr=i % 4 == 0); bass(b); saw(b, "x-------x-------" if i % 2 == 0 else "x-------x-..x---")
        if i < 8: theme(b, i)
        else: line(b, "2小節" if n == "流れ星" else "食う", i, off=2)
        if i % 4 == 3: star(b, 2.0, i); tail(b, N(tones(b, 76, 88)[-1]), 0.0, 1.5) if i >= 8 else None
        if i == 0: FXB.add(b, 0, "impact", 1.5)
        if last: break_crumble(D, b, i)
    elif n in ("流れ星2", "流れ星3"):                          # サビ（別の和音）: 半音ずつ下がる
        two(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, "x---x---x-..x---"); line(b, "5小節" if n == "流れ星2" else "連打", i, off=2)
        if i % 5 == 4: star(b, 2.0, i)
        if last: break_crumble(D, b, i)
    elif n in ("夢のソロ", "ひとつ星"):                        # ソロ: 夢のリードが細かく、最後に大きな流れ星
        kfb_half(D, b, i, cr=i % 4 == 0); bass(b); saw(b, "x-------x-------")
        ts = tones(b, 69, 93); j = (i * 2) % max(1, len(ts) - 6)
        if i == L - 1: DR.bar(b, " ".join(f"{N(ts[j + q])}:0.25" for q in range(6)) + " " + tape_stop(N(ts[j + 6]), 2.5, 12)); star(b, 1.5, i, chop=False)
        else: DR.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4, 3, 5)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 4])}:2")
    elif n in ("ひそひそ", "夜店のあかり", "願いごと", "雲の上", "夜明け前", "帰り道"):   # A・新しい歌・早口
        two(b, i + 2, cr=i % 8 == 0); bass(b)
        kd = {"ひそひそ": "下りる", "夜店のあかり": "3小節", "願いごと": "2小節", "雲の上": "長い", "夜明け前": "3小節", "帰り道": "まん中"}[n]; line(b, kd, i, off=1)
        pad(b) if i % 2 == 0 else saw(b, "x-------........", 58)
        if n == "ひそひそ" and i % 2 == 1: CH[b] = "R:2.75 " + " ".join(f"{N(m)}:0.25:{'き' if q % 2 == 0 else 'ら'}" for q, m in enumerate(tones(b, 64, 79)[-2:][::-1])) + " R:0.75"
        if i % 4 == 3: star(b, 2.5, i, chop=False)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("にせ", "にせ2", "にせ3"):                     # にせの立ち上げ → 夢のリードがすべり落ちて、静かへ
        bass(b); (saw(b, "x.x.x.x.x.x.x.x."), snare_build(D, b, min(3, i * 4 // L))) if i < L - 2 else saw(b, "x---------------", 58)
        if i == L - 3: FXB.add(b, 0, "up", 4)
        if i == L - 2: stop_bar(DR, "E6", b, 0.0, 2.0, 12); FXB.add(b, 0, "down", 4)
        if i == L - 1: pad(b, 64)
    elif n == "星が近づく":                                    # 立ち上げ: スネアが詰まる。最後の1拍は全員休み
        bass(b) if i < L - 1 else SUB.bar(b, grid("x-----------....", lambda q: lr(b)))
        saw(b, "x.x.x.x.x.x.x.x." if i >= 3 else "x---x---x---x---"); snare_build(D, b, min(3, i // 2 + (1 if i >= 4 else 0)))
        if i == 3: FXB.add(b, 0, "up", 8)
    elif n == "しずかな丘":                                    # 静か: ブレイクビーツを弱く、パッドと、星
        brk_soft(b, i, cr=i == 0); bass(b, long=True); pad(b, 64); line(b, "たたみ", i, off=-1)
        if i == 2: star(b, 1.0, i)
    elif n == "朝":                                            # 終わり: 夢のリードのソロ → それまで1度も出てこない旋律を1回だけ → 最後の1音
        if i < 4:
            kfb_half(D, b, i, cr=i == 0); bass(b); saw(b, "x-------x-------")
            ts = tones(b, 69, 93); j = (i * 2) % max(1, len(ts) - 6); DR.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3)[q % 4]])}:0.25" for q in range(8)) + f" {N(ts[j + 4])}:2")
        else:
            DR.bar(b, LASTMEL[i]); pad(b, 66); bass(b, long=True)
            if i < L - 1: two(b, i, cr=i == 4); saw(b, "x---------------", 58)
            else: put_bar(D, b, {"k": "x" + "." * 15, "s": "." * 16, "h": "." * 16, "t": "." * 16, "c": "c" + "." * 15}); star(b, 1.0, i)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（2ステップ・165・イ長調・約4分27秒）。夏祭りの帰り道、わたあめの雲から流れ星が降る物語。"
          "夢のリードの旋律、すべり落ちるスーパーソウ（浅いポンプ）、グロッケン、声の「き・ら」。句の終わりで最後の音がすべり落ち、星が高い所から降る。"
          "大きな流れ星はひずんだ衝撃とサブドロップ。最後のサビの旋律をグロッケンが先に鳴らして始まり、1度も出てこなかった旋律を1回だけ鳴らして終わる。形はくじ（種 8907）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"綿あめの雲": 17.0, "流れ星ドロップ": 1.5, "見上げる": 2.0, "流れ星": 1.5, "夢のソロ": 1.5, "ひそひそ": 1.5, "夜店のあかり": 1.5, "願いごと": 1.5,
                                         "流れ星2": 1.5, "にせ": 1.5, "雲の上": 1.5, "星くずドロップ": 1.5, "にせ2": 1.5, "夜明け前": 1.5, "流れ星3": 1.5, "星が近づく": 1.5,
                                         "大流星": 1.5, "ひとつ星": 1.5, "帰り道": 1.5, "流れ星4": 1.5, "にせ3": 1.5, "しずかな丘": 2.3, "朝": 1.8},
     swing=0.15, feel="laid", human=0.32)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.16)
from cc_fix import fix as _fix; _fix(sys.argv[1])
