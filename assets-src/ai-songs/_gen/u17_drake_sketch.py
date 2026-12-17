# ドレイクの曲のサビのスケッチ（2026-12-17）: 楽しそうな悪の幹部。ダークだけど明るい。
# 人間「旋律はもっと楽しそうな悪の幹部感は欲しいな。ダークだけど明るい感じな」
#   ダーク: ハ短調・半音下から忍び寄る音（#7,→1・#4→5）・♭II（D♭maj7）のきらっとした暗さ・最後は G7 で下へ一気に落ちる。
#   明るい: ドリアンの明るい6（ラ♮）と、F9（明るい IV）・A♭maj7・B♭6 の明るい和音／はずむ 3・3・2 と少しはねた16分／「は・は・は」と3連で笑うように下りる／同じ音の刻み（ほくそ笑む）／下から一気にかけ上がる
# 使い方: python3 u17_drake_sketch.py out.json
from kp10_lib import *
import os as _os, sys as _sys
DARK = _os.environ.get("DARK") in ("1", "3", "4", "5", "6", "7"); V3 = _os.environ.get("DARK") in ("3", "4", "5", "6", "7"); V4 = _os.environ.get("DARK") in ("4", "5", "6", "7"); V5 = _os.environ.get("DARK") in ("5", "6", "7"); V6 = _os.environ.get("DARK") in ("6", "7"); V7 = _os.environ.get("DARK") == "7"
# V7（2026-12-17 人間「これ足せるものないの？強弱とか伸ばしとか。」「伸ばしながら小さくするとか。」）: 音ごとの表情。のばす音は「伸ばしながら小さく」（>）、
#   句の頭ののばす音と空間系のパッドは「ふくらませて入る」（<）、速い上り下りはつなげる（_）、はじく音のアクセントはより強く   # 2026-12-17 直し: 5・6 でダーク版の設定が効いていなかった（スケッチ5・6はスケッチ1を156にしただけになっていた）
# V6（2026-12-17 人間「空間系の音入れよう」）: 空間系（残響と広がり。やまびこは使わない）: 音程が落ちるパッドとぼやけたサインのプラックをセットで（深い残響・広く）・息の層・主役に少し深い残響
# V5（2026-12-17 人間「これにさらにアレンジ入れて」）: 対旋律（オルゴールが旋律の休みに答える）・エレピの裏打ち・旋律の32分のつっかかり（グリッチ）・逆回し・
#   ドロップ前のタムとスネアのフィル・ドロップのきらめき（16分・順番を跳ばす）・声の切れはしの左右ピンポン・最後は全員止まって「ふふ」だけ
# V4（2026-12-17 人間「これはこれであり。では今まで言ったやつのかっこいいバージョンでテンポ早めにして」）: 156・半分の速さのドラム（スネア3拍め）と細かいハイハット／
#   後半はドロップ: うなるベースが16分で切れて動き、声の切れはしと主役が1オクターブで重なる／ハイハットは強弱で転がす
# V3（2026-12-17 人間「キレが足りない。あと出だしもっと高い音でいい。音の種類も違うかも。なんか物語の合間のバッグBGMみたいに聞こえる。」）:
#   出だしを1オクターブ上に／主役はシンクのリード＋明るく厚い主役の2枚重ね／和音は厚いノコギリ波を16分で細かく切る（音の長さ 35%）／キックで和音が大きく沈む／
#   4・8 小節めは全員が同じ所を打つキメ／ドラムは並列でつぶした音を足し、アタックを強く（前に出す）
S = Song("99", "u17-drake-v7" if V7 else "u17-drake-v6" if V6 else "u17-drake-v5" if V5 else "u17-drake-v4" if V4 else "u17-drake-v3" if V3 else "u17-drake-dark" if DARK else "u17-drake-sketch", "ドレイクのサビのスケッチ（仮）", "Villain Sketch", 156 if _os.environ.get("DARK") in ("4", "5", "6", "7") else 128, 4, "C", "minor", "Kawaii future bass のサビのスケッチ（悪の幹部）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.08"
KA = Key("C", "minor")
CH8 = ["Cm9", "F9", "Abmaj7", "Bb6", "Cm9", "F9", "Dbmaj7", "G7"]
if DARK:   # 2026-12-17 人間「違う。これは明るいけど、ダークな感じが優しすぎる。」→ 和音を暗く（C の上の D♭＝♭II の重ね・減七・#11・最後は G7♭9）。明るさはリズムのはずみと刻みだけで出す
    CH8 = ["Cm9", "Db/C", "Bdim7", "Abmaj7#11", "Cm9", "Db/C", "Fm6", "G7b9"]
S.scene("サビ", 16, "chorus", CH8 + (CH8[:6] + ["Gb7", "G7b9"] if DARK else CH8))
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3; S.plain_scenes = ("サビ",)
D = S.drumkit(); NO = "." * 16
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
MEL = NEW("旋律（主役）", "kfbLiveSync" if V3 else "kfbLiveVox", 3, 0.0, [{"type": "filter", "kind": "highpass", "freq": 200, "q": 0.6}, {"type": "plate", "mix": 0.3, "size": 3.4, "tone": -0.2, "predelay": 35, "lowcut": 400}, {"type": "widen", "mix": 0.35}] if _os.environ.get("DARK") in ("6", "7") else PL(0.26, 2.6, 200, 0.3), humanTiming=0.1)
CHD = [NEW(f"和音{i + 1}", "kfbLiveSuper" if V3 else "kfbLiveStab" if DARK else "kfbKawaiiChord", -5 if V3 else -7, (0.3, -0.3, 0.12, -0.12)[i], PL(0.2, 2.0, 200, 0.7 if V3 else 0.5), duck=0.8 if V3 else 0.45, humanTiming=0.0) for i in range(4)]
STB = [NEW(f"スタブ{i + 1}", "kfbLiveStab", -8, (-0.3, 0.3, 0.0)[i], PL(0.2, 2.0, 220, 0.4), duck=0.3, humanTiming=0.0) for i in range(3)]
PLK = NEW("はじく音（ほくそ笑む刻み）", "kfbKawaiiPluck" if V3 else "kfbLivePluck", -4, 0.3, PL(0.24, 2.4, 250, 0.4))
CHOP = NEW("声の切れはし", "kfbKawaiiChop", 0, -0.2, PL(0.28, 2.6, 220))
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.0)
GRW = NEW("うなるベース", "kfbKawaiiGrowl", -2 if V3 else -5 if DARK else -7, 0.0, PL(0.08, 1.0, 120, 0.2), humanTiming=0.0)

def ev(tr, t, L, note, vel): tr.ev.append((t, L, f"{N(note) if isinstance(note, int) else note}:{L:g}%{vel}"))
def line(tr, t, s, oct=4, vel=76):
    toks = s.split(); marks = [("!" if x.endswith("!") else "?" if x.endswith("?") else "") for x in toks]
    out = KA.mel(" ".join(x.rstrip("!?") for x in toks), oct=oct).split(); tot = 0
    for x, m in zip(out, marks):
        nm, L = x.split(":")[0], float(x.split(":")[1]); tot += L
        if nm != "R": tr.ev.append((t, L, f"{nm}:{L:g}%{110 if m == '!' else 46 if m == '?' else vel}"))
        t += L
    assert abs(tot - 4) < 0.01, (s, tot)
    return t
def steps(trs, b, pat, center, vmap={"X": 104, "x": 70, "o": 44}):
    va = sorted(voice(S.chords[b], center, len(trs))); i = 0
    while i < 16:
        c = pat[i]
        if c in vmap:
            L = 1
            while i + L < 16 and pat[i + L] == "-": L += 1
            for j, tr in enumerate(trs): ev(tr, b * 4 + i * 0.25, L * 0.25, va[j], vmap[c] - 3 * j)
            i += L
        else: i += 1
def bpc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def subn(b): return 36 + ((bpc(S.chords[b]) - 36) % 12)

# ================= 旋律（1＝C4。#7＝シ♮・#4＝ファ#・#6＝ラ♮（明るい6）） =================
M = ["R:0.25 #7,:0.25 1:0.25 1:0.25 R:0.25 1:0.25 b3:0.5! R:0.5 5:0.25 #4:0.25 5:0.5 R:0.5",          # 1 Cm9: 半音下から忍び寄って、同じ音をほくそ笑むように刻む
     "#6:0.75! 5:0.25 4:0.5 b3:0.5 R:0.25 4:0.25 5:0.25 #6:0.25 1':1",                                # 2 F9: 明るいラ♮
     "1:0.125 b3:0.125 5:0.125 b6:0.125 1':0.125 b3':0.125 5':0.25! R:0.5 b3':0.25 b3':0.25 R:0.25 b3':0.25 1':1.5",   # 3 A♭maj7: 下から一気にかけ上がり、上で同じ音を刻む
     "b7:0.333! 1':0.333 b7:0.334 5:0.333 #4:0.333 5:0.334 b3:2",                                     # 4 B♭6: 3連で「は・は・は」と笑って下りる
     "R:0.25 #4:0.25 5:0.25 5:0.25 R:0.25 5:0.25 b7:0.5! R:0.5 1':0.25 #7:0.25 1':0.5 R:0.5",           # 5: 1 を高い所で
     "2':0.75! 1':0.25 #6:0.5 5:0.5 R:0.25 4:0.25 5:0.25 #6:0.25 1':1",
     "b2':1.5! 1':0.25 b7:0.25 b6:0.5 4:0.5 b2:1",                                                     # 7 D♭maj7（♭II）: 暗いきらめき
     "5':0.25! 4':0.25 2':0.25 #7:0.25 b6:0.25 5:0.25 4:0.25 2:0.25 #7,:0.5 1:0.5 R:1"]               # 8 G7: 上から一気に落ちる
M2 = M[:7] + ["R:0.5 5:0.25 5:0.25 R:0.25 5:0.25 1':0.5! R:2"]                                       # 16: ほくそ笑んで、止まる
if DARK:                                                   # 低い所でほくそ笑む刻み → 半音上（D♭）で同じ形 → 減七を上下 → 3連の笑いは暗く → 1オクターブ上で同じ形 → 一気にかけ上がる → 和声短音階で一気に落ちる
    M = ["1:0.25! 1:0.25 R:0.25 1:0.25 R:0.5 b3:0.25 2:0.25 1:0.5 #7,:0.5 1:1",
         "b2:0.25! b2:0.25 R:0.25 b2:0.25 R:0.5 4:0.25 b3:0.25 b2:0.5 1:0.5 #7,:1",
         "R:0.25 #7,:0.25 2:0.25 4:0.25 b6:0.75! #7:0.25 b6:0.5 4:0.5 2:0.5 R:0.5",
         "1':0.333! b6:0.333 5:0.334 2:0.333 b3:0.333 1:0.334 b6,:1.5 R:0.5",
         "5:0.25! 5:0.25 R:0.25 5:0.25 R:0.5 b7:0.25 b6:0.25 5:0.5 #4:0.5 5:1",
         "b6:0.25! b6:0.25 R:0.25 b6:0.25 R:0.5 1':0.25 b7:0.25 b6:0.5 5:0.5 4:1",
         "4,:0.125 b6,:0.125 1:0.125 2:0.125 4:0.125 b6:0.125 1':0.125 2':0.125 4':1.5! 2':0.5 1':0.5 b6:0.5",
         "b6':0.25! 5':0.25 4':0.25 2':0.25 #7:0.25 b6:0.25 5:0.25 4:0.25 2:0.25 #7,:0.25 R:0.5 5,:1"]
    M2 = M[:6] + ["b5:0.25! b5:0.25 R:0.25 b5:0.25 R:0.5 b7:0.25 b6:0.25 b5:0.5 4:0.5 b2:1", "R:0.5 5,:0.25 5,:0.25 R:0.25 #7,:0.25 1:0.5! R:2"]
t = 0
for k_, s in enumerate(M + M2): t = line(MEL, t, s, oct=(5 if V3 and k_ % 8 < 6 else 4))       # V3: 出だしから高い所で
if V3:                                                     # 主役の2枚め（明るく厚い主役）を同じ旋律で小さく重ね、かたさと明るさを足す
    L2 = NEW("主役の重ね", "kfbKawaiiBrightLead", -6, -0.1, PL(0.24, 2.4, 250, 0.4))
    L2.ev[:] = [(a_, b_, c_) for a_, b_, c_ in MEL.ev]

# ================= 伴奏（3・3・2 ではずむ。パートどうしが同じ所を打たない） =================
CP = ["X..x..x.........", "x..x..X...x.x...", "X..x..x...o.o...", "x--x--x-........",
      "X..x..x.........", "x..x..X...x.x...", "X-----x-----x---", "x..x..x.X..X..X."]
KP = ["X..X..X...X.....", "X..X..X...X..X..", "X..X..X...X.....", "X..X..X.X.X.X...",
      "X..X..X...X.....", "X..X..X...X..X..", "X.....X.....X...", "X..X..X...X.XXXX"]
for b in range(16):
    i = b % 8; second = b >= 8
    steps(CHD, b, CP[i], 67)
    if i in (0, 4): steps(STB, b, "........x.x...x.", 72)                                         # 和音のすき間に、短いスタブで「ちょん・ちょん」
    if i == 3:                                                                                     # 4小節め: 和音を3連で連打（笑い声のように）
        va = sorted(voice(S.chords[b], 67, 4))
        for k in range(12):
            for j, tr in enumerate(CHD): ev(tr, b * 4 + 2 + k / 6, 1 / 6, va[j], 44 + 5 * k)
    kp = KP[i]; j = 0
    while j < 16:
        if kp[j] == "X":
            L = 1
            while j + L < 16 and kp[j + L] == ".": L += 1
            ev(SUB, b * 4 + j * 0.25, min(L, 3) * 0.25, subn(b), 100); j += L
        else: j += 1
    if second or DARK:                                                                             # 後半（DARK は始めから）: うなるベースが 3・3・2 でうなる
        for st in (0, 3, 6, 10, 13): ev(GRW, b * 4 + st * 0.25, 0.25, subn(b) + 12, 90 if st in (0, 6) else 66)
    # ほくそ笑む刻み: はじく音が同じ高い音（ソ）を、強い・弱いを付けて16分で。旋律がのばす所では止まる
    for st, v in zip(range(16), "x.oox.oo..x.oo.o"):
        if v != "." and not (i in (2, 7) and st >= 8): ev(PLK, b * 4 + st * 0.25, 0.25, ("G5" if V3 else "G4" if DARK else "G5"), {"x": 70, "o": 42}[v])
    if i in (1, 5):                                                                                 # 声の切れはし: 旋律の休みに「ふふ」（同じ音×2）
        for st in (8, 9): ev(CHOP, b * 4 + st * 0.25, 0.25, ("C5" if DARK else "Eb5"), 70)
    if not second: D.set(b, kp, "....X.......X...", "x.x.x.x.x.x.x.x." if i % 2 == 0 else "x.xox.xox.xox.O.")
    else: D.set(b, kp, "....X.......X..o", "x.xox.xox.xox.xo")
    if i == 0: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
    if i == 7: put_bar(D, b, dict(k=D.K[b], s="....X...X.X.XXXX", h=D.H[b], t=NO, c=NO))
if DARK:                                                   # 暗い低音の層: シンセベース（うなり）を、和音の根音の1オクターブ下で長く
    LB = NEW("シンセベース（暗い層）", "kfbLiveBass", -8, 0.0, [], humanTiming=0.0)
    for b in range(16): ev(LB, b * 4, 2.0, subn(b) - 12 if subn(b) - 12 >= 28 else subn(b), 80); ev(LB, b * 4 + 2.75, 1.0, subn(b) - 12 if subn(b) - 12 >= 28 else subn(b), 60)
if DARK:                                                   # 2026-12-17 人間「kawaiiフューチャーベースだけどもいちょっとキレがある感じにして欲しいな。」
    #   キレ: 和音・スタブ・刻み・うなるベースの音を短く切る（音の長さ 55%・16分は最長 0.15 拍）／8・16小節めの最後の1拍は旋律だけ残して全員止まる（キメの前の無音）／はねをなくす
    for tr in CHD + STB + [PLK, GRW, CHOP]:
        tr.ev[:] = [(t0, (min(L * 0.55, 0.15) if L <= 0.25 else L * 0.55), x.split(":")[0] + ":" + f"{(min(L * 0.55, 0.15) if L <= 0.25 else L * 0.55):g}" + "%" + x.split("%")[1]) for t0, L, x in tr.ev]
    for tr in CHD + STB + [PLK, GRW, CHOP, SUB, LB]:
        tr.ev[:] = [e_ for e_ in tr.ev if not any(bb * 4 + 3 <= e_[0] < bb * 4 + 4 for bb in (7, 15))]
    for bb in (7, 15): D.set(bb, "X..X..X.X.......", "....X...X.X.X...", "x.x.x.x.x.x.....")
    if V3:
        G_ = 0.35                                          # もっと短く
        for tr in CHD:
            tr.ev[:] = [(t0, round(min(L, 0.25) * G_ / 0.55, 3), x.split(":")[0] + ":" + f"{round(min(L, 0.25) * G_ / 0.55, 3):g}" + "%" + x.split("%")[1]) for t0, L, x in tr.ev]
        for bb in (3, 7, 11, 15):                          # キメ: 全員で 3・3・2 の同じ所を強く打って、最後の半拍は無音
            va = sorted(voice(S.chords[bb], 67, 4))
            for tr in CHD + [SUB, GRW]: tr.ev[:] = [e_ for e_ in tr.ev if not (bb * 4 <= e_[0] < bb * 4 + 4)]
            for st in (0, 3, 6, 10, 12):
                for j, tr in enumerate(CHD): ev(tr, bb * 4 + st * 0.25, 0.12, va[j], 110)
                ev(SUB, bb * 4 + st * 0.25, 0.2, subn(bb), 110); ev(GRW, bb * 4 + st * 0.25, 0.12, subn(bb) + 12, 110)
            D.set(bb, "X..X..X...X.X...", "X..X..X...X.X...", "X..X..X...X.X...")
        FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
        FXB = FxBus([FXT("効果音の重ね1", 0.06, 0.1, 0.25), FXT("効果音の重ね2", 0.05, -0.15, 0.3)])
        for bb in (0, 4, 8, 12): FXB.add(bb, 0, "impact", 2)
        FXB.add(0, 0, "subdrop", 2); FXB.add(8, 0, "subdrop", 2); FXB.add(6, 0, "riser", 4); FXB.add(14, 0, "riser", 4); FXB.write()
    if V4:
        HR = ("x.xox.xoxxxox.xo", "x.xox.xox.xoxxxx", "x.xox.xoxxxox.xo", "xxxxxxxxXxXxXXXX")       # 転がるハイハット（強弱つき）
        for bb in range(16):
            i_ = bb % 8
            if i_ in (3, 7): continue
            k_ = "X.........X....." if i_ % 2 == 0 else "X.........X..X.."
            if bb >= 8: k_ = "X..X......X..X.." if i_ % 2 == 0 else "X..X......X...X."
            D.set(bb, k_, "........X......." if i_ % 4 != 2 else "........X.....o.", HR[i_ % 4])
        GRW.ev[:] = [e_ for e_ in GRW.ev if e_[0] < 32]                                  # 後半のドロップ: うなるベースを16分で切って、オクターブを動かす
        for bb in range(8, 16):
            if bb % 8 in (3, 7): continue
            for st, oc, v in ((0, 0, 110), (2, 12, 80), (3, 0, 90), (6, 12, 100), (8, 0, 110), (10, 12, 80), (11, 0, 90), (14, 7, 100)):
                ev(GRW, bb * 4 + st * 0.25, 0.14, subn(bb) + 12 + oc, v)
        CH2 = NEW("声の切れはし（ドロップ）", "kfbKawaiiChopNa", -2, 0.15, PL(0.26, 2.4, 220, 0.3))
        CH2.ev[:] = [(a_, min(b_, 0.5), c_.split(":")[0] + ":" + f"{min(b_, 0.5):g}" + "%" + c_.split("%")[1]) for a_, b_, c_ in MEL.ev if a_ >= 32]
    if V5:
        mel_on = sorted((a_, a_ + b_) for a_, b_, c_ in MEL.ev)
        def free(t0, t1): return not any(x0 < t1 and t0 < x1 for x0, x1 in mel_on)
        MB = NEW("オルゴール（対旋律）", "kfbKawaiiMusicBox", -3, 0.35, PL(0.3, 3.0, 300, 0.5))
        def slots(bb, w, ok):                              # その小節で、旋律が w 拍だけ休んでいる所（16分の位置）
            return [bb * 4 + q * 0.25 for q in range(16) if ok(bb * 4 + q * 0.25, bb * 4 + q * 0.25 + w)]
        for bb in range(16):                               # 旋律が休む半拍に、オルゴールが和音の上の音で「ち・ろ」と答える（上・下）。1小節に1回
            va = sorted(voice(S.chords[bb], 84, 4)); sl = slots(bb, 0.5, free)
            if sl and bb % 8 not in (3, 7):
                for k, idx in enumerate((3, 1)): ev(MB, sl[0] + k * 0.25, 0.25, va[idx], 70 - 10 * k)
        EP = [NEW(f"エレピ（裏打ち）{i + 1}", "kfbLiveKeys", -8, (-0.2, 0.2, 0.0)[i], PL(0.2, 2.0, 200, 0.4)) for i in range(3)]
        for bb in range(8):
            if bb % 8 in (3, 7): continue
            steps(EP, bb, "..x...x...x...x.", 64)                                  # 前半: 8分ウラにエレピ（ノコギリ波の和音とずらす）
        for bb in (1, 5, 9, 13):                                                    # グリッチ: 旋律の小節の最後の音を32分で6回つっかからせる
            last = [e_ for e_ in MEL.ev if bb * 4 <= e_[0] < bb * 4 + 4]
            if last:
                nm = last[-1][2].split(":")[0]
                for k in range(6): MEL.ev.append((bb * 4 + 3.25 + k * 0.125, 0.1, f"{nm}:0.1%{60 + 8 * k}"))
        SP = NEW("きらめき（ドロップ）", "kfbKawaiiSparkle", -6, -0.25, PL(0.3, 3.0, 400, 0.7))
        for bb in range(8, 16):
            if bb % 8 in (3, 7): continue
            va = sorted(voice(S.chords[bb], 86, 4))
            for st, idx in zip((1, 4, 7, 9, 12, 15), (3, 0, 2, 1, 3, 2)): ev(SP, bb * 4 + st * 0.25, 0.25, va[idx], 62)
        CHL = NEW("声の切れはし（左）", "kfbKawaiiChop", -2, -0.55, PL(0.25, 2.4, 220, 0.2)); CHR = NEW("声の切れはし（右）", "kfbKawaiiChop", -2, 0.55, PL(0.25, 2.4, 220, 0.2))
        for bb in (2, 6, 10, 14):                                                   # 左右に跳ねる「ふ・ふ・ふ・ふ」
            for k in range(4): ev(CHL if k % 2 == 0 else CHR, bb * 4 + 3 + k * 0.25, 0.2, "C5" if k < 3 else "G5", 66 + 8 * k)
        FXB2 = FxBus([FXT("効果音の重ね3（逆回し）", 0.05, 0.0, 0.3), FXT("効果音の重ね4", 0.04, 0.0, 0.3)])
        for bb in (2, 6, 10): FXB2.add(bb, 2, "rev", 2)
        FXB2.write()
        put_bar(D, 7, dict(k="X..X..X...X.X...", s="X..X..X...X.X.XX", h=NO, t="..............12", c=NO))      # ドロップの前: キメの最後にタム
        for tr in [t_ for t_ in S.tr if t_ is not MEL and t_ not in (CHL, CHR)] if hasattr(S, "tr") else []: pass
        for tr in CHD + STB + [PLK, GRW, SUB, LB, CH2, SP, MB, L2] + EP:                # 最後の小節の後半: 全員止まって、主役の最後の音と「ふふ」だけ
            tr.ev[:] = [e_ for e_ in tr.ev if not (15 * 4 + 2 <= e_[0])]
        ev(CHL, 15 * 4 + 3, 0.2, "C5", 80); ev(CHR, 15 * 4 + 3.25, 0.25, "C5", 70)
    if V6:
        SPC = lambda mix, size, pre, lc, wide: [{"type": "filter", "kind": "highpass", "freq": 250, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.1, "predelay": pre, "lowcut": lc}, {"type": "widen", "mix": wide}]
        FP = [NEW(f"音程が落ちるパッド{i + 1}", "kfbVelocityFallPad", -9, (-0.6, 0.6, 0.0)[i], SPC(0.5, 4.6, 40, 450, 0.95), duck=0.5, humanTiming=0.0) for i in range(3)]
        HZ = NEW("ぼやけたサインのプラック", "kfbHazySinePluck", -6, 0.0, SPC(0.48, 4.2, 30, 500, 0.9))
        AIR = NEW("息の層", "kfbLiveAir", -14, 0.0, SPC(0.55, 5.0, 50, 600, 1.0), duck=0.4)
        mel_on2 = sorted((a_, a_ + b_) for a_, b_, c_ in MEL.ev)
        def free2(t0, t1): return not any(x0 < t1 and t0 < x1 for x0, x1 in mel_on2)
        for bb in range(16):
            i_ = bb % 8
            if i_ in (0, 4) or (bb >= 8 and i_ in (2, 6)): steps(FP, bb, "x---------------", 64)      # 4小節ごと（ドロップは2小節ごと）に、音程が落ちるパッドが空間を広げる
            if i_ not in (3, 7):
                va = sorted(voice(S.chords[bb], 79, 4))
                sl = [bb * 4 + q * 0.25 for q in range(16) if free2(bb * 4 + q * 0.25, bb * 4 + q * 0.25 + 0.25)]
                for t0, idx in zip(sl[::3][:2], (3, 1)): ev(HZ, t0, 1.5, va[idx], 58)          # ぼやけたプラック: 旋律のすき間にだけ、遠くで2つ
            ev(AIR, bb * 4, 4, sorted(voice(S.chords[bb], 72, 3))[-1], 50)             # 息の層: 和音のいちばん上の音を、うすく長く
        for tr in FP + [HZ, AIR]:
            tr.ev[:] = [e_ for e_ in tr.ev if not (15 * 4 + 2 <= e_[0])]
if V7:
    def mark(tr, fn):
        evs = sorted(tr.ev, key=lambda e_: e_[0]); out = []
        for k, (t0, L, x) in enumerate(evs):
            nxt = evs[k + 1][0] if k + 1 < len(evs) else 1e9; prv = evs[k - 1] if k else None
            mk = fn(t0, L, nxt, prv)
            if mk: nm, rest = x.split(":", 1); d, v = (rest.split("%") + ["76"])[:2]; x = f"{nm}:{d}{mk}%{v}"
            out.append((t0, L, x))
        tr.ev[:] = out
    def mel_mark(t0, L, nxt, prv):
        head = prv is None or t0 - (prv[0] + prv[1]) >= 0.25
        if L >= 0.75 and nxt - (t0 + L) >= 0.25: return ">"                    # 句の終わりの、のばす音: 伸ばしながら小さく
        if L >= 0.75 and head: return "<"                                          # 句の頭の、のばす音: ふくらませて入る
        if L <= 0.125 and nxt - (t0 + L) < 0.01: return "_"                        # 32分の上り下り: つなげる
        return ""
    for tr in [MEL, L2]: mark(tr, mel_mark)
    for tr in FP + [AIR]: mark(tr, lambda t0, L, nxt, prv: "<")                   # 空間系のパッド: ふくらませて入る
    mark(HZ, lambda t0, L, nxt, prv: ">")                                          # ぼやけたプラック: 鳴らしてから小さく
    mark(GRW, lambda t0, L, nxt, prv: "!" if t0 % 4 in (0, 1.5) else "")          # うなるベース: 3・3・2 の頭を強く
S.fade_out = 0; S.desc = "仮: ドレイクのサビのスケッチ（楽しそうな悪の幹部・ダークだけど明るい）"
LY = Lyrics(S); V = Voice(S, vol=0.0, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save
path = _sys.argv[1]; js = load(path); drum_center(js)
js["swing"] = 0.0; js["swing16"] = 0.0 if DARK else 0.14; js["grooveFeel"] = "tight"; js["human"] = 0.3
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
