# 旋律の作り方を変える試し（2026-12-17）: Kawaii future bass のサビ 16 小節のスケッチを3案。歌の代わりに、声のようなリード（kfbLiveVox）が旋律を弾く。
# 人間「旋律結構既存の流れが多いよね。何か縛られてる感じが。曲として成り立つけどオリジナリティ溢れている旋律で、kawaiiフューチャーベースを作ってみて。
#       分からなければ、プロの旋律の作り方学ぼう。このままじゃ枠の中に収まったままだ。」
# 今までの旋律を測った（Shatter Call・赤ペンの子守歌）: 音の 80〜88% が8分のおもて／5度以上の跳びは 3〜4%／句は小節の頭から入り、1小節＝1句。和音を先に決めて、和音の音を順になぞっていた。
# 調べたこと（docs/sound/melody-original.md）をもとに、3案は作り方を変える:
#   A「ずれる3拍」: リズムを先に決める。3拍のモチーフを4/4でくり返し、毎回ちがう拍に着く（リズムのずらし）。同じ旋律の下で和音を変える。後半は短く切って積む
#   B「跳んで、外して、戻る」: 句は前の小節の4拍めウラから入り、6度の跳びで小節の頭に「和音にない音」で着地 → 半音・全音で和音の音へ落ちる（倚音）。調の外の和音（E）を1回
#   C「切れはしで組み立てる」: のばす長い旋律の上で、声の切れはしが短く答える（2つのフックを重ねる）。旋律は 4音→3音→2音→1音 と短く切っていき、最後は1つの音を細かく刻む
# 使い方: SK=A python3 u17_mel_sketch.py out.json
from kp10_lib import *
from groove_lib import Groove
import os as _os, sys as _sys, re as _re
SK = _os.environ.get("SK", "A")
CFG = {
    "A": dict(bpm=150, key=("F", "major"), name="ずれる3拍",
              ch=["Fmaj9", "Dm9", "Bbmaj7", "C7sus4", "Dm9", "Bbmaj7", "Gm9", "C7", "Fmaj9", "Dm9", "Bbmaj7", "C7sus4", "Bbmaj7", "C/Bb", "Am7", "Fmaj9"]),
    "B": dict(bpm=140, key=("Ab", "major"), name="跳んで外して戻る",
              ch=["Fm9", "Dbmaj7", "Ab/C", "Bbm9", "Fm9", "Dbmaj7", "Ebsus4", "E", "Dbmaj7", "Eb/Db", "Cm7", "Fm9", "Bbm9", "Db/Eb", "Ebsus4", "Abmaj7"]),
    "C": dict(bpm=156, key=("D", "minor"), name="切れはしで組み立てる",
              ch=["Dm9", "G9", "Bbmaj7", "A7sus4", "Dm9", "G9", "Bbmaj7", "C6", "Bbmaj7", "C6", "Dm9", "G9", "Bbmaj7", "C6", "Asus4", "A7"]),
}[SK]
S = Song("99", f"u17-mel-{SK.lower()}", f"旋律スケッチ{SK}「{CFG['name']}」（仮）", f"Melody Sketch {SK}", CFG["bpm"], 4, CFG["key"][0], CFG["key"][1], "Kawaii future bass のサビのスケッチ")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.08"
KA = Key(*CFG["key"])
S.scene("サビ", 16, "chorus", CFG["ch"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3; S.plain_scenes = ("サビ",)
D = S.drumkit(); NO = "." * 16
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
MEL = NEW("旋律（声のようなリード）", "kfbLiveVox", 2, 0.0, PL(0.3, 3.0, 200, 0.3), humanTiming=0.15)
CHOP = NEW("声の切れはし", "kfbKawaiiChopNa", 0, 0.15, PL(0.3, 2.8, 220))
CHD = [NEW(f"和音{i + 1}", "kfbKawaiiChord", -8, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
PADS = [NEW(f"ベルとパッド{i + 1}", "kfbKawaiiBellPad", -10, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.2)
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}
def vg(pat, f):
    out = []; i = 0
    while i < 16:
        c = pat[i]; L = 1
        if c in VEL:
            while i + L < 16 and pat[i + L] == "-": L += 1
            out.append(f"{N(f(i))}:{L * 0.25:g}%{VEL[c]}"); i += L
        else:
            while i + L < 16 and pat[i + L] not in VEL: L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)
def chord(tr, b, pat, c):
    va = sorted(voice(S.chords[b], c, len(tr)))
    for j, t in enumerate(tr): t.bar(b, vg(pat, lambda i, j=j: va[j]))
def bpc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def sub(b, pat): SUB.bar(b, vg(pat, lambda i: 33 + ((bpc(S.chords[b]) - 33) % 12) + (12 if pat[i] in "Rr" else 0)))
def line(tr, beat0, s, oct=4, vel=76):
    """小節をまたいでよい旋律: 「度数:長さ」を続けて置く。! は強い段、? は弱い段"""
    toks = s.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = KA.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); t = beat0
    for x, m in zip(out, marks):
        nm, L = x.split(":")[0], float(x.split(":")[1])
        if nm != "R": tr.ev.append((t, L, f"{nm}:{L:g}%{110 if m == '!' else 46 if m == '?' else vel}"))
        t += L
    return t
# ================= 旋律 =================
if SK == "A":                               # 1＝F4。3拍のモチーフ M（16分の食い・5度の跳び・下りて休む）。4/4 の上でくり返すと、毎回ちがう拍に着く
    M = "R:0.25 5:0.25 6:0.5 3':0.75! 2':0.75 R:0.5"
    Mq = "R:0.25 4:0.25 5:0.5 2':0.75! 1':0.75 R:0.5"     # 1つ下で同じ形（模続）
    t = 0
    for _ in range(4): t = line(MEL, t, M)                              # 1〜3小節: 3拍 × 4
    t = line(MEL, t, "3':0.5 2':2.5? R:1")                              # 4小節め: 2（落ち着かない音）で止まる＝問い
    for _ in range(4): t = line(MEL, t, Mq)
    t = line(MEL, t, "7:0.5 1':0.5 3':1! 1':2")                         # 8小節め: 答え（1 に落ち着く）
    for _ in range(4): t = line(MEL, t, M)
    t = line(MEL, t, "3':0.5 2':2.5? R:1")
    t = line(MEL, t, "R:0.5 6:0.25 3':0.75! R:0.5 6:0.25 3':0.75! R:0.5 6:0.25 4':0.25")   # 13: モチーフを短く切って積む
    t = line(MEL, t, "5':2! 4':0.5 3':0.5 2':1")                        # 14: いちばん高い音（ここだけ）
    t = line(MEL, t, "R:0.5 5:0.25 6:0.5 3':0.75 2':2")                 # 15: モチーフを1回
    t = line(MEL, t, "1':3 R:1")
    for b in (3, 11): CHOP.bar(b, "R:3 " + " ".join(f"{n}:0.25%70" for n in ("D5", "C5", "A4", "G4")))
elif SK == "B":                             # 1＝Ab4。句は前の小節の4拍めウラから入り、小節の頭で和音にない音に着いて、下へ解ける
    t = 3.0
    for s in ["5,:0.5 1:0.5",                                         # 1小節め: 入りの2音
              "5:1.5! 4:0.5 R:0.5 1:0.5 6:1",                         # 2 Dbmaj7: E♭（和音にない）→ D♭、1→6 で6度上へ
              "5:2 R:1 3:0.5 5:0.5",
              "1':1.5! 6:0.5 R:0.5 5:0.5 4:1",                        # 4: 4（落ち着かない音）で問い
              "R:0.5 5,:0.5 1:0.5 3:0.5 7:1.5! 6:0.5",                # 5: 3→7 の5度跳び
              "5:2 4:0.5 3:0.5 R:1",
              "R:0.5 2:0.5 5:0.5 1':1.5! 6:1",
              "b6:1.5! 5:0.5 b3:1 R:1",                               # 8: 調の外の和音 E（F♭）の上で ♭6・♭3
              "R:0.5 1:0.5 6:0.5 1':0.5 3':1.5! 2':0.5",              # 9: 1→6→3' と上へ開く
              "1':2 R:0.5 5:0.5 6:0.5 1':0.5",
              "2':1.5! 7:0.5 5:1 3:1",                                # 11: B♭（和音の9度）から落ちる
              "R:0.5 3:0.5 5:0.5 1':0.5 6:2",
              "4:1! 3:0.5 2:0.5 R:0.5 6,:0.5 1:0.5 2:0.5",
              "4:1.5 5:0.5 6:1 1':1",
              "3':2! 2':1 1':1",                                       # 15: いちばん高い音（ここだけ）
              "1':3 R:1"]:
        t = line(MEL, t, s)
    for b in (3, 7, 11): CHOP.bar(b, "R:2 " + " ".join(f"{n}:0.5%66" for n in ("Eb5", "C5", "Ab4", "Bb4")))
else:                                       # 1＝D4（ドリアン: 6 は B♮ を #6 で書く）。長い旋律 ＋ 切れはしの答え。4音→3音→2音→1音
    t = 0
    for s in ["5:3 3:1", "#6:2 5:1.5 R:0.5", "4:3 3:1", "2:3 R:1",                     # 1〜4: 全音符に近い、のばす旋律
              "5:0.75 3:0.75 1:0.5 3:2", "5:0.75 3:0.75 #6:2.5!", "5:0.75 1':3.25!", "2':4",     # 5〜8: 4音 → 3音 → 2音 → 1音
              "3':0.25! 3':0.25 R:0.25 3':0.25 2':1 1':2", "2':0.25! 2':0.25 R:0.25 2':0.25 1':1 7:2",   # 9〜11: 1つの音を刻んでから下りる
              "1':0.25! 1':0.25 R:0.25 1':0.25 #6:1 5:2", "4:1.5 5:0.5 #6:2",
              "1':3 R:0.5 5:0.5", "2':1.5 3':0.5! 2':2", "2':2 1':2", "#7:3 R:1"]:
        t = line(MEL, t, s)
    ANS = "R:0.5 1':0.25? 1':0.25 R:0.5 5:0.5 R:1 b7:0.5 1':0.5!"                   # 切れはし「な」の答え（旋律がのばす間だけ）
    for b in (0, 1, 2, 3, 12, 13): CHOP.bar(b, " ".join(f"{x.split(':')[0]}:{x.split(':')[1]}" if x.startswith("R") else x for x in KA.mel(ANS.replace("!", "").replace("?", ""), oct=5).split()))
# ================= 伴奏（3案とも同じ作り。旋律だけをくらべる） =================
KD = ("X.....X.X.......", "X.....X.X...X...", "X.....X.X.......", "X.....X.X..X..X.")
SD = ("....X.......X...", "....X.......X..o", "....X.......X...", "....X..o....X.XX")
HD = ("x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.x.O.", "x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.O.")
for b in range(S.nb):
    i = b
    D.set(b, KD[i % 4], SD[i % 4], HD[i % 4]); sub(b, ("X-..X-..X-..X-x-", "X-..X-..X--xX---")[i % 2])
    chord(CHD, b, ("X--x--x-x--x--x-", "X--x--x-x-x-x---")[i % 2], 66); chord(PADS, b, "o---------------", 60)
    if i % 4 == 0: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))
S.fade_out = 0; S.desc = f"仮: 旋律の作り方を変える試し。案{SK}「{CFG['name']}」"
LY = Lyrics(S); V = Voice(S, vol=0.0, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save
path = _sys.argv[1]; js = load(path); drum_center(js)
js["swing"] = 0.0; js["swing16"] = 0.0; js["grooveFeel"] = "tight"; js["human"] = 0.3
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
