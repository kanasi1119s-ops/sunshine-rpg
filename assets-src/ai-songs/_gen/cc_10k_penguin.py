# CC 10「ペンギンの非常ベル」（作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（2ビート＝ドッタン・ドッタン）。150・ハ長調。約4分18秒。
# 2026-12-02 人間「kawaiifutureベースでキュートコア一から作り直して」→ 前の CC10 を捨てて、一から作った。
# 芯（cc2_lib から）: キックで凹むソウのスタブ／フォルマントのリード（声のような主役の旋律）／2ビートのドラム＋場面の終わりの崩し／
#   テトの声のチョップ（キュート。「ぴ・ぽ」）／ピロピロピロピーン（矩形波のプラック）／テープストップ／かわいい効果音。
# 形: くじ（form_dice.py --skeleton 7008 262 150 --min-chorus 2）。始まり＝和音を1回鳴らして、すぐ旋律（1小節を前に足した）。
#   終わり: くじは「テンポを落とす」だが CC07 と同じになるので「非常ベルを止める」に変えた＝サイレンがいちばん広がった所で、カチッと全部止まり、最後に「ぽ」だけ。
# 物語: 水族館のペンギンが、まちがえて非常ベルのボタンを押してしまう。みんな大あわて、氷の上ですべって転び、飼育員さんが来て、最後にベルを止める。
# この曲だけのもの: 「広がるサイレン」＝ フックの「ぴーぽー」（2つの音の行ったり来たり）の幅が、出てくるたびに広がる（2度→3度→4度→5度→6度→オクターブ）。
#   声の「ぴ・ぽ」がサイレンをまねして追いかける。
from cc2_lib import *
VOCAL = False

S = Song("99", "penguin", "ペンギンの非常ベル（仮）", "The Penguin's Alarm Bell", 150, 4, "C", "major", "キュートコア × Kawaii future bass（2ビート・インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Fmaj9", "G6", "Em7", "Am9", "D9", "Dm9", "Fmaj9", "G7sus4"]                 # D9 → Dm9（明るい→くもる）
HOOK = ["Am9", "Fmaj9", "Dm9", "E7"]                                                   # E7 でサイレンのあせり
A = ["Cmaj9", "Bbmaj7", "Am9", "Abmaj7"]; QUIET = ["Fmaj7#11", "Em7", "Dm9", "Cmaj9"]   # A: 全音・半音で下がる（よちよち）
B = ["Dm9", "Em7", "Fmaj9", "Fm6", "Em7", "Am9", "Dm9", "G7sus4"]; NEW = ["Am9", "Bbmaj7", "Cmaj9", "Dm9", "Ebmaj7", "G7sus4"]
scene("ベルが鳴る", 1, "intro", ["G7sus4"])                 # 0 和音を1回 → すぐ旋律
scene("非常ベル", 8, "chorus", SABI)                        # 1 サビ たたみかけ
scene("大さわぎ", 4, "drop", HOOK)                          # 2 ドロップ
scene("よちよち", 16, "verse", A)                           # 3 A 低い→跳ぶ
scene("氷の上", 6, "break", QUIET)                          # 4 静か 2小節の句
scene("大さわぎ2", 10, "drop", HOOK)                        # 5 ドロップ
scene("すべって転ぶ", 8, "chorus", SABI)                    # 6 サビ（半分）2小節の句
scene("よちよち2", 16, "verse", A)                          # 7 A 4小節のばす
scene("ぴーぽー", 8, "interlude", HOOK)                     # 8 フック（サイレン）
scene("水の中", 4, "break", QUIET)                          # 9 静か 2小節の句
scene("飼育員さん", 6, "verse", A[:2] * 3)                  # 10 早口 たたみかけ
scene("どうしよう", 16, "bridge", B)                        # 11 B 連打→跳ぶ
scene("ぴーぽー2", 12, "interlude", HOOK)                   # 12 フック（サイレン）
scene("非常ベル2", 8, "chorus", SABI)                       # 13 サビ 2小節の句
scene("立ち上げ", 8, "pre", ["Dm9", "Em7", "Fmaj9", "G7sus4"])   # 14 立ち上げ
scene("みんなで行進", 12, "verse", NEW + NEW)               # 15 新しい歌 低い→跳ぶ
scene("ペンギンのソロ", 10, "solo", HOOK)                   # 16 ソロ
scene("非常ベル3", 8, "chorus", SABI[:6] + ["E7", "E7"])    # 17 サビ 下りてくる → サイレンがいちばん広がって、ベルを止める
SCL = {0, 2, 4, 5, 7, 9, 11}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_pluck, rack_bass
FM = S.track("フォルマントのリード（旋律・主役）", "lead", patch="kfbFormantLead", volume=0.068, mono=True, pan=0.04, reverb=0.24, fx=[LP(5400), {"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.22}])
SIR = S.track("サイレン（ぴーぽー）", "lead", patch="kfbFormantLead", volume=0.05, mono=True, pan=-0.2, reverb=0.3, fx=[LP(5000), {"type": "delay", "beats": 1.0, "mix": 0.16, "feedback": 0.28}])
PIRO = S.track("ピロピロピロピーン（矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.034, mono=True, pan=0.26, reverb=0.2, fx=rack_pluck(0.75) + [LP(5400)])
STAB = [S.track(f"凹むソウのスタブ{i + 1}", "lead", patch="kfbSawStab", volume=0.022, pan=0.0, reverb=0.14, duck=0.6, fx=rack_supersaw(180, 4200)) for i in range(4)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.4)
GRB = S.track("うなるベース（中域）", "bass", patch="kfbGrowlBass", volume=0.03, pan=0, duck=0.4, fx=rack_bass() + [LP(1900)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.3), FXT("効果音2（きゅっ・ぴょん・グリッチ）", 0.036, -0.12, 0.26)])
CH = {}

def lr(b, lo=24): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def stab(b, pat="x-------x-------", lo=60): pump_chords(S, STAB, b, pat, lo)
BP = [("x-------x-------", [0, 7]), ("x-----..x---x---", [0, 12, 7]), ("x-------x-..x-x-", [0, 12, 10, 7]), ("x---..x-x-------", [0, 7, 12])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x-------x-------", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    GRB.bar(b, grid(p_, f))
WIDE = [2, 3, 5, 7, 9, 12]; LV = [0]                       # 広がるサイレン: 出てくるたびに幅が広がる
def siren(b, i, chop=True):
    w = WIDE[min(LV[0], len(WIDE) - 1)]; ts = tones(b, 72, 84); lo = ts[0]; hi = lo + w
    SIR.bar(b, f"{N(hi)}:1 {N(lo)}:1 {N(hi)}:1 {N(lo)}:1")
    if chop: CH[b] = (f"R:0.5 {N(hi - 12)}:0.25:ぴ R:0.75 {N(lo - 12)}:0.25:ぽ R:0.75 {N(hi - 12)}:0.25:ぴ R:0.75 {N(lo - 12)}:0.5:ぽ" if i % 2 == 0
                      else f"R:2.5 {N(hi - 12)}:0.25:ぴ {N(hi - 12)}:0.25:ぴ {N(lo - 12)}:1:ぽ")
def pirorin7(b, at=2.0, k=0): pirorin(PIRO, S, b, at=at, n=6, k=k)

THEME = ["C6:0.25 R:0.25 A5:0.25 R:0.25 E6:0.5 G6:0.5 R:0.5 F6:0.25 E6:0.25 C6:1", "D6:0.25 R:0.25 B5:0.25 R:0.25 G5:0.5 E6:1 D6:0.5 B5:1",
         "E6:0.25 R:0.25 G6:0.25 R:0.25 B5:0.5 D6:0.5 R:0.5 E6:0.25 D6:0.25 B5:1", "A5:1.5 R:0.5 C6:0.25 E6:0.25 B5:0.5 A5:1",
         "F#6:0.25 R:0.25 D6:0.25 R:0.25 A5:0.5 C6:0.5 R:0.5 E6:0.25 D6:0.25 A5:1", "F6:0.5 E6:0.5 D6:0.5 C6:0.5 A5:2",
         "A5:0.25 R:0.25 C6:0.25 R:0.25 F6:0.5 A6:1 G6:0.5 E6:1", "D6:2 R:1 C6:0.5 D6:0.5"]
def theme(b, k): FM.bar(b, THEME[k % 8])
def ph(b, pat, steps, lo=67, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    FM.bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91)))
ST = {
 "たたみ": [("x.x.x-......x-..", "0 1 2 4"), ("x.x.x-..x.x.x---", "2 1 0 1 2 3")],
 "跳ぶ": [("x.x.....x-x-x---", "-3 -2 3 2 1"), ("..x.x.x.x-------", "0 1 2 4"), ("x.x.....x-x-x---", "-2 -1 4 3 2"), ("x-------....x...", "2 1")],
 "2小節": [("x...x.x.x.......", "0 1 2 3"), ("x.x.x---x-------", "4 3 2 3")],
 "長い": [("x.x.x-----------", "0 1 2"), ("x---------------", "2"), ("....x.x.x-------", "3 2 4"), ("x-----------....", "3")],
 "連打": [("x.x.x.x.x-------", "1 1 1 1 5"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x-------", "0 0 0 0 4"), ("x-------x...x...", "3 2 1")],
 "下りる": [("x.x.x.x.x---x---", "6 5 4 3 2 1"), ("x---x.x.x-------", "4 3 2 1"), ("x.x.x.x.x---x---", "5 4 3 2 1 0"), ("x-------x-......", "1 0")],
}
def line(b, kind, i, off=0): pat, st = ST[kind][i % len(ST[kind])]; ph(b, pat, st, 67, off)

TWO = [dict(k="x.......x.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="x.......x.....x.", s="....X.......X...", h="x.x.x.x.x.x.xxx."),
       dict(k="x.....x.x.......", s="....X.......X..o", h="x.x.x.x.x.x.x.x."), dict(k="x.......x.x.....", s="....X..o....X...", h="x.xxx.x.x.x.x.x.")]
TRES = [dict(k="x.....x.....x...", s="........X.......", h="x...x...x...x..."), dict(k="x.....x.....x.x.", s="........X.....o.", h="x...x.x.x...x.x.")]
def two(b, k, cr=False): G_ = TWO[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def tres(b, k, cr=False): G_ = TRES[k % 2]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "ベルが鳴る":                                     # 始まり: 和音を1回ジャン → 「ぴ」
        stab(b, "x---------------"); SUB.bar(b, f"{N(lr(b))}:2 R:2"); put_bar(D, b, {"k": "x...............", "s": "X...............", "h": "." * 16, "t": "." * 16, "c": "c" + "." * 15})
        CH[b] = "R:2.5 G5:0.25:ぴ R:0.25 E5:0.5:ぽ R:0.5"; FXB.add(b, 3, "up", 1)
    elif n in ("非常ベル", "非常ベル2", "非常ベル3"):          # サビ: 2ビート＋凹む和音、フォルマントのリードの芯の旋律
        two(b, i, cr=i % 4 == 0); bass(b); stab(b, "x-------x---..x-" if i % 2 else "x-------x-------")
        if n == "非常ベル": theme(b, i)
        elif n == "非常ベル2": theme(b, i) if i < 4 else line(b, "2小節", i, off=2)
        elif i < 6: line(b, "下りる", i, off=2) if i >= 4 else theme(b, i)
        if i % 4 == 3: pirorin7(b, 2.0, i)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if n == "非常ベル3" and i >= 6:                    # 終わり: サイレンがいちばん広がって（オクターブ）→ カチッと全部止まる → 「ぽ」
            LV[0] = len(WIDE) - 1
            if i == 6: siren(b, 0); FXB.add(b, 0, "riser", 4)
            else:
                SIR.bar(b, "C6:0.5 R:3.5"); D.set(b, "x" + "." * 15, "X" + "." * 15, "." * 16); D.cym(b, "C2:1"); SUB.bar(b, f"{N(lr(b))}:0.5 R:3.5")
                for t in STAB: t.bar(b, "R:4")
                FXB.add(b, 0.5, "glitch", 0.25); CH[b] = "R:2.5 C4:1:ぽ R:0.5"
        elif last: break_crumble(D, b, i)
    elif n in ("大さわぎ", "大さわぎ2"):                       # ドロップ: 旋律なし。凹む和音、声の「ぴ・ぽ」の連打、ピロピロ
        two(b, i + 1, cr=i % 4 == 0); bass(b); stab(b, "x.xx.x.xx.xx.x.x")
        ts = tones(b, 67, 79); CH[b] = (stutter_chop(N(ts[-1]), "ぴ", 4, 0.25, (N(ts[-3]), 1.0, "ぽ")) + " R:2") if i % 2 == 0 else f"R:2 {N(ts[-1])}:0.25:ぴ R:0.25 {N(ts[-2])}:0.25:ぴ R:0.25 {N(ts[0])}:1:ぽ"
        if i % 2 == 1: pirorin7(b, 0.0, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: break_crumble(D, b, i)
    elif n in ("よちよち", "よちよち2", "飼育員さん"):          # A: 3・3・2 のよちよち歩き
        tres(b, i, cr=i % 8 == 0); bass(b); line(b, {"よちよち": "跳ぶ", "よちよち2": "長い", "飼育員さん": "たたみ"}[n], i, off=0)
        stab(b, "x-----x-----x---", 58) if i % 2 == 0 else None
        if i % 4 == 3: FXB.add(b, 3, "pyon", 0.5)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("氷の上", "水の中"):                             # 静か: すべる氷・水の中。ドラムは軽く、和音はのばす
        put_bar(D, b, {"k": "x...............", "s": "........o.......", "h": "..x...x...x...x.", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        bass(b, long=True); stab(b, "x---------------", 56); line(b, "2小節", i, off=-1)
        if i % 2 == 1: FXB.add(b, 2, "awa", 1)
        if last: FXB.add(b, 0, "up", 4)
    elif n == "すべって転ぶ":                                   # サビ（半分）: ドラムは頭だけ、旋律が2小節ずつ。小節の終わりでテープストップ（すべる）
        put_bar(D, b, {"k": "x...............", "s": "........X.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})
        bass(b, long=True); stab(b, "x---------------", 58)
        if i % 4 == 3: stop_bar(FM, N(tones(b, 72, 84)[-1]), b, 1.0, 2.0, 12); FXB.add(b, 1, "down", 2)
        else: line(b, "2小節", i, off=1)
    elif n in ("ぴーぽー", "ぴーぽー2"):                        # フック: 広がるサイレン（4小節ごとに幅が広がる）
        two(b, i, cr=i % 4 == 0); bass(b); stab(b, "x-------x-------")
        if i % 4 == 0 and i > 0: LV[0] += 1
        siren(b, i)
        if i % 4 == 3: pirorin7(b, 2.0, i)
        if last: break_crumble(D, b, i); LV[0] += 1
    elif n == "どうしよう":                                     # B: 3・3・2、連打→跳ぶ
        tres(b, i + 1, cr=i % 8 == 0); bass(b); line(b, "連打", i, off=1); stab(b, "x-----x-----x---" if i % 2 == 0 else "x---------------", 58)
        if i == 8: LV[0] += 1; siren(b, 0, chop=False)
        if last: break_crumble(D, b, i)
    elif n == "立ち上げ":
        bass(b); stab(b, "x.x.x.x.x.x.x.x." if i >= 4 else "x---x---x---x---"); snare_build(D, b, min(3, i // 2))
        if i == 5: FXB.add(b, 0, "up", 4)
        if last: FXB.add(b, 3, "riser", 1)
    elif n == "みんなで行進":                                   # 新しい歌: 2ビートの行進
        two(b, i + 2, cr=i % 6 == 0); bass(b); stab(b, "x-------x-------"); line(b, "跳ぶ", i, off=1)
        if i % 6 == 5: pirorin7(b, 2.0, i)
        if last: break_crumble(D, b, i)
    elif n == "ペンギンのソロ":                                 # ソロ: フォルマントのリードが細かく、声が答える
        two(b, i, cr=i % 4 == 0); bass(b); stab(b, "x-------x-..x---")
        ts = tones(b, 67, 91); j = (i * 2) % max(1, len(ts) - 6)
        FM.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4, 3, 5)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 4])}:2")
        if i % 2 == 1: CH[b] = "R:2 " + stutter_chop(N(ts[j + 4] - 12), "ぽ", 4, 0.25, None) + " R:1"
        if last: glitch_bar(FM, N(ts[j + 4]), b); FXB.add(b, 3, "up", 1)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（2ビート・150・ハ長調・約4分18秒）。水族館のペンギンが非常ベルを押してしまう物語。"
          "フォルマントのリードの旋律、キックで凹むソウのスタブ、声の「ぴ・ぽ」。サイレンの「ぴーぽー」の幅が出てくるたびに広がり、いちばん広がった所でカチッとベルが止まって、最後に「ぽ」。形はくじ（種 7008）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ベルが鳴る": 1.5, "非常ベル": 1.5, "大さわぎ": 1.5, "よちよち": 1.5, "氷の上": 2.5, "大さわぎ2": 1.5, "すべって転ぶ": 2.0, "よちよち2": 1.5,
                                         "ぴーぽー": 1.5, "水の中": 2.5, "飼育員さん": 1.5, "どうしよう": 1.5, "ぴーぽー2": 1.5, "非常ベル2": 1.5, "立ち上げ": 1.5, "みんなで行進": 1.5,
                                         "ペンギンのソロ": 1.5, "非常ベル3": 1.5},
     swing=0.0, feel="pushed", human=0.32)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.16)
from cc_fix import fix as _fix; _fix(sys.argv[1])
