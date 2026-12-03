# PO 01「ドアがひらくまで踊ってた」（仮）Dancing Till the Doors Open — インスト。明るいエレクトロポップ。122・ト長調（最後のサビは変イ長調）。約4分20秒。
# 2026-12-04 人間「20種類使って明るいポップな曲作って欲しいな。ドラムは、バスドラがドン、ドン、ドンと単純でいいかな。電子系メインでいいな。
#   リズムを感じて、体で取りやすいリズム曲にして欲しいかな。」
# 物語: エレベーターにひとり。だれも見ていないから最上階まで踊ってしまう。ドアがひらくたびに、何事もなかったふりでぴたりと止まる。
# この曲だけのもの: 「止まる」場面＝ベルの「ポーン」で全員止まり、1小節ほぼ無音 → キックだけでそっと再開。最後も「ポーン」で終わる。
# ノリ（体で取りやすく）: キックは4つ打ちで単純に（ドン・ドン・ドン・ドン）。裏のハイハット・2と4拍の手びょうし・ベースの裏打ちのオクターブで揺らす。
#   指パッチン（A）・和音の裏の刻み（サビ）・声のかけら（間奏）で、場面ごとに体の揺れる所を変える。
# 似た曲との区別: 4つ打ちの SC09「コインランドリー・ディスコ」（128・ニューディスコ・イ長調）とは、テンポ・調・ノリ・音色（ギターなし）を変える。
# 20 の音源（電子の音が中心・ギターと生楽器なし）: 電子ドラム・フックのトランスリード・はずむ A の音（DNA シーケンス）・ソロのリード・矩形波の和音の刻み
#   ・ポップコーンのプラック・やわらかい和音・FM の電子ピアノ・ベルの「ポーン」・ちいさな声のかけら・サブベース・はずむベース・手びょうし（かわいい効果音）
#   ・指パッチン（季節の効果音）・ライザー・逆回しのふくらみ・逆回しのシンバル・シュッ（場面の変わり目）・キラキラのベル・デジタルのマレット。
from kp10_lib import *
import os as _os, random, re as _re
VOCAL = False

S = Song("93", "elevator", "ドアがひらくまで踊ってた（仮）", "Dancing Till the Doors Open", 122, 4, "G", "major", "明るいエレクトロポップ（インスト）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.35
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
    return "/".join(one(c) if k == 0 else NAMES[(PCX[c] + n) % 12] for k, c in enumerate(ch.split("/")))

VA = ["Gmaj9", "Bm7", "Cmaj9", "Cm6"]                                                   # A（Ⅳ → Ⅳm でくもって戻る）
VB = ["Am9", "Bm7", "Cmaj9", "Bbmaj7", "Am9", "Bm7", "Cmaj9", "D7sus4"]                 # B（♭Ⅵ に横ずれ）
CH = ["Gmaj9", "F6", "Cmaj9", "Cm6", "Em9", "D6", "Cmaj9", "D7sus4"]                    # サビ（Ⅰ → ♭Ⅶ の明るさ）
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("始まり", 8, "intro", VA * 2)
scene("A1", 16, "verse", VA * 4)
scene("B1", 8, "pre", VB)
scene("サビ1", 16, "chorus", CH * 2)
scene("止まる1", 2, "break", ["Gmaj9", "Gmaj9"])
scene("A2", 16, "verse", VA * 4)
scene("B2", 8, "pre", VB)
scene("サビ2", 16, "chorus", CH * 2)
scene("間奏", 16, "solo", CH * 2)
scene("止まる2", 2, "break", ["D7sus4", "D7sus4"])
scene("最後のサビ", 16, "chorus", [tp(c, 1) for c in CH * 2])
scene("終わり", 8, "outro", [tp(c, 1) for c in VA * 2])
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律（自作）=================
HOOK = [["D5:0.5 B4:0.5 R:0.5 D5:0.5 E5:0.75! D5:0.75 R:0.5", "C5:0.5 A4:0.5 R:0.5 C5:0.5 D5:1.5! R:0.5"],          # 跳ねる2小節のフック
        ["G5:0.5 E5:0.5 R:0.5 G5:0.5 A5:0.75! G5:0.75 R:0.5", "Eb5:0.5 C5:0.5 R:0.5 Eb5:0.5 D5:1.5! R:0.5"],
        ["B5:0.5 G5:0.5 R:0.5 B5:0.5 A5:0.75! F#5:0.75 R:0.5", "E5:0.5 D5:0.5 R:0.5 F#5:0.5 A5:1.5! R:0.5"],
        ["G5:0.5 E5:0.5 G5:0.5 A5:0.5 B5:1! A5:0.5 G5:0.5", "A5:2! R:2"]]
HOOK4B = ["G5:0.5 E5:0.5 G5:0.5 A5:0.5 C6:1! B5:0.5 A5:0.5", "G5:2! R:2"]                                         # 2回目の答え（主音に着く）
HOOKB = [["D5:0.75 B4:0.25 D5:0.5 E5:1! D5:0.5 R:1", "C5:0.75 A4:0.25 C5:0.5 D5:2! R:0.5"],                         # サビの後半: 同じ形を付点で食うリズムに
         ["G5:0.75 E5:0.25 G5:0.5 A5:1! G5:0.5 R:1", "Eb5:0.75 C5:0.25 Eb5:0.5 D5:2! R:0.5"],
         ["B5:0.75 G5:0.25 B5:0.5 A5:1! F#5:0.5 R:1", "E5:0.75 D5:0.25 F#5:0.5 A5:2! R:0.5"], HOOK4B]
VM2 = ["B4:0.75 D5:0.25 R:0.5 G5:0.5 F#5:0.5 D5:0.5 B4:1", "R:0.25 D5:0.25 F#5:0.5 A5:0.5 R:0.5 F#5:0.75 D5:0.25 B4:1",
       "E5:0.5 G5:0.25 E5:0.25 R:0.5 B5:0.5 A5:0.5 G5:0.5 E5:1", "G5:1 Eb5:0.5 D5:0.5 C5:1 R:1"]                    # A2: リズムを変えた答え
VM = ["R:0.5 B4:0.25 B4:0.25 D5:0.5 R:0.5 B4:0.5 A4:0.5 G4:1", "R:0.5 D5:0.25 D5:0.25 F#5:0.5 R:0.5 D5:0.5 B4:0.5 A4:1",
      "R:0.5 E5:0.25 E5:0.25 G5:0.5 R:0.5 E5:0.5 D5:0.5 B4:1", "Eb5:0.75 D5:0.75 C5:0.5 R:0.5 A4:0.5 G4:1"]          # A: 短く切って、はずむ
BM = ["C5:0.5 E5:0.5 G5:0.5 R:0.5 E5:0.5 G5:0.5 B5:1", "D5:0.5 F#5:0.5 A5:0.5 R:0.5 F#5:0.5 A5:0.5 D6:1",
      "E5:0.5 G5:0.5 B5:0.5 R:0.5 G5:0.5 B5:0.5 D6:1", "F5:0.5 A5:0.5 D6:1 C6:1 R:1",
      "C5:0.5 E5:0.5 G5:0.5 R:0.5 E5:0.5 G5:0.5 C6:1", "D5:0.5 F#5:0.5 A5:0.5 R:0.5 B5:0.5 A5:0.5 F#5:1",
      "E5:0.5 G5:0.5 B5:0.5 R:0.5 C6:0.5 B5:0.5 G5:1", "D6:0.5 C6:0.5 A5:0.5 G5:0.5 R:2"]                         # B: 上へのぼる
SOLO = ["G5:0.25 A5:0.25 B5:0.5 D6:0.5 R:0.5 B5:0.5 A5:0.5 G5:1", "A5:0.5 C6:0.5 R:0.5 A5:0.25 G5:0.25 F5:1 R:1",
        "E5:0.25 G5:0.25 B5:0.5 E6:1 D6:0.5 B5:0.5 G5:1", "Eb6:0.5 D6:0.5 C6:0.5 A5:0.5 G5:2",
        "B5:0.5 G5:0.25 E5:0.25 F#5:0.5 G5:0.5 B5:1 R:1", "A5:0.25 B5:0.25 A5:0.5 F#5:0.5 D5:0.5 E5:0.5 F#5:0.5 A5:1",
        "G5:0.5 E5:0.5 C5:0.5 E5:0.5 G5:0.5 B5:0.5 D6:1", "C6:1 A5:1 D6:2"]


def tok(x, t=0, k=1):
    if x.startswith("R"): return f"R:{float(x.split(':')[1]) * k:g}"
    n_, d = x.split(":", 1); acc = "!" if d.endswith("!") else ""
    return f"{N(midi(n_) + t)}:{float(d.rstrip('!')) * k:g}{acc}"


def put(tr, b, s, t=0):
    assert abs(sum(float(x.split(":")[1].rstrip("!")) for x in s.split()) - 4) < 1e-6, s
    tr.bar(b, " ".join(tok(x, t) for x in s.split()))


# ================= 音色（20 の音源）=================
HOOKL = S.track("フックのトランスリード", "lead", patch="kfbTranceLead", volume=0.07, pan=0.0, reverb=0.2, fx=[LP(6500), DL(0.75, 0.12, 0.22)])
VERS = S.track("はずむ A の音（DNA シーケンス）", "lead", patch="surgeDnaSeq", volume=0.07, pan=0.05, reverb=0.18, fx=[LP(6500), DL(0.5, 0.1, 0.18)])
SOLOL = S.track("ソロのリード", "lead", patch="kfbOdinEdmLead", volume=0.065, pan=0.1, reverb=0.22, fx=[LP(6500), DL(0.75, 0.15, 0.25)])
SQC = [S.track(f"矩形波の和音の刻み{i + 1}", "keys", patch="kfbSquareChord", volume=0.026, pan=0, reverb=0.15, duck=0.35, fx=[LP(6000)]) for i in range(4)]
POP = S.track("ポップコーンのプラック", "lead", patch="surgePopcorn", volume=0.03, pan=-0.3, reverb=0.2, fx=[LP(6500), DL(0.75, 0.15, 0.22)])
MEL = [S.track(f"やわらかい和音{i + 1}", "pad", patch="kfbMellowChord", volume=0.02, pan=0, reverb=0.4, duck=0.3, fx=[LP(5000)]) for i in range(3)]
EP = [S.track(f"FM の電子ピアノ{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.03, pan=-0.1, reverb=0.25, fx=[LP(5000)]) for i in range(4)]
DING = S.track("ベルの「ポーン」（エレベーター）", "lead", patch="popBell", volume=0.05, pan=0.0, reverb=0.35, fx=[{"type": "plate", "mix": 0.15}])
VOX = S.track("ちいさな声のかけら", "lead", patch="kfbMunchkinVox", volume=0.04, pan=0.2, reverb=0.2, fx=[DL(0.5, 0.12, 0.2)])
SUB = S.track("サブベース（低い正弦波）", "bass", patch="kfbSub", volume=0.065, pan=0, duck=0.3)
POPB = S.track("はずむベース（裏打ちのオクターブ）", "bass", patch="surgeBassPop", volume=0.05, pan=0, duck=0.2, fx=[LP(2500)])
CLAP = S.track("手びょうし（かわいい効果音）", "guitar", patch="kawaiiFx", volume=0.035, pan=0.05, reverb=0.2, modulate=False)
SNAP = S.track("指パッチン", "guitar", patch="seasonFx", volume=0.03, pan=-0.2, reverb=0.15, modulate=False)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.035, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
CYM = S.track("シンバルの効果音（逆回し）", "guitar", patch="cymbalFx", volume=0.05, pan=0, modulate=False)
WSH = S.track("効果音（場面の変わり目のシュッ）", "guitar", patch="kfbTransitionFx", volume=0.03, pan=0, reverb=0.3, modulate=False)
BELL = S.track("キラキラのベル（分散和音）", "lead", patch="kfbBrightBells", volume=0.022, pan=0.3, reverb=0.35, fx=[DL(0.75, 0.18, 0.25)])
MAL = S.track("デジタルのマレット（合いの手）", "lead", patch="kfbDigiMallet", volume=0.03, pan=-0.25, reverb=0.25, fx=[LP(6500)])


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def broot(ch, lo=31):
    if "/" in ch: pc = PCX[ch.split("/")[1]]; return lo + ((pc - lo) % 12)
    return low_root(ch, lo)


def arp(tr, b, pat, center=79, up=True):
    v = sorted(voice(S.chords[b], center, 4)); seq = v + v[::-1][1:-1] if up else v[::-1] + v[1:-1]
    it = iter(seq * 8); tr.bar(b, grid(pat, lambda i: next(it)))


def swell(b, beats=2): CYM.bar(b, f"R:{4 - beats:g} C4:{beats:g}")
def ding(b, at=0.0): DING.bar(b, (f"R:{at:g} " if at else "") + f"B5:0.5 G5:{3.5 - at:g}")                    # エレベーターの「ポーン」（2音）


def bass(b, kind, i=0):
    """サブは拍の頭（キックと同じ）、はずむベースは裏のオクターブ。2つ合わせて「ドン・タ・ドン・タ」"""
    ch = S.chords[b]; r = broot(ch); nx = broot(S.chords[min(b + 1, S.nb - 1)]); ps = nx + 1 if nx < r else nx - 1 if nx > r else r + 7
    if kind == "sub": SUB.bar(b, f"{N(r)}:4"); return
    SUB.bar(b, f"{N(r)}:0.5! R:0.5 {N(r)}:0.5 R:0.5 {N(r)}:0.5! R:0.5 {N(r)}:0.5 R:0.5")
    P = {"off": f"R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 12)}:0.5",
         "walk": (f"R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 19)}:0.5 {N(r + 12)}:0.5 {N(r + 10)}:0.5",
                  f"R:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 15 if 'm' in ch else r + 16)}:0.5 R:0.5 {N(r + 12)}:0.5 {N(ps + 12)}:0.5 R:0.5")[i % 2]}[kind]
    POPB.bar(b, P)


# ================= ドラム（キックは4つ打ちで単純に。裏のハイハットと手びょうしで揺らす）=================
KICK = "X...X...X...X..."
DR = {"kick": (KICK, NO, NO), "off": (KICK, NO, "..x...x...x...x."), "pop": (KICK, "....X.......X...", "..x...x...x...x."),
      "pop2": (KICK, "....X.......X...", "x.O.x.O.x.O.x.O."), "pop16": (KICK, "....X.......X..o", "x.Oxx.Oxx.Oxx.Ox")}
def dr(b, kind, fill=None, crash=False, clap=True):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxxx"; h = h[:8] + "........"
    elif fill == "stop": k, s, h = "X...............", NO, NO
    D.set(b, k, s, h)
    if clap and s != NO and fill != "stop": CLAP.bar(b, "R:1 B4:1 R:1 B4:1")                         # 2・4拍の手びょうし
    if crash: D.cym(b, "C2:4")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "始まり":                                     # ひとりで乗ってボタンを押す: キックだけ → 裏のハイハット → 和音
        if i == 0: ding(b)
        dr(b, "kick" if i < 2 else "off" if i < 4 else "pop", clap=i >= 4)
        chords(MEL, b, "x---------------", 62) if i < 4 else None                                       # 最初から和音で空気を作る（前奏が小さすぎないように）
        bass(b, "sub") if i < 2 else bass(b, "off")
        if i >= 4: chords(SQC, b, "..x...x...x...x.", 66); chords(MEL, b, "x---------------", 62)
        if i >= 6: arp(POP, b, "x.x.x.x.x.x.x.x.", up=i % 2 == 0)
        if i == 6: RIS.bar(b, "C4:8")
        if last: swell(b, 2)
    elif n in ("A1", "A2"):                               # つま先でリズム: はずむ旋律、指パッチン、ベースの裏打ち
        put(VERS, b, VM[i % 4] if (n == "A1" or i % 8 < 4) else VM2[i % 4])
        chords(EP, b, ("x.....x.........", "..x.....x.....x.")[i % 2], 62)
        SNAP.bar(b, "R:1 C#5:1 R:1 C#5:1") if n == "A1" else None
        if n == "A2": MAL.bar(b, (f"R:2.5 {N(sorted(voice(ch, 79, 3))[2])}:0.5 {N(sorted(voice(ch, 79, 3))[1])}:0.5 R:0.5", "R:4")[i % 2])
        if n == "A2" and i >= 8: arp(BELL, b, "x...x...x...x...", up=i % 2 == 0)
        bass(b, "off" if n == "A1" else "walk", i); dr(b, "pop" if n == "A1" else "pop2", crash=i == 0)
    elif n in ("B1", "B2"):                               # 肩が勝手にゆれる: 上へのぼる。手びょうしが増える
        put(VERS, b, BM[i])
        chords(MEL, b, "x---------------", 62); chords(EP, b, "x---x---x---x---" if i >= 4 else "x-------x-------", 62)
        bass(b, "off"); dr(b, "pop", fill="roll" if last else None)
        if i == 6: RIS.bar(b, "C4:8")
        if last: swell(b, 2)
    elif n in ("サビ1", "サビ2", "最後のサビ"):            # だれもいないから全力で踊る
        t = 1 if n == "最後のサビ" else 0; j = i % 8
        if j % 2 == 0: (lambda two: [put(HOOKL, b + q, two[q], t) for q in (0, 1)])((HOOK if i < 8 else HOOKB)[j // 2])
        chords(SQC, b, ("..x...x...x...x.", "..x...x...x.x.x.")[i % 2], 66)                              # 裏の和音の刻み
        if i % 4 == 0: chords(MEL, b, "x---------------", 62)
        arp(BELL, b, "x.x.x.x.x.x.x.x.", up=i % 2 == 0)
        arp(POP, b, "..x...x...x...x.", up=i % 2 == 1)
        if i % 4 == 2: chords(MEL, b, "x---------------", 62)
        if j in (1, 5): VOX.bar(b, " ".join(tok(x, t) for x in "R:3 D6:0.25 D6:0.25 B5:0.5".split()))   # 句の終わりの合いの手
        bass(b, "walk", i); dr(b, "pop2" if i < 8 else "pop16", crash=j == 0)
        if i == 0: WSH.bar(b, "C4:2 R:2")
    elif n.startswith("止まる"):                          # ドアがひらく: 「ポーン」で全員止まり、何事もなかったふり → キックだけでそっと再開
        if i == 0: ding(b); D.set(b, NO, NO, NO)
        else: dr(b, "kick", clap=False); bass(b, "sub"); REV.bar(b, "R:1 C5:3")
    elif n == "間奏":                                    # 鏡の前でキメポーズ: ソロのリードと声のかけらの掛け合い
        put(SOLOL, b, SOLO[i % 8])
        if i % 2 == 1: VOX.bar(b, "R:3 G6:0.25 E6:0.25 D6:0.5")
        chords(SQC, b, "..x...x...x...x.", 66); arp(POP, b, "x.x.x.x.x.x.x.x.", up=i % 2 == 0)
        if i % 4 == 0: chords(MEL, b, "x---------------", 62)
        bass(b, "walk", i); dr(b, "pop16" if i >= 8 else "pop2", crash=i % 8 == 0, fill="roll" if last else None)
    elif n == "終わり":                                  # 最上階: 楽器が抜けて、キックが残り、「ポーン」で終わる
        if i < 4: put(VERS, b, VM[i % 4], 1); chords(EP, b, "x.....x.........", 63); bass(b, "off"); dr(b, "pop", crash=i == 0)
        elif i < 6: chords(MEL, b, "x---------------", 63); bass(b, "sub"); dr(b, "off", clap=False)
        elif i == 6: dr(b, "kick", clap=False); bass(b, "sub")
        else: ding(b, 0); D.set(b, "X...............", NO, NO)

S.fade_out = 0
S.desc = ("仮: インスト。明るいエレクトロポップ・122・ト長調（最後のサビは変イ長調）・20 の音源（電子の音が中心）。エレベーターにひとりで踊る。"
          "キックは4つ打ちで単純に、裏のハイハット・2と4拍の手びょうし・ベースの裏打ちで揺らす。ベルの「ポーン」でドアがひらくと、全員ぴたりと止まり、キックだけで再開。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="tight", human=0.2, kick=0.9)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
