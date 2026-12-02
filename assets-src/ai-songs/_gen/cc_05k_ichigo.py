# CC 05「いちごミルク・ハイパー」（作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（4つ打ちのカワイイ・ハウス寄り）。175・ヘ長調から半音ずつ上がる。約4分20秒。
# 2026-12-02 人間「kawaiifutureベースでキュートコア一から作り直して」→ 前の CC05（スピードコア）を捨てて、一から作った。
# 芯（cc2_lib から）: キックで凹むスーパーソウ（4つ打ちのポンプ）／明るいベル（主役の旋律）／レイブのスタブで刻む和音／テトの声のチョップ（キュート。「あま・あま」）／
#   ピロピロのプラック／グリッチ（くり返しが細かくなる）／テープストップ／かわいい効果音。ドラムは主にブレイク（くじ）、サビとフックは4つ打ち。
# 形: くじ（form_dice.py --skeleton 6503 258 175 --min-chorus 2）。始まり＝歌なしのフックを全員で／終わり＝全員で1打して止まる。
# 物語: いちごミルクを3本飲んだら、甘さで体が止まらなくなる。走って、しゃべって、踊って、最後は急に電池が切れる。
# この曲だけのもの: 「甘さのメーター」＝ 歌なしのフックが来るたびに、調が半音ずつ上がる（ヘ → 嬰ヘ → ト → 変イ）。上がるたびに声のチョップが1つずつ増える。
#   最後の1打だけ、元のヘ長調にもどる。
from cc2_lib import *
from lm25_lib import tr_chord
VOCAL = False

S = Song("99", "ichigo", "いちごミルク・ハイパー（仮）", "Strawberry Milk Hyper", 175, 4, "F", "major", "キュートコア × Kawaii future bass（インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.07"
UP = {}
def scene(name, n, kind, chs, up=0):
    chs = (chs * (n // len(chs) + 1))[:n]; chs = [tr_chord(c, up) for c in chs] if up else chs
    r = S.scene(name, n, kind, chs)
    for b in r: UP[b] = up
HOOK = ["Fmaj9", "Dbmaj7", "Bbmaj9", "C7sus4"]
SABI = ["Bbmaj9", "C6", "Am7", "Dm9", "Gm9", "Gbmaj7", "Fmaj9", "F7"]
OTHER = ["Dm9", "Dbmaj7", "Cm7", "F7", "Bbmaj9", "Bbm6", "Am7", "Abmaj7"]
A = ["Fmaj9", "Dm9", "Bbmaj7#11", "C7sus4"]; NEW = ["Gm9", "Am7", "Bbmaj9", "C6", "Dbmaj7", "C7sus4"]; QUIET = ["Bbmaj7#11", "Am7", "Gm9", "Fmaj9"]
B = ["Dm9", "Am7", "Bbmaj9", "Gm9", "Dbmaj7", "C7sus4"]
scene("いきなり", 4, "intro", HOOK)                 # 0 フック（ヘ長調）
scene("ストローのソロ", 4, "solo", HOOK)            # 1 ソロ
scene("止まらない", 16, "chorus", SABI)             # 2 サビ 4小節のばす
scene("一口め", 6, "verse", NEW)                    # 3 新しい歌 食って入る
scene("しゃべる", 12, "verse", A)                   # 4 早口 4小節のばす
scene("ドロップ1", 8, "drop", HOOK)                 # 5 ドロップ
scene("にせ", 8, "pre", ["Gm9", "Am7", "Bbmaj9", "C6", "Dbmaj7", "Dbmaj7", "C7sus4", "C7sus4"])   # 6 にせの立ち上げ
scene("ひと息", 12, "break", QUIET)                 # 7 静か 5小節の句
scene("甘さ1", 4, "interlude", HOOK, up=1)          # 8 フック（嬰ヘ長調）
scene("二口め", 8, "verse", NEW, up=1)              # 9 新しい歌 3小節の句
scene("廊下", 12, "verse", A, up=1)                 # 10 A まん中から
scene("ゆらゆら", 12, "break", QUIET, up=1)         # 11 静か 食って入る
scene("階段", 8, "verse", A, up=1)                  # 12 A 下りてくる
scene("止まる", 1, "break", ["C#7sus4"])            # 13
scene("走る", 12, "bridge", B, up=1)                # 14 B 4小節のばす
scene("ゆっくりサビ", 8, "chorus", SABI, up=1)      # 15 サビ（半分）下りてくる
scene("ちがう甘さ", 8, "chorus", OTHER, up=1)       # 16 サビ（別の和音）4小節のばす
scene("三口め", 4, "bridge", B, up=1)               # 17 B 下りてくる
scene("甘さ2", 8, "interlude", HOOK, up=2)          # 18 フック（ト長調）
scene("電池がへる", 12, "break", QUIET, up=2)       # 19 静か 連打→跳ぶ
scene("止まらない2", 8, "chorus", SABI, up=2)       # 20 サビ まん中から
scene("止まらない3", 8, "chorus", SABI, up=2)       # 21 サビ 2小節の句
scene("甘さ3", 9, "outro", HOOK + HOOK + ["Fmaj9"], up=3)   # 22 フック（変イ長調）→ 最後の1打だけヘ長調
S.chords[-1] = "Fmaj9"
SCL0 = {5, 7, 9, 10, 0, 2, 4}
def scl(b): u = UP.get(b, 0); return {(x + u) % 12 for x in SCL0}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_pluck, rack_bass
BELL = S.track("明るいベル（旋律・主役）", "lead", patch="kfbBrightBells", volume=0.062, mono=True, pan=0.03, reverb=0.22, fx=[LP(5600), {"type": "delay", "beats": 0.75, "mix": 0.14, "feedback": 0.22}])
STB = [S.track(f"レイブのスタブ{i + 1}（刻む和音）", "lead", patch="kfbRaveStab", volume=0.02, pan=0.0, reverb=0.16, fx=[LP(4600)]) for i in range(3)]
PIRO = S.track("ピロピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.038, mono=True, pan=-0.24, reverb=0.18, fx=rack_pluck(0.75) + [LP(5600)])
SAW = [S.track(f"ポンプするスーパーソウ{i + 1}", "lead", patch="kfbSupersaw", volume=0.02, pan=0.0, reverb=0.12, duck=0.65, fx=rack_supersaw(180, 4400)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.068, pan=0, duck=0.4)
FMB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.038, pan=0, duck=0.4, fx=rack_bass() + [LP(2600)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.3), FXT("効果音2（きゅっ・ぴょん・きらめき・グリッチ）", 0.038, -0.12, 0.24)])
CH = {}

def lr(b, lo=29): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def saw(b, pat="x---x---x---x---", lo=60): pump_chords(S, SAW, b, pat, lo)
def stab(b, pat, c=70): chord_tracks(S, STB, b, pat, c)
BP = [("x--x--x-..x--x-.", [0, 12, 0, 7, 0]), ("x-..x--x-.x--x..", [0, 0, 12, 0, 10]), ("x--x..x-x--x..x-", [0, 7, 12, 0, 7, 5]), ("x-..x-..x--x--x-", [0, 0, 0, 12, 7])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid(p_, lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, grid(p_, f))
AMA = ["F5:0.25:あ F5:0.25:ま R:0.5", "A5:0.25:あ A5:0.25:ま R:0.5", "C6:0.25:あ C6:0.25:ま R:0.5", "D6:0.5:あ R:0.5"]
def ama(b, n):                                                # 声のチョップ「あま・あま」（甘さのメーターが上がるほど増える）
    toks = " ".join(AMA[:min(4, n)]); used = min(4, n) * 1.0
    CH[b] = toks + (f" R:{4 - used:g}" if used < 4 else "")

THEME = ["C6:0.5 C6:0.25 A5:0.25 C6:0.5 F6:1 E6:0.5 C6:1", "D6:0.5 C6:0.5 A5:0.5 G5:0.5 A5:2",
         "Bb5:0.5 Bb5:0.25 G5:0.25 Bb5:0.5 Eb6:1 D6:0.5 Bb5:1", "C6:3 R:1",
         "A5:0.5 A5:0.25 F5:0.25 A5:0.5 D6:1 C6:0.5 A5:1", "Bb5:0.5 A5:0.5 F5:0.5 Eb5:0.5 F5:2",
         "Db6:0.5 Db6:0.25 Bb5:0.25 Db6:0.5 F6:1 Eb6:0.5 Db6:1", "C6:3 R:1"]
def theme(b, k, up=0, tr=None):
    u = UP.get(b, 0) + up; s = THEME[k % 8]
    if u: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + u)}:{t.split(':')[1]}" for t in s.split())
    (tr or BELL).bar(b, s)
def ph(b, pat, steps, lo=67, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, scl(b)); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    (tr or BELL).bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 90)))
ST = {
 "長い": [("x---------------", "3"), ("x-------x-------", "2 1"), ("x---------------", "0"), ("x.x.x---x.x.x---", "0 1 2 1 2 4")],
 "食う": [("x---x.x.x---..x-", "2 1 0 1 2"), ("--..x.x.x-------", "2 1 0"), ("x---x.x.x---..x-", "3 2 1 2 3"), ("--..x-----------", "4")],
 "5小節": [("x.x.x---x-------", "0 1 2 4"), ("..x.x.x-x-------", "3 2 1 0"), ("x-------x-------", "1 0"), ("..x.x.x-x---x---", "2 3 4 5 4"), ("x-----------....", "3")],
 "3小節": [("x.x.x---x-------", "0 1 2 4"), ("..x.x.x-x-------", "3 2 1 0"), ("x-----------....", "1")],
 "まん中": [("........x.x.x---", "0 1 2"), ("x-------x.x.x---", "3 2 1 2"), ("........x.x.x---", "1 2 4"), ("x-----------....", "3")],
 "下りる": [("x.x.x.x.x---x---", "6 5 4 3 2 1"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x---x---", "5 4 3 2 1 0"), ("x-------x-......", "1 0")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x-------", "0 0 0 0 4"), ("x-------x...x...", "3 2 1")],
 "2小節": [("x.x.x.x.x---x---", "0 1 2 3 2"), ("x-------x-......", "1 0"), ("x.x.x.x.x---x---", "2 3 4 5 4"), ("x-----------....", "3")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 67, off, tr)
NO = "." * 16
BRK = [dict(k="x.........x.....", s="....X..o.o..X..o", h="x.x.x.x.x.x.x.x."), dict(k="x.x.......x..x..", s="....X.o...o.X.oo", h="x.xxx.x.x.xxx.x."),
       dict(k="x......x..x.....", s="....X..oX..o..X.", h="xxx.x.x.xxx.x.x."), dict(k="x.........xx....", s="....X.o.X.o.X.X.", h="x.x.xxx.x.x.xxx.")]
def brk(b, k, cr=False): G_ = BRK[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": NO, "c": ("c" if cr else ".") + "." * 15})

HOOKS = {"いきなり": 1, "甘さ1": 2, "甘さ2": 3, "甘さ3": 4}
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in HOOKS and not (n == "甘さ3" and last):           # フック: 4つ打ち、スタブの刻み、ベルの芯、声の「あま」（甘さが上がるほど増える）
        four_kfb(D, b, cr=i % 4 == 0); bass(b); saw(b); stab(b, "..x...x...x.x.x."); theme(b, i)
        if i % 2 == 1: ama(b, HOOKS[n])
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1)
        if n != "いきなり" and i == 0: FXB.add(b, 0, "pyon", 1)
        if last: FXB.add(b, 2, "up", 2)
    elif n == "甘さ3":                                       # 最後の1打（元のヘ長調）
        D.set(b, "x...............", "X...............", "." * 16); D.cym(b, "C2:4"); BELL.bar(b, "F6:1 R:3"); SUB.bar(b, "F1:1 R:3"); FMB.bar(b, "F2:1 R:3")
        for t in STB: t.bar(b, "F5:0.5 R:3.5") if t is STB[0] else t.bar(b, "R:4")
        CH[b] = "F5:0.25:あ A5:0.25:ま C6:1.5:あ R:2"; FXB.add(b, 0, "impact", 2)
    elif n == "ストローのソロ":                               # ソロ: ベルがストローを吸うように細かく上がって下がる（グリッチで終わる）
        brk(b, i, cr=i == 0); bass(b); saw(b, "x-------x-------")
        ts = tones(b, 67, 91); j = (i * 3) % max(1, len(ts) - 6)
        BELL.bar(b, " ".join(f"{N(ts[j + (0, 1, 2, 3, 4, 3, 2, 1)[q % 8]])}:0.25" for q in range(12)) + f" {N(ts[j + 5])}:1") if i < 3 else glitch_bar(BELL, N(ts[j + 4]), b)
    elif n in ("止まらない", "止まらない2", "止まらない3"):    # サビ: 4つ打ち＋ポンプ。後ろ半分は句の性格を場面ごとに
        four_kfb(D, b, cr=i % 4 == 0); bass(b); saw(b); stab(b, "....x.......x...")
        if i < 4 or (n == "止まらない" and 8 <= i < 12): theme(b, i)
        else: line(b, {"止まらない": "長い", "止まらない2": "まん中", "止まらない3": "2小節"}[n], i, off=2)
        if i % 4 == 3: pirorin(PIRO, S, b, at=2.0, n=6, k=i)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "glitch", 1)
    elif n in ("ドロップ1",):                                 # ドロップ: 旋律なし。和音のポンプ・スタブ・声のチョップの連打・ピロピロ
        four_kfb(D, b, cr=i % 4 == 0); bass(b); saw(b, "x.xx.x.xx.xx.x.x"); stab(b, "x..x..x...x..x..")
        CH[b] = (stutter_chop("C6", "ま", 4, 0.25, ("F6", 1.0, "あ")) + " R:2") if i % 2 == 0 else "R:4"
        if i % 2 == 1: pirorin(PIRO, S, b, at=0.0, k=i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: stop_bar(BELL, "F6", b, 2.0, 2.0, 12)
    elif n in ("一口め", "二口め"):
        brk(b, i, cr=i == 0); bass(b); line(b, "食う" if n == "一口め" else "3小節", i, off=1); saw(b, "x-------........", 58)
    elif n in ("しゃべる",):                                  # 早口: 声のチョップがしゃべるように細かく、旋律はのばす
        brk(b, i + 1, cr=i % 8 == 0); bass(b); line(b, "長い", i)
        CH[b] = ("F5:0.25:あ G5:0.25:ま A5:0.25:あ F5:0.25:ま R:3", "R:2 C6:0.25:あ A5:0.25:ま F5:0.5:あ R:1", "A5:0.25:ま A5:0.25:ま A5:0.25:ま R:0.25 C6:1:あ R:2", "R:4")[i % 4]
        if last: break_crumble(D, b, i)
    elif n in ("廊下", "階段"):
        brk(b, i + 2, cr=i % 8 == 0); bass(b); line(b, "まん中" if n == "廊下" else "下りる", i); stab(b, "....x.......x...")
        if i % 4 == 3: pirorin(PIRO, S, b, at=2.0, n=6, k=i)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n == "にせ":                                         # にせの立ち上げ → テープストップで静かへ落とす
        bass(b); (saw(b, "x.x.x.x.x.x.x.x."), snare_build(D, b, min(3, i // 2))) if i < 6 else saw(b, "x---------------", 58)
        if i == 4: FXB.add(b, 0, "up", 4)
        if i == 6: stop_bar(BELL, "C6", b, 0.0, 2.0, 12); FXB.add(b, 0, "down", 4)
    elif n in ("ひと息", "ゆらゆら", "電池がへる"):           # 静か: 4つ打ちをうすく（くじの静かな場面の取り方）、和音はのばす
        put_bar(D, b, {"k": "x...x...x...x...", "s": "........o.......", "h": "..x...x...x...x." if n != "電池がへる" or i < 8 else "." * 16, "t": NO, "c": ("c" if i == 0 else ".") + "." * 15})
        bass(b, long=True); saw(b, "x---------------", 58); line(b, {"ひと息": "5小節", "ゆらゆら": "食う", "電池がへる": "連打"}[n], i, off=-1)
        if i % 4 == 2: CH[b] = "R:2 A5:1:あ R:1"
        if n == "電池がへる" and last: stop_bar(BELL, "A5", b, 2.0, 2.0, 12)
    elif n == "止まる":
        BELL.bar(b, "C6:0.25 R:3.75"); FXB.add(b, 0, "down", 4); CH[b] = "R:2 C6:0.25:あ R:1.75"
    elif n in ("走る", "三口め"):
        brk(b, i, cr=i % 8 == 0); bass(b); line(b, "長い" if n == "走る" else "下りる", i, off=1); stab(b, "x..x..x.........")
        if i % 3 == 2: pirorin(PIRO, S, b, at=2.0, n=6, k=i)
    elif n == "ゆっくりサビ":                                # サビ（半分）: 半分の速さ、和音はのばして、ベルは下りてくる
        kfb_half(D, b, i, cr=i == 0); bass(b, long=True); saw(b, "x-------x-------"); line(b, "下りる", i, off=1)
    elif n == "ちがう甘さ":                                  # サビ（別の和音）: 半音ずつ下がる和音を 3・3・2 で
        four_kfb(D, b, cr=i % 4 == 0); bass(b); saw(b, "x--x--x-x--x--x-"); line(b, "長い", i, off=2); stab(b, "x--x--x-........")
        if last: break_crumble(D, b, i); FXB.add(b, 2, "up", 2)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（175・ヘ長調から半音ずつ上がる・約4分20秒）。いちごミルクを3本飲んで、甘さで止まらなくなる物語。"
          "明るいベルの旋律、キックで凹むスーパーソウ、レイブのスタブ、声の「あま・あま」、グリッチ、テープストップ。フックのたびに調が半音上がり声が増える「甘さのメーター」。形はくじ（種 6503）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"いきなり": 1.5, "ストローのソロ": 1.5, "止まらない": 1.5, "一口め": 1.5, "しゃべる": 1.5, "ドロップ1": 1.5, "にせ": 1.5, "ひと息": 2.5, "甘さ1": 1.5,
                                         "二口め": 1.5, "廊下": 1.5, "ゆらゆら": 2.5, "階段": 1.5, "止まる": 2.0, "走る": 1.5, "ゆっくりサビ": 2.0, "ちがう甘さ": 1.5, "三口め": 1.5,
                                         "甘さ2": 1.5, "電池がへる": 2.5, "止まらない2": 1.5, "止まらない3": 1.5, "甘さ3": 2.0}, swing=0.0, feel="pushed", human=0.3)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.32, pan=0.14)
from cc_fix import fix as _fix; _fix(sys.argv[1])
