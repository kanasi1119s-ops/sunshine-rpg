# CC 07「キャンディの歯車」（仮）Candy Gears — インスト。キュートコア × プログレ（8分の7拍子）。210・ニ長調。約4分20秒。
# 2026-12-02 人間「コアキュートで10曲作って」の5曲め。
# 混ぜるもの: プログレの変拍子。ドラム・ベース・歯車のアルペジオは 8分の7（2+2+3）で回り、和音とパッドは 4分の4 の小節で動く。
#   作曲ソフトは 4分の4 の入れ物なので、PM01 と同じく、7拍子の流れは「場面の頭からの拍」で置く（tr.at）。
#   7拍子の小節（3.5拍）と 4拍子の小節は、7小節（＝7拍子の 8小節）ごとに頭がそろう。その、そろった瞬間に「カチン」と噛み合う音を置く。
# 形: くじ（form_dice.py --skeleton 5307 258 210 --min-chorus 2）。始まりと終わりは見せた表のとおり:
#   始まり＝ドラムだけ（4小節を前に足した）／終わり＝最後の音で終わる（くじの「全員で1打」から変えた）。
# 物語: こわれて止まっていたお菓子工場の歯車が、夜中にむりやり動き出す。つまずきながら、キャンディを作りつづける。
# v2（2026-12-02）: 7.40。汚れた太いベースを本物のシンセベース風に替え、旋律の高い所を丸く、2つの歯車を少し下げた。
# この曲だけのもの: 「歯車の噛み合い」＝ 7拍子で回るアルペジオと、4拍子で回るアルペジオが、ずれながら回り、7小節ごとにぴたりと重なる。
#   重なる所で、金属の「カチン」（リムとベル）が鳴る。
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("99", "haguruma", "キャンディの歯車（仮）", "Candy Gears", 210, 4, "D", "major", "キュートコア × プログレ（8分の7・インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): chs = (chs * (n // len(chs) + 1))[:n]; S.scene(name, n, kind, chs)
def two(L): return [c for c in L for _ in (0, 1)]                               # 和音は 2小節ずつ
A = two(["Dmaj9", "Bm9", "Gmaj7#11", "A6"]); B = two(["Em9", "F#m7", "Gmaj9", "A7sus4"])
SABI = two(["Gmaj9", "A6", "F#m7", "Bm9", "Em9", "A7sus4", "Bbmaj7", "C6"])
HOOK = two(["Dmaj9", "Bbmaj7", "Gmaj9", "A7sus4"]); QUIET = two(["Gmaj7#11", "F#m7", "Em9", "Dmaj9"]); NEW = two(["Em9", "F#m7", "Gmaj7#11", "A6", "Bbmaj7", "A7sus4"])
scene("動き出す", 4, "intro", ["Dmaj9"] * 4)              # 0 始まり: ドラムだけ
scene("歯車のフック", 8, "interlude", HOOK)               # 1 フック
scene("ぎくしゃく", 8, "pre", NEW[:8])                    # 2 にせの立ち上げ
scene("ベルトコンベア", 10, "verse", A)                   # 3 A 低い→跳ぶ
scene("キャンディ", 12, "verse", NEW)                     # 4 新しい歌 小節のまん中から
scene("工場", 8, "chorus", SABI)                          # 5 サビ 4小節のばす
scene("油さし", 4, "verse", A[:4])                        # 6 A 食って入る
scene("止まる", 2, "break", ["A7sus4", "A7sus4"])         # 7
scene("ゆっくりの工場", 8, "chorus", SABI)                # 8 サビ（半分）下りてくる
scene("夜の倉庫", 12, "break", QUIET)                     # 9 静か まん中から
scene("包み紙", 6, "verse", A)                            # 10 A 休みからのばす
scene("ドロップ1", 6, "drop", HOOK)                       # 11
scene("月あかり", 8, "break", QUIET)                      # 12 静か 2小節の句
scene("ラムネ", 8, "verse", NEW)                          # 13 新しい歌 食って入る
scene("立ち上げ1", 8, "pre", B)                           # 14
scene("工場2", 8, "chorus", SABI)                         # 15 サビ 4小節のばす
scene("にせ", 8, "pre", B)                                # 16 にせの立ち上げ
scene("ねじ", 12, "verse", A)                             # 17 A 休みからのばす
scene("立ち上げ2", 4, "pre", ["Bbmaj7", "Bbmaj7", "A7sus4", "A7sus4"])   # 18
scene("工場3", 12, "chorus", SABI)                        # 19 サビ 食って入る
scene("歯車のフック2", 8, "interlude", HOOK)              # 20 フック
scene("早口", 8, "verse", B)                              # 21 早口 3小節の句
scene("べっこう飴", 8, "verse", A)                        # 22 A 低い→跳ぶ
scene("冷ます", 10, "break", QUIET)                       # 23 静か 3小節の句
scene("箱づめ", 8, "verse", A)                            # 24 A 食って入る
scene("ゆっくりの工場2", 12, "chorus", SABI)              # 25 サビ（半分）休みからのばす
scene("出荷", 10, "bridge", B)                            # 26 B 2小節の句
scene("歯車のソロ", 10, "solo", HOOK + ["Dmaj9", "Dmaj9"])  # 27 ソロ → 最後の音で終わる
SCL = {2, 4, 6, 7, 9, 11, 1}
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "delay", "beats": beats, "mix": mix, "feedback": fb}
LEAD = S.track("FMの明るい鍵盤（旋律）", "keys", patch="surgeKeysDxTonez", volume=0.064, mono=True, pan=0.04, reverb=0.26, fx=[LP(6000), DL(0.75, 0.14, 0.22)])
G7 = S.track("歯車A（7拍子で回るアルペジオ）", "lead", patch="surgeConvex", volume=0.036, mono=True, pan=-0.3, reverb=0.2, fx=[LP(5800)])
G4 = S.track("歯車B（4拍子で回るアルペジオ）", "lead", patch="surgeNicePluck", volume=0.032, mono=True, pan=0.3, reverb=0.22, fx=[LP(6200)])
BEL = [S.track(f"ベルと矩形波の和音{i + 1}", "keys", patch="surgeChordBellSquare2", volume=0.02, pan=(-0.2, 0.2)[i], reverb=0.26, fx=[LP(6000)]) for i in range(2)]
PAD = [S.track(f"脈打つパッド{i + 1}", "pad", patch="surgePadMwPulsating", volume=0.02, pan=(-0.35, 0.35)[i], reverb=0.34, duck=0.3, fx=[LP(5800)]) for i in range(2)]
BAS = S.track("本物のシンセベースのようなベース", "bass", patch="surgeBassEmulation", volume=0.064, pan=0, duck=0.35, fx=[LP(3000)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.04, 0.1, 0.32), FXT("効果音2（カチン・グリッチ）", 0.04, -0.1, 0.26)])

def lr(b, lo=26): return low_root(S.chords[b], lo)
def chord_at(beat): return S.chords[min(S.nb - 1, int(beat // 4))]
def tones_at(beat, lo, hi): pcs = {v % 12 for v in voice(chord_at(beat), 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def stream(tr, beat, cells, step=0.25):
    out = []; i = 0
    while i < len(cells):
        c = cells[i]; L = 1
        while i + L < len(cells) and cells[i + L] == "-": L += 1
        out.append(("R" if c is None or c == "-" else N(c)) + f":{L * step:g}"); i += L
    tr.at(beat, " ".join(out))
def pad(b, c=65): chord_tracks(S, PAD, b, "x---------------", c)
def bell(b, pat="x-------........", c=72): chord_tracks(S, BEL, b, pat, c)

# ---- 7拍子（14マス＝2+2+3 の8分）の流れ。場面の頭から、場面の終わりまで ----
K7 = ["x...x...x.....", "x...x.x.x.....", "x.x.....x...x.", "x...x...x.x..."]
S7 = ["..X...X.....X.", "..X...X..o..X.", "..X.o.X.....X.", "..X...X..oX.X."]
H7 = ["x.x.x.x.x.x.x.", "x.xxx.x.x.xxx.", "x.x.x.x.xxx.x.", "x...x...x...x."]
def drums7(name, k=0, light=False, ride=False):
    bars = S.sc(name); n16 = len(bars) * 16; ks, ss, hs = "", "", ""
    for c in range(n16 // 14 + 1):
        kk = (k + c) % 4
        ks += K7[kk]; ss += (S7[kk] if not light else "......X.......") if not light or c % 2 else "............." + "."
        hs += H7[kk] if not ride else "." * 14
    ks, ss, hs = ks[:n16], ss[:n16], hs[:n16]
    for j, b in enumerate(bars):
        put_bar(D, b, {"k": ks[j * 16:j * 16 + 16], "s": ss[j * 16:j * 16 + 16], "h": hs[j * 16:j * 16 + 16], "t": "." * 16, "c": "." * 16})
    if ride:
        b0 = bars[0] * 4
        for c in range(n16 // 14): D.R.at(b0 + c * 3.5, "D2:1 D2:1 F2:1.5")
    D.cym(bars[0], "C2:4")
def gear7(name, lo=62, hi=84, every=1):                    # 歯車A: 7拍子（14マス）で回る。1周の頭は少し強い音
    bars = S.sc(name); b0 = bars[0] * 4; end = (bars[-1] + 1) * 4; c = 0
    while b0 + c * 3.5 < end - 1e-6:
        st = b0 + c * 3.5
        if c % every == 0:
            ts = tones_at(st, lo, hi); cells = []
            for q in range(14):
                if q in (0, 4, 8, 10, 12): cells.append(ts[(q // 2 + c) % len(ts)])
                else: cells.append("-" if q in (1, 5, 9) else None)
            if st + 3.5 > end: cells = cells[:int((end - st) * 4)]
            stream(G7, st, cells)
        c += 1
def gear4(b, k=0, lo=67, hi=91):                           # 歯車B: 4拍子（16マス）で回る
    ts = tones_at(b * 4, lo, hi); seq = [ts[(q * 2 + k) % len(ts)] if q % 2 == 0 else None for q in range(16)]
    stream(G4, b * 4, seq)
def clank(name):                                           # 7小節ごとに頭がそろう所で「カチン」
    bars = S.sc(name)
    for j, b in enumerate(bars):
        if j % 7 == 0 and j: FXB.add(b, 0, "rim", 1); FXB.add(b, 0, "kira", 1)
def bass7(name, half=False):
    bars = S.sc(name); b0 = bars[0] * 4; end = (bars[-1] + 1) * 4; c = 0
    while b0 + c * 3.5 < end - 1e-6:
        st = b0 + c * 3.5; r = low_root(chord_at(st), 26)
        cells = ([r, "-", "-", "-", "-", "-", "-", "-", r + 7, "-", "-", "-", "-", "-"] if half else
                 [r, "-", None, r, r + 12, "-", None, r, r + 7, "-", "-", None, r + 10 if c % 2 else r + 5, "-"])
        if st + 3.5 > end: cells = cells[:int((end - st) * 4)]
        stream(BAS, st, cells); c += 1

# ---- 旋律（4拍子の小節。リズムには 3+3+2 の8分の切れ目をまぜて、7拍子とぶつけ合う）----
THEME = ["F#6:0.75 E6:0.75 D6:0.5 A5:1 B5:1", "C#6:1.5 A5:1.5 E6:1", "D6:0.75 C#6:0.75 B5:0.5 F#5:1 A5:1", "B5:3 R:1",
         "B5:0.75 A5:0.75 G5:0.5 D6:1 E6:1", "F#6:1.5 E6:1.5 C#6:1", "D6:0.75 C6:0.75 Bb5:0.5 F5:1 G5:1", "A5:3 R:1"]
def ph(b, pat, steps, lo=66, off=0, tr=None):
    L, z = scale_ladder(S, b, lo, SCL); st = [int(x) for x in steps.split()]; it = iter(st * 4)
    (tr or LEAD).bar(b, grid(pat, lambda i: min(L[max(0, min(len(L) - 1, z + off + next(it)))], 88)))
ST = {
 "跳ぶ": [("x--x--x-x-------", "-3 -2 3 2"), ("x--x--x---x-----", "1 0 -1 0"), ("x--x--x-x-------", "-2 -1 4 3"), ("x-------x--x----", "2 1 0")],
 "まん中": [("........x--x--x-", "0 1 2"), ("x-----x---x-----", "3 2 1"), ("........x--x--x-", "1 2 4"), ("x---------------", "3")],
 "長い": [("x---------------", "4"), ("x-------x-------", "3 2"), ("x---------------", "1"), ("x--x--x-x-------", "0 1 2 4")],
 "食う": [("x--x--x-x---..x-", "2 1 0 1 2"), ("--..x--x--x-----", "2 1 0"), ("x--x--x-x---..x-", "3 2 1 2 3"), ("--..x-----------", "4")],
 "下りる": [("x--x--x-x--x--x-", "6 5 4 3 2 1"), ("x-------x-------", "1 0"), ("x--x--x-x--x--x-", "5 4 3 2 1 0"), ("x---------------", "-1")],
 "休み": [("....x--x--x-----", "0 1 2"), ("....x--x--x-----", "3 2 4"), ("....x--x--x-x---", "1 2 3 5"), ("....x-----------", "4")],
 "2小節": [("x--x--x-x---x---", "0 1 2 3 2"), ("x-------x-------", "1 0"), ("x--x--x-x---x---", "2 3 4 5 4"), ("x---------------", "3")],
 "3小節": [("x--x--x-x-------", "0 1 2 4"), ("x--x--x---x-----", "3 2 1 0"), ("x---------------", "1")],
 "早口": [("x.x.x.x.x.x.x.x.", "0 0 1 2 1 2 3 4"), ("x.x.x.x.x-x-x---", "5 4 3 2 1 0 1"), ("x.x.x.x.x.x.x.x.", "1 1 2 3 2 3 4 5"), ("x.x.x.x.x-------", "4 3 2 1 0")],
}
def line(b, kind, i, off=0, tr=None):
    pat, st = ST[kind][i % len(ST[kind])]
    if pat.startswith("--"): pat = "x-" + pat[2:]
    ph(b, pat, st, 66, off, tr)
def theme(b, k, tr=None, up=0):
    s = THEME[k % 8]
    if up: s = " ".join(t if t.startswith("R") else f"{N(midi(t.split(':')[0]) + up)}:{t.split(':')[1]}" for t in s.split())
    (tr or LEAD).bar(b, s)

DONE = set()
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1; first = n not in DONE; DONE.add(n)
    loud = kind in ("chorus", "drop", "interlude", "solo") and "ゆっくり" not in n
    if first and n not in ("止まる", "立ち上げ1", "立ち上げ2"):
        if n in ("夜の倉庫", "月あかり", "冷ます"): pass
        elif "ゆっくり" in n: drums7(n, light=True)
        else: drums7(n, k=len(DONE), ride=n in ("工場2", "工場3"))
        if n != "動き出す": bass7(n, half=n in ("夜の倉庫", "月あかり", "冷ます") or "ゆっくり" in n)
        if loud or n in ("ベルトコンベア", "ねじ", "べっこう飴", "箱づめ", "早口"): gear7(n, every=1 if loud else 2)
        clank(n)
    if n == "動き出す":
        if i == 3: FXB.add(b, 0, "riser", 4)
        continue
    if n in ("歯車のフック", "歯車のフック2"):
        gear4(b, i); theme(b, i, G4 if False else LEAD, 12 if n == "歯車のフック2" else 0) if i % 2 == 0 else bell(b, "x--x--x-........")
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n in ("ぎくしゃく", "にせ"):
        pad(b, 64); bell(b, "x--x--x-x--x--x-" if i < L - 2 else "x---------------")
        if i == L - 4: FXB.add(b, 0, "riser", 4)
        if i == L - 2: FXB.add(b, 0, "down", 4); [D.set(bb, "." * 16, "." * 16, "." * 16) for bb in (b, b + 1)]
    elif n in ("工場", "工場2", "工場3"):
        pad(b); bell(b, "x-------x-------")
        if i < 4: theme(b, i)
        else: line(b, {"工場": "長い", "工場2": "長い", "工場3": "食う"}[n], i, off=2)
        if i % 4 == 2: gear4(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif "ゆっくり" in n:
        pad(b, 64); line(b, "下りる" if n == "ゆっくりの工場" else "休み", i, off=1); bell(b, "x---------------", 70)
    elif n in ("ベルトコンベア", "べっこう飴"): line(b, "跳ぶ", i); pad(b, 63) if i % 2 == 0 else None
    elif n in ("キャンディ", "ラムネ"): line(b, "まん中" if n == "キャンディ" else "食う", i, off=1); bell(b, "....x--x........")
    elif n in ("油さし", "箱づめ"): line(b, "食う", i)
    elif n in ("包み紙", "ねじ"): line(b, "休み", i); gear4(b, i) if i % 3 == 2 else None
    elif n == "止まる":
        LEAD.bar(b, "A5:0.25 R:3.75" if i == 0 else "R:4"); FXB.add(b, 0, "down", 4) if i == 0 else FXB.add(b, 3, "glitch", 1)
    elif n in ("夜の倉庫", "月あかり", "冷ます"):         # 静か: 7拍子はベースだけ、上は 4拍子でゆっくり
        pad(b, 63); line(b, {"夜の倉庫": "まん中", "月あかり": "2小節", "冷ます": "3小節"}[n], i, off=-1); bell(b, "x---------------", 66)
        if i >= 2: put_bar(D, b, {"k": "x.......x.......", "s": "........o.......", "h": "x...x...x...x...", "t": "." * 16, "c": ("c" if i == 0 else ".") + "." * 15})   # v1 の前に直した: ドラムなしだと -20 より小さくなるので、うすい半分の速さのドラム
        if i % 4 == 3: gear4(b, i, 72, 91)
    elif n == "ドロップ1":
        gear4(b, i); theme(b, i * 2 % 8, LEAD, 12); FXB.add(b, 0, "impact", 2) if i == 0 else None
    elif n in ("立ち上げ1", "立ち上げ2"):
        pad(b); gear4(b, i); D.set(b, "x...x...x...x...", ("x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx")[1 if i >= L // 2 else 0], "." * 16)
        BAS.bar(b, grid("x-x-x-x-x-x-x-x-", lambda q: lr(b)))
        if i == L - 4 or (L == 4 and i == 0): FXB.add(b, 0, "riser", 4)
    elif n == "早口": line(b, "早口" if i % 2 == 0 else "3小節", i, tr=G4)
    elif n == "出荷": line(b, "2小節", i, off=1); pad(b, 64); bell(b, "x--x--x-........")
    elif n == "歯車のソロ":                                # ソロ: 7拍子の歯車がリードになり、最後の音で止まる
        if i < 8:
            ts = tones_at(b * 4, 69, 93); j = (i * 2) % max(1, len(ts) - 6)
            LEAD.bar(b, " ".join(f"{N(ts[j + (0, 2, 1, 3, 2, 4, 3)[q]])}:0.5" for q in range(7)) + f" {N(ts[j + 5])}:0.5")
            if i % 2: FXB.add(b, 3, "glitch", 1)
        elif i == 8: LEAD.bar(b, "F#6:1 E6:1 D6:2"); pad(b)
        else:
            LEAD.bar(b, "D6:0.5 R:3.5"); D.set(b, "x" + "." * 15, "X" + "." * 15, "." * 16); BAS.bar(b, "D2:0.5 R:3.5"); FXB.add(b, 0, "rim", 1)
            for t_ in (G7,): t_.ev = [e for e in t_.ev if e[0] < b * 4]
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。キュートコア × プログレ（8分の7拍子・210・ニ長調・約4分20秒）。こわれたお菓子工場の歯車が、夜中にむりやり動き出す物語。"
          "FMの明るい鍵盤、7拍子で回る歯車と 4拍子で回る歯車、本物のシンセベース風のベース。2つの歯車が 7小節ごとに噛み合う「カチン」がこの曲だけの音。形はくじ（種 5307）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"動き出す": 2.5, "歯車のフック": 2.5, "歯車のフック2": 3.0, "工場": 2.0, "工場2": 2.5, "工場3": 2.5, "ドロップ1": 3.0, "歯車のソロ": 2.5,
                                         "ぎくしゃく": 1.5, "にせ": 1.5, "ベルトコンベア": 1.5, "キャンディ": 1.5, "油さし": 1.5, "ゆっくりの工場": 1.5, "夜の倉庫": 3.5, "包み紙": 1.5,
                                         "月あかり": 3.5, "ラムネ": 1.5, "立ち上げ1": 2.0, "ねじ": 1.5, "立ち上げ2": 2.0, "早口": 1.5, "べっこう飴": 1.5, "冷ます": 3.5, "箱づめ": 1.5,
                                         "ゆっくりの工場2": 2.0, "出荷": 2.0, "止まる": 2.0}, swing=0.0, feel="pushed", human=0.3)
