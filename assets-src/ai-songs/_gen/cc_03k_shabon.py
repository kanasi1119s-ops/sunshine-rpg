# CC 03「シャボン玉の通学路」（作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass。4分の4・150・ホ長調。158小節・約4分13秒。
# 2026-12-02 人間「キュートコアっぽさまったくないね。kawaiifutureベースでキュートコア一から作り直して」→ 前の CC03（ジャングル × ベル）を捨てて、一から作った。
# 芯（cc2_lib.py の道具から、この曲で使うもの）: キックで凹むスーパーソウの和音（ポンプ）／半分の速さ＋場面の終わりのブレイクコアの崩し／
#   テトの声のチョップ（キュート1種類。「ぷ・ぷ・ぷ」）／ピロピロピロピーン（矩形波のプラック）／テープストップ／泡・きゅっ・きらめきの効果音。
# 主役の音: 矩形波のリード（kfbSquareLead・高い所を少しこもらせる）が旋律。ベルは飾りだけ。
#   k2（2026-12-02 人間「03のリードの音を変えよう」）: 丸いプラック（kfbBoops）から矩形波のリードに替えた。
# 形: くじ（form_dice.py --skeleton 6301 262 150 --min-chorus 2）。始まり＝歌なしのフックを全員で／終わり＝くじは「テンポを落とす」だが CC02 と同じになるので、
#   「泡が全部はじけて、最後の1音で止まる」に変えた。リズムの取り方: くじの主は4つ打ち → サビとフックだけ4つ打ち、ほかは KFB の半分の速さ。
# 物語: 登校中にシャボン玉を見つけて追いかけ、遅刻ぎりぎりで校門にすべりこむ。
# この曲だけのもの: 「泡がはじける」＝ サビとフックで、和音が半拍だけ止まる（すき間に「ぽっ」と泡の音と声の「ぷ」）。止まる位置は小節ごとにずれる。
from cc2_lib import *
VOCAL = False

S = Song("99", "shabon", "シャボン玉の通学路（仮）", "Bubble Route to School", 150, 4, "E", "major", "キュートコア × Kawaii future bass（インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.08"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
HOOK = ["Amaj9", "B6", "G#m7", "C#m9"]
SABI = ["Amaj9", "B6", "G#m7", "C#m9", "F#m9", "Fm7", "Emaj9", "E7"]                   # 半音ずつ下がる（F#m9 → Fm7 → Emaj9）KFB の進み方
OTHER = ["C#m9", "Cmaj7", "Bm7", "E7", "Amaj9", "Am6", "G#m7", "Gmaj7"]                 # 別の和音: 半音ずつ下がりつづける
A = ["Emaj9", "C#m9", "Amaj7#11", "B7sus4"]; NEW = ["F#m9", "G#m7", "Amaj9", "Bsus4", "Cmaj7", "B7sus4"]; QUIET = ["Amaj9", "G#m7", "F#m9", "Emaj9"]
scene("泡のフック", 4, "intro", HOOK)            # 0 始まり: 歌なしのフックを全員で
scene("ストローのソロ", 8, "solo", HOOK)          # 1 ソロ
scene("ふーっ", 16, "verse", A)                    # 2 早口 低い→跳ぶ
scene("シャボン玉", 12, "chorus", SABI)           # 3 サビ 休みからのばす
scene("ひと息", 4, "break", QUIET)                 # 4 静か 連打→跳ぶ
scene("虹色", 8, "chorus", OTHER)                 # 5 サビ（別の和音）たたみかけ
scene("曲がり角", 12, "verse", A)                  # 6 A まん中から
scene("にせ1", 4, "pre", ["F#m9", "G#m7", "Amaj9", "B7sus4"])   # 7
scene("信号", 4, "verse", A)                       # 8 A まん中から
scene("早口", 6, "verse", NEW)                     # 9 早口 3小節の句
scene("にせ2", 8, "pre", ["F#m9", "G#m7", "Amaj9", "B6", "Cmaj7", "Cmaj7", "B7sus4", "B7sus4"])  # 10
scene("ぽこぽこのソロ", 8, "solo", HOOK)          # 11 ソロ
scene("風に乗る", 12, "verse", NEW)               # 12 新しい歌 2小節の句
scene("見つけた", 4, "verse", A)                   # 13 A 食って入る
scene("公園のベンチ", 16, "break", QUIET)         # 14 静か 3小節の句
scene("坂道", 12, "verse", A)                      # 15 A 低い→跳ぶ
scene("校門が見える", 6, "verse", NEW)            # 16 新しい歌 まん中から
scene("虹色2", 10, "chorus", OTHER + ["Amaj9", "B7sus4"])  # 17 サビ（別の和音）5小節の句
scene("すべりこみ", 8, "chorus", SABI)            # 18 サビ 連打→跳ぶ → 最後の1音で止まる
SCL = {4, 6, 8, 9, 11, 1, 3}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_pluck, rack_bass
BOOP = S.track("矩形波のリード（旋律・主役）", "lead", patch="kfbSquareLead", volume=0.062, mono=True, pan=0.04, reverb=0.22, fx=[LP(4800), {"type": "delay", "beats": 0.75, "mix": 0.14, "feedback": 0.22}])
PIRO = S.track("ピロピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.04, mono=True, pan=-0.22, reverb=0.18, fx=rack_pluck(0.75) + [LP(5600)])
BELL = S.track("鉄琴（飾り）", "lead", patch="kfbGlocken", volume=0.03, mono=True, pan=0.3, reverb=0.3, fx=[LP(5400)])
SAW = [S.track(f"ポンプするスーパーソウ{i + 1}", "lead", patch="kfbSupersaw", volume=0.022, pan=0.0, reverb=0.12, duck=0.62, fx=rack_supersaw(180, 4600)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.4)
FMB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.04, pan=0, duck=0.4, fx=rack_bass() + [LP(2600)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.3), FXT("効果音2（泡・きゅっ・きらめき・グリッチ）", 0.04, -0.12, 0.24)])
CH = {}                                                                        # 声のチョップ（小節 → 文字列）

def lr(b, lo=28): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
POP = ["x---x---x-..x---", "x---x-..x---x---", "x-..x---x---x---", "x---x---x---x-.."]        # 泡がはじける: 半拍止まる位置が小節ごとにずれる
def saw(b, pat=None, k=0, lo=60): pump_chords(S, SAW, b, pat or POP[k % 4], lo)
BP = [("x-----x---x-x---", [0, 0, 12, 7]), ("x-..x-----x---x-", [0, 7, 0, 12]), ("x-----x-x-----x-", [0, 0, 7, 10]), ("x---..x---x-..x-", [0, 12, 7, 5])]
def bass(b, pat=None):                                 # ベース: 小節ごとに形を回す（4つ打ちのまっすぐな根音は、ほかの曲と同じになった）。サブは根音だけ、FM は上の音も
    p_, iv = BP[(b + b // 4) % 4] if pat is None else (pat, [0])
    SUB.bar(b, grid(p_, lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, grid(p_, f))
def pop_fx(b, k):
    hole = POP[k % 4].find("..") / 4
    if hole >= 0: FXB.add(b, hole, "awa", 0.5); CH[b] = (f"R:{hole:g} " if hole else "") + f"B5:0.25:ぷ R:{4 - hole - 0.25:g}"

THEME = ["B5:0.5 C#6:0.5 E6:0.5 B5:0.5 G#6:1 F#6:1", "E6:0.5 C#6:0.5 B5:1 R:0.5 G#5:0.5 A5:0.5 B5:0.5",
         "C#6:0.5 B5:0.5 G#5:0.5 B5:0.5 E6:1 D#6:1", "C#6:3 R:1",
         "A5:0.5 B5:0.5 C#6:0.5 A5:0.5 F#6:1 E6:1", "D6:0.5 C#6:0.5 A5:1 R:0.5 G#5:0.5 A5:0.5 B5:0.5",
         "B5:0.5 G#5:0.5 E5:0.5 G#5:0.5 E6:1 D6:1", "E6:3 R:1"]
def ph(b, pat, steps, lo=69, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    (tr or BOOP).bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 90)))
ST = {
 "跳ぶ": [("x.x.....x-x-x---", "-3 -2 3 2 1"), ("..x.x.x.x-------", "0 1 2 4"), ("x.x.....x-x-x---", "-2 -1 4 3 2"), ("x---x---........", "2 1")],
 "休み": [("....x.x.x-x-----", "0 1 2 4"), ("....x.x.x-------", "3 2 1"), ("....x.x.x-x-----", "1 2 3 5"), ("....x-----------", "4")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x-------", "0 0 0 0 4"), ("x-------x...x...", "3 2 1")],
 "たたみ": [("x.x.x-..........", "0 1 2"), ("x.x.x-..x.x.x-..", "2 1 0 1 2 3"), ("x.x.x-..........", "1 2 4"), ("x-------........", "3")],
 "まん中": [("........x.x.x---", "0 1 2"), ("x-------x.x.x---", "3 2 1 2"), ("........x.x.x---", "1 2 4"), ("x-----------....", "3")],
 "3小節": [("x.x.x---x-------", "0 1 2 4"), ("..x.x.x-x-------", "3 2 1 0"), ("x-----------....", "1")],
 "2小節": [("x.x.x.x.x---x---", "0 1 2 3 2"), ("x-------x-......", "1 0"), ("x.x.x.x.x---x---", "2 3 4 5 4"), ("x-----------....", "3")],
 "食う": [("x---x.x.x---..x-", "2 1 0 1 2"), ("--..x.x.x-------", "2 1 0"), ("x---x.x.x---..x-", "3 2 1 2 3"), ("--..x-----------", "4")],
 "5小節": [("x.x.x---x-------", "0 1 2 4"), ("..x.x.x-x-------", "3 2 1 0"), ("x-------x-------", "1 0"), ("..x.x.x-x---x---", "2 3 4 5 4"), ("x-----------....", "3")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 69, off, tr)
def theme(b, k, tr=None, up=0):
    s = THEME[k % 8]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    (tr or BOOP).bar(b, s)

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in ("泡のフック",):                                 # 始まり: 全員でフック。4つ打ち、ポンプする和音、声の「ぷ・ぷ・ぷ・ぷーん」
        four_kfb(D, b, cr=i == 0); bass(b); saw(b, k=i); theme(b, i)
        CH[b] = stutter_chop("E5", "ぷ", 3, 0.25, ("G#5", 0.75, "ぷ")) + " R:2.25" if i % 2 == 0 else "R:4"
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("ストローのソロ", "ぽこぽこのソロ"):           # ソロ: 矩形波のリードが細かく、ピロピロがかけ合う
        kfb_half(D, b, i, cr=i % 4 == 0, roll=i % 4 == 3); bass(b); saw(b, "x-------x-------")
        ts = tones(b, 69, 93); j = (i * 2) % max(1, len(ts) - 6)
        BOOP.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4, 3, 5)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 4])}:2")
        if i % 2 == 1: pirorin(PIRO, S, b, at=0.0, k=i)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "glitch", 1)
    elif n in ("ふーっ", "早口"):                             # 早口: 声のチョップが細かくしゃべり、旋律は短く
        kfb_half(D, b, i, cr=i % 8 == 0); bass(b); line(b, "跳ぶ" if n == "ふーっ" else "3小節", i)
        if i % 4 == 1: CH[b] = "E5:0.25:ぷ E5:0.25:ぷ R:0.5 G#5:0.25:ぱ R:0.75 R:2"
        if i % 4 == 3: pirorin(PIRO, S, b, at=2.0, n=6, k=i)
        if last: break_crumble(D, b, i)
    elif n in ("シャボン玉", "すべりこみ"):                 # サビ: 4つ打ち＋泡がはじける和音（半拍止まる）
        four_kfb(D, b, cr=i % 4 == 0); bass(b); saw(b, k=i); pop_fx(b, i)
        if i < 8 and n == "シャボン玉": theme(b, i) if i < 4 else line(b, "休み", i, off=2)
        elif n == "すべりこみ": theme(b, i) if i < 7 else None
        if i % 4 == 3: pirorin(PIRO, S, b, at=2.0, n=6, k=i)
        if n == "シャボン玉" and i >= 8: line(b, "休み", i, off=2)
        if n == "すべりこみ" and last:                       # 最後: 泡が全部はじけて、1音で止まる
            for t in SAW + [SUB, FMB, PIRO]: t.bar(b, "R:4")
            BOOP.bar(b, "E6:0.5 R:3.5"); D.set(b, "x...............", "X...............", "." * 16); D.cym(b, "C2:4")
            FXB.add(b, 0, "awa", 0.5); FXB.add(b, 0.5, "kira", 1); CH[b] = "E6:0.5:ぷ R:3.5"
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("虹色", "虹色2"):                             # サビ（別の和音）: 半音ずつ下がる和音を、3・3・2 で刻む
        kfb_half(D, b, i, cr=i % 4 == 0); bass(b, "x--x--x-x--x--x-"); saw(b, "x--x--x-x--x--x-")
        line(b, "たたみ" if n == "虹色" else "5小節", i, off=2); BELL.bar(b, grid("....x.......x...", lambda q: tones(b, 81, 93)[q // 8 % 2]))
        if last: break_crumble(D, b, i); stop_bar(BOOP, "B5", b, 2.0, 2.0, 12)
    elif n in ("ひと息", "公園のベンチ"):                   # 静か: ドラムは遠く、和音はのばす、声の「ぷ」がひとつ
        put_bar(D, b, {"k": "x...............", "s": "........o.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        saw(b, "x---------------", lo=58); SUB.bar(b, grid("x---------------", lambda q: lr(b))); line(b, "連打" if n == "ひと息" else "3小節", i, off=-1)
        if i % 3 == 2: FXB.add(b, 2, "awa", 0.5); CH[b] = "R:2 G#5:0.5:ぷ R:1.5"
    elif n in ("曲がり角", "信号", "見つけた", "坂道"):
        kfb_half(D, b, i, cr=i % 8 == 0); bass(b); line(b, {"曲がり角": "まん中", "信号": "まん中", "見つけた": "食う", "坂道": "跳ぶ"}[n], i)
        saw(b, "x-------........", lo=58) if i % 2 == 0 else None
        if i % 4 == 2: pirorin(PIRO, S, b, at=2.0, n=6, k=i)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("にせ1", "にせ2"):                           # にせの立ち上げ: スネアが細かくなって、テープストップで落とす
        bass(b); saw(b, "x.x.x.x.x.x.x.x.") if i < L - 2 else saw(b, "x---------------", lo=58)
        if i < L - 2: snare_build(D, b, min(3, i * 4 // L))
        if i == L - 3: FXB.add(b, 0, "up", 4)
        if i == L - 2: stop_bar(BOOP, "E6", b, 0.0, 2.0, 12); FXB.add(b, 0, "down", 4)
    elif n in ("風に乗る", "校門が見える"):
        kfb_half(D, b, i, cr=i % 6 == 0); bass(b); line(b, "2小節" if n == "風に乗る" else "まん中", i, off=1); saw(b, "x-------x-------", lo=58)
        if i % 3 == 1: CH[b] = "R:2 E5:0.25:ぷ R:0.25 B5:0.5:ぱ R:1"
        if last: break_crumble(D, b, i); FXB.add(b, 0, "up", 4)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（150・ホ長調・約4分13秒）。登校中にシャボン玉を追いかけ、遅刻ぎりぎりで校門にすべりこむ物語。"
          "矩形波のリードの旋律、キックで凹むスーパーソウ、ピロピロのプラック、声の「ぷ・ぷ・ぷ」、テープストップ。和音が半拍止まる「泡がはじける」がこの曲だけの形。形はくじ（種 6301）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"泡のフック": 1.5, "ストローのソロ": 1.5, "ふーっ": 1.5, "シャボン玉": 1.5, "ひと息": 3.0, "虹色": 1.5, "曲がり角": 1.5, "にせ1": 1.5, "信号": 1.5, "早口": 1.5,
                                         "にせ2": 1.5, "ぽこぽこのソロ": 1.5, "風に乗る": 1.5, "見つけた": 1.5, "公園のベンチ": 3.0, "坂道": 1.5, "校門が見える": 1.5, "虹色2": 2.0, "すべりこみ": 2.0},
     swing=0.0, feel="tight", human=0.3)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.34, pan=0.16)
from cc_fix import fix as _fix; _fix(sys.argv[1])
