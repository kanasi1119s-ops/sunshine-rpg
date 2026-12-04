# PO 10「0.5秒の一目ぼれ」（仮）Love at First Half-Second — インスト。Kawaii future bass。160・嬰ヘ短調。20小節・ちょうど30秒。
# 2026-12-05 人間「30秒だけのインパクトある kawaii future base の曲が欲しいな。」（表に「おk」）
# v2: ベースの形が PO08 と同じだった・和音の進み方が合鍵に近かった → ベースを鼓動の形に、和音を F#m9 → Amaj9 → Gmaj7#11 → C#7sus4 に。
# 物語: 目が合った瞬間（全員で爆発）→ 心臓がはねる → 時間が止まる（テープが止まるように音が下がって消える＝この曲だけの音）→ 恋に落ちる → 息をのむ → もう一度。
# 終わりは全員のひと打ちとグロッケンの余韻だけ → 頭の爆発へつながるので、インスタでくり返し再生しても自然にまわる。
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("99", "hitomebore", "0.5秒の一目ぼれ（仮）", "Love at First Half-Second", 160, 4, "F#", "minor", "Kawaii future bass（インスト・30秒）")
S.kit = "jpop"; S.flags = S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
HK = ["F#m9", "Amaj9", "Gmaj7#11", "C#7sus4"]                                         # ♭Ⅱ の G（ナポリの和音）で胸がきゅっとなる
SC = []
def scene(name, n, kind, chs): assert len(chs) == n; SC.append(name); S.scene(name, n, kind, chs)
scene("目が合う", 1, "intro", ["F#m9"])
scene("はねる", 4, "chorus", HK)
scene("止まる", 1, "break", ["C#7sus4"])
scene("落ちる", 8, "chorus", HK * 2)
scene("息をのむ", 2, "bridge", ["Gmaj7#11", "C#7sus4"])
scene("もう一度", 4, "chorus", ["F#m9", "Amaj9", "Gmaj7#11", "F#m9"])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

HOOK = ["R:0.5 C#5:0.25 E5:0.25 G#5:0.5' A5:0.25 G#5:0.5 R:0.25 E5:0.25 F#5:0.25 R:0.5 G#5:0.5",        # 9度で止まる
        "R:0.25 A5:0.25 C#6:0.5' R:0.25 E6:0.25 G#6:1_ R:0.5 F#6:0.25 E6:0.25 C#6:0.5",                 # #11 で浮く
        "D6:0.5' R:0.25 C#6:0.25 B5:0.5 R:0.25 F#5:0.25 A5:0.5 C#6:0.5 R:0.5 E6:0.5",
        "D#6:1.5_ R:0.5 C#6:0.25 B5:0.25 G#5:0.5 F#5:1"]
HOOK2 = ["R:0.5 C#5:0.25 E5:0.25 G#5:0.5' A5:0.25 G#5:0.5 R:0.25 F#5:0.25 F#6:0.75!/ E6:0.5",           # オクターブで跳んで滑る
         HOOK[1],
         "D6:0.5' R:0.25 C#6:0.25 B5:0.5 R:0.25 B4:0.25 B5:0.5! C#6:0.5 D6:0.5 E6:0.5",
         "F#6:2< R:0.5 E6:0.25 D#6:0.25 C#6:1"]
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s): assert abs(beats(s) - 4) < 1e-3, (b, s, beats(s)); tr.bar(b, s)

LEAD = S.track("主役（ハードコアのシンセ）", "lead", patch="kfbHardcoreLead", volume=0.058, pan=0.0, reverb=0.2, fx=[LP(6000), DL(0.75, 0.12, 0.22)])
STAB = [S.track(f"ノコギリ波のキメ{i + 1}", "pad", patch="kfbSawStab", volume=0.03, pan=(-0.4, 0.4, 0.0)[i], reverb=0.25, fx=[LP(6000)]) for i in range(3)]
POW = [S.track(f"ふくらむ和音（ポワン）{i + 1}", "pad", patch="kfbPowanChord", volume=0.026, pan=(-0.4, 0.4, 0.0)[i], reverb=0.3, duck=0.5, fx=[LP(5800)]) for i in range(3)]
SAW = [S.track(f"広いスーパーソウ{i + 1}", "pad", patch="kfbSupersawWide", volume=0.02, pan=(-0.5, 0.5, 0.0)[i], reverb=0.3, duck=0.5, fx=[LP(5200)]) for i in range(3)]
TAPE = [S.track(f"テープが止まる和音{i + 1}", "pad", patch="kfbSupersaw", volume=0.03, pan=(-0.3, 0.3, 0.0)[i], reverb=0.3, fx=[LP(4500)]) for i in range(3)]
PLK = S.track("矩形波のプラック（16分の連打）", "lead", patch="kfbSquarePluck", volume=0.034, pan=0.3, reverb=0.22, fx=[LP(6000), DL(0.75, 0.22, 0.3)])
CHOP = S.track("声のかけら（チョップ）", "lead", patch="kfbChopAh", volume=0.042, pan=-0.2, reverb=0.25, fx=[LP(6000), DL(0.5, 0.14, 0.22)])
GLK = S.track("グロッケン（きらめき・余韻）", "keys", patch="kfbGlocken", volume=0.036, pan=-0.3, reverb=0.4, fx=[LP(6500), DL(0.75, 0.3, 0.4)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.055, pan=0, duck=0.3)
B808 = S.track("808（すべるベース）", "bass", patch="kfb808Slide", volume=0.04, pan=0, duck=0.2, fx=[LP(2400)])
IMP = S.track("インパクト", "impactHit", volume=0.05, pan=0.0, reverb=0.35)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
KFX = S.track("かわいい効果音（きらめき）", "guitar", patch="kawaiiFx", volume=0.03, pan=0.15, reverb=0.3, modulate=False)

def chords(tr, b, pat, c): chord_tracks(S, tr, b, pat, c)
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def broot(ch, lo=30): return low_root(ch, lo)
def arp(b, pat="xxxxxxxxxxxxxxxx", c=82):
    v = sorted(voice(S.chords[b], c, 4)); seq = v + [v[-1] + 12] + v[::-1][:-1]
    it = iter(seq * 8); PLK.bar(b, grid(pat, lambda i: next(it)))
def chop(b):
    v = sorted(voice(S.chords[b], 77, 4)); CHOP.bar(b, f"R:2.5 {N(v[-1])}:0.25' {N(v[-2])}:0.25' {N(v[-1])}:0.5 R:0.5")
def bass(b):
    r = broot(S.chords[b]); SUB.bar(b, f"{N(r)}:0.75! R:0.25 {N(r)}:0.25' R:0.75 {N(r)}:1 R:0.5 {N(r + 12)}:0.25' {N(r)}:0.25'")   # 鼓動のように「ドッ・ドン」
    B808.bar(b, f"R:1 {N(r + 12)}:0.5' R:1 {N(r)}:1 R:0.5")
DR = {"hit": ("X...............", "X...............", NO),
      "bounce": ("X.....X...X.....", "....X.......X...", "x.x.x.x.x.x.x.xx"),
      "drop": ("X.....X.X.X..X..", "....X..x....X..x", "xxxxxxxxxxxxxxxx"),
      "half": ("X.........X.....", "........X.......", "x...x...x...x...")}
def dr(b, kind, crash=False, fill=None):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "目が合う":                                  # 全員を 1 拍めでいっせいに。高い音から一気に落ちる 1 音のキメ
        put(LEAD, b, "C#7:0.5!/ F#5:1 R:2.5"); held(STAB, b, 68, "?:1! R:3"); held(SAW, b, 66, "?:2 R:2"); SUB.bar(b, f"{N(broot(ch))}:2! R:2")
        dr(b, "hit", crash=True); IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3"); GLK.bar(b, "R:2 F#6:0.25 A6:0.25 C#7:0.25 E7:0.25 G#7:1")
        REV.bar(b, "R:3 C4:1")
    elif n == "はねる":                                   # 心臓がはねる: 短いフック
        put(LEAD, b, HOOK[i]); chords(POW, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66); bass(b)
        dr(b, "bounce", crash=i == 0, fill="roll" if last else None)
        if i % 2 == 1: chop(b)
        if last: arp(b, "xxxxxxxx........")
    elif n == "止まる":                                   # 時間が止まる: 和音が 1 オクターブすべり落ちて消える（テープが止まる音）。声のかけらだけ残る
        v = sorted(voice(ch, 66, 3))
        for j, t in enumerate(TAPE): t.bar(b, f"{N(v[j])}:0.5/ {N(v[j] - 12)}:1.5 R:2")
        SUB.bar(b, f"{N(broot(ch))}:0.5/ {N(broot(ch) - 7)}:1.5 R:2")
        CHOP.bar(b, "R:2.5 G#5:0.25' C#6:0.25' F#6:0.5 R:0.5"); REV.bar(b, "R:2 C4:2")
    elif n == "落ちる":                                   # 恋に落ちる: 808 と 16 分の連打。フックがオクターブで跳ぶ
        put(LEAD, b, (HOOK if i < 4 else HOOK2)[i % 4]); held(SAW, b, 66, "?:4" if i % 4 == 0 else "R:0.5 ?:3.5<")
        chords(POW, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66); arp(b); bass(b)
        if i % 2 == 1: chop(b)
        if i == 0: IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3")
        if i in (3, 7): GLK.bar(b, "R:2 C#7:0.25 A6:0.25 F#6:0.25 E6:0.25 C#6:1")
        dr(b, "drop", crash=i in (0, 4), fill="roll" if i == 3 else None)
    elif n == "息をのむ":                                 # ふっと息をのむ: ビートは半分、のばす音だけ
        put(LEAD, b, ("A5:4<", "G#5:3 R:1")[i]); held(SAW, b, 64, "?:4"); SUB.bar(b, f"{N(broot(ch))}:4")
        dr(b, "half", fill="roll" if last else None)
        if last: REV.bar(b, "R:2 C4:2")
    elif n == "もう一度":                                 # もう一度、高い所で。最後は全員のひと打ち → グロッケンの余韻だけ
        if not last:
            put(LEAD, b, (HOOK[0], HOOK[1], HOOK2[2])[i]); held(SAW, b, 66, "?:4" if i == 0 else "R:0.5 ?:3.5<")
            chords(POW, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 66); arp(b); bass(b); chop(b) if i == 1 else None
            dr(b, "drop", crash=i == 0, fill="roll" if i == 2 else None)
            if i == 0: IMP.bar(b, "C2:4")
        else:
            put(LEAD, b, "F#6:0.5! R:3.5"); held(STAB, b, 68, "?:0.5! R:3.5"); held(POW, b, 66, "?:0.5! R:3.5")
            SUB.bar(b, f"{N(broot(ch))}:0.5! R:3.5"); dr(b, "hit"); D.cym(b, "C2:2")
            GLK.bar(b, "R:1 F#6:0.25 A6:0.25 C#7:0.25 G#7:2.25")

S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass・160・嬰ヘ短調・ちょうど30秒。目が合った瞬間に全員で爆発 → はねるフック → テープが止まるように時間が止まる → "
          "808 と連打で恋に落ちる → 息をのむ → もう一度。最後は全員のひと打ちとグロッケンの余韻で、頭の爆発へつながる。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"目が合う": 0.8, "はねる": 0.6, "止まる": 1.2, "落ちる": 1.3, "息をのむ": 1.0, "もう一度": 1.6},
     swing=0.0, feel="tight", human=0.2, kick=0.95)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
