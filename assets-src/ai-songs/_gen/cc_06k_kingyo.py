# CC 06「雨の日の金魚」（作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（はねる16分）。140・変イ長調。150小節・約4分17秒。
# 2026-12-02 人間「kawaiifutureベースでキュートコア一から作り直して」→ 前の CC06（リキッド・ドラムンベース）を捨てて、一から作った。
# 芯（cc2_lib から）: ポンプするスーパーソウ／ガラスのエレピ（主役の旋律）／はねる16分のドラム（くじ。はね 0.3）＋場面の終わりの崩し／
#   テトの声のチョップ（キュート。声を低くした「ぽ」＝水の中の泡）／ピロピロ／グリッチ／テープストップ／しずく・泡の効果音。
# 形: くじ（form_dice.py --skeleton 6604 262 140 --min-chorus 2）。始まり＝ドラムだけ（2小節を前に足した）／終わり＝フックをくり返しながら消えていく。
# 物語: 雨の日、窓辺の金魚鉢をながめている。金魚がはねるたびに、水の輪が広がる。雨がやむと、金魚鉢に日が差す。
# この曲だけのもの: 「水の輪」＝ 金魚がはねる所で、ガラスのエレピの1音が 3連のやまびこで、輪のように広がって消える。声の「ぽ」がそのあとを追う。
#   雨の間は和音の高い所を丸く、雨がやむ「ドロップ2」で和音を明るく開く。
from cc2_lib import *
VOCAL = False

S = Song("99", "kingyo", "雨の日の金魚（仮）", "Goldfish on a Rainy Day", 140, 4, "Ab", "major", "キュートコア × Kawaii future bass（インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.12"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
HOOK = ["Dbmaj9", "Cm7", "Fm9", "Ebsus4"]
SABI = ["Dbmaj9", "Eb6", "Cm7", "Fm9", "Bbm9", "Bm7", "Cm7", "Fm9"]                     # Bbm9 → Bm7 → Cm7（半音ずつ上がる）
OTHER = ["Fm9", "Em7", "Ebm7", "Ab7", "Dbmaj9", "Dbm6", "Cm7", "Bmaj7"]                 # 別の和音: 半音ずつ下がる
A = ["Abmaj9", "Fm9", "Dbmaj7#11", "Eb6"]; NEW = ["Bbm9", "Cm7", "Dbmaj7#11", "Eb6", "Emaj7", "Ebsus4"]; B = ["Fm9", "Cm7", "Dbmaj9", "Bbm9", "Emaj7", "Ebsus4"]
scene("雨音", 2, "intro", ["Dbmaj9", "Ebsus4"])     # 0 ドラムだけ
scene("金魚鉢", 8, "interlude", HOOK)               # 1 フック
scene("止まる", 2, "break", ["Ebsus4", "Ebsus4"])   # 2
scene("ぽちゃん", 8, "chorus", SABI)               # 3 サビ 食って入る
scene("窓辺", 10, "verse", A)                      # 4 A 低い→跳ぶ
scene("ゆっくり泳ぐ", 8, "chorus", SABI)           # 5 サビ（半分）連打→跳ぶ
scene("尾びれ", 12, "verse", A)                    # 6 A 5小節の句
scene("水の輪", 16, "chorus", SABI)                # 7 サビ 下りてくる
scene("金魚鉢2", 8, "interlude", HOOK)              # 8 フック
scene("にせ1", 8, "pre", ["Bbm9", "Cm7", "Dbmaj9", "Eb6", "Emaj7", "Emaj7", "Ebsus4", "Ebsus4"])  # 9
scene("あまだれ", 8, "verse", A)                   # 10 A 連打→跳ぶ
scene("エレピのソロ", 8, "solo", HOOK)              # 11 ソロ
scene("はねる", 8, "drop", HOOK)                   # 12 ドロップ1
scene("くもり空", 6, "bridge", B)                  # 13 B 下りてくる
scene("にせ2", 4, "pre", ["Bbm9", "Cm7", "Emaj7", "Ebsus4"])   # 14
scene("雨がやむ", 10, "verse", NEW)                 # 15 新しい歌 まん中から
scene("日が差す", 16, "chorus", OTHER)              # 16 サビ（別の和音）5小節の句
scene("ドロップ2", 10, "drop", HOOK)                # 17 ドロップ2（明るく開く）→ フックをくり返して消える
SCL = {8, 10, 0, 1, 3, 5, 7}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_pluck, rack_bass
EP = S.track("ガラスのエレピ（旋律・主役）", "lead", patch="kfbGlassEp", volume=0.074, mono=True, pan=0.04, reverb=0.28, fx=[LP(5800), {"type": "delay", "beats": 0.75, "mix": 0.14, "feedback": 0.24}])
RING = S.track("水の輪（3連のやまびこ）", "lead", patch="kfbGlassEp", volume=0.04, mono=True, pan=-0.26, reverb=0.4, fx=[LP(5600), {"type": "delay", "beats": 0.333333, "mix": 0.38, "feedback": 0.55}])
PIRO = S.track("ピロピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.034, mono=True, pan=0.26, reverb=0.2, fx=rack_pluck(0.75) + [LP(5400)])
SAW = [S.track(f"ポンプするスーパーソウ{i + 1}", "lead", patch="kfbSupersawWide", volume=0.02, pan=0.0, reverb=0.14, duck=0.6, fx=rack_supersaw(180, 4000)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.4)
FMB = S.track("うなるベース（中域・丸く）", "bass", patch="kfbGrowlBass", volume=0.03, pan=0, duck=0.4, fx=rack_bass() + [LP(1700)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.038, 0.1, 0.34), FXT("効果音2（しずく・泡・きらめき）", 0.036, -0.12, 0.34)])
CH = {}

def lr(b, lo=29): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def saw(b, pat="x-------x-------", lo=60): pump_chords(S, SAW, b, pat, lo)
BP = [("x-----x-..x-----", [0, 12, 7]), ("x---..x---x---x-", [0, 7, 12, 10]), ("x-------x-..x-x-", [0, 0, 12, 7]), ("x-..x-----x-..x-", [0, 12, 0, 5])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid(p_, lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    FMB.bar(b, grid(p_, f))
def ripple(b, at=1.0):                                        # 水の輪: 1音が3連のやまびこで広がる → 声の「ぽ」（低くした声）が追う
    ts = tones(b, 76, 88); a = ts[-1] if ts else 84
    RING.bar(b, (f"R:{at:g} " if at else "") + f"{N(a)}:{4 - at:g}"); FXB.add(b, at, "drop", 0.5)
    p = a - 24; CH[b] = (f"R:{at + 1:g} " if at + 1 else "") + f"{N(p)}:0.25:ぽ R:0.25 {N(p - 5)}:0.25:ぽ R:{4 - at - 1.75:g}"

THEME = ["R:0.5 Eb6:0.5 C6:0.5 Ab5:0.5 Eb6:0.75 F6:0.25 Eb6:1", "Db6:1.5 C6:0.5 Bb5:1 Ab5:1", "R:0.5 C6:0.5 Bb5:0.5 G5:0.5 C6:0.75 Db6:0.25 C6:1", "Ab5:3 R:1",
         "R:0.5 F6:0.5 Db6:0.5 Bb5:0.5 F6:0.75 Gb6:0.25 F6:1", "Eb6:1.5 D6:0.5 C6:1 Bb5:1", "R:0.5 Eb6:0.5 C6:0.5 G5:0.5 Eb6:0.75 F6:0.25 Eb6:1", "C6:3 R:1"]
def theme(b, k, up=0):
    s = THEME[k % 8]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    EP.bar(b, s)
def ph(b, pat, steps, lo=67, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    EP.bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 89)))
ST = {
 "食う": [("x---x.x.x---..x-", "2 1 0 1 2"), ("--..x.x.x-------", "2 1 0"), ("x---x.x.x---..x-", "3 2 1 2 3"), ("--..x-----------", "4")],
 "跳ぶ": [("x.x.....x-x-x---", "-3 -2 3 2 1"), ("..x.x.x.x-------", "0 1 2 4"), ("x.x.....x-x-x---", "-2 -1 4 3 2"), ("x---x---........", "2 1")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x-------", "0 0 0 0 4"), ("x-------x...x...", "3 2 1")],
 "5小節": [("x.x.x---x-------", "0 1 2 4"), ("..x.x.x-x-------", "3 2 1 0"), ("x-------x-------", "1 0"), ("..x.x.x-x---x---", "2 3 4 5 4"), ("x-----------....", "3")],
 "下りる": [("x.x.x.x.x---x---", "6 5 4 3 2 1"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x---x---", "5 4 3 2 1 0"), ("x-------x-......", "1 0")],
 "まん中": [("........x.x.x---", "0 1 2"), ("x-------x.x.x---", "3 2 1 2"), ("........x.x.x---", "1 2 4"), ("x-----------....", "3")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 67, off)
NO = "." * 16
BOUNCE = [dict(k="x.....x...x.....", s="........X.....o.", h="x.xxx.x.x.xxx.x."), dict(k="x..x......x.....", s="........X..o....", h="x.x.x.xxx.x.x.xx"),
          dict(k="x.....x.x.......", s="....o...X.......", h="xxx.x.x.xxx.x.x."), dict(k="x.........x..x..", s="........X...o..o", h="x.x.xxx.x.x.xxx.")]
TWO = [dict(k="x.......x.x.....", s="....X.......X...", h="..x...x...x...x."), dict(k="x.....x...x.....", s="....X.......X..o", h="..x...x...x.x.x.")]
def bounce(b, k, cr=False): G_ = BOUNCE[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": NO, "c": ("c" if cr else ".") + "." * 15})
def twostep(b, k, cr=False): G_ = TWO[k % 2]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": NO, "c": ("c" if cr else ".") + "." * 15})

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "雨音":                                          # 始まり: ドラムだけ（はねる16分）
        bounce(b, i); FXB.add(b, 2, "drop", 0.5) if i == 1 else None
    elif n in ("金魚鉢", "金魚鉢2"):                         # フック: ポンプする和音、ガラスのエレピの芯、水の輪
        bounce(b, i, cr=i % 4 == 0); bass(b); saw(b); theme(b, i)
        if i % 4 == 3: ripple(b, 2.0)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "glitch", 1)
    elif n == "止まる":
        (stop_bar(EP, "Eb6", b, 0.0, 2.0, 12), FXB.add(b, 0, "down", 4)) if i == 0 else CH.update({b: "R:2 Eb4:0.5:ぽ R:1.5"})
    elif n in ("ぽちゃん", "水の輪"):                        # サビ
        bounce(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, "x---x---x---x---")
        if i < 4 or (n == "水の輪" and 8 <= i < 12): theme(b, i)
        else: line(b, "食う" if n == "ぽちゃん" else "下りる", i, off=2)
        if i % 4 == 2: ripple(b, 1.0)
        if i % 4 == 3: pirorin(PIRO, S, b, at=2.0, n=6, k=i)
        if last: break_crumble(D, b, i)
    elif n in ("窓辺", "尾びれ", "あまだれ"):
        twostep(b, i, cr=i % 8 == 0); bass(b); line(b, {"窓辺": "跳ぶ", "尾びれ": "5小節", "あまだれ": "連打"}[n], i)
        saw(b, "x-------........", 58) if i % 2 == 0 else None
        if i % 4 == 3: ripple(b, 2.0)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n == "ゆっくり泳ぐ":                                 # サビ（半分）: ドラムは頭だけ、和音はのばして、エレピは連打→跳ぶ
        put_bar(D, b, {"k": "x.......x.......", "s": "........X.......", "h": "x...x...x...x...", "t": NO, "c": ("c" if i == 0 else ".") + "." * 15})
        bass(b, long=True); saw(b, "x---------------", 58); line(b, "連打", i, off=1)
        if i % 2 == 1: ripple(b, 2.0)
    elif n in ("にせ1", "にせ2"):
        bass(b); (saw(b, "x.x.x.x.x.x.x.x."), snare_build(D, b, min(3, i * 4 // L))) if i < L - 2 else saw(b, "x---------------", 58)
        if i == L - 3: FXB.add(b, 0, "up", 4)
        if i == L - 2: stop_bar(EP, "C6", b, 0.0, 2.0, 12); FXB.add(b, 0, "down", 4)
    elif n == "エレピのソロ":                                # ソロ: エレピが細かく、声の「ぽ」がかけ合う
        bounce(b, i, cr=i % 4 == 0); bass(b); saw(b, "x-------x-------")
        ts = tones(b, 67, 91); j = (i * 2) % max(1, len(ts) - 6)
        EP.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4, 3, 5)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 4])}:2")
        if i % 2 == 1: CH[b] = "R:2 " + stutter_chop(N(ts[j + 4] - 24), "ぽ", 4, 0.25, None) + " R:1"
        if last: glitch_bar(EP, N(ts[j + 4]), b)
    elif n in ("はねる", "ドロップ2"):                       # ドロップ: 旋律なし。ポンプの和音、ピロピロ、声の「ぽ」の連打、水の輪
        bounce(b, i, cr=i % 4 == 0); bass(b); saw(b, "x.xx.x.xx.xx.x.x", 62 if n == "ドロップ2" else 60)
        CH[b] = (stutter_chop("Ab4", "ぽ", 4, 0.25, ("Eb5", 1.0, "ぽ")) + " R:2") if i % 2 == 0 else "R:4"
        if i % 2 == 1: pirorin(PIRO, S, b, at=0.0, k=i)
        if i % 4 == 2: ripple(b, 2.0)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if n == "ドロップ2" and i >= 6: theme(b, i)                                 # 終わり: フックをくり返しながら消えていく
    elif n == "くもり空":
        twostep(b, i, cr=i == 0); bass(b); line(b, "下りる", i, off=1); saw(b, "x-------........", 58)
    elif n == "雨がやむ":                                     # 新しい歌: 雨がやむ（和音を少しずつ開く）
        bounce(b, i, cr=i % 6 == 0); bass(b); line(b, "まん中", i, off=1); saw(b, "x-------x-------", 58 + min(4, i // 2))
        if i == L - 1: FXB.add(b, 0, "up", 4)
    elif n == "日が差す":                                     # サビ（別の和音）: 5小節の句
        bounce(b, i + 2, cr=i % 4 == 0); bass(b); saw(b, "x---x---x---x---", 62); line(b, "5小節", i, off=2)
        if i % 5 == 4: ripple(b, 2.0)
        if last: break_crumble(D, b, i); FXB.add(b, 2, "up", 2)
FXB.write()
S.fade_out = 12
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（140・変イ長調・約4分17秒）。雨の日、窓辺の金魚鉢をながめる物語。"
          "ガラスのエレピの旋律、はねる16分のドラム、キックで凹むスーパーソウ、低くした声の「ぽ」。1音が3連のやまびこで広がる「水の輪」。形はくじ（種 6604）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"雨音": 2.5, "金魚鉢": 1.5, "止まる": 2.0, "ぽちゃん": 1.5, "窓辺": 1.5, "ゆっくり泳ぐ": 2.0, "尾びれ": 1.5, "水の輪": 1.5, "金魚鉢2": 1.5, "にせ1": 1.5,
                                         "あまだれ": 1.5, "エレピのソロ": 1.5, "はねる": 1.5, "くもり空": 1.5, "にせ2": 1.5, "雨がやむ": 1.5, "日が差す": 1.5, "ドロップ2": 1.5},
     swing=0.3, feel="laid", human=0.34)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.16)
from cc_fix import fix as _fix; _fix(sys.argv[1])
