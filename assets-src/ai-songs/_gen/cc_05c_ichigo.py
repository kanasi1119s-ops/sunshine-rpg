# CC 05「いちごミルク・ハイパー」（決まりから作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（4つ打ちのカワイイ・ハウス）。175・ヘ長調から半音ずつ上がる。約4分14秒。
# 2026-12-02 人間「全部、コアキュート決まりから作り直そう。kawaiifutureベース主体で。」→ docs/sound/cutecore-rules.md の決まりから作った。
# 芯（決まりの1〜6）:
#   1 かわいい × 過激: ドロップの前ごとに、ブレイクコアの爆発（つぶれたドラム・声の連打）が 1小節 → 2小節 → 3小節 と長くなる（甘さで止まらなくなる）。
#   2 KFB のドロップ: 半分の速さ・7th/9th のスーパーソウ・浅いポンプ・ドロップの1拍前は全員休み。
#   3 動く和音: ドロップでスーパーソウの刻みが 8分 → 16分 → 32分（ヴァヴァ → ミョワワ）と速くなる。
#   4 声のチョップが旋律の相手: サビとフックで、ベルが1小節よびかけ → 声の「あま」がこたえる。
#   5 甘い旋律: サビの Gm9 → F#m7 → Fm9 → C7sus4（Ⅱm → ♭Ⅱm → Ⅰm → Ⅴ。KFB の半音下り）を、同じ形の節で追う。
#   6 この曲だけ: 「甘さのメーター」＝ ドロップが来るたびに調が半音上がる（ヘ → 嬰ヘ → ト → 変イ）。
# リード: 明るいベル＋鉄琴（ドロップ2から鉄琴の対旋律）。
# 形: くじ（form_dice.py --skeleton 8503 262 175 --min-chorus 2）。静かな場面が5つ（54小節）あり、甘さで止まらない物語に合わないので、
#   静かな場面を短くし、ドロップを3つ（いきなり・ドロップ1・甘さMAX）とブレイクコアの爆発を入れた。
#   始まり＝いきなりドロップ（くじは「フックを全員で」だが CC03 と同じになるので引き直した）／終わり＝フックをくり返しながら消えていく。
# 物語: いちごミルクを3本飲んだら、甘さで体が止まらなくなる。走って、しゃべって、踊って、どんどん甘くなる。
from cc3_lib import *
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
SABI = ["Bbmaj9", "C6", "Am7", "Dm9", "Gm9", "F#m7", "Fm9", "C7sus4"]                  # Ⅱm → ♭Ⅱm → Ⅰm → Ⅴ
OTHER = ["Dm9", "Dbmaj7", "Cm7", "F7", "Bbmaj9", "Bbm6", "Am7", "Abmaj7"]
A = ["Fmaj9", "Am7", "Bbmaj7#11", "C6"]; NEW = ["Gm9", "Am7", "Bbmaj9", "C6", "Dbmaj7", "C7sus4"]; QUIET = ["Dm9", "Bbmaj9", "C7sus4", "Am7"]
B = ["Dm9", "Am7", "Bbmaj9", "Gm9", "Dbmaj7", "C7sus4"]
scene("いきなり", 8, "drop", HOOK)                  # ドロップ0（ヘ長調）
scene("一口め", 6, "verse", NEW)                    # 新しい歌 3小節の句
scene("止まらない", 12, "chorus", SABI + SABI[:4])  # サビ 連打→跳ぶ
scene("ひと息", 6, "break", QUIET + QUIET[:2])      # 静か 2小節の句
scene("爆発1", 1, "break", ["C7sus4"])              # ブレイクコア 1小節
scene("ドロップ1", 8, "drop", HOOK, up=1)           # ドロップ1（嬰ヘ長調）
scene("ちがう甘さ", 8, "chorus", OTHER, up=1)       # サビ（別の和音）食って入る
scene("ゆらゆら", 8, "break", QUIET, up=1)          # 静か まん中から
scene("二口め", 8, "chorus", OTHER, up=1)           # サビ（別の和音）4小節のばす
scene("しゃべる", 8, "verse", NEW, up=1)            # 新しい歌 3小節の句
scene("廊下", 10, "bridge", B + B[:4], up=1)        # B まん中から
scene("階段", 8, "verse", NEW, up=1)                # 新しい歌 2小節の句
scene("止まらない2", 16, "chorus", SABI, up=1)      # サビ 連打→跳ぶ
scene("爆発2", 2, "break", ["C#7sus4", "C#7sus4"])  # ブレイクコア 2小節
scene("甘さ", 4, "interlude", HOOK, up=2)           # フック（ト長調）
scene("電池がへる", 8, "break", QUIET, up=2)        # 静か 低い→跳ぶ
scene("走る", 6, "verse", NEW, up=2)                # 新しい歌 たたみかけ
scene("三口め", 10, "verse", A + A + A[:2], up=2)   # A 食って入る
scene("止まる", 1, "break", ["D7sus4"])
scene("ストローのソロ", 8, "solo", HOOK, up=2)      # ソロ
scene("四口め", 6, "verse", A + A[:2], up=2)        # A たたみかけ
scene("ちがう甘さ2", 12, "chorus", OTHER + OTHER[:4], up=2)   # サビ（別の和音）2小節の句
scene("最後のひと息", 6, "break", QUIET + QUIET[:2], up=2)    # 静か 連打→跳ぶ
scene("爆発3", 3, "break", ["D7sus4"] * 3)          # ブレイクコア 3小節
scene("甘さMAX", 12, "drop", HOOK, up=3)            # ドロップ2（変イ長調）→ フックをくり返しながら消える
SCL0 = {5, 7, 9, 10, 0, 2, 4}
def scl(b): u = UP.get(b, 0); return {(x + u) % 12 for x in SCL0}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_pluck, rack_bass
BELL = S.track("明るいベル（旋律・主役）", "lead", patch="kfbBrightBells", volume=0.064, mono=True, pan=0.03, reverb=0.22, fx=[LP(5600), {"type": "delay", "beats": 0.75, "mix": 0.14, "feedback": 0.22}])
GLK = S.track("鉄琴（対旋律・きらめき）", "lead", patch="kfbGlocken", volume=0.036, mono=True, pan=-0.28, reverb=0.28, fx=[LP(5800), {"type": "delay", "beats": 0.5, "mix": 0.16, "feedback": 0.22}])
PIRO = S.track("ピロピロピロピーン（鉄琴のかけ上がり）", "lead", patch="kfbGlocken", volume=0.034, mono=True, pan=0.24, reverb=0.2, fx=rack_pluck(0.75) + [LP(5800)])
SAW = [S.track(f"刻みが速くなるソウのスタブ{i + 1}", "lead", patch="kfbSawStab", volume=0.021, pan=0.0, reverb=0.12, duck=DUCK, fx=rack_supersaw(180, 4400)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.068, pan=0, duck=0.3)
FMB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.036, pan=0, duck=0.3, fx=rack_bass() + [LP(2500)])
CK, CS = crush_tracks(S, 0.11, 0.1)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.3), FXT("効果音2（きゅっ・ぴょん・きらめき・グリッチ）", 0.038, -0.12, 0.24)])
CH = {}

def lr(b, lo=29): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def saw(b, pat="x-------x-------", lo=60): pump_chords(S, SAW, b, pat, lo)
def gate(b, lv, lo=60):                                       # ヴァヴァ → ミョワワ: 刻みが 8分 → 16分 → 32分
    v = wide9(S.chords[b].split("|")[0], lo, len(SAW)); L_ = (0.5, 0.25, 0.125)[lv]; n = int(4 / L_)
    for j, t in enumerate(SAW):
        t.bar(b, " ".join((f"{N(v[j])}:{L_ / 2:g} R:{L_ / 2:g}" if lv == 0 else f"{N(v[j])}:{L_:g}") for _ in range(n)))
BP = [("..x-..x-..x-..x-", [0, 12, 0, 7]), ("..x-..x-..x.x.x-", [0, 12, 7, 10, 12]), ("x...x...x...x...", [12, 0, 7, 0]), ("..x-..x-.xx-..x-", [0, 12, 12, 0, 7])]   # ハウスのうら打ちのベース
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x---x---x---x---" if (b // 2) % 2 else "x-------x---x---", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, grid(p_, f))

THEME = ["C6:0.5 C6:0.25 A5:0.25 C6:0.5 F6:1 E6:0.5 C6:1", "D6:0.5 C6:0.5 A5:0.5 G5:0.5 A5:2",
         "C6:0.5 C6:0.25 A5:0.25 C6:0.5 E6:1 D6:0.5 C6:1", "D6:3 R:1",
         "Bb5:0.5 Bb5:0.25 G5:0.25 Bb5:0.5 D6:1 C6:0.5 A5:1", "A5:0.5 A5:0.25 F#5:0.25 A5:0.5 C#6:1 B5:0.5 A5:1",
         "Ab5:0.5 Ab5:0.25 F5:0.25 Ab5:0.5 C6:1 Bb5:0.5 Ab5:1", "G5:3 R:1"]
def theme(b, k, tr=None):
    u = UP.get(b, 0); s = THEME[k % 8]
    if u: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + u)}:{t.split(':')[1]}" for t in s.split())
    (tr or BELL).bar(b, s)
def ph(b, pat, steps, lo=67, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, scl(b)); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    (tr or BELL).bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 90)))
ST = {   # この曲の句のリズム（はねる付点が多い）
 "長い": [("x..x..x---------", "0 1 2"), ("x---------------", "2"), ("......x..x..x---", "3 2 4"), ("x-----------....", "3")],
 "食う": [("x--x..x.x-----.x", "2 1 0 1 2"), ("--..x..x.x------", "2 1 0"), ("x--x..x.x-----.x", "3 2 1 2 3"), ("--..x-----------", "4")],
 "3小節": [("x..x..x-x-------", "0 1 2 4"), (".x..x.x--x------", "3 2 1 0"), ("x-----------....", "1")],
 "まん中": [("........x..x.x--", "0 1 2"), ("x-------x..x.x--", "3 2 1 2"), ("........x..x.x--", "1 2 4"), ("x-----------....", "3")],
 "連打": [("x.x.x.x..x------", "1 1 1 1 5"), ("x--x..x.x-------", "4 3 2 1"), ("x.x.x.x..x------", "0 0 0 0 4"), ("x------x...x....", "3 2 1")],
 "2小節": [("x..x..x.x---x---", "0 1 2 3 2"), ("x------x-.......", "1 0"), ("x..x..x.x---x---", "2 3 4 5 4"), ("x-----------....", "3")],
 "跳ぶ": [("x..x....x--x.x--", "-3 -2 3 2 1"), ("..x..x..x-------", "0 1 3"), ("x..x....x--x.x--", "-2 -1 4 3 2"), ("x-------...x....", "2 1")],
 "たたみ": [("x.xx-.......x-..", "0 1 2 4"), ("x.xx-...x.xx----", "2 1 0 1 2 3")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 67, off, tr)
def ama(b, i):                                                # 声のこたえ「あま」（ベルのよびかけのあと）
    ts = tones(b, 65, 79); CH[b] = f"R:2.5 {N(ts[-1])}:0.25:あ {N(ts[-2])}:0.25:ま {N(ts[-3])}:1:あ"
NO = "." * 16
FOUR = [dict(k="x...x...x...x...", s="....X.......X...", h="..x...x...x...x."), dict(k="x...x...x...x...", s="....X.......X..o", h="..x.x.x...x.x.x."),
        dict(k="x...x...x...x.x.", s="....X..o....X...", h="..x...x.x.x...x."), dict(k="x...x...x...x...", s="....X.......X.o.", h="x.x.x.x.x.x.x.x.")]
def four(b, k, cr=False): G_ = FOUR[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": NO, "c": ("c" if cr else ".") + "." * 15})
DROPS = {"いきなり": 0, "ドロップ1": 1, "甘さMAX": 2}

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in DROPS:                                            # ドロップ: 半分の速さ、刻みが速くなる和音、声の「あま」の連打
        lv = DROPS[n]; kfb_half(D, b, i, cr=i % 4 == 0); bass(b)
        gate(b, min(2, (i // 3) % 3 if lv < 2 else 1 + (i // 4) % 2))
        ts = tones(b, 67, 79)
        CH[b] = f"{N(ts[-1])}:0.75:あ {N(ts[-1])}:0.25:ま R:0.5 {N(ts[-2])}:0.5:あ {N(ts[-3])}:0.5:ま R:1.5" if i % 2 == 0 else f"R:1 {N(ts[-2])}:0.25:あ {N(ts[-2])}:0.25:ま {N(ts[-1])}:0.25:あ R:0.25 {N(ts[0])}:1.5:ま R:0.5"
        if i % 2 == 1: pirorin(PIRO, S, b, at=0.0, k=i)
        if lv >= 1: ph(b, ("x.x.x---x.x.x---", "x---x.x.x-------")[i % 2], ("4 3 2 3 4 6", "5 4 3 2")[i % 2], 79, 0, GLK)   # ドロップ2から鉄琴の対旋律
        if n == "甘さMAX" and i >= 4: theme(b, i - 4)          # 終わり: フックの旋律をくり返しながら消える
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2); FXB.add(b, 0, "pyon", 1)
        if i % 4 == 3 and n != "甘さMAX": CS.bar(b, "R:3.5 x:0.25 x:0.25")
        if last and n != "甘さMAX": break_crumble(D, b, i)
    elif n in ("爆発1", "爆発2", "爆発3"):                    # ブレイクコアの爆発（だんだん長くなる）→ 最後の1拍は全員休み
        burst(CK, CS, D, b, i); bass(b) if not last else None
        CH[b] = stutter_chop(N(tones(b, 67, 79)[-1]), "あ", 8, 0.125, None) + " R:3" if i % 2 == 0 else "R:2 " + stutter_chop(N(tones(b, 67, 79)[-2]), "ま", 8, 0.125, None) + " R:1"
        glitch_bar(BELL, N(tones(b, 72, 84)[-1]), b) if i == 0 else None
        if last: CK.bar(b, lane16("x.x.xxxxxxxx....")); CS.bar(b, lane16("xxxxxxxxxxxx....")); FXB.add(b, 0, "up", 3)
    elif n in ("止まらない", "止まらない2"):                   # サビ: 4つ打ち、ベルの芯の旋律（よびかけ）↔ 声の「あま」（こたえ）
        four(b, i, cr=i % 4 == 0); bass(b); saw(b, "x-------x-..x---" if i % 2 else "x-------x-------")
        if i < 8: theme(b, i); ama(b, i) if i % 2 == 1 else None
        else: line(b, "連打", i, off=2)
        if i % 4 == 3: pirorin(PIRO, S, b, at=2.0, n=6, k=i)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "glitch", 1)
    elif n in ("ちがう甘さ", "二口め", "ちがう甘さ2"):          # サビ（別の和音）
        four(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, "x--x--x-x--x--x-")
        line(b, {"ちがう甘さ": "食う", "二口め": "長い", "ちがう甘さ2": "2小節"}[n], i, off=2)
        if i % 2 == 1: ama(b, i)
        if last: break_crumble(D, b, i)
    elif n == "甘さ":                                         # フック: ベル↔声のよびかけとこたえ
        four(b, i, cr=i == 0); bass(b); saw(b); theme(b, i); ama(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "pyon", 1)
        if last: break_crumble(D, b, i)
    elif n in ("一口め", "しゃべる", "階段", "走る", "三口め", "四口め", "廊下"):   # 新しい歌・A・B: 4つ打ち（A は少しうすく）
        four(b, i + 2, cr=i % 8 == 0); bass(b)
        kd = {"一口め": "3小節", "しゃべる": "3小節", "階段": "2小節", "走る": "たたみ", "三口め": "食う", "四口め": "たたみ", "廊下": "まん中"}[n]; line(b, kd, i, off=1)
        saw(b, "x-------........", 58) if i % 2 == 0 else None
        if n == "しゃべる" and i % 2 == 1: CH[b] = "R:2 " + " ".join(f"{N(m)}:0.25:{'あ' if q % 2 == 0 else 'ま'}" for q, m in enumerate(tones(b, 65, 79)[-4:])) + " R:1"
        if i % 4 == 3: GLK.bar(b, "R:3 " + " ".join(f"{N(m)}:0.25" for m in tones(b, 84, 96)[-4:][::-1]))
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("ひと息", "ゆらゆら", "電池がへる", "最後のひと息"):   # 静か: あと乗りの半分を弱く、和音はのばす
        put_bar(D, b, {"k": "x.........x.....", "s": "........o.......", "h": "x...x...x...x...", "t": NO, "c": ("c" if i == 0 else ".") + "." * 15})
        bass(b, long=True); saw(b, "x---------------", 58)
        line(b, {"ひと息": "2小節", "ゆらゆら": "まん中", "電池がへる": "跳ぶ", "最後のひと息": "連打"}[n], i, off=-1)
        if i % 3 == 2: CH[b] = f"R:2 {N(tones(b, 65, 77)[-1])}:1:あ R:1"
        if last: FXB.add(b, 0, "up", 4)
    elif n == "止まる":
        BELL.bar(b, "D6:0.25 R:3.75"); FXB.add(b, 0, "down", 4); CH[b] = "R:2 D6:0.25:あ R:1.75"
    elif n == "ストローのソロ":                               # ソロ: ベルがストローを吸うように細かく上がって下がる → グリッチ
        put_bar(D, b, {"k": "x.........x.....", "s": "....X..o.o..X..o", "h": "x.x.x.x.x.x.x.x.", "t": NO, "c": ("c" if i == 0 else ".") + "." * 15}); bass(b); saw(b)
        ts = tones(b, 67, 91); j = (i * 3) % max(1, len(ts) - 6)
        BELL.bar(b, " ".join(f"{N(ts[j + (0, 1, 2, 3, 4, 3, 2, 1)[q % 8]])}:0.25" for q in range(12)) + f" {N(ts[j + 5])}:1") if i % 4 != 3 else glitch_bar(BELL, N(ts[j + 4]), b)
        if last: break_crumble(D, b, i)
FXB.write()
S.fade_out = 14
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（175・ヘ長調から半音ずつ上がる・約4分14秒）。いちごミルクを3本飲んで、甘さで止まらなくなる物語。"
          "明るいベルと鉄琴、刻みが速くなるスーパーソウ（浅いポンプ）、声の「あま」がベルにこたえる。ドロップの前のブレイクコアの爆発が 1→2→3小節と長くなり、"
          "ドロップが来るたびに調が半音上がる。いきなりドロップで始まり、フックをくり返しながら消える。形はくじ（種 8503）を、決まりに合わせて引き直した")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"いきなり": 1.5, "一口め": 1.5, "止まらない": 1.5, "ひと息": 2.3, "爆発1": 1.5, "ドロップ1": 1.5, "ちがう甘さ": 1.5, "ゆらゆら": 2.3, "二口め": 1.5,
                                         "しゃべる": 1.5, "廊下": 1.5, "階段": 1.5, "止まらない2": 1.5, "爆発2": 1.5, "甘さ": 1.5, "電池がへる": 2.3, "走る": 1.5, "三口め": 1.5,
                                         "止まる": 2.0, "ストローのソロ": 1.5, "四口め": 1.5, "ちがう甘さ2": 1.5, "最後のひと息": 2.3, "爆発3": 1.5, "甘さMAX": 1.5},
     swing=0.0, feel="pushed", human=0.3)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.32, pan=0.14)
from cc_fix import fix as _fix; _fix(sys.argv[1])
