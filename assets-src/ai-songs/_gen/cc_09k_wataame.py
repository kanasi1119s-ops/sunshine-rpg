# CC 09「わたあめ流星群」（作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（あと乗りの半分の速さ）。165・イ長調。約4分22秒。
# 2026-12-02 人間「kawaiifutureベースでキュートコア一から作り直して」→ 前の CC09 を捨てて、一から作った。
# 芯（cc2_lib から）: キックで凹むスーパーソウ（ふくらむ音）／夢のリード（主役の旋律）／あと乗りの半分の速さ＋場面の終わりの崩し／
#   テトの声のチョップ（キュート。「きら」）／グロッケンのきらめき／テープストップ／かわいい効果音。
# 形: くじ（form_dice.py --skeleton 6907 262 165 --min-chorus 2）。始まり＝最後のサビの旋律を、グロッケンが先に1人で鳴らす（4小節を前に足した）／
#   終わり＝それまで1度も出てこない新しい旋律を、最後に1回だけ鳴らして終わる。
# 物語: 夏祭りの帰り道、わたあめみたいな雲から流れ星がたくさん降ってくる。願いごとを数えているうちに、夜が明けそうになる。
# この曲だけのもの: 「流れ星」＝ 句の終わりで、夢のリードの最後の音がテープストップのように1オクターブすべり落ち、
#   声の「き・ら」とグロッケンが、高い所から下へ星のように降ってくる（降る高さと場所は毎回ちがう）。
from cc2_lib import *
VOCAL = False

S = Song("99", "wataame", "わたあめ流星群（仮）", "Cotton Candy Meteor Shower", 165, 4, "A", "major", "キュートコア × Kawaii future bass（インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space hall --space-wet 0.12"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Dmaj9", "E6", "C#m7", "F#m9", "Bm9", "C#7", "F#m9", "E7sus4"]               # C#7（Ⅲ7）で ふっと上を向く
NEW = ["Bm9", "C#m7", "Dmaj7#11", "E6", "Fmaj7", "E7sus4"]; QUIET = ["Dmaj7#11", "C#m7", "Bm9", "Amaj9"]
A = ["Amaj9", "Gmaj7", "F#m9", "Dmaj7#11"]; LASTW = ["Amaj9", "Gmaj7", "F#m9", "Dmaj7#11", "E6", "Amaj9"]
scene("綿あめの雲", 4, "intro", SABI[:4])                   # 0 最後のサビの旋律をグロッケンが先に
scene("夜店のあかり", 8, "verse", NEW)                      # 1 新しい歌 3小節の句
scene("流れ星", 16, "chorus", SABI)                         # 2 サビ 食って入る
scene("見上げる", 4, "verse", NEW)                          # 3 新しい歌 低い→跳ぶ
scene("しずかな丘", 16, "break", QUIET)                     # 4 静か 5小節の句
scene("流れ星2", 16, "chorus", SABI)                        # 5 サビ 低い→跳ぶ
scene("きらきら落ちる", 8, "drop", SABI[:4])                # 6 ドロップ
scene("願いごと", 10, "verse", NEW)                         # 7 新しい歌 低い→跳ぶ
scene("流れ星3", 8, "chorus", SABI)                         # 8 サビ 4小節のばす
scene("にせ", 8, "pre", ["Bm9", "C#m7", "Dmaj7#11", "E6", "Fmaj7", "Fmaj7", "E7sus4", "E7sus4"])   # 9 にせの立ち上げ
scene("ゆっくり落ちる", 8, "chorus", SABI)                  # 10 サビ（半分）休みからのばす
scene("流れ星4", 8, "chorus", SABI)                         # 11 サビ 下りてくる
scene("雲の上", 16, "verse", A)                             # 12 A 4小節のばす
scene("ひそひそ", 8, "verse", A)                            # 13 早口 連打→跳ぶ
scene("きらきら落ちる2", 8, "drop", SABI[:4])               # 14 ドロップ
scene("ひそひそ2", 12, "verse", A)                          # 15 早口 食って入る
scene("夢のソロ", 8, "solo", SABI)                          # 16 ソロ
scene("朝が来る前に", 8, "verse", NEW + NEW[:2])            # 17 新しい歌 3小節の句
scene("最後のお願い", 6, "verse", LASTW)                    # 18 A 連打 → 新しい旋律を1回だけ
SCL = {9, 11, 1, 2, 4, 6, 8}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_bass
DR = S.track("夢のリード（旋律・主役）", "lead", patch="kfbDreamLead", volume=0.07, mono=True, pan=0.04, reverb=0.3, fx=[LP(5600), {"type": "delay", "beats": 0.75, "mix": 0.16, "feedback": 0.26}])
GLK = S.track("グロッケン（星・はじめの旋律）", "lead", patch="kfbGlocken", volume=0.05, mono=True, pan=-0.24, reverb=0.36, fx=[LP(6400), {"type": "delay", "beats": 0.5, "mix": 0.2, "feedback": 0.3}])
SAW = [S.track(f"ふくらんで凹むスーパーソウ{i + 1}", "lead", patch="kfbSupersawSwell", volume=0.02, pan=0.0, reverb=0.16, duck=0.6, fx=rack_supersaw(180, 4200)) for i in range(5)]
PAD = [S.track(f"きらきらのパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.018, pan=0.0, reverb=0.4, duck=0.3, fx=[LP(6000)]) for i in range(2)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.4)
FMB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.032, pan=0, duck=0.4, fx=rack_bass() + [LP(2200)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.038, 0.1, 0.34), FXT("効果音2（きらめき・レーザー・ぴょん）", 0.034, -0.12, 0.34)])
CH = {}

def lr(b, lo=28): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def saw(b, pat="x-------x-------", lo=60): pump_chords(S, SAW, b, pat, lo)
def pad(b, c=66): v = sorted(voice(S.chords[b], c, 2)); [t.bar(b, grid("x---------------", lambda i, j=j: v[j])) for j, t in enumerate(PAD)]
BP = [("x-------..x-----", [0, 12, 7]), ("x-----x---..x---", [0, 7, 12, 10]), ("x---------x-..x-", [0, 12, 7]), ("x-------x-..x---", [0, 10, 12, 7])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x-------x-------", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, grid(p_, f))
def star(b, at=2.0, k=0, chop=True):                       # 流れ星: 高い所から、グロッケンと声の「き・ら」が降ってくる
    ts = tones(b, 72, 96); top = len(ts) - 1 - (k % 3); seq = [ts[max(0, top - q)] for q in range(5)]
    GLK.bar(b, f"R:{at:g} " + " ".join(f"{N(m)}:0.25" for m in seq[:-1]) + f" {N(seq[-1])}:{4 - at - 1:g}")
    if chop:
        vs = [m - 12 for m in seq[1:5]]; CH[b] = f"R:{at + 0.25:g} " + " ".join(f"{N(m)}:0.25:{'き' if q % 2 == 0 else 'ら'}" for q, m in enumerate(vs[:3])) + f" {N(vs[3])}:{4 - at - 1:g}:ら"
    FXB.add(b, at, "kira", 1)

THEME = ["E6:0.5 R:0.25 C#6:0.25 A5:0.5 F#6:1 R:0.5 E6:0.5 C#6:0.5", "B5:0.75 C#6:0.25 E6:1 R:0.5 G#5:0.5 B5:1",
         "C#6:0.5 R:0.25 E6:0.25 G#6:0.5 E6:1 R:0.5 C#6:0.5 B5:0.5", "A5:2.5 R:0.5 C#6:0.25 E6:0.25 A6:0.5",
         "D6:0.5 R:0.25 B5:0.25 F#5:0.5 D6:1 R:0.5 C#6:0.5 B5:0.5", "G#5:0.75 B5:0.25 F6:1 R:0.5 C#6:0.5 G#5:1",
         "A5:0.5 C#6:0.5 F#6:1.5 E6:0.5 C#6:1", "B5:2 R:1 E6:0.5 D6:0.5"]
def theme(b, k, tr=None): (tr or DR).bar(b, THEME[k % 8])
def tail(b, pitch, at=2.0, beats=1.5):                     # 流れ星の尾: 最後の音が1オクターブすべり落ちる
    DR.bar(b, f"R:{at:g} " + tape_stop(pitch, beats, 12) + (f" R:{4 - at - beats:g}" if 4 - at - beats > 1e-6 else ""))
def ph(b, pat, steps, lo=69, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    DR.bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 93)))
ST = {
 "3小節": [("x.x...x-x.x-----", "0 1 2 1 3 2"), ("x...x.x.x-------", "4 3 2 3"), ("x-----------....", "1")],
 "食う": [("x---x...x.x.x---", "2 1 0 1 2"), ("--..x.x.x-------", "2 1 0"), ("x---x...x.x.x---", "3 2 1 2 4"), ("--..x-----------", "3")],
 "跳ぶ": [("x.x.....x-x-x---", "-3 -2 3 2 1"), ("..x.x...x-------", "0 1 3"), ("x.x.....x-x-x---", "-2 -1 4 3 2"), ("x-------....x...", "2 1")],
 "5小節": [("x.x.x---x-------", "0 1 2 4"), ("..x.x...x-------", "3 2 1"), ("x-------x-------", "1 0"), ("..x.x.x.x---x---", "2 3 4 5 4"), ("x-----------....", "3")],
 "長い": [("x.x.x-----------", "0 1 2"), ("x---------------", "2"), ("....x.x.x-------", "3 2 4"), ("x-----------....", "3")],
 "休み": [("....x.x.x.x-----", "0 1 2 4"), ("....x.x.x-------", "3 2 1"), ("....x.x.x.x-----", "1 2 3 5"), ("....x-----------", "4")],
 "下りる": [("x.x.x.x.x---x---", "6 5 4 3 2 1"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x---x---", "5 4 3 2 1 0"), ("x-------x-......", "1 0")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x-------", "0 0 0 0 4"), ("x-------x...x...", "3 2 1")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 69, off)
LASTMEL = {2: "A5:1.5 C#6:0.5 E6:1 G#5:1", 3: "F#5:1 A5:0.5 G#5:0.5 C#6:2", 4: "B5:1 G#5:0.5 B5:0.5 E6:2", 5: "A5:4"}   # 最後に1回だけの新しい旋律

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "綿あめの雲":                                     # 始まり: 最後のサビの旋律を、グロッケンが1人で（パッドだけ添える）
        theme(b, i, GLK); pad(b)
        if i == 3: FXB.add(b, 2, "up", 2)
    elif n in ("流れ星", "流れ星2", "流れ星3", "流れ星4"):       # サビ: あと乗りの半分の速さ＋凹む和音、夢のリード、流れ星
        kfb_half(D, b, i, cr=i % 4 == 0); bass(b); saw(b, "x-------x-..x---" if i % 2 else "x-------x-------")
        mode = {"流れ星": None, "流れ星2": "跳ぶ", "流れ星3": "長い", "流れ星4": "下りる"}[n]
        if mode is None or (n == "流れ星2" and i < 8): theme(b, i)
        else: line(b, mode if not (n == "流れ星" and i >= 8) else "食う", i, off=2)
        if n == "流れ星" and i >= 8: line(b, "食う", i, off=2)
        if i % 4 == 3: star(b, 2.0, i); tail(b, N(tones(b, 76, 88)[-1]), 0.0, 1.5) if mode in ("長い",) else None
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: break_crumble(D, b, i)
    elif n in ("夜店のあかり", "見上げる", "願いごと", "朝が来る前に"):   # 新しい歌: まっすぐ4つ打ち、夢のリードの句
        four_kfb(D, b, cr=i == 0); bass(b); saw(b, "x-------........", 58) if i % 2 == 0 else pad(b)
        line(b, {"夜店のあかり": "3小節", "見上げる": "跳ぶ", "願いごと": "跳ぶ", "朝が来る前に": "3小節"}[n], i, off=1)
        if i % 4 == 3: star(b, 2.5, i, chop=i % 8 == 3)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n == "しずかな丘":                                    # 静か: 4つ打ちを弱く、パッドと夢のリード、星がときどき
        put_bar(D, b, {"k": "x.......x.......", "s": "................", "h": "..x...x...x...x.", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        bass(b, long=True); pad(b, 64); line(b, "5小節", i, off=-1)
        if i % 5 == 4: star(b, 1.0, i)
        if last: FXB.add(b, 0, "up", 4)
    elif n in ("きらきら落ちる", "きらきら落ちる2"):            # ドロップ: 旋律なし。凹む和音、星が次々に降る、声の「きら」の連打
        kfb_half(D, b, i + 1, cr=i % 4 == 0); bass(b); saw(b, "x.xx.x.xx.xx.x.x" if n == "きらきら落ちる2" else "x---x.x.x---x.x.")
        if i % 2 == 0: CH[b] = stutter_chop(N(tones(b, 72, 84)[-1]), "き", 4, 0.25, (N(tones(b, 64, 76)[-1]), 1.0, "ら")) + " R:2"
        else: star(b, 0.5 + (i % 3) * 0.5, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if i % 4 == 2: FXB.add(b, 3, "laser", 1)
        if last: break_crumble(D, b, i)
    elif n == "にせ":
        bass(b); (saw(b, "x.x.x.x.x.x.x.x."), snare_build(D, b, min(3, i * 4 // L))) if i < L - 2 else saw(b, "x---------------", 58)
        if i == L - 3: FXB.add(b, 0, "up", 4)
        if i == L - 2: stop_bar(DR, "E6", b, 0.0, 2.0, 12); FXB.add(b, 0, "down", 4)
        if i == L - 1: pad(b, 64)
    elif n == "ゆっくり落ちる":                                # サビ（半分）: ドラムは頭だけ、和音はのばす
        put_bar(D, b, {"k": "x...............", "s": "........X.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        bass(b, long=True); saw(b, "x---------------", 58); pad(b); line(b, "休み", i, off=1)
        if i % 4 == 3: star(b, 2.0, i)
    elif n == "雲の上":                                        # A: 4つ打ち、夢のリードがのばす
        four_kfb(D, b, cr=i % 8 == 0) if i >= 4 else put_bar(D, b, {"k": "x.......x.......", "s": "........X.......", "h": "..x...x...x...x.", "t": "." * 16, "c": "." * 16})
        bass(b); pad(b) if i % 2 == 0 else saw(b, "x-------........", 58); line(b, "長い", i, off=1)
        if i % 4 == 3: tail(b, N(tones(b, 76, 88)[-1]), 2.0, 1.5); star(b, 2.5, i, chop=False)
        if last: break_crumble(D, b, i)
    elif n in ("ひそひそ", "ひそひそ2"):                       # 早口: 細かい句、声の「きら」がささやき返す
        four_kfb(D, b, cr=i % 6 == 0); bass(b); saw(b, "x---..x---..x---" if i % 2 else "x-------........", 58)
        line(b, "連打" if n == "ひそひそ" else "食う", i)
        if i % 2 == 1: CH[b] = "R:2.5 " + " ".join(f"{N(m)}:0.25:{'き' if q % 2 == 0 else 'ら'}" for q, m in enumerate(tones(b, 64, 79)[-3:][::-1])) + " R:0.75"
        if last: break_crumble(D, b, i)
    elif n == "夢のソロ":                                      # ソロ: 夢のリードが細かく、最後に大きな流れ星
        kfb_half(D, b, i, cr=i % 4 == 0); bass(b); saw(b, "x-------x-------")
        ts = tones(b, 69, 93); j = (i * 2) % max(1, len(ts) - 6)
        if i == L - 1: DR.bar(b, " ".join(f"{N(ts[j + q])}:0.25" for q in range(6)) + " " + tape_stop(N(ts[j + 6]), 2.5, 12)); star(b, 1.5, i)
        else: DR.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4, 3, 5)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 4])}:2")
        if i == 3: star(b, 2.0, i, chop=False)
    elif n == "最後のお願い":                                  # 終わり: 連打の句 → それまで1度も出てこない旋律を1回だけ → 最後の1音
        if i < 2: four_kfb(D, b, cr=i == 0); bass(b); line(b, "連打", i); saw(b, "x-------x-------")
        else:
            DR.bar(b, LASTMEL[i]); pad(b, 66); bass(b, long=True)
            if i < L - 1: put_bar(D, b, {"k": "x.......x.......", "s": "........X.......", "h": "x.x.x.x.x.x.x.x.", "t": "." * 16, "c": ("c" if i == 2 else ".") + "." * 15}); saw(b, "x---------------", 58)
            else: put_bar(D, b, {"k": "x...............", "s": "................", "h": "................", "t": "." * 16, "c": "c" + "." * 15}); star(b, 1.0, i)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（165・イ長調・約4分22秒）。夏祭りの帰り道、わたあめの雲から流れ星が降る物語。"
          "夢のリードの旋律、ふくらんで凹むスーパーソウ、グロッケン、声の「き・ら」。句の終わりで最後の音がすべり落ち、星が高い所から降ってくる。"
          "最後のサビの旋律をグロッケンが先に鳴らして始まり、最後は1度も出てこなかった旋律を1回だけ鳴らして終わる。形はくじ（種 6907）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"綿あめの雲": 3.0, "夜店のあかり": 1.5, "流れ星": 1.5, "見上げる": 1.5, "しずかな丘": 2.5, "流れ星2": 1.5, "きらきら落ちる": 1.5,
                                         "願いごと": 1.5, "流れ星3": 1.5, "にせ": 1.5, "ゆっくり落ちる": 2.0, "流れ星4": 1.5, "雲の上": 1.5, "ひそひそ": 1.5,
                                         "きらきら落ちる2": 1.5, "ひそひそ2": 1.5, "夢のソロ": 1.5, "朝が来る前に": 1.5, "最後のお願い": 2.0},
     swing=0.0, feel="laid", human=0.32)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.16)
from cc_fix import fix as _fix; _fix(sys.argv[1])
