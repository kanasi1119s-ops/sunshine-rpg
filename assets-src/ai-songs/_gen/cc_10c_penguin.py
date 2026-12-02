# CC 10「ペンギンの非常ベル」（決まりから作り直し・仮）— インスト（声のチョップだけ）。キュートコア × Kawaii future bass（2ビート＝ドッタン・ドッタン）。150・ハ長調。約4分29秒。
# 2026-12-02 人間「全部、コアキュート決まりから作り直そう。kawaiifutureベース主体で。」→ docs/sound/cutecore-rules.md の決まりから作った。
# 芯（決まりの1〜6）:
#   1 かわいい × 過激: サイレンがだんだんひずんでいき（ビットクラッシュしたフォルマント）、「こわれたサイレン」の最後はブレイクコアの爆発になる。
#   2 KFB のドロップ: 半分の速さ・7th/9th のソウ・浅いポンプ・ドロップの1拍前は全員休み。
#   3 動く和音: 付点8分の刻み（ヴァッ・ヴァッ・ヴァッ）。ドロップでは付点8分の刻みに、キックが半分の速さでぶつかる。
#   4 声のチョップが旋律の相手: 声の「ぴ・ぽ」が、サイレンをまねして追いかける／リードの句にこたえる。
#   5 甘い旋律: サビの D9 → Dm9（明るい → くもる）、A の Bbmaj7・Abmaj7（全音・半音で下がる、よちよち歩き）。
#   6 この曲だけ: 「広がるサイレン」＝ 「ぴーぽー」の2つの音の幅が、出てくるたびに広がる（2度→3度→4度→5度→6度→オクターブ）。
# 形: くじ（form_dice.py --skeleton 9311 262 150 --min-chorus 2）。始まり＝和音を1回ジャンと鳴らして、すぐサビの旋律（1小節を前に足し、ソロは後ろへ）。
#   終わり＝サイレンがいちばん広がった所で、全員で1打してベルを止める（くじは「フックをくり返して消える」だが CC05 と同じ）。ノリ: 2ビート（くじは 3・3・2 だが CC08 と同じ）。
# c2（2026-12-02）: c1 は 7.41。ひずんだサイレンとつぶれたドラムを少し下げ（ビットを 5→6）、フォルマントの高い所を少し丸め、静かな場面を上げた。
# 物語: 水族館のペンギンが、まちがえて非常ベルを押してしまう。みんな大あわて、氷の上ですべって転び、サイレンはこわれ、最後に飼育員さんがベルを止める。
from cc3_lib import *
VOCAL = False

S = Song("99", "penguin", "ペンギンの非常ベル（仮）", "The Penguin's Alarm Bell", 150, 4, "C", "major", "キュートコア × Kawaii future bass（2ビート・インスト・声のチョップ）")
S.no_depth = True; S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
SABI = ["Fmaj9", "G6", "Em7", "Am9", "D9", "Dm9", "Fmaj9", "G7sus4"]
DROP = ["Am9", "Fmaj9", "Dm9", "E7"]; A = ["Cmaj9", "Bbmaj7", "Am9", "Abmaj7"]; QUIET = ["Am9", "Em7", "Fmaj9", "G6"]
B = ["Dm9", "Em7", "Fmaj9", "Fm6", "Em7", "Am9", "Dm9", "G7sus4"]; NEW = ["Am9", "Bbmaj7", "Cmaj9", "Dm9", "Ebmaj7", "G7sus4"]
OTHER = ["Dm9", "Dbmaj7", "Cmaj9", "B7", "Em7", "Ebmaj7", "Dm9", "G7sus4"]
scene("ベルが鳴る", 1, "intro", ["G7sus4"])              # 和音を1回 → すぐ旋律
scene("非常ベル", 8, "chorus", SABI)                     # サビ（芯の旋律）
scene("大さわぎ", 6, "pre", ["Dm9", "Em7", "Fmaj9", "G6", "Ab7", "G7sus4"])   # 2 にせの立ち上げ
scene("よちよち", 12, "verse", A)                        # 3 A 連打→跳ぶ
scene("みんなで行進", 12, "verse", NEW + NEW)            # 4 新しい歌 3小節の句
scene("どうしよう", 8, "bridge", B)                      # 5 B 連打→跳ぶ
scene("氷の上", 6, "break", QUIET + QUIET[:2])           # 6 静か たたみかけ
scene("すべって転ぶ", 10, "bridge", B + B[:2])           # 7 B 下りてくる
scene("非常ベル2", 8, "chorus", SABI)                    # 8 サビ まん中から
scene("ぴーぽー", 8, "drop", DROP)                       # 9 ドロップ1（サイレン）
scene("水の中", 10, "verse", NEW + NEW[:4])              # 10 新しい歌 低い→跳ぶ
scene("飼育員さん", 8, "chorus", OTHER)                  # 11 サビ（別の和音）連打→跳ぶ
scene("非常ベル3", 16, "chorus", SABI)                   # 12 サビ 下りてくる
scene("ペンギンのソロ", 8, "solo", DROP)                 # 13 ソロ
scene("ひそひそ", 8, "verse", A)                         # 14 早口 まん中から
scene("こわれたサイレン", 12, "bridge", B + B[:4])       # 15 B 休みからのばす → ブレイクコアの爆発
scene("水族館の夜", 6, "break", QUIET + QUIET[:2])       # 16 静か 連打→跳ぶ
scene("ぴーぽーMAX", 10, "drop", DROP + DROP[:2])        # 17 ドロップ2（サイレンがオクターブまで）
scene("ベルを止める", 1, "outro", ["Cmaj9"])             # 全員で1打
SCL = {0, 2, 4, 5, 7, 9, 11}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
from vocalo_lib import rack_supersaw, rack_bass
FM = S.track("フォルマントのリード（旋律・主役）", "lead", patch="kfbFormantLead", volume=0.068, mono=True, pan=0.04, reverb=0.24, fx=[LP(4800), {"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.22}])
SIR = S.track("サイレン（ぴーぽー）", "lead", patch="kfbFormantLead", volume=0.05, mono=True, pan=-0.2, reverb=0.3, fx=[LP(5000), {"type": "delay", "beats": 1.0, "mix": 0.16, "feedback": 0.28}])
SIRC = S.track("こわれたサイレン（ビットクラッシュ）", "lead", patch="kfbFormantLead", volume=0.03, mono=True, pan=0.2, reverb=0.2,
               fx=[{"type": "bitcrusher", "bits": 6}, {"type": "tubescreamer", "gain": 12}, LP(4200)])
STAB = [S.track(f"付点8分で刻むソウのスタブ{i + 1}", "lead", patch="kfbSawStab", volume=0.022, pan=0.0, reverb=0.14, duck=DUCK, fx=rack_supersaw(180, 4200)) for i in range(4)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
GRB = S.track("うなるベース（中域）", "bass", patch="kfbGrowlBass", volume=0.03, pan=0, duck=0.3, fx=rack_bass() + [LP(1900)])
CK, CS = crush_tracks(S, 0.08, 0.07, bits=6)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "lead", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.3), FXT("効果音2（きゅっ・ぴょん・グリッチ）", 0.036, -0.12, 0.26)])
CH = {}

def lr(b, lo=24): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
DOT = "x-.x-.x-.x-.x-.x"                                      # 付点8分の刻み
def stab(b, pat=DOT, lo=60): pump_chords(S, STAB, b, pat, lo)
BP = [("x-----x---x-----", [0, 7, 12]), ("x--x-----x-x----", [0, 12, 7, 10]), ("x-------x--x-x--", [0, 7, 12, 5]), ("x---x-----x--x--", [0, 12, 0, 7])]
def bass(b, long=False):
    if long: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
    p_, iv = BP[(b + b // 4) % 4]; SUB.bar(b, grid("x-------x-------", lambda i: lr(b))); k = [0]
    def f(i): v = lr(b) + 12 + iv[k[0] % len(iv)]; k[0] += 1; return v
    GRB.bar(b, grid(p_, f))
WIDE = [2, 3, 5, 7, 9, 12]; LV = [0]
def siren(b, i, chop=True, crushed=False):                  # 広がるサイレン（crushed=True でひずんだサイレン）
    w = WIDE[min(LV[0], len(WIDE) - 1)]; ts = tones(b, 72, 84); lo = ts[0]; hi = lo + w
    (SIRC if crushed else SIR).bar(b, f"{N(hi)}:1 {N(lo)}:1 {N(hi)}:1 {N(lo)}:1")
    if chop: CH[b] = (f"R:0.5 {N(hi - 12)}:0.25:ぴ R:0.75 {N(lo - 12)}:0.25:ぽ R:0.75 {N(hi - 12)}:0.25:ぴ R:0.75 {N(lo - 12)}:0.5:ぽ" if i % 2 == 0
                      else f"R:2.5 {N(hi - 12)}:0.25:ぴ {N(hi - 12)}:0.25:ぴ {N(lo - 12)}:1:ぽ")

THEME = ["C6:0.25 R:0.25 A5:0.25 R:0.25 E6:0.5 G6:0.5 R:0.5 F6:0.25 E6:0.25 C6:1", "D6:0.25 R:0.25 B5:0.25 R:0.25 G5:0.5 E6:1 D6:0.5 B5:1",
         "E6:0.25 R:0.25 G6:0.25 R:0.25 B5:0.5 D6:0.5 R:0.5 E6:0.25 D6:0.25 B5:1", "A5:1.5 R:0.5 C6:0.25 E6:0.25 B5:0.5 A5:1",
         "F#6:0.25 R:0.25 D6:0.25 R:0.25 A5:0.5 C6:0.5 R:0.5 E6:0.25 D6:0.25 A5:1", "F6:0.5 E6:0.5 D6:0.5 C6:0.5 A5:2",
         "A5:0.25 R:0.25 C6:0.25 R:0.25 F6:0.5 A6:1 G6:0.5 E6:1", "D6:2 R:1 C6:0.5 D6:0.5"]
def theme(b, k): FM.bar(b, THEME[k % 8])
def ph(b, pat, steps_, lo=67, off=0):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps_.split()]; it = iter(st * 4)
    FM.bar(b, grid(pat, lambda i: max(62, min(L[max(0, min(len(L) - 1, z + off + next(it)))], 91))))
ST = {   # この曲の句のリズム（ペンギンのよちよち: 短い音と休みを交互に）
 "連打": [("x.x.x.x.....x---", "1 1 1 1 5"), ("x...x.x.x-------", "4 3 2 1"), ("x.x.x.x.....x---", "0 0 0 0 4"), ("x-----x...x.....", "3 2 1")],
 "3小節": [("x...x.x...x-----", "0 1 2 4"), ("..x...x.x-------", "3 2 1"), ("x-----------....", "1")],
 "たたみ": [("x.x.x.......x...", "0 1 2 4"), ("x.x.x...x.x.x---", "2 1 0 1 2 3")],
 "下りる": [("x.x.x.x...x.x---", "6 5 4 3 2 1"), ("x...x.x.x-------", "4 3 2 1"), ("x.x.x.x...x.x---", "5 4 3 2 1 0"), ("x-------x.......", "1 0")],
 "まん中": [("........x...x.x-", "0 1 2"), ("x-------x...x.x-", "3 2 1 2"), ("........x...x.x-", "1 2 4"), ("x-----------....", "3")],
 "跳ぶ": [("x.x.........x-x-", "-3 -2 3 2"), ("..x...x.x-------", "0 1 3"), ("x.x.........x-x-", "-2 -1 4 3"), ("x-------....x...", "2 1")],
 "休み": [("....x...x.x.x---", "0 1 2 4"), ("....x...x-------", "3 2"), ("....x...x.x.x---", "1 2 3 5"), ("....x-----------", "4")],
}
def line(b, kind, i, off=0): pat, st = ST[kind][i % len(ST[kind])]; ph(b, pat, st, 67, off)
TWO = [dict(k="x.......x.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="x.......x.....x.", s="....X.......X...", h="x.x.x.x.x.x.xxx."),
       dict(k="x.....x.x.......", s="....X.......X..o", h="x.x.x.x.x.x.x.x."), dict(k="x.......x.x.....", s="....X..o....X...", h="x.xxx.x.x.x.x.x.")]
def two(b, k, cr=False): G_ = TWO[k % 4]; put_bar(D, b, {"k": G_["k"], "s": G_["s"], "h": G_["h"], "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def tres_soft(b, cr=False): put_bar(D, b, {"k": "x.....x.....x...", "s": "........o.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
CHD = ["{a}:0.5:ぴ R:0.5 {c}:0.5:ぽ R:0.25 {a}:0.25:ぴ R:2", "R:2 {a}:0.25:ぴ R:0.25 {b}:0.25:ぴ R:0.25 {c}:0.75:ぽ R:0.25"]

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "ベルが鳴る":                                     # 始まり: 和音を1回ジャン → 「ぴ」
        stab(b, "x---------------"); SUB.bar(b, f"{N(lr(b))}:2 R:2"); put_bar(D, b, {"k": "x...............", "s": "X...............", "h": "." * 16, "t": "." * 16, "c": "c" + "." * 15})
        CH[b] = "R:2.5 G5:0.25:ぴ R:0.25 E5:0.5:ぽ R:0.5"; FXB.add(b, 3, "up", 1)
    elif n in ("非常ベル", "非常ベル2", "非常ベル3", "飼育員さん"):   # サビ: 2ビート＋付点8分の刻み、フォルマントの芯の旋律
        two(b, i, cr=i % 4 == 0); bass(b); stab(b)
        if n == "非常ベル" or (n == "非常ベル3" and i < 8): theme(b, i)
        else: line(b, {"非常ベル2": "まん中", "非常ベル3": "下りる", "飼育員さん": "連打"}[n], i, off=2)
        if i % 2 == 1 and n != "非常ベル": ts = tones(b, 64, 77); CH[b] = f"R:2.5 {N(ts[-1])}:0.25:ぴ {N(ts[-2])}:0.25:ぽ {N(ts[-1])}:1:ぴ"
        if i % 4 == 3: siren(b, i, chop=False) if n == "非常ベル3" else None
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: break_crumble(D, b, i)
    elif n in ("ぴーぽー", "ぴーぽーMAX"):                     # ドロップ: 半分の速さ、付点8分の刻み、広がるサイレン、声の「ぴ・ぽ」
        kfb_half(D, b, i, cr=i % 4 == 0); bass(b); stab(b)
        if n == "ぴーぽーMAX": LV[0] = 5 if i >= 4 else 4
        elif i % 4 == 0 and i > 0: LV[0] += 1
        if i % 2 == 0: siren(b, i)
        else: ts = tones(b, 64, 77); CH[b] = CHD[i % 2].format(a=N(ts[-1]), b=N(ts[-2]), c=N(ts[0])); pirorin(FM, S, b, at=2.0, n=6, k=i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if n == "ぴーぽーMAX" and i >= 6: siren(b, i, chop=False, crushed=True)
        if last and n == "ぴーぽー": break_crumble(D, b, i); LV[0] += 1
    elif n in ("よちよち", "みんなで行進", "水の中", "ひそひそ"):   # A・新しい歌・早口: 2ビートのよちよち
        two(b, i + 1, cr=i % 8 == 0); bass(b)
        line(b, {"よちよち": "連打", "みんなで行進": "3小節", "水の中": "跳ぶ", "ひそひそ": "まん中"}[n], i)
        stab(b, "x-----x-........", 58) if i % 2 == 0 else None
        if i % 4 == 3: FXB.add(b, 3, "pyon", 0.5)
        if last: break_crumble(D, b, i); FXB.add(b, 3, "kyu", 1)
    elif n in ("どうしよう", "すべって転ぶ"):                    # B
        tres_soft(b, cr=i == 0) if i < 4 else two(b, i); bass(b); line(b, "連打" if n == "どうしよう" else "下りる", i, off=1); stab(b, DOT, 58) if i % 2 == 0 else None
        if n == "すべって転ぶ" and i % 4 == 3: stop_bar(FM, N(tones(b, 72, 84)[-1]), b, 1.0, 2.0, 12); FXB.add(b, 1, "down", 2)
        if n == "どうしよう" and i == 6: LV[0] = max(LV[0], 1); siren(b, 0, chop=False)
        if last: break_crumble(D, b, i)
    elif n == "大さわぎ":                                       # にせの立ち上げ → テープストップで静かへ
        bass(b); (stab(b, "x.x.x.x.x.x.x.x."), snare_build(D, b, min(3, i))) if i < L - 2 else stab(b, "x---------------", 58)
        if i == L - 3: FXB.add(b, 0, "up", 4)
        if i == L - 2: stop_bar(FM, "C6", b, 0.0, 2.0, 12); FXB.add(b, 0, "down", 4)
    elif n in ("氷の上", "水族館の夜"):                          # 静か: 3・3・2 を弱く、和音はのばす
        tres_soft(b, cr=i == 0); bass(b, long=True); stab(b, "x---------------", 56); line(b, "たたみ" if n == "氷の上" else "連打", i, off=-1)
        if i % 2 == 1: FXB.add(b, 2, "awa", 1)
        if last: FXB.add(b, 0, "up", 4); SUB.bar(b, grid("x-----------....", lambda q: lr(b)))
    elif n == "ペンギンのソロ":                                 # ソロ: フォルマントが細かく、声が答える
        two(b, i, cr=i % 4 == 0); bass(b); stab(b)
        ts = tones(b, 67, 91); j = (i * 2) % max(1, len(ts) - 6)
        FM.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4, 3, 5)[q]])}:0.25" for q in range(8)) + f" {N(ts[j + 4])}:2")
        if i % 2 == 1: CH[b] = "R:2.25 " + " ".join(f"{N(ts[j + 4] - 12)}:0.25:{'ぴ' if q % 2 == 0 else 'ぽ'}" for q in range(3)) + " R:1"
        if last: glitch_bar(FM, N(ts[j + 4]), b); FXB.add(b, 3, "up", 1)
    elif n == "こわれたサイレン":                               # B: サイレンがひずんでいき、最後の2小節はブレイクコアの爆発
        LV[0] = max(LV[0], 3 + i // 6)
        if i < L - 2:
            two(b, i + 2, cr=i == 0); bass(b); line(b, "休み", i, off=1); stab(b, DOT, 58) if i % 2 == 0 else None
            if i % 2 == 1: siren(b, i, chop=False, crushed=i >= 4)
        else:
            burst(CK, CS, D, b, i); siren(b, i, chop=False, crushed=True); bass(b)
            CH[b] = stutter_chop("E5", "ぴ", 8, 0.125, None) + " " + stutter_chop("C5", "ぽ", 8, 0.125, None) + " R:2"
            if last: FXB.add(b, 0, "glitch", 1); FXB.add(b, 3, "down", 1)
    elif n == "ベルを止める":                                   # 終わり: 全員で1打して、ベルを止める
        for t, m in zip(STAB, wide9("Cmaj9", 60, 4)): t.bar(b, f"{N(m)}:0.5 R:3.5")
        put_bar(D, b, {"k": "x...............", "s": "X...............", "h": "." * 16, "t": "." * 16, "c": "c" + "." * 15}); SUB.bar(b, f"{N(lr(b))}:1 R:3")
        CK.bar(b, "x:0.5 R:3.5"); FM.bar(b, "C6:0.5 R:3.5"); FXB.add(b, 0, "impact", 2); CH[b] = "R:2 C5:1:ぽ R:1"
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト（テトの声のチョップだけ）。キュートコア × Kawaii future bass（2ビート・150・ハ長調・約4分29秒）。水族館のペンギンが非常ベルを押してしまう物語。"
          "フォルマントのリードの旋律、付点8分で刻むソウのスタブ（浅いポンプ）、声の「ぴ・ぽ」。サイレンの「ぴーぽー」の幅が出てくるたびに広がり、だんだんひずみ、"
          "こわれたサイレンはブレイクコアの爆発に。和音を1回鳴らしてすぐ旋律で始まり、全員で1打してベルを止める。形はくじ（種 9311）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ベルが鳴る": 1.5, "非常ベル": 1.5, "大さわぎ": 1.5, "よちよち": 1.5, "みんなで行進": 1.5, "どうしよう": 1.5, "氷の上": 2.9, "すべって転ぶ": 1.5,
                                         "非常ベル2": 1.5, "ぴーぽー": 1.5, "水の中": 1.5, "飼育員さん": 1.5, "非常ベル3": 1.5, "ペンギンのソロ": 1.5, "ひそひそ": 1.5,
                                         "こわれたサイレン": 1.5, "水族館の夜": 2.9, "ぴーぽーMAX": 1.5, "ベルを止める": 1.5},
     swing=0.0, feel="pushed", human=0.32)
chop_voice(sys.argv[1], S, CH, voice="cute", vol=0.3, pan=-0.16)
from cc_fix import fix as _fix; _fix(sys.argv[1])
