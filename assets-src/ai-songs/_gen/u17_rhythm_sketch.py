# リズムとアレンジだけを変える試し（2026-12-17）。Shatter Call のサビ（和音はそのまま）を 16 小節。
# 人間「コードは良いのかも。曲にオリジナリティないのはアレンジが出てないからかも。なんか、8分音符ばかりな気がする。」
#   測った（Shatter Call）: 歌の 88%・和音 76%・サブベース 93%・ピアノ 100%・エレピ 90% が 8分のグリッドの上。和音の4本は全部同じリズム。3連は 0。
#   → 和音は変えず、リズムの言葉を増やす: 16分の食い・付点・3連・32分の刻み・休み。パートどうしが同じ所を打たない（かみ合わせる）。
# 使い方: python3 u17_rhythm_sketch.py out.json
from kp10_lib import *
import os as _os, sys as _sys
V2 = _os.environ.get("V2") == "1"; ADD = _os.environ.get("ADD", ""); PAL = _os.environ.get("PAL", ""); MRUN = _os.environ.get("MRUN") == "1"
# 2026-12-17 人間「音の種類なのが、この旋律だからなのか分からない。あと旋律の下から一気に上がるとか、その逆とかも試して欲しい」
#   PAL=2: 旋律は試し2のまま、音の種類だけ変える／MRUN=1: 音は試し2のまま、旋律だけ変える（下から一気にかけ上がる・上から一気に落ちる）
if ADD or PAL or MRUN: V2 = True
P_ = (lambda a, b: b if PAL == "2" else a)
S = Song("99", (f"u17-rhythm-{ADD}" if ADD else "u17-rhythm-pal2" if PAL == "2" else "u17-rhythm-run" if MRUN else "u17-rhythm-b") if V2 else "u17-rhythm-a", "リズムとアレンジの試し（Shatter Call のサビ）（仮）", "Rhythm Sketch", 150, 4, "D", "major", "Kawaii future bass のサビのスケッチ")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.08"
KA = Key("D", "major")
CHO8 = ["Dmaj7", "A/C#", "Bm7", "Bbmaj7", "G6", "F#m7", "Em9", "A7sus4"]
S.scene("サビ", 16, "chorus", CHO8 + CHO8)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3; S.plain_scenes = ("サビ",)
D = S.drumkit(); NO = "." * 16
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
MEL = NEW("旋律（声のようなリード）", P_("kfbLiveVox", "kfbLiveSync"), 3, 0.0, PL(0.28, 2.8, 200, 0.3), humanTiming=0.1)
CHD = [NEW(f"和音{i + 1}", P_("kfbKawaiiChord", "kfbLiveStab"), -7, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.7 if ADD == "pump" else 0.35, humanTiming=0.0) for i in range(4)]
BEND = [NEW(f"曲がって入る和音{i + 1}", P_("kfbKawaiiBend", "kfbLivePad"), -9, (-0.3, 0.3, 0.0)[i], PL(0.3, 3.0, 180, 0.5), duck=0.3, humanTiming=0.0) for i in range(3)]
PLK = NEW("はじく音（すき間の16分）", P_("kfbLivePluck", "kfbKawaiiMusicBox"), -3, 0.3, PL(0.26, 2.6, 250, 0.4))
CHOP = NEW("声の切れはし", "kfbKawaiiChop", 0, -0.2, PL(0.3, 2.8, 220))
SUB = NEW("サブベース", P_("kfbKawaiiSub", "kfbLiveBass"), 0, 0.0, [], humanTiming=0.0)
GLS = NEW("ガラスのかけら", "kfbGlassFx", -2, 0.0, [{"type": "plate", "mix": 0.18, "size": 2.4, "tone": 0.0, "predelay": 10, "lowcut": 300}, {"type": "widen", "mix": 0.5}], humanTiming=0.0)

def ev(tr, t, L, note, vel): tr.ev.append((t, L, f"{N(note) if isinstance(note, int) else note}:{L:g}%{vel}"))
def line(tr, t, s, oct=4, vel=76):
    toks = s.split(); marks = [("!" if x.endswith("!") else "?" if x.endswith("?") else "") for x in toks]
    out = KA.mel(" ".join(x.rstrip("!?") for x in toks), oct=oct).split()
    for x, m in zip(out, marks):
        nm, L = x.split(":")[0], float(x.split(":")[1])
        if nm != "R": tr.ev.append((t, L, f"{nm}:{L:g}%{110 if m == '!' else 46 if m == '?' else vel}"))
        t += L
    return t
def steps(tr_list, b, pat, center, vmap={"X": 104, "x": 70, "o": 44}, L16=None):
    """16分の型（X/x/o＝強さ、-＝のばす）。和音の音を割り振る"""
    va = sorted(voice(S.chords[b], center, len(tr_list))); i = 0
    while i < 16:
        c = pat[i]
        if c in vmap:
            L = 1
            while i + L < 16 and pat[i + L] == "-": L += 1
            for j, tr in enumerate(tr_list): ev(tr, b * 4 + i * 0.25, (L16 or L) * 0.25, va[j], vmap[c] - 3 * j)
            i += L
        else: i += 1
def trip_roll(tr_list, b, beat, n, center, v0=50, v1=100):
    """3連の16分（1拍に6つ）で、和音を強くしながら連打する"""
    va = sorted(voice(S.chords[b], center, len(tr_list)))
    for k in range(n):
        for j, tr in enumerate(tr_list): ev(tr, b * 4 + beat + k / 6, 1 / 6, va[j], int(v0 + (v1 - v0) * k / max(1, n - 1)))
def bpc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def subn(b): return 33 + ((bpc(S.chords[b]) - 33) % 12)

# ================= 旋律（音の高さは今の Shatter Call のサビに近く、リズムだけ変える: 16分の食い・付点・3連・休み） =================
M = ["R:0.25 3:0.25 5:0.25 1':0.75! 7:0.5 R:0.5 6:0.333 5:0.333 3:0.334 R:0.5",
     "5:1.5 R:0.25 5:0.25 6:0.5 5:0.25 3:1.25",
     "R:0.5 4:0.25 6:0.25 2':0.75! 1':0.25 6:0.5 R:0.5 4:0.333 6:0.333 1':0.334",
     "b6:1.5! 1':0.25 2':0.25 1':2",
     "R:0.25 3:0.25 5:0.25 1':0.75! 7:0.25 6:0.25 R:0.5 5:0.333 3:0.333 5:0.334 R:0.5",
     "6:1 5:0.5 3:0.25 2:0.25 3:2",
     "R:0.5 2:0.25 4:0.25 6:0.5 1':0.25 2':0.75! 1':0.5 R:1",
     "1':0.333 2':0.333 1':0.334 5:2.5 R:0.5"]
M2 = M[:7] + ["5:0.25 5:0.25 R:0.5 2':0.5 1':2.5!"]
if V2:                                                    # 2026-12-17 人間「同じ音の刻みとかも欲しいよね。」: 同じ音を16分で刻んでから動く句を、1・3・5・7小節めに
    M[0] = "R:0.25 1':0.25 1':0.25 1':0.25? 1':0.5! 7:0.5 R:0.5 6:0.333 5:0.333 3:0.334 R:0.5"
    M[2] = "R:0.5 2':0.25 2':0.25 2':0.25? 2':0.25 1':0.5! 6:0.5 R:0.5 4:0.333 6:0.333 1':0.334"
    M2[0] = "5:0.25 5:0.25 R:0.25 5:0.25 5:0.25 R:0.25 5:0.25 1':0.75! 7:0.5 R:0.5 6:0.25 5:0.25"
    M2[4] = "3:0.25 3:0.25 R:0.25 3:0.25 3:0.25 R:0.25 3:0.25 1':0.75! 7:0.25 6:0.25 R:0.5 5:0.5"
if MRUN:                                                   # 下から一気にかけ上がって強く着地／上から一気に落ちる。分散和音でかけ上がる所と、音階で落ちる所
    M = ["5,:0.125 6,:0.125 7,:0.125 1:0.125 2:0.125 3:0.125 5:0.125 6:0.125 1':1! 7:0.5 R:0.5 6:0.25 5:0.25 3:0.5",
         "5:1.5 R:0.5 3:0.25 5:0.25 6:0.25 5:0.25 3:1",
         "R:0.5 2:0.25 4:0.25 6:0.25 1':0.25 2':1! 1':0.25 6:0.25 4:0.25 2:0.25 R:0.5",
         "b3':0.25! 2':0.25 1':0.25 b7:0.25 b6:0.25 4:0.25 b3:0.25 2:0.25 1:2",
         "5,:0.125 7,:0.125 2:0.125 3:0.125 5:0.125 7:0.125 2':0.125 3':0.125 2':1.5! R:0.5 6:0.25 5:0.25 3:0.5",
         "3:1 5:0.5 3:0.25 2:0.25 3:2",
         "R:0.5 2:0.25 4:0.25 6:0.25 2':0.25 4':0.5! 2':0.25 1':0.25 6:0.25 4:0.25 2:1",
         "5':0.25! 4':0.25 2':0.25 1':0.25 6:0.25 5:0.25 4:0.25 2:0.25 1:1 R:1"]
    M2 = M[:7] + ["1:0.125 2:0.125 3:0.125 5:0.125 6:0.125 1':0.125 2':0.125 3':0.125 5':3!"]
t = 0
for s in M + M2: t = line(MEL, t, s)

# ================= 伴奏: パートどうしが同じ所を打たないように =================
CP = ["X..x..x...x..x..", "..x..x.-x...x.x.", "X..x..x...x..x..", "x-----..........",          # 和音: 16分の食い。4小節め（B♭）は1つ鳴らして、後半は3連の連打
      "X..x..x...x..x..", "..x..x.-x...x.x.", "X..x...x..x.x...", "x--x--x-........"]
KP = ["X.....X...X.....", "X.....X.X.....X.", "X.....X...X..X..", "X.......X.X.X...",          # キック（半分の速さの感じ。3拍めはスネア）
      "X.....X...X.....", "X.....X.X.....X.", "X.....X...X..X..", "X...X...X...X..."]
for b in range(16):
    i = b % 8; second = b >= 8
    steps(CHD, b, CP[i], 69)
    if i == 3: trip_roll(CHD, b, 2.0, 12, 69)                                                # B♭: 3連の連打で、ガラスが割れる前のふるえ
    if i == 7: trip_roll(CHD, b, 2.0, 12, 69, 40, 96)
    if i in (0, 4): steps(BEND, b, "X---------------", 64, L16=8)
    # サブベース: キックと同じ所＋16分の食い（休みも）
    kp = KP[i]; sp = "".join("X" if c == "X" else "." for c in kp)
    if i in (1, 5): sp = sp[:13] + "x.."
    j = 0
    while j < 16:
        if sp[j] in "Xx":
            L = 1
            while j + L < 16 and sp[j + L] == ".": L += 1
            ev(SUB, b * 4 + j * 0.25, min(L, 3) * 0.25, subn(b) + (12 if sp[j] == "x" else 0), 100 if sp[j] == "X" else 70)
            j += L
        else: j += 1
    # はじく音: 旋律がのばす所（2・4・6・8小節め）のすき間だけ、16分で和音の音を「上・下・中」と跳ばして
    if i in (1, 3, 5, 7):
        va = sorted(voice(S.chords[b], 76, 4)); order = (3, 0, 2, 1, 3, 1, 0, 2)
        for k, st in enumerate((8, 9, 11, 12, 13, 14, 15) if i != 3 else (4, 5, 6, 7)):
            ev(PLK, b * 4 + st * 0.25, 0.25, va[order[k % 8]], 60 + 6 * (k % 3))
    # 声の切れはし: 旋律の休みに 16分の答え
    if i in (2, 6):
        for k, (st, nt) in enumerate(((13, "A5"), (14, "F#5"), (15, "D5"))): ev(CHOP, b * 4 + st * 0.25, 0.25, nt, 74)
    # ドラム: 前半は半分の速さ（スネア3拍め・16分のハイハット・3連のハイハット）、後半はキックが増えて前に進む
    if not second:
        hat = "x.xox.xox.xox.xo" if i % 2 == 0 else "x.xox.xoxxxox.O."
        D.set(b, kp, "........X.......", hat)
    else:
        D.set(b, kp if i % 2 else "X..X..X...X..X..", "....X.......X...", "x.xox.xox.xox.xo")
    if i == 0: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
    if i == 7: put_bar(D, b, dict(k=D.K[b], s="....X...X.XXXXXX", h=D.H[b], t=NO, c=NO))
    if i in (3,):                                                                             # ガラスのかけら: 3連で落ちる
        va = sorted(voice(S.chords[b], 81, 4), reverse=True)
        for k in range(6): ev(GLS, b * 4 + 2 + k / 3, 0.5, va[k % 4] - (12 if k >= 4 else 0), 70 - 5 * k)
    if V2:
        # 同じ音の刻み1: はじく音が、和音が変わっても同じ高い音（A5＝5）を、強い・弱いを付けて16分で刻む（ペダルの刻み）
        for st, v in zip(range(16), "X.xoX.xox.X.xoxo"):
            if v != "." and not (i in (1, 3, 5, 7) and st >= 8): ev(PLK, b * 4 + st * 0.25, 0.25, "A5", {"X": 96, "x": 66, "o": 42}[v])
        # 同じ音の刻み2: 4・8小節めの終わりで、和音を32分で8回刻んで次へ飛びこむ
        if i in (3, 7):
            va = sorted(voice(S.chords[b], 69, 4))
            for k in range(8):
                for j, tr in enumerate(CHD): ev(tr, b * 4 + 3 + k * 0.125, 0.125, va[j], 50 + 7 * k)
        # 同じ音の刻み3: ドロップ前の声の切れはしを、同じ音で 16分×4
        if i == 6:
            for k in range(4): ev(CHOP, b * 4 + 2 + k * 0.25, 0.25, "D5", 60 + 10 * k)
if ADD:                                                    # 2026-12-17 人間「なんか足りないんだよな…」→ 足りないものの候補を1つずつ足して、聞きくらべる
    if ADD == "fx":                                       # 1 動き: 上がる・当たる・落ちる・逆回し・きらめき・旋律の32分のつっかかり
        FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
        FXB = FxBus([FXT("効果音の重ね1", 0.06, 0.1, 0.3), FXT("効果音の重ね2", 0.05, -0.15, 0.4)])
        FXB.add(0, 0, "impact", 2); FXB.add(0, 0, "subdrop", 2); FXB.add(3, 2, "rev", 2); FXB.add(4, 0, "kira", 2); FXB.add(6, 0, "riser", 4); FXB.add(7, 0, "riser", 4)
        FXB.add(8, 0, "impact", 2); FXB.add(8, 0, "subdrop", 2); FXB.add(11, 2, "rev", 2); FXB.add(12, 0, "kira", 2); FXB.add(14, 0, "riser", 4); FXB.add(15, 2, "down", 2)
        FXB.write()
        for k in range(8): ev(MEL, 7 * 4 + 3 + k * 0.125, 0.125, "D5", 50 + 6 * k)          # 8小節めの最後: 旋律を32分でつっかからせて、後半へ
    if ADD == "layer":                                    # 2 厚み: のこぎり波の和音・うなるベース（後半）・旋律の1オクターブ上
        SUP = [NEW(f"厚いノコギリ波{i + 1}", "kfbLiveSuper", -9, (-0.35, 0.35, 0.0)[i], PL(0.24, 2.4, 220, 0.7), duck=0.4, humanTiming=0.0) for i in range(3)]
        GRW = NEW("うなるベース", "kfbKawaiiGrowl", -6, 0.0, PL(0.1, 1.2, 120, 0.2), humanTiming=0.0)
        OCT = NEW("旋律の1オクターブ上（きらめき）", "kfbKawaiiSparkle", -10, 0.1, PL(0.3, 3.0, 400, 0.6))
        for b in range(16):
            i = b % 8; steps(SUP, b, ("X--x--x-x--x--x-", "x---------x-----")[i % 2], 64, L16=None)
            if b >= 8:
                for st in (0, 3, 6, 10, 13): ev(GRW, b * 4 + st * 0.25, 0.25, subn(b) + 12, 92 if st in (0, 6) else 70)
        for t0, L, x in [e_ for e_ in list(MEL.ev)]:
            nm = x.split(":")[0]; m = __import__("re").match(r"([A-G][#b]?)(-?\d)", nm)
            if m: OCT.ev.append((t0, L, f"{m[1]}{int(m[2]) + 1}:{L:g}%55"))
S.fade_out = 0; S.desc = "仮: リズムとアレンジだけを変える試し（Shatter Call のサビ・和音はそのまま）"
LY = Lyrics(S); V = Voice(S, vol=0.0, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save
path = _sys.argv[1]; js = load(path); drum_center(js)
js["swing"] = 0.0; js["swing16"] = 0.16 if ADD == "pump" else 0.08; js["grooveFeel"] = "tight"; js["human"] = 0.3
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
