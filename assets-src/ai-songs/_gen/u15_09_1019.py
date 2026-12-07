# U15-09「1130_1019（仮）」— 2026-12-08 人間「次」（15曲の9曲め）。インスト。
# 元: 打ち込み（耳コピ）11/30 10:19（1本目）。76.6 BPM・ロ長調・ギター6小節。B3 を鳴らしながら A#3→B3 と何度もハンマリングし、ときどき高い A#4 を強く、
#   低い E2・G#2・D#2 を親指で。和音は C → Bmaj7 → Bmaj7 → Bsus4 → G#m7 → F#7（半音上の C から主和音に落ちる ♭Ⅱ → Ⅰ）。
#   同じ楽譜から 11/30 に「ハンドドリップ」（SC06・ネオソウル・77・ホ長調・形のくじ 種 1019）を作った。今回は重ならないように、
#   ジャンルはレゲエ（ワンドロップ）× ダブ（これまでの全曲で初めて）、調はト長調、形のくじは別の種、物語・旋律も別にした。
# 決まり（15曲で学んだこと）: 元の形（主音を鳴らしながらの半音下からのハンマリング・♭Ⅱ → Ⅰ）を土台にする。旋律・場面・音はこの曲のために書いた。
# レゲエの決まり（2026-12-08 に調べた: ワンドロップ＝1拍めを空けて3拍めにキックとリム／ギターのスカとオルガンのバブルが裏拍／
#   ベースは低く前に・旋律がある・1拍めを抜いたり先取りしたり／ダブ＝スプリングの響き・ディレイを投げる・フィルターでこもらせる・休みも場面）。
#   ステッパーズ（4分のキック）・ロッカーズ（8分のキック）は盛り上げに使う。
# 形: くじ（form_dice.py --skeleton 101923 265 76 --min-chorus 2）。始まり＝曲のいちばん静かな場面から／終わり＝最後の音で、後奏なしに終わる。
#   場面: 新しい歌 10 → A 8 → B 12 → サビ 12 → ソロ 12 → 止まる 1 → A 8 → 早口 6 → 歌なしのフック 4 → 別の和音のサビ 11。
#   旋律の芯（くじ）: 跳び下りてから、階段で戻る（7度下・2度上・2度上）。崩し: 調の外の音を強い拍に置いて半音ですべりこむ／句を 5・3 小節に／芯を1拍ずらして入る。
# 物語: 午前10時19分、ふつうのアパート。となりの部屋から、同じギターのフレーズ（G を鳴らしながら F#→G のハンマリング）が何度も聞こえる。
#   はじめは途中で止まる → こちらの部屋でレゲエが鳴りだす → となりも合わせて弾きはじめる → ダブ（ドラムとベースだけ、こだまが飛ぶ）→ となりのギターのソロ →
#   フックでもう少しでひける → 最後のサビの最後に、フレーズが最後までひけて、満足して弾くのをやめる（後奏なし）。
# この曲だけの音: となりのフレーズが、はじめは途中で止まり、少しずつ先までつながって、最後の2小節でやっと最後までひける。
# 楽器: クリーンのエレキ（Gretsch・コーラスなし）＝となりのギター（主旋律）とスカ、ドローバーオルガン＝バブルと A・B・早口の旋律、
#   エレピ、指弾きのベース（bnb の録音）、ドラム（naked・リムはクロススティックの録音）。オーケストラの楽器・アコーディオン・クラップは使わない。
from kp10_lib import *
from vp25_lib import midi
import os as _os, sys as _sys
VOCAL = False

S = Song("99", "u15-1019", "1130_1019（仮）", "10:19", 76, 4, "G", "major", "レゲエ（ワンドロップ）× ダブ（インスト・人間の打ち込みの形から）")
S.kit = "naked"; S.flags = "--bass bnb --guitar gretsch " + S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.2
G, GS, EM, D7, AB, C, D, BM, AM, DS = "Gmaj7", "Gsus4", "Em7", "D7", "Abmaj7", "Cmaj7", "D", "Bm7", "Am7", "D7sus4"
SCN = [("となりの練習", "intro", [G, GS, GS, G, GS, EM, EM, AB, G, DS]),
       ("A1", "verse", [G, C, G, C, EM, AM, AB, D7]),
       ("B", "pre", [EM, BM, C, G, EM, BM, C, G, AM, BM, C, DS]),
       ("サビ", "chorus", [C, D, BM, EM, C, D, BM, EM, AM, AB, G, D7]),
       ("ダブ", "solo", [G, G, EM, EM] * 3),
       ("止まる", "bridge", [AB]),
       ("A2", "verse", [G, C, G, C, EM, AM, AB, D7]),
       ("早口", "pre", [C, D, EM, C, D, EM]),
       ("もう少しでひける", "drop", [G, GS, EM, D7]),
       ("別の和音のサビ", "chorus", [AM, BM, C] * 3 + [AB, G])]
for n, k, chs in SCN: S.scene(n, len(chs), k, chs)
S.plain_scenes = tuple(n for n, *_ in SCN)
SCL = {7, 9, 11, 0, 2, 4, 6}
D_ = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
SPR = lambda mix, size=1.0: {"type": "spring", "mix": mix, "size": size}
def chk(name, bars):
    for k, s in enumerate(bars):
        t = sum(float(x.split(":")[1].rstrip("!")) for x in s.split())
        assert abs(t - 4) < 1e-6, (name, k, t, s)
    return bars

# ================= 旋律 =================
# となりのフレーズ（元の打ち込みの形: 主音を鳴らしながら、半音下から 0.125 拍でハンマリング。ときどき高い F#4 を強く）
H1 = "R:0.5 F#3:0.125 G3:0.875 F#4:0.5! R:0.5 F#3:0.125 G3:0.625 B3:0.25 D4:0.5"
H2 = "C4:0.75 B3:0.25 R:0.5 F#3:0.125 G3:0.875 R:0.5 A3:0.5 C4:0.5"
H3 = "R:0.5 F#3:0.125 G3:0.875 F#4:0.5! E4:0.5 D4:0.5 B3:0.5 D4:0.5"
H4 = "F#4:1.5 E4:0.25 D4:0.25 F#3:0.125 G3:1.875"
H2X = "C4:0.75 B3:0.25 R:0.5 F#3:0.125 G3:0.375 R:2"                      # 1回め: 2小節めの途中で止まる
H3X = "R:0.5 F#3:0.125 G3:0.875 F#4:0.5! R:2"                              # 2回め: 3小節めの途中で止まる
H4X = "F#4:1.5 E4:0.25 D4:0.25 F#3:0.125 G3:0.375 R:1.5"                   # フック: 最後の音をのばせずに止まる
chk("フレーズ", [H1, H2, H3, H4, H2X, H3X, H4X])
# A（オルガン）: 1小節の短い句をたたみかける。芯＝7度跳び下りて2度・2度で戻る（D5→E4→F#4→G4）。5・6小節めは芯を1拍ずらす。
#   7小節めは調の外の A#（=B♭）を強い拍に置き、次の小節の A へ半音ですべりこむ
A1 = chk("A1", ["R:0.5 D5:0.5 E4:0.5 F#4:0.5 G4:1 R:1", "R:0.5 E5:0.5 F#4:0.5 G4:0.5 A4:1 R:1",
                "R:0.5 D5:0.5 E4:0.5 F#4:0.5 G4:0.5 B4:0.5 R:1", "R:0.5 E5:0.5 F#4:0.5 G4:0.5 A4:0.5 C5:0.5 R:1",
                "R:1.5 G5:0.5 A4:0.5 B4:1.5", "R:1.5 A5:0.5 B4:0.5 C5:1.5", "R:1 A#4:2! R:1", "A4:3 R:1"])
# A2: 同じ音を連打してから跳ぶ
A2 = chk("A2", ["R:0.5 B4:0.5 B4:0.5 B4:0.5 E5:1! D5:1", "R:0.5 C5:0.5 C5:0.5 C5:0.5 G5:1! E5:1",
                "R:0.5 B4:0.5 B4:0.5 B4:0.5 F#5:1! D5:1", "R:0.5 C5:0.5 C5:0.5 C5:0.5 A5:1! G5:1"] + A1[4:])
# B（オルガン）: 休みから入って最後をのばす。句の長さは 5 → 3 → 4 小節
BB = chk("B", ["R:1 B4:0.5 C5:0.5 D5:1 E5:1", "F#5:1.5 E5:0.5 D5:2", "R:1 E5:0.5 F#5:0.5 G5:1 E5:1", "D5:2 B4:1 G4:1", "B4:4",
               "R:1 E5:1 F#4:0.5 G4:0.5 A4:1", "B4:2.5 C5:0.5 B4:1", "A4:1 G4:3",
               "R:1 C5:0.5 D5:0.5 E5:1 F#5:1", "R:0.5 A5:1! B4:0.5 C#5:0.5 D5:1.5", "E5:1 D5:1 C5:1 B4:1", "A4:3.5 R:0.5"])
# サビ（となりのギター）: 高い音から下りてくる。10小節めは調の外の E♭（=D#）を強い拍に置いて D へすべりこむ
SA = chk("サビ", ["R:0.5 B5:1! A5:0.5 G5:0.5 E5:1.5", "F#5:1 E5:0.5 D5:0.5 A4:2", "R:0.5 D5:0.5 E4:0.5 F#4:0.5 G4:0.5 A4:0.5 B4:1", "G4:3 R:1",
                  "R:0.5 C6:1! B5:0.5 A5:0.5 G5:1.5", "A5:1 F#5:0.5 E5:0.5 D5:2", "R:0.5 F#5:0.5 G4:0.5 A4:0.5 B4:1 D5:1", "E5:3 R:1",
                  "R:0.5 E5:0.5 E5:0.5 E5:0.5 G5:1 E5:1", "D#5:1.5! D5:0.5 C5:1 R:1", "B4:3 R:1", "A4:2 R:2"])
# ダブの後半: となりのギターのソロ（ハンマリングの手ぐせ・16分の分散和音でかけ上がる）
SOLO = chk("ソロ", ["R:0.5 F#4:0.125 G4:0.375 B4:0.5 D5:0.5 F#5:1! E5:0.5 D5:0.5", "B4:1.5 A4:0.5 G4:1 R:1",
                    "R:0.5 D5:0.125 E5:0.375 G5:0.5 E5:0.5 D5:0.5 B4:0.5 G4:1", "A4:0.5 B4:0.5 G4:1 E4:2",
                    "R:0.25 D4:0.25 G4:0.25 B4:0.25 D5:0.25 F#5:0.25 A5:0.5! G5:1 F#5:0.5 D5:0.5", "E5:0.5 D5:0.5 B4:1 F#4:0.125 G4:1.875",
                    "R:0.5 B4:0.5 B4:0.5 B4:0.5 E5:1! D5:0.5 B4:0.5", "D5:0.125 E5:1.875 R:2"])
# 早口（オルガン）: 3小節の句 × 2
QK = chk("早口", ["R:0.5 E5:0.25 D5:0.25 C5:0.25 B4:0.25 C5:0.5 E5:0.5 G5:0.5 E5:0.5 D5:0.5",
                  "F#5:0.25 E5:0.25 D5:0.25 A4:0.25 D5:0.5 F#5:0.5 A5:0.5! F#5:0.5 E5:0.5 D5:0.5", "E5:2 B4:1 R:1",
                  "R:0.5 G5:0.25 F#5:0.25 E5:0.25 D5:0.25 E5:0.5 G5:0.5 B5:0.5 G5:0.5 E5:0.5",
                  "F#5:0.25 E5:0.25 D5:0.25 C#5:0.25 D5:0.5 F#5:0.5 A5:0.5 F#5:0.5 E5:0.5 D5:0.5", "G5:2 E5:1 R:1"])
# 別の和音のサビ（となりのギター）: 3小節の句 × 3。最後の2小節で、となりのフレーズが最後までひける
SB = chk("別の和音のサビ", ["R:0.5 G5:1! F#5:0.5 E5:0.5 C5:1.5", "D5:1 F#5:0.5 E5:0.5 D5:2", "R:0.5 E5:0.5 E5:0.5 G5:1.5 E5:1",
                            "R:0.5 A5:1! G5:0.5 E5:0.5 C5:1.5", "D5:1 F#5:0.5 A5:0.5 F#5:2", "R:0.5 G5:0.5 G5:0.5 B5:1.5! A5:1",
                            "R:0.5 C6:1! B5:0.5 A5:0.5 E5:1.5", "F#5:1 A5:0.5 G5:0.5 F#5:2", "E5:1 D5:1 E5:1 G5:1"])

# ================= 楽器 =================
GSPEC = lambda v, pn, rv: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.4, "bright": -0.15, "reverb": rv}
NEI = S.track("となりのギター（主旋律・クリーン）", "guitar", mono=True, fx=[SPR(0.12), DL(0.75, 0.12, 0.28)], **GSPEC(0.15, 0.22, 0.2))
NEI0 = S.track("となりのギター（前奏・壁ごし）", "guitar", mono=True, fx=[LP(3800), SPR(0.16), DL(0.75, 0.14, 0.3)], **GSPEC(0.3, 0.3, 0.24))   # v6: 前奏だけ別の線で大きく（パートの大きさの倍率は2倍までのため）
EP0 = [S.track(f"エレピ（前奏）{i + 1}", "keys", volume=0.085, pan=(0.15, 0.25, 0.05)[i], reverb=0.26, fx=[LP(3200)]) for i in range(3)]
SK = [S.track(f"スカのギター{i + 1}", "guitar", fx=[HP(250), LP(4500), SPR(0.14)], **{**GSPEC(0.06, (0.45, 0.55, 0.35)[i], 0.14), "sustain": 0.9, "bright": 0.05}) for i in range(3)]
SKD = S.track("スカのこだま（ダブのディレイを投げる）", "guitar", fx=[HP(400), LP(2600), DL(0.75, 0.6, 0.55)], **{**GSPEC(0.05, -0.3, 0.3), "sustain": 0.9})
ORG = [S.track(f"オルガンのバブル{i + 1}", "drawbarOrgan", volume=0.045, pan=(-0.4, -0.25, -0.5)[i], reverb=0.15, fx=[LP(3800)]) for i in range(3)]
OLD = S.track("オルガン（旋律）", "drawbarOrgan", volume=0.085, mono=True, pan=-0.12, reverb=0.22, fx=[{"type": "rotary", "rate": 0.8}, LP(4200), DL(0.75, 0.1, 0.2)])
EP = [S.track(f"エレピ{i + 1}", "keys", volume=0.04, pan=(0.15, 0.25, 0.05)[i], reverb=0.22, fx=[LP(3600)]) for i in range(3)]
BASS = S.track("指弾きのベース（太く前に）", "bass", volume=0.24, pan=0, duck=0.05, fx=[{"type": "eq", "low": 2.5, "mid": 1.0, "midHz": 700, "high": -3}, LP(1400)])
RIM = S.track("リム（クロススティック）", "keys", patch="kawaiiFx", volume=0.05, pan=0.08, reverb=0.2, modulate=False, fx=[LP(5000), SPR(0.22)])
RIMD = S.track("リムのこだま（ダブ）", "keys", patch="kawaiiFx", volume=0.015, pan=-0.2, reverb=0.3, modulate=False, fx=[HP(500), LP(5000), DL(0.75, 0.55, 0.5), SPR(0.3)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる）", 0.035, 0.1, 0.34), FXT("効果音2（きらめき）", 0.03, -0.15, 0.34)])

def tone(ch, deg):
    """和音の中の音（ベース用）: 1・2・3・5・6・7・8"""
    q = ch.split("|")[0]; minor = "m" in q.replace("maj", "") and not q.startswith("D7")
    third = 3 if minor else (5 if "sus4" in q else 4)
    sev = 11 if "maj7" in q else (10 if "7" in q else 9)
    return {"1": 0, "2": 2, "3": third, "5": 7, "6": 9, "7": sev, "8": 12}[deg]
BP = {"drop": [(2, 2, "1"), (4, 1, "1"), (6, 2, "5"), (8, 4, "8"), (12, 2, "7"), (14, 2, "5")],       # 1拍めを抜いて、3拍めでオクターブ上
      "walk": [(0, 3, "1"), (3, 1, "1"), (4, 2, "3"), (6, 2, "5"), (8, 2, "6"), (10, 2, "5"), (12, 3, "3"), (15, 1, "2")],
      "space": [(0, 6, "1"), (8, 3, "5"), (11, 1, "5"), (12, 4, "8")],
      "step": [(0, 2, "1"), (2, 2, "1"), (4, 2, "5"), (6, 2, "8"), (8, 2, "1"), (10, 2, "3"), (12, 2, "5"), (14, 2, "7")],
      "dub": [(0, 8, "1"), (10, 2, "5"), (12, 4, "1")],
      "lean": [(0, 3, "1"), (6, 2, "3"), (8, 3, "5"), (12, 2, "6"), (14, 2, "8")]}                     # 最後の8分で次の和音へ先取りする気持ち
def bass(b, kind):
    ch = S.chords[b]; r = low_root(ch, 31); out = []; pos = 0
    for st, L, dg in BP[kind]:
        if st > pos: out.append(f"R:{(st - pos) / 4:g}")
        out.append(f"{N(r + tone(ch, dg))}:{L / 4:g}"); pos = st + L
    if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
    BASS.bar(b, " ".join(out))
def skank(b, pat="....x-......x-..", center=62): chord_tracks(S, SK, b, pat, center)
def bubble(b, k=0):
    """オルガンのバブル: 下の2音は裏の8分、上の1音は16分の裏で「ぽこ」と（短すぎないように 1マス半）"""
    v = sorted(voice(S.chords[b], 58, 3))
    for j, t in enumerate(ORG):
        pat = "..x-..x-..x-..x-" if j < 2 else ("...x...x...x...x" if k % 2 == 0 else ".x.x...x.x.x...x")
        t.bar(b, grid(pat, lambda i, j=j: v[j] + (12 if j == 2 else 0)))
def ep(b, pat="x---------------", center=64): chord_tracks(S, EP, b, pat, center)
def rim(b, pat="........x......."):
    out = []; pos = 0
    for i, c in enumerate(pat):
        if c in "xX":
            if i > pos: out.append(f"R:{(i - pos) / 4:g}")
            out.append("D#5:0.25" + ("!" if c == "X" else "")); pos = i + 1
    if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
    RIM.bar(b, " ".join(out))
def throw_rim(b, at=2.0): RIMD.bar(b, f"R:{at:g} D#5:0.25 R:{4 - at - 0.25:g}")
def throw_skank(b, at=1.0):
    v = sorted(voice(S.chords[b], 64, 3)); SKD.bar(b, f"R:{at:g} {N(v[1])}:0.5 R:{4 - at - 0.5:g}")
def drums(b, kind, i, fill=None, crash_=False):
    """ワンドロップ（1拍めを空けて3拍めにキックとリム）・ステッパーズ（4分のキック）・ロッカーズ（8分のキック）"""
    H8 = "x.x.x.x.x.x.x.x."; H16 = "x.xxx.x.x.xxx.x."
    if kind == "drop": D_.set(b, "........X.......", NO, H8 if i % 4 != 3 else H16); rim(b, "........X.......")
    elif kind == "drop2": D_.set(b, "........X.......", "........x.......", H16 if i % 2 else H8); rim(b, "....x...X.......")        # B: 3拍めはスネアも重ねて少し強く
    elif kind == "step": D_.set(b, "X...x...X...x...", "........X.......", "x.x.x.x.x.x.x.x."); rim(b, "....x.......x...")
    elif kind == "rock": D_.set(b, "X.x.x.x.X.x.x.x.", "........X.......", "..x...x...x...x."); rim(b, "....x.......x..x")
    elif kind == "dub": D_.set(b, "........X.......", NO, "x...x...x...x..." if i % 2 == 0 else "x.....x...x....."); rim(b, "........X.......")
    elif kind == "hat": D_.set(b, NO, NO, "x...x...x...x...")
    if fill == "drag": D_.over(b, s="            x.xX")
    if fill == "roll": D_.over(b, s="        x.x.xxXX"); D_.tom(b, "R:2 A3:0.25 A3:0.25 F3:0.5! D3:1")
    if crash_: D_.cym(b, "C2:4")

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "となりの練習":                                 # いちばん静かな場面: となりのフレーズが2回止まる。エレピとスカのこだまが少しずつ。3回めの前でこちらのリムとベースが入る
        NEI0.bar(b, [H1, H2X, "R:4", H1, H2, H3X, "R:4", "R:4", H1, H2][i])
        if i in (1, 5): throw_skank(b, 3.0)
        chord_tracks(S, EP0, b, "x---------------" if i != 8 else "x-------x-------", 62)            # v3: こちらの部屋のエレピは最初から（前奏が小さすぎた）
        if i in (2, 6): throw_rim(b, 2.0)
        if i == 7: FXB.add(b, 0, "kira", 2)                  # ♭Ⅱ の和音（A♭）をエレピで1回
        if i >= 8: rim(b); bass(b, "space"); D_.set(b, NO, NO, "x...x...x...x..."); skank(b)
    elif kd == "verse":                                     # A: ワンドロップ。オルガンが旋律、スカとバブル、ベースは1拍めを抜く
        OLD.bar(b, (A1 if n == "A1" else A2)[i]); skank(b); bubble(b, i); bass(b, "drop" if i % 4 != 3 else "lean")
        drums(b, "drop", i, fill="drag" if i % 4 == 3 else None, crash_=i == 0)
        if n == "A2": ep(b, "x-------x-------", 64)
        if i == 3: throw_skank(b, 3.0)
        if last: throw_rim(b, 3.0)
    elif n == "B":                                          # B: スネアも重ねたワンドロップ。ベースが歩きはじめ、エレピがのびる
        OLD.bar(b, BB[i]); skank(b, "....x-......x-.." if i < 8 else "....x-..x...x-.."); bubble(b, i); ep(b, "x---------------", 64)
        bass(b, "walk" if i % 2 == 0 else "drop"); drums(b, "drop2", i, fill="roll" if last else ("drag" if i in (4, 7) else None))
        if i in (4, 7): throw_rim(b, 2.0)
        if last: FXB.add(b, 0, "riser", 4)
    elif kd == "chorus":                                    # サビ: となりのギターが旋律。ステッパーズ（4分のキック）、別の和音のサビはロッカーズ（8分のキック）
        sb = n == "別の和音のサビ"
        if sb and i >= 9: NEI.bar(b, H4 if i == 10 else "R:1 F#3:0.125 G3:0.875 F#4:0.5! E4:0.5 D4:0.5 B3:0.5 D4:0.5")        # 最後の2小節: フレーズが最後までひける
        else: NEI.bar(b, (SB if sb else SA)[i])
        skank(b, "....x-..x-..x-.." if i % 2 else "....x-......x-.."); bubble(b, i + 1); ep(b, "x-------x-------", 65)
        bass(b, "step" if not sb else ("lean" if i % 3 == 2 else "step"))
        if sb and last: D_.set(b, "X...............", NO, "x..............."); rim(b, "X..............."); BASS.bar(b, N(low_root(G, 31)) + ":2 R:2")
        else: drums(b, "rock" if sb else "step", i, fill="roll" if (i % 4 == 3 and not (sb and i >= 8)) else None, crash_=i % 4 == 0)
        if i % 4 == 1: throw_skank(b, 3.0)
        if i == 0: FXB.add(b, 0, "kira", 2)
    elif n == "ダブ":                                       # ダブ: 前半はドラムとベースだけ（リムとスカのこだまを投げる）、後半はとなりのギターのソロ。音の種類を減らすだけで、大きさは下げない
        bass(b, "dub" if i < 4 else ("drop" if i % 2 else "space")); drums(b, "dub", i, fill="drag" if i in (3, 7) else ("roll" if last else None))
        if i < 4: throw_rim(b, (2.0, 3.5, 2.0, 1.5)[i]); throw_skank(b, (1.0, 3.0, 1.0, 3.0)[i]) if i % 2 == 0 else None
        else: NEI.bar(b, SOLO[i - 4]); skank(b); (bubble(b, i) if i >= 8 else None)
    elif n == "止まる":                                     # 止まる: 全員休み。♭Ⅱ の和音を1回だけ鳴らして、こだまだけ残る
        ep(b, "x---------------", 63); throw_skank(b, 0.0); throw_rim(b, 0.5)
    elif n == "早口":                                       # 早口: オルガンの16分。ステッパーズ
        OLD.bar(b, QK[i]); skank(b, "....x-..x-..x-.."); bubble(b, i); bass(b, "step" if i % 3 != 2 else "lean")
        drums(b, "step", i, fill="drag" if i % 3 == 2 else None, crash_=i == 0)
    elif n == "もう少しでひける":                            # 歌なしのフック: 全員でとなりのフレーズ。でも最後の音をのばせずに止まる
        NEI.bar(b, [H1, H2, H3, H4X][i]); skank(b); bubble(b, i); bass(b, "drop"); ep(b, "x-------x-------", 64)
        drums(b, "drop2", i, crash_=i == 0, fill="roll" if last else None)
        if last: throw_skank(b, 2.5); FXB.add(b, 0, "riser", 4)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。レゲエ（ワンドロップ）× ダブ（76・ト長調）。人間の打ち込み（11/30 10:19（1本目）。主音を鳴らしながら半音下からハンマリングするギター・♭Ⅱ→Ⅰ）を土台にした曲。"
          "午前10時19分のアパート。となりの部屋のギターの練習が、はじめは途中で止まり、少しずつつながって、最後のサビの最後でやっと最後までひける（後奏なし）。"
          "ダブの場面ではドラムとベースだけになり、リムとスカのこだまが飛ぶ。形はくじ（種 101923）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(_sys.argv[1], S, False, "clear", gains={}, swing=0.14, feel="laidback", human=0.35)
from vt3x_lib import load, save, scene_gain
# v2: v1（7.95）は 前奏の最初の4秒が本体より -13.7dB・仕上げが静かな場面（となりの練習・ダブ・止まる）を持ち上げて次で下ろす段差・
#   音割れ 53 か所（スカのギターの頭とリムが重なる2拍め・4拍め）→ 静かな場面はパートの音量で大きくし、スカとリムを下げる
scene_gain(_sys.argv[1], S, {"となりの練習": 1.6, "ダブ": 1.3, "止まる": 1.5})
# v5: v4（8.06）は 前奏の最初の4秒が本体より -13.2dB・サビが A より +1.2dB → となりのギターとエレピだけを前奏でさらに上げ、サビで強まるパートを上げる
scene_gain(_sys.argv[1], S, {"サビ": 1.15, "別の和音のサビ": 1.18}, only=lambda p: p["role"].startswith(("となりのギター", "指弾きのベース", "キック", "スネア", "スカのギター", "エレピ")))
js = load(_sys.argv[1])
# v3: v2 は ダブの2小節め（リムのこだま）と早口の2小節め（オルガンの高い音）で、仕上げの天井が -1.6〜-1.9dB 音を押し下げていた。音割れも 44 点
#   → リムのこだまを半分に、オルガンの旋律と強い音を下げ、スカ・リムの高い所を少し切り、ハイハットを下げる
MIXDB = {"スカのギター": -2.5, "リム（": -1.5, "オルガン（旋律）": -1.5, "ハイハット": -2.0, "キック": -1.0}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    if p_["role"].startswith("スネア"): p_.setdefault("fx", []).append(SPR(0.16))          # ダブ: スネアにスプリングの響き
    # v4: v3 は 仕上げの天井が 0.5 秒ごとに -0.7〜-2.0dB 上下し（間の多いレゲエで、キック・リム・スカの頭だけがとがっていた）、音割れも 51 点
    #   → 頭のとがった パート（キック・スネア・リム・スカ）と ベースに、速いコンプレッサーをかけて頭をそろえる
    if any(p_["role"].startswith(k) for k in ("キック", "スネア", "リム", "スカのギター")):
        p_.setdefault("fx", []).insert(0, {"type": "compressor", "threshold": -20, "ratio": 3, "attack": 0.003, "release": 0.12})
    if p_["role"].startswith("指弾きのベース"): p_.setdefault("fx", []).insert(0, {"type": "compressor", "threshold": -18, "ratio": 3, "attack": 0.01, "release": 0.15})
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "popLeadClear"]
save(_sys.argv[1], js)
