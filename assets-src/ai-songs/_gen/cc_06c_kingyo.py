# CC 06「雨の日の金魚」（決まりから作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（はねる16分）。140・変イ長調。約4分28秒。
# 2026-12-02 人間「全部、コアキュート決まりから作り直そう。kawaiifutureベース主体で。」→ docs/sound/cutecore-rules.md の決まりから作った。
# 芯（決まりの1〜6）:
#   1 かわいい × 過激: 雷＝ 一瞬だけ、つぶれた（ビットクラッシュの）キックとスネアが鳴り、エレピがグリッチして、サブが落ちる。雨の中に3回。
#   2 KFB のドロップ: 半分の速さ・7th/9th のスーパーソウ・浅いポンプ・ドロップの1拍前は全員休み（くじの「歌なしのフック」2つをドロップにした）。
#   3 動く和音: 雨のあいだは、スーパーソウに拍で開け閉めするフィルター（syncfilter）。雨がやむと、フィルターなしで下からしゃくって入る和音に変わる。
#   4 声のチョップが旋律の相手: 低くした声の「ぽ」（水の中の泡）が、エレピの句のあとを追う。
#   5 甘い旋律: サビは Dbmaj9 → Dbm6（Ⅳ → Ⅳm）で、ふっと雨の色。
#   6 この曲だけ: 「水の輪」＝ 金魚がはねる所で、ガラスのエレピの1音が 3連のやまびこで輪のように広がって消える。
# 形: くじ（form_dice.py --skeleton 8604 262 140 --min-chorus 2）。始まり＝声の「ぽ」だけ（2小節を前に足した。くじは「フックを全員で」だが CC03 と同じ）。
#   終わり＝雨がやんで日が差し、明るい和音を1つのばして終わる（くじは「楽器が抜けて1つ残る」だが CC12 と同じになるので引き直した）。
#   ノリ: はねる16分（bounce・はね 0.3）。静かな場面は 3・3・2 を弱く。
# 物語: 雨の日、窓辺の金魚鉢をながめている。金魚がはねるたびに水の輪が広がる。雷が鳴り、やがて雨がやんで金魚鉢に日が差す。
from cc3_lib import *
VOCAL = False

S = Song("99", "kingyo", "雨の日の金魚（仮）", "Goldfish on a Rainy Day", 140, 4, "Ab", "major", "キュートコア × Kawaii future bass（インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.12"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Dbmaj9", "Dbm6", "Cm7", "Fm9", "Bbm9", "Eb7sus4", "Abmaj9", "Ab7"]           # Ⅳ → Ⅳm
DROP = ["Fm9", "Dbmaj9", "Bbm9", "Eb6"]; A = ["Abmaj9", "Cm7", "Dbmaj7#11", "Eb6"]; NEW = ["Bbm9", "Cm7", "Dbmaj9", "Dbm6", "Eb7sus4", "Eb7sus4"]
QUIET = ["Fm9", "Cm7", "Dbmaj9", "Eb7sus4"]; B = ["Dbmaj9", "Dbm6", "Abmaj9", "Fm9", "Bbm9", "Eb7sus4"]
scene("ぽつぽつ", 2, "intro", ["Fm9", "Eb7sus4"])         # 始まり: 声の「ぽ」だけ
scene("金魚鉢", 16, "chorus", SABI)                      # 1 サビ 3小節の句
scene("水の輪ドロップ", 8, "drop", DROP)                 # 2 フック → ドロップ1
scene("窓辺", 4, "break", QUIET)                         # 3 静か 2小節の句
scene("雨の音", 12, "verse", NEW + NEW)                  # 4 新しい歌 4小節のばす
scene("水たまり", 4, "break", QUIET)                     # 5 静か 低い→跳ぶ
scene("ゆっくり泳ぐ", 8, "chorus", SABI)                 # 6 サビ（半分）たたみかけ
scene("金魚鉢2", 8, "chorus", SABI)                      # 7 サビ 4小節のばす
scene("尾びれ", 8, "verse", A)                           # 8 A 食って入る
scene("あまだれ", 12, "verse", A)                        # 9 早口 まん中から（最後に雷）
scene("どしゃぶり", 8, "verse", A)                       # 10 A（倍の速さ）3小節の句
scene("金魚鉢3", 8, "chorus", SABI)                      # 11 サビ 下りてくる
scene("雷の水の輪", 8, "drop", DROP)                     # 12 フック → ドロップ2（雷と、細かい刻み）
scene("くもり空", 10, "bridge", B + B[:4])               # 13 B 休みからのばす
scene("ささやき", 4, "verse", A)                         # 14 早口 食って入る
scene("雲が切れる", 8, "pre", ["Bbm9", "Cm7", "Dbmaj9", "Eb7sus4"])   # 15 立ち上げ
scene("雨がやむ", 16, "verse", NEW + NEW + NEW[:4])      # 16 新しい歌 食って入る
scene("日が差す", 8, "chorus", SABI[:6] + ["Abmaj9", "Abmaj9"])   # 17 サビ 休みからのばす → 明るい和音を1つのばして終わる
SCL = {8, 10, 0, 1, 3, 5, 7}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_pluck, rack_bass
EP = S.track("ガラスのエレピ（旋律・主役）", "lead", patch="kfbGlassEp", volume=0.074, mono=True, pan=0.04, reverb=0.28, fx=[LP(5800), {"type": "delay", "beats": 0.75, "mix": 0.14, "feedback": 0.24}])
RING = S.track("水の輪（3連のやまびこ）", "lead", patch="kfbGlassEp", volume=0.042, mono=True, pan=-0.26, reverb=0.4, fx=[LP(5600), {"type": "delay", "beats": 0.333333, "mix": 0.38, "feedback": 0.55}])
SAWR = [S.track(f"雨のスーパーソウ（拍で開け閉め）{i + 1}", "lead", patch="kfbSupersawWide", volume=0.02, pan=0.0, reverb=0.16, duck=DUCK,
                fx=rack_supersaw(180, 4200) + [{"type": "syncfilter", "beats": 0.5, "depth": 0.7, "freq": 1400}]) for i in range(5)]
SAWS = [S.track(f"晴れのスーパーソウ（しゃくって入る）{i + 1}", "lead", patch="kfbSupersawWide", volume=0.02, pan=0.0, reverb=0.14, duck=DUCK, fx=rack_supersaw(180, 4600)) for i in range(5)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
GRB = S.track("うなるベース（中域・丸く）", "bass", patch="kfbGrowlBass", volume=0.03, pan=0, duck=0.3, fx=rack_bass() + [LP(1700)])
CK, CS = crush_tracks(S, 0.12, 0.1, bits=5)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.038, 0.1, 0.34), FXT("効果音2（しずく・泡・きらめき）", 0.036, -0.12, 0.34)])
CH = {}
SUNNY = set()

def lr(b, lo=29): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def chg(b): return b == 0 or S.chords[b] != S.chords[b - 1]
def saw(b, pat="x-------x-------", lo=60):
    if b in SUNNY: scoop_chords(S, SAWS, b, pat, lo, scoop=chg(b))
    else: pump_chords(S, SAWR, b, pat, lo)
BP = [("x-----x--x------", [0, 7, 12]), ("x--x-----x--x-..", [0, 12, 7, 5]), ("x-------x--x----", [0, 7, 10]), ("x--x--x-----x---", [0, 12, 7, 0])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x---------x-----", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    GRB.bar(b, grid(p_, f))
def ripple(b, at=1.0):                                        # 水の輪: 1音が3連のやまびこで広がる → 低い声の「ぽ」が追う
    ts = tones(b, 76, 88); a = ts[-1] if ts else 84
    RING.bar(b, (f"R:{at:g} " if at else "") + f"{N(a)}:{4 - at:g}"); FXB.add(b, at, "drop", 0.5)
    p = a - 24; e = at + 0.75
    if e + 1.25 <= 4: CH[b] = f"R:{e:g} {N(p)}:0.25:ぽ R:0.5 {N(p - 5)}:0.5:ぽ" + (f" R:{4 - e - 1.25:g}" if 4 - e - 1.25 > 1e-6 else "")
def thunder(b, at=3.0):                                       # 雷: つぶれたドラム・エレピのグリッチ・サブが落ちる（一瞬だけ）
    CK.bar(b, f"R:{at:g} x:0.25 x:0.25 x:{4 - at - 0.5:g}" if at <= 3.25 else f"R:{at:g} x:{4 - at:g}"); CS.bar(b, f"R:{at:g} x:0.125 x:0.125 x:0.125 x:0.125" + (f" R:{4 - at - 0.5:g}" if 4 - at - 0.5 > 1e-6 else ""))
    FXB.add(b, at, "glitch", min(1, 4 - at)); FXB.add(b, at, "subdrop", min(1, 4 - at))

THEME = ["F5:0.25 Ab5:0.25 C6:0.5 R:0.25 Eb6:0.75 Db6:1 R:0.5 C6:0.5", "E6:0.75 Db6:0.25 R:0.5 Bb5:0.5 Ab5:1 R:0.5 E5:0.5",
         "Eb6:0.25 G6:0.25 Bb5:0.5 R:0.25 C6:0.75 G5:1 R:0.5 Bb5:0.5", "Ab5:2 R:0.5 C6:0.25 Eb6:0.25 G6:1",
         "Db6:0.25 F6:0.25 Ab5:0.5 R:0.25 C6:0.75 Bb5:1 R:0.5 F5:0.5", "Bb5:0.75 Ab5:0.25 R:0.5 Db6:0.5 Eb6:1 R:0.5 Bb5:0.5",
         "C6:0.25 Eb6:0.25 G6:0.5 R:0.25 Bb6:0.75 Ab6:1 R:0.5 Eb6:0.5", "Gb6:1.5 Eb6:0.5 C6:2"]
def theme(b, k): EP.bar(b, THEME[k % 8])
def ph(b, pat, steps, lo=67, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    EP.bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 90)))
ST = {
 "3小節": [("x.xx..x-x-------", "0 1 2 3 4"), ("..x.xx..x-------", "3 2 1 0"), ("x-----------....", "1")],
 "長い": [("x.xx------------", "0 1 2"), ("x---------------", "2"), ("......x.xx------", "3 2 4"), ("x-----------....", "3")],
 "跳ぶ": [("x.x.......xx-x--", "-3 -2 3 2 1"), ("...x.x..x-------", "0 1 3"), ("x.x.......xx-x--", "-2 -1 4 3 2"), ("x-------....x...", "2 1")],
 "たたみ": [("xx.x-.......xx-.", "0 1 2 3 4"), ("xx.x-...xx.x----", "2 1 0 1 2 3")],
 "食う": [("x---xx.x..x-----", "2 1 0 1 2"), ("--..xx.x--------", "2 1 0"), ("x---xx.x..x-----", "3 2 1 2 4"), ("--..x-----------", "3")],
 "まん中": [("........xx.x----", "0 1 2"), ("x-------xx.x----", "3 2 1 2"), ("........xx.x-x--", "1 2 4 3"), ("x-----------....", "3")],
 "下りる": [("xx.xx.xx.x--x---", "6 5 4 3 2 1 0"), ("x---xx.x--------", "4 3 2 1"), ("xx.xx.xx.x--x---", "5 4 3 2 1 0 -1"), ("x-------x-......", "1 0")],
 "休み": [("....xx.x.x------", "0 1 2 4"), ("....xx.x--------", "3 2 1"), ("....xx.x.x------", "1 2 3 5"), ("....x-----------", "4")],
 "倍": [("xxxx.xxx.x.x----", "0 1 2 3 4 3 2 1 2"), ("xxxx.xxx--------", "4 3 2 1 0 1"), ("x-----------....", "2")],
 "2小節": [("x.xx..x.........", "0 1 2 3"), ("xx.x--x---------", "4 3 2 3")],
}
def line(b, kind, i, off=0):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 67, off)
NO = "." * 16
BOUNCE = [dict(k="x.....x...x.....", s="........X.....o.", h="x.xxx.x.x.xxx.x."), dict(k="x..x......x.....", s="........X..o....", h="x.x.x.xxx.x.x.xx"),
          dict(k="x.....x.x.......", s="....o...X.......", h="xxx.x.x.xxx.x.x."), dict(k="x.........x..x..", s="........X...o..o", h="x.x.xxx.x.x.xxx.")]
FOURB = [dict(k="x...x...x...x...", s="....X.......X...", h="x.xxx.x.x.xxx.x."), dict(k="x...x...x...x.x.", s="....X..o....X...", h="x.x.x.xxx.x.x.xx")]
def bounce(b, k, cr=False): G_ = BOUNCE[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": NO, "c": ("c" if cr else ".") + "." * 15})
def tres_soft(b, cr=False): put_bar(D, b, {"k": "x.....x.....x...", "s": "........o.......", "h": "x...x...x...x...", "t": NO, "c": ("c" if cr else ".") + "." * 15})
CHOPD = ["{a}:0.5:ぽ R:0.25 {a}:0.25:ぽ R:1 {b}:0.75:ぽ R:1.25", "R:0.75 {b}:0.25:ぽ {c}:0.25:ぽ R:0.75 {a}:0.5:ぽ R:1.5"]

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n in ("雨がやむ", "日が差す"): SUNNY.add(b)
    if n == "ぽつぽつ":                                       # 始まり: 低い声の「ぽ」だけ（雨つぶ）
        ts = tones(b, 52, 64); CH[b] = f"R:0.5 {N(ts[-1])}:0.25:ぽ R:1.25 {N(ts[-2])}:0.25:ぽ R:0.75 {N(ts[-1])}:0.25:ぽ {N(ts[0])}:0.25:ぽ R:0.5"
        if i == 1: FXB.add(b, 3, "drop", 1)
    elif n in ("金魚鉢", "金魚鉢2", "金魚鉢3", "日が差す"):      # サビ: はねる16分＋拍で開け閉めする和音、エレピの芯の旋律、水の輪
        if n == "日が差す" and i >= L - 2:                  # 終わり: 明るい和音を1つ、のばして終わる
            for t, m in zip(SAWS, wide9("Abmaj9", 60, 5)): t.bar(b, f"{N(m)}:4" + ("/" if i == L - 2 and t is SAWS[0] else ""))
            SUB.bar(b, f"{N(lr(b))}:4"); EP.bar(b, "Eb6:4" if i == L - 2 else "R:4"); RING.bar(b, "R:2 C6:2" if i == L - 2 else "R:4")
            put_bar(D, b, {"k": "x" + "." * 15, "s": NO, "h": NO, "t": NO, "c": ("c" if i == L - 2 else ".") + "." * 15})
            if i == L - 2: FXB.add(b, 0, "kira", 1)
            continue
        bounce(b, i + 1, cr=i % 4 == 0); bass(b); saw(b, "x---x---x---x---" if n != "金魚鉢" or i >= 8 else "x-------x-------")
        kd = {"金魚鉢": "3小節", "金魚鉢2": "長い", "金魚鉢3": "下りる", "日が差す": "休み"}[n]
        theme(b, i) if i < 8 and n != "日が差す" else line(b, kd, i, off=2)
        if n == "日が差す": theme(b, i)
        if i % 4 == 2: ripple(b, 1.0)
        if i == 0: FXB.add(b, 0, "impact", 1.5)
        if last: break_crumble(D, b, i)
    elif n in ("水の輪ドロップ", "雷の水の輪"):                # ドロップ: 半分の速さ、浅いポンプ、低い声の「ぽ」、水の輪。ドロップ2は雷と細かい刻み
        kfb_half(D, b, i, cr=i % 4 == 0); bass(b); saw(b, "x-------x-..x---" if n == "水の輪ドロップ" else "x.xx.x.xx.xx.x.x")
        ts = tones(b, 55, 67); CH[b] = CHOPD[i % 2].format(a=N(ts[-1]), b=N(ts[-2]), c=N(ts[0]))
        if i % 2 == 1: ripple(b, 2.0)
        if n == "雷の水の輪" and i in (3, 6): thunder(b, 3.0)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: break_crumble(D, b, i)
    elif n in ("窓辺", "水たまり"):                             # 静か: 3・3・2 を弱く、和音はのばす
        tres_soft(b, cr=i == 0); bass(b, long=True); saw(b, "x---------------", 56); line(b, "2小節" if n == "窓辺" else "跳ぶ", i, off=-1)
        if i % 2 == 1: ripple(b, 2.0)
        if last: FXB.add(b, 0, "up", 4)
    elif n in ("雨の音", "雨がやむ"):                           # 新しい歌
        bounce(b, i, cr=i % 6 == 0); bass(b); line(b, "長い" if n == "雨の音" else "食う", i, off=1)
        saw(b, "x-------........", 58 + (min(4, i // 3) if n == "雨がやむ" else 0)) if i % 2 == 0 else None
        if i % 4 == 3: ripple(b, 2.0)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "up", 1)
    elif n == "ゆっくり泳ぐ":                                   # サビ（半分）: ドラムは頭だけ、和音はのばす
        put_bar(D, b, {"k": "x.......x.......", "s": "........X.......", "h": "x...x...x...x...", "t": NO, "c": ("c" if i == 0 else ".") + "." * 15})
        bass(b, long=True); saw(b, "x---------------", 58); line(b, "たたみ", i, off=1)
        if i % 2 == 1: ripple(b, 2.0)
    elif n in ("尾びれ", "あまだれ", "どしゃぶり", "ささやき"):   # A・早口
        FOUR = n == "どしゃぶり"
        (put_bar(D, b, {**FOURB[i % 2], "t": NO, "c": ("c" if i == 0 else ".") + "." * 15}) if FOUR else bounce(b, i + 2, cr=i % 8 == 0)); bass(b)
        line(b, {"尾びれ": "食う", "あまだれ": "まん中", "どしゃぶり": "倍", "ささやき": "食う"}[n], i)
        saw(b, "x-------........", 58) if i % 2 == 0 else None
        if n == "あまだれ" and last: thunder(b, 2.5)
        elif last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
        if n == "どしゃぶり" and i % 2 == 1: CH[b] = "R:2 " + " ".join(f"{N(m)}:0.25:ぽ" for m in tones(b, 55, 67)[-3:]) + " R:1.25"
    elif n == "くもり空":                                       # B: 休みからのばす。くもり空の雷
        tres_soft(b, cr=i == 0) if i < 6 else bounce(b, i); bass(b); line(b, "休み", i, off=1); saw(b, "x---------------", 58)
        if i == 5: thunder(b, 3.0)
        if last: break_crumble(D, b, i)
    elif n == "雲が切れる":                                     # 立ち上げ: スネアが詰まる。最後の1拍は全員休み
        bass(b) if i < L - 1 else SUB.bar(b, grid("x-----------....", lambda q: lr(b)))
        saw(b, "x.x.x.x.x.x.x.x." if i >= 4 else "x---x---x---x---"); snare_build(D, b, min(3, i // 2))
        if i == 5: FXB.add(b, 0, "up", 8)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（はねる16分・140・変イ長調・約4分28秒）。雨の日、窓辺の金魚鉢をながめる物語。"
          "ガラスのエレピの旋律、雨のあいだは拍で開け閉めするスーパーソウ、晴れるとしゃくって入るスーパーソウ（浅いポンプ）、低い声の「ぽ」。"
          "1音が3連のやまびこで広がる「水の輪」。雷は一瞬だけつぶれたドラムとグリッチ。声の「ぽ」だけで始まり、明るい和音を1つのばして終わる。形はくじ（種 8604）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ぽつぽつ": 2.5, "金魚鉢": 1.5, "水の輪ドロップ": 1.5, "窓辺": 2.3, "雨の音": 1.5, "水たまり": 2.3, "ゆっくり泳ぐ": 2.0, "金魚鉢2": 1.5,
                                         "尾びれ": 1.5, "あまだれ": 1.5, "どしゃぶり": 1.5, "金魚鉢3": 1.5, "雷の水の輪": 1.5, "くもり空": 1.6, "ささやき": 1.5, "雲が切れる": 1.5,
                                         "雨がやむ": 1.5, "日が差す": 1.6},
     swing=0.3, feel="laid", human=0.34)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.16)
from cc_fix import fix as _fix; _fix(sys.argv[1])
