# KF 01「虹の階段かけ上がれ」（仮）Run Up the Rainbow Stairs — インスト。明るい Kawaii future bass。180・変ホ長調（最後のドロップはホ長調）。約4分10秒。
# 2026-12-04 人間「音源20個使ってkawaiiFuturebaseでテンポ180で明るく、音の交互の刻みから始まる曲を。あとたららんみたいな音を入れて流れも作るようにして。」
#   同日「ソフトのチャンネル数増やしたら？」→ 15 チャンネルをこえる曲も1回で書き出せるようにした（src/audio/midi-export.ts の channelGroups）。この曲は 20 音源を1回で書く。
# 物語: 雨がやんで、しずくが左右から落ちる → 水たまりに虹が映る → 1段目に足をかける → 虹の階段をかけ上がる → 雲の上で休む
#   → てっぺんで空がひらける（半音上）→ 虹が消えて、晴れ空。
# この曲だけのもの: 「交互の刻み」＝左のプラック（DX）と右のプラック（はじく音）が16分で1音ずつ交互に鳴る、雨上がりのしずく。曲の始まり・ドロップ・終わりに戻ってくる。
#   「たららん」＝FM のベルの「タ・ラ・ラーン」（2つの短い音と、のばす1音）。句の終わりと場面のつなぎ目に置いて、次の場面へ流れを渡す。
#   （気に入ってもらった「ピロピロピーン」（kfbSquarePluck の16分の駆け上がり）とは、音色も形も変える）
# 和音: 定番の進行は使わない。明るい変ホ長調の中に、横にずれるロ長調の和音（Bmaj7）を1か所ずつ入れる（虹の色が変わる所）。
# 20 の音源: 主役のうねるリード・交互の刻み（DX のプラック／はじくプラック）・たららん（FM ベル）・ぽわんの和音・ふくらむスーパーソウ・ガラスの電子ピアノ
#   ・トイピアノ・グロッケン・声のかけら・ぽこっと答える音（ブープ）・母音の合唱・きらめくパッド・サブベース・ゆれるベース・電子ドラム
#   ・ライザー・逆回しのふくらみ・逆回しのシンバル・かわいい効果音（衝撃・手びょうし）。
# 学び（2026-12-03〜04）を最初から: 旋律は lead（C3〜C7）／役割名に「リード」「旋律」を入れない／前奏は楽器で大きさを作る／場面の中で鳴りを急に切らさない
#   ／kfbSupersawWide はサビの点数を下げた（EP01・WF01）ので使わない。
from kp10_lib import *
import os as _os, random, re as _re
VOCAL = False

S = Song("92", "niji", "虹の階段かけ上がれ（仮）", "Run Up the Rainbow Stairs", 180, 4, "Eb", "major", "明るい Kawaii future bass（インスト）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
    return "/".join(one(c) if k == 0 else NAMES[(PCX[c] + n) % 12] for k, c in enumerate(ch.split("/")))

IN = ["Ebmaj9", "Abmaj9", "Ebmaj9", "Bmaj7"]                                                   # 始まり: しずく（4小節目でロ長調へ横ずれ）
VA = ["Ebmaj9", "Dbmaj7", "Cm9", "Abmaj7/Bb"]                                                   # A
VB = ["Fm9", "Gm7", "Abmaj9", "Bmaj7", "Fm9", "Gm7", "Abmaj9", "Bb7sus4"]                       # B（4小節目で横ずれ）
DR_ = ["Abmaj9", "Bb6", "Gm7", "Cm9", "Fm9", "Gm7", "Abmaj7", "Bmaj7#11"]                       # ドロップ（最後で横ずれ）
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("始まり", 16, "intro", IN * 4)
scene("A1", 16, "verse", VA * 4)
scene("B1", 8, "pre", VB)
scene("ドロップ1", 24, "drop", DR_ * 3)
scene("つなぎ", 8, "drop", IN * 2)
scene("A2", 16, "verse", VA * 4)
scene("B2", 8, "pre", VB)
scene("ドロップ2", 24, "drop", DR_ * 3)
scene("間", 16, "bridge", ["Ebmaj9", "Ebmaj9", "Cm9", "Cm9", "Abmaj9", "Abmaj9", "Bmaj7", "Bb7sus4"] * 2)
scene("ため", 4, "break", ["Bb7sus4", "Bb7sus4", "C7sus4", "C7sus4"])
scene("最後のドロップ", 32, "drop", [tp(c, 1) for c in DR_ * 4])
scene("終わり", 12, "outro", [tp(c, 1) for c in IN * 2] + ["Emaj9", "Amaj9", "Emaj9", "Emaj9"])
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律（自作。1つの句＝2小節）=================
HOOK = [["Bb5:0.5 C6:0.5 Eb6:0.75 F6:0.25 G6:1! R:0.5 F6:0.5", "Eb6:0.5 C6:0.5 Bb5:1 R:1 G5:0.5 Bb5:0.5"],     # 跳ねて上がる
        ["C6:0.5 Eb6:0.5 F6:0.75 G6:0.25 Bb6:1! R:0.5 Ab6:0.5", "G6:0.5 F6:0.5 Eb6:1.5 R:1.5"],
        ["Ab6:0.75 G6:0.25 F6:0.5 Eb6:0.5 F6:1! R:0.5 Eb6:0.5", "D6:0.5 Eb6:0.5 F6:1 R:0.5 Bb5:0.5 C6:1"],
        ["Eb6:0.5 F6:0.5 G6:0.5 Ab6:0.5 Bb6:1! R:0.5 G6:0.5", "F#6:2! R:2"]]                                   # 最後は横ずれの和音の上で F#
HOOKV = [["Bb5:0.75 C6:0.25 Eb6:0.5 F6:0.5 G6:1.5! F6:0.5", "Eb6:0.75 C6:0.75 Bb5:0.5 R:1 G5:0.25 Bb5:0.75"],    # 2回目の8小節: 同じ形をリズムだけ変える
         ["C6:0.25 Eb6:0.25 F6:0.5 G6:1 Bb6:1.5! Ab6:0.5", "G6:0.75 F6:0.25 Eb6:2 R:1"],
         ["Ab6:0.5 G6:0.5 F6:0.25 Eb6:0.25 F6:1.5! Eb6:1", "D6:0.25 Eb6:0.25 F6:1.5 R:0.5 Bb5:0.75 C6:0.75"],
         ["Eb6:0.25 F6:0.25 G6:0.5 Ab6:0.5 Bb6:1.5! G6:1", "F#6:3! R:1"]]
VM = [["G5:1 F5:0.5 Eb5:0.5 Bb4:1 R:1", "C5:0.5 Eb5:0.5 F5:1 Ab5:1 R:1"],                                       # A（ゆったり、句の終わりを空ける）
      ["G5:0.5 Ab5:0.5 Bb5:1 G5:0.5 Eb5:0.5 R:1", "F5:1.5 Eb5:0.5 D5:1 R:1"],
      ["G5:1 F5:0.5 Eb5:0.5 Bb4:1 R:1", "C5:0.5 Eb5:0.5 F5:1 Bb5:1 R:1"],
      ["C6:1 Bb5:0.5 G5:0.5 Ab5:1 G5:1", "F5:2 R:2"]]
BM = ["C5:0.5 Eb5:0.5 F5:0.5 Ab5:0.5 G5:1 R:1", "D5:0.5 F5:0.5 G5:0.5 Bb5:0.5 A5:1 R:1", "Eb5:0.5 G5:0.5 Ab5:0.5 C6:0.5 Bb5:1 R:1",
      "D#5:0.5 F#5:0.5 A#5:0.5 B5:0.5 C#6:1 R:1",                                                                # B: 短い句を重ねて上がる
      "F5:0.5 Ab5:0.5 C6:0.5 Eb6:0.5 Db6:1 R:1", "G5:0.5 Bb5:0.5 D6:0.5 F6:0.5 Eb6:1 R:1", "Ab5:0.5 C6:0.5 Eb6:0.5 G6:0.5 F6:1.5 R:0.5", "R:4"]


def tok(x, t=0, k=1):
    if x.startswith("R"): return f"R:{float(x.split(':')[1]) * k:g}"
    n_, d = x.split(":", 1); acc = "!" if d.endswith("!") else ""
    return f"{N(midi(n_) + t)}:{float(d.rstrip('!')) * k:g}{acc}"


def mel(tr, b, two, t=0, k=1):
    for j, s in enumerate(two):
        assert abs(sum(float(x.split(":")[1].rstrip("!")) for x in s.split()) - 4) < 1e-6, s
        tr.bar(b + j * k, " ".join(tok(x, t, k) for x in s.split()))


# ================= 音色（20 の音源）=================
LEAD = S.track("主役のうねる音（ウォブルの笛）", "lead", patch="kfbWobbleLead", volume=0.075, pan=0.0, reverb=0.22, fx=[LP(6200), DL(0.75, 0.12, 0.22)])
ALTL = S.track("交互の刻み・左（DX のプラック）", "lead", patch="kfbDxPluck", volume=0.04, pan=-0.45, reverb=0.2, fx=[LP(6500)])
ALTR = S.track("交互の刻み・右（はじくプラック）", "lead", patch="kfbSnapPluck", volume=0.04, pan=0.45, reverb=0.2, fx=[LP(6500)])
TRR = S.track("たららん（FM のベル）", "lead", patch="kfbFmBellPluck", volume=0.045, pan=0.15, reverb=0.35, fx=[LP(7000), DL(0.75, 0.2, 0.28), {"type": "plate", "mix": 0.12}])
POW = [S.track(f"ぽわんの和音{i + 1}", "keys", patch="kfbPowanChord", volume=0.03, pan=0, reverb=0.25, duck=0.35, fx=[LP(6500)]) for i in range(4)]
SAW = [S.track(f"ふくらむスーパーソウ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.018, pan=0, reverb=0.3, duck=0.3, fx=[LP(5500)]) for i in range(3)]
EP = [S.track(f"ガラスの電子ピアノ{i + 1}", "keys", patch="kfbGlassEp", volume=0.032, pan=-0.08, reverb=0.28, fx=[LP(5000), {"type": "plate", "mix": 0.08}]) for i in range(4)]
TOY = S.track("トイピアノ（答え）", "lead", patch="kfbOdinToyPiano", volume=0.03, pan=0.3, reverb=0.3, fx=[LP(6500)])
GLO = S.track("グロッケン（虹の粒）", "lead", patch="kfbGlocken", volume=0.022, pan=-0.3, reverb=0.4, fx=[LP(7000), DL(0.5, 0.15, 0.2)])
CHOP = S.track("声のかけら", "lead", patch="kfbChopAh", volume=0.045, pan=0.2, reverb=0.2, fx=[DL(0.5, 0.12, 0.2)])
BOOP = S.track("ぽこっと答える音（ブープ）", "lead", patch="kfbBoops", volume=0.035, pan=-0.2, reverb=0.2)
CHO = [S.track(f"母音の合唱{i + 1}", "pad", patch="kfbVowelChoir", volume=0.02, pan=0, reverb=0.5, fx=[LP(5000)]) for i in range(3)]
SPK = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.018, pan=0, reverb=0.5, duck=0.25, fx=[LP(6000)]) for i in range(3)]
SUB = S.track("サブベース（低い正弦波）", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.3)
WOB = S.track("ゆれるベース", "bass", patch="kfbOdinWobbleBass", volume=0.03, pan=0, duck=0.2, fx=[LP(1700)])
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.035, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
CYM = S.track("シンバルの効果音（逆回し）", "guitar", patch="cymbalFx", volume=0.05, pan=0, modulate=False)
KFX = S.track("かわいい効果音（衝撃・手びょうし）", "guitar", patch="kawaiiFx", volume=0.04, pan=0, reverb=0.25, modulate=False)


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def broot(ch, lo=28):
    if "/" in ch: pc = PCX[ch.split("/")[1]]; return lo + ((pc - lo) % 12)
    return low_root(ch, lo)


def alt(b, pat="xxxxxxxxxxxxxxxx", k=0, center=72):
    """交互の刻み: 16分のマスの偶数を左（低い方の音）、奇数を右（高い方の音）が1音ずつ鳴らす。pat の . は休み"""
    v = sorted(voice(S.chords[b], center, 4)); L_, R_ = [], []
    for i, c in enumerate(pat):
        on = c in "xX"; side = (i % 2 == 0)
        note = v[(i // 2 + k) % 2] if side else v[2 + (i // 2 + k) % 2]
        (L_ if side else R_).append((on, note))
    def line(seq, offset):
        out = [] if not offset else ["R:0.25"]
        for on, nt in seq: out += [f"{N(nt)}:0.25" if on else "R:0.25", "R:0.25"]
        return " ".join(out[:16])
    ALTL.bar(b, line(L_, False)); ALTR.bar(b, line(R_, True))


def tararan(b, at=3.0, up=True, hi=84):
    """たららん: 和音の音で「タ・ラ・ラーン」（16分・16分・のばす）。at 拍めから"""
    v = sorted({m for m in voice(S.chords[b], 76, 4)}); seq = [m + 12 if m < 70 else m for m in v][:3]
    seq = sorted(seq) if up else sorted(seq, reverse=True); seq = [min(m, hi) for m in seq]
    L = 4 - at - 0.5
    TRR.bar(b, (f"R:{at:g} " if at else "") + f"{N(seq[0])}:0.25 {N(seq[1])}:0.25 {N(seq[2])}:{L:g}")


def arp(tr, b, pat, center=80, up=True):
    v = sorted(voice(S.chords[b], center, 4)); seq = v + v[::-1][1:-1] if up else v[::-1] + v[1:-1]
    it = iter(seq * 8); tr.bar(b, grid(pat, lambda i: next(it)))


def swell(b, beats=2): CYM.bar(b, f"R:{4 - beats:g} C4:{beats:g}")


def bass(b, kind, i=0):
    ch = S.chords[b]; r = broot(ch); nx = broot(S.chords[min(b + 1, S.nb - 1)])
    ps = nx + 1 if nx < r else nx - 1 if nx > r else r + 7
    P = {"long": f"{N(r)}:3 {N(ps)}:1",
         "verse": (f"{N(r)}:1.5! R:0.5 {N(r)}:0.5 {N(r + 12)}:0.5 {N(r + 7)}:1", f"{N(r)}:2! R:0.5 {N(r + 7)}:0.5 {N(ps)}:1")[i % 2],
         "drop": (f"{N(r)}:0.75! {N(r)}:0.25 R:0.5 {N(r + 12)}:0.5 {N(r)}:0.75! R:0.25 {N(r + 7)}:0.5 {N(r + 12)}:0.5",
                  f"{N(r)}:1! R:0.5 {N(r)}:0.5 {N(r + 10)}:0.5 {N(r + 12)}:0.5 R:0.5 {N(ps)}:0.5")[i % 2],
         "kime": f"{N(r)}:0.75! {N(r)}:0.75! {N(r)}:0.5! R:1 {N(r + 12)}:0.5! {N(ps)}:0.5"}[kind]
    SUB.bar(b, P)


# ================= ドラム（電子ドラム。X 強い・x ふつう・o ゴースト・O 開いたハイハット）=================
DR = {
    "four": ("X...X...X...X...", "....X.......X...", "..O...O...O...O."),
    "half": ("X.........X.....", "........X.......", "x.x.x.x.x.x.x.x."),
    "half2": ("X.....X...X.....", "........X...o...", "x.x.x.x.x.x.xOx."),
    "bounce": ("X..X......X.....", "....X.......X..o", "x.xxx.x.x.xxx.x."),
    "bounce2": ("X.......X.X.....", "....X..o....X...", "x.x.x.xOx.x.x.x."),
    "light": ("X.......X.......", "........x.......", "x...x...x...x..."),
    "kime": ("X..X..X.....X...", "X..X..X.....X...", "................"),
}
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxxxXXXXXXXX"[8:]; h = h[:8] + "." * 8
    elif fill == "tom": s = s[:12] + "...."; h = h[:12] + "...."; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.25 D3:0.25!")
    elif fill == "stop": k, s, h = k[:12] + "....", s[:12] + "....", h[:12] + "...."
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")
    elif kind == "kime": D.cym(b, "C2:0.75! C2:0.75! C2:2.5!")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "始まり":                                     # しずくが左右から落ちる: 交互の刻みだけで始まり、1つずつ音が増える
        alt(b, ("xxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxx")[0 if i < 4 else 1], k=i)                              # 最初から16分の交互の刻み（前奏が小さすぎないように）
        if i % 4 == 3: tararan(b)                                                                      # 4小節ごとに「たららん」
        chords(SPK, b, "x---------------", 66); chords(EP, b, "x-------x-------" if i >= 4 else "x---------------", 62)
        if i >= 8: arp(GLO, b, "x...x...x...x...", up=i % 2 == 0); bass(b, "long")
        if i >= 12: dr(b, "light" if i < 14 else "half", fill="roll" if last else None)
        if i == 14: RIS.bar(b, "C4:8")
        if last: swell(b, 2)
    elif n in ("A1", "A2"):                               # 水たまりに虹: ゆったりした旋律、句のすきまにトイピアノと「たららん」
        if i % 2 == 0: mel(LEAD, b, VM[(i // 2) % 4])
        chords(EP, b, ("x-----x---x-----", "x-------x-x-----", "x-----x-----x---", "x---------x-x---")[i % 4], 62)
        if i % 4 == 1: TOY.bar(b, f"R:3 {N(sorted(voice(ch, 79, 3))[2])}:0.5 {N(sorted(voice(ch, 79, 3))[1])}:0.5")
        if i % 4 == 3: tararan(b, at=2.5)
        if n == "A2": alt(b, "x...x...x...x...", k=i)                                                   # 2回目は、しずくが遠くで鳴りつづける
        bass(b, "verse", i); dr(b, "half" if i % 2 == 0 else "half2", fill="tom" if i % 8 == 7 else None, crash=i == 0)
    elif n in ("B1", "B2"):                               # 1段目に足をかける: 短い句を重ねて上がる。最後は休符で止める
        LEAD.bar(b, " ".join(tok(x) for x in BM[i].split())) if not last else None
        if not last:
            chords(CHO, b, "x---------------", 62); chords(EP, b, "x---x---x---x---" if i >= 4 else "x-------x-------", 62)
            bass(b, "long"); dr(b, "bounce2" if i >= 4 else "light", fill="roll" if i == 6 else None)
            if i % 2 == 1: BOOP.bar(b, f"R:2.5 {N(sorted(voice(ch, 76, 3))[0])}:0.5 R:1")
            if i == 5: RIS.bar(b, "C4:8")
        else:
            chords(POW, b, "x-------........", 66); D.set(b, "X...............", NO, NO); tararan(b, at=0.5); swell(b, 2)
    elif n.startswith("ドロップ") or n == "最後のドロップ":   # 虹の階段をかけ上がる: ぽわんの和音・声のかけら・交互の刻みが戻る
        t = 1 if n == "最後のドロップ" else 0; j = i % 8
        kime = j == 7 and i % 16 == 15
        HK_ = HOOK if (i // 8) % 2 == 0 else HOOKV
        if j % 2 == 0: mel(LEAD, b, HK_[j // 2], t=t)
        if j in (1, 5): tararan(b, at=2.0)                                                              # 句のすきまで「たららん」がかけ上がる
        if j == 3: CHOP.bar(b, " ".join(tok(x, t) for x in "Bb5:0.25 Bb5:0.25 R:0.25 C6:0.25 Eb6:0.5 C6:0.5 R:2".split()))
        chords(POW, b, ("x--x--x---x-x---", "x-----x---x---x-")[i % 2] if not kime else "x..x..x.....x---", 66)
        if i % 4 == 0: chords(SAW, b, "x---------------", 64)
        if i >= 8: alt(b, "xxxxxxxxxxxxxxxx", k=i, center=79)
        if n != "ドロップ1" or i >= 8: arp(GLO, b, "x.x.x.x.x.x.x.x.", up=i % 2 == 0)
        if kime: bass(b, "kime"); dr(b, "kime")
        else:
            bass(b, "drop", i); WOB.bar(b, f"R:0.5 {N(broot(ch) + 12)}:0.5! R:0.5 {N(broot(ch) + 12)}:0.5 R:0.5 {N(broot(ch) + 19)}:0.5 {N(broot(ch) + 12)}:1")
            dr(b, ("bounce", "bounce2")[i % 2] if n != "ドロップ1" else ("half", "half2")[i % 2], fill="tom" if j == 7 and not last else "stop" if last else None, crash=j == 0)
        if j == 0: KFX.bar(b, "G5:1 R:3")                                                               # 頭の衝撃
        if i == L - 2 and n != "最後のドロップ": swell(b, 2)
    elif n == "つなぎ":                                   # しずくと、ぽこっと答える音だけ（ドロップの余韻から次の A へ）
        alt(b, "xxxxxxxxxxxxxxxx", k=i); BOOP.bar(b, f"R:1 {N(sorted(voice(ch, 76, 3))[0])}:0.5 R:1 {N(sorted(voice(ch, 76, 3))[1])}:0.5 R:1")
        chords(SPK, b, "x---------------", 66); bass(b, "long"); dr(b, "four", crash=i == 0, fill="roll" if last else None)
        if i % 4 == 3: tararan(b)
    elif n == "間":                                      # 雲の上で休む: 刻みがゆっくりになり、オルゴールのようなトイピアノとパッド
        alt(b, "x...x...x...x..." if i < 8 else "x.x.x.x.x.x.x.x.", k=i)
        chords(SPK, b, "x---------------", 66); chords(CHO, b, "x---------------", 60); bass(b, "long")                  # 鳴りを切らさない
        if i % 4 == 0: TOY.bar(b, " ".join(f"{N(v)}:0.5" for v in (sorted(voice(ch, 79, 4)) * 2)[:8]))
        if i % 4 == 2: mel(LEAD, b, VM[(i // 4) % 4], t=12) if i < 12 else None
        if i % 4 == 3: tararan(b, up=False)
        if i >= 12: D.set(b, "X.......X.......", NO, "x.x.x.x.x.x.x.x." if i >= 14 else "x...x...x...x...")
    elif n == "ため":                                    # ためて、スネアが細かく、最後の1拍は止まる
        chords(SPK, b, "x---------------", 66); bass(b, "long"); alt(b, "xxxxxxxxxxxxxxxx" if i >= 2 else "x.x.x.x.x.x.x.x.", k=i)
        D.set(b, "X.......X.......", ("....x.......x...", "..x...x...x...x.", "x.x.x.x.x.x.x.x.", "xxxxxxxxXXXX....")[i], NO)
        if i == 0: RIS.bar(b, "C4:8")
        if i == 3: swell(b, 1); REV.bar(b, "C5:3 R:1")
    elif n == "終わり":                                  # 虹が消えて晴れ空: 交互の刻みが1つずつ抜け、最後は「たららん」で上がって終わる
        if i < 8:
            alt(b, ("xxxxxxxxxxxxxxxx", "x.x.x.x.x.x.x.x.", "x...x...x...x...", "x.......x.......")[i // 2], k=i)
            chords(SPK, b, "x---------------", 67) if i % 2 == 0 else None
            if i < 4: mel(LEAD, b, VM[i // 2], t=1) if i % 2 == 0 else None; bass(b, "long"); dr(b, "light" if i < 2 else "half")
            if i % 4 == 3: tararan(b)
        elif i == 8: chords(EP, b, "x---------------", 64); chords(SPK, b, "x---------------", 67); bass(b, "long")
        elif i == 9: tararan(b, at=0, up=True); chords(SPK, b, "x---------------", 67)
        elif i == 10: TRR.bar(b, f"{N(midi('G#5'))}:0.25 {N(midi('B5'))}:0.25 {N(midi('E6'))}:3.5")             # 最後の「たららん」
        elif i == 11: GLO.bar(b, f"{N(midi('E6'))}:4")

S.fade_out = 0
S.desc = ("仮: インスト。明るい Kawaii future bass・180・変ホ長調（最後のドロップはホ長調）・20 の音源。雨上がりの虹の階段をかけ上がる。"
          "左右のプラックが16分で1音ずつ交互に鳴る「交互の刻み」で始まり、FM のベルの「たららん」が句の終わりと場面のつなぎ目で流れを渡す。"
          "明るい長調に、横にずれるロ長調の和音が1か所ずつ。最後は刻みが1つずつ抜けて、たららんで上がって終わる。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="tight", human=0.25, kick=0.85)
import json as _jj; _js = _jj.load(open(sys.argv[1])); _js["rit"] = {"bar": S.nb - 3, "bars": 3, "to": 0.8}
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
