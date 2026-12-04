# PO 03「星がひとつ、またひとつ」（仮）One Star, Then Another — インスト。シティポップ × エレクトロの夜。100・ヘ長調（Ⅰ ⇄ ♭Ⅶ）。112小節・約4分30秒。
# 2026-12-04 人間「下書きのままの作り方を真似て曲を作りましょう。コンセプトは綺麗な夜」
#   （同じ日「下書きのままの曲構成が良すぎるんだよな…」「下書きのままの始まり方は良い始まり方だった」）
# 下書きのまま（SC01）からまねた作り方:
#   ・小さな音1つだけで始め、2小節ごとに楽器が加わる（星 → 電子ピアノの右手 → 左手とベース → ドラム）
#   ・物語の役を持つ音（カーソルの点滅 → ここでは「星のまたたき」）: 場面ごとに数が増え、雲で消え、最後はひとつだけ
#   ・主題は電子ピアノの右手が和音ではずむ16分。2つの和音の行き来が土台（下書きのままの Ⅰ ⇄ Ⅲm とはちがう Ⅰ ⇄ ♭Ⅶ）
#   ・Naked のドラム、あと乗りのはねる16分。場面は全部が物語の動作。フックは早めに短く。
# 形: くじ（form_dice.py --skeleton 1219 270 100 --min-chorus 2）。最初の場面（くじでは語り・早口）は、下書きのままの始まり方で「積み上げ」にした。
# 旋律の芯（くじ）: 裏・裏・表の3音（シンコペーション）で同じ高さ。崩し: 芯をさかさまにして戻す・句の最後を次の句の頭に食いこませる・句の長さを 3・3・2。
# 終わり方（くじ）: 始まりと同じ音にもどって終わる（星ひとつ）。
# 似た曲との区別: 下書きのまま（105・ロ長調・E ⇄ G#m・カーソル・テンポを落として終わる）／借りたままの傘（98・変イ長調）／おやすみの手前（98・変ニ長調）。
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("96", "hoshi", "星がひとつ、またひとつ（仮）", "One Star, Then Another", 100, 4, "F", "major", "シティポップ × エレクトロの夜（インスト）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.24
F, E = "Fmaj9", "Ebmaj7#11"
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("雨あがり", 10, "intro", [F, E] * 4 + ["Dbmaj7", "C7sus4"])
scene("窓をあける", 8, "verse", [F, E, "Dm9", "Dbmaj7", F, E, "Bbmaj9", "C7sus4"])
scene("街の灯り", 12, "drop", [F, E] * 2 + ["Dm9", "Dbmaj7", "Bbmaj9", "C7sus4"] + [F, E] * 2)
scene("雲が切れる", 8, "chorus", ["Bbmaj9", "Am7", "Gm9", "Fmaj9/A", "Bbmaj9", "Am7", "Dbmaj7", "C7sus4"])
scene("星のソロ", 4, "solo", [F, E, "Dm9", "C7sus4"])
scene("流れ星", 6, "drop", [F, E, F, E, "Dbmaj7", "C7sus4"])
scene("夜道を歩く", 10, "verse", ["Dm9", "Bbmaj9", "Fmaj9/A", "C7sus4"] * 2 + ["Dbmaj7", "C7sus4"])
scene("口ずさむ", 12, "drop", [F, E, "Dm9", "Dbmaj7"] * 3)
scene("星がふえる", 12, "drop", [F, E] * 2 + ["Dm9", "Dbmaj7", "Bbmaj9", "C7sus4"] + [F, E] * 2)
scene("ふと思い出す", 6, "pre", ["Gm9", "Am7", "Bbmaj9", "Dbmaj7", "Gm9", "C7sus4"])
scene("雲がかかる", 16, "bridge", ["Dm9", "Bbmaj9", "C7sus4", "Am7", "Dm9", "Gm9", "Bbmaj9", "Fmaj9/A", "Dbmaj7", "Gm9", "C7sus4", F, "Dm9", "Bbmaj9", "Dbmaj7", "C7sus4"])
scene("星がひとつ", 6, "outro", [F, E, F, E, F, F])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律（自作。記号: ! 強く ,弱く ' 短く切る _ つなぐ < 遅れてふくらむ）=================
# 主題（電子ピアノの右手の上の音。芯「裏・裏・表で同じ高さ」→ 下りる／さかさまで上る）
MOT = ["R:0.25 C6:0.25' R:0.25 C6:0.25' C6:0.5! A5:0.25 G5:0.25 F5:0.5 R:0.5 E5:0.25 F5:0.25 A5:0.5",
       "R:0.25 Bb5:0.25' R:0.25 Bb5:0.25' Bb5:0.5! D6:0.25 F6:0.25 G6:0.5 R:0.5 A5:0.25 G5:0.25 F5:0.5"]
WIN = ["R:0.75 G5:0.25 A5:0.25 C6:0.5' A5:0.25 G5:0.5 R:0.5 E6:0.5/ D6:0.5",
       "C6:0.75 Bb5:0.25 R:0.5 A5:0.25 G5:0.25 A5:1.5_ R:0.5",
       "R:0.75 E5:0.25 F5:0.25 A5:0.5' E6:0.75 R:0.5 C6:0.25 D6:0.25 A5:0.5",
       "C6:0.5 Bb5:0.25 Ab5:0.25 R:0.25 Eb6:1.75_ R:1",
       "R:0.75 G5:0.25 A5:0.25 C6:0.5' A5:0.25 G5:0.5 R:0.5 G6:0.5/ E6:0.5",
       "D6:0.75 C6:0.25 R:0.5 Bb5:0.25 A5:0.25 G5:0.5 F5:0.25 G5:0.25 R:1",
       "R:0.25 C6:0.25 D6:0.25 F6:0.5' C6:0.75 R:0.5 A5:0.5 D6:0.5 C6:0.5",
       "Bb5:0.75 G5:0.25 F5:0.5 G5:2.5_"]
CH = ["R:0.5 C6:0.25 D6:0.25 F6:0.75! E6:0.25 D6:0.5 C6:0.5 A5:0.5 C6:0.5",
       "R:0.25 B5:0.25/ C6:0.5' G5:0.75 E5:0.25 G5:0.5 R:1.5",
       "R:0.5 Bb5:0.25 C6:0.25 F6:0.75! E6:0.25 D6:0.5 A5:0.5 Bb5:0.5 A5:0.5",
       "G5:0.75 F5:0.25 E5:0.5 C5:0.5 R:0.5 G5:0.25/ A5:0.25 C6:1_",
       "R:0.5 D6:0.25 F6:0.25 A6:0.75! G6:0.25 F6:0.5 D6:0.5 C6:0.5 D6:0.5",
       "R:0.25 E6:0.25/ G6:0.5' E6:0.75 C6:0.25 B5:0.5 R:1.5",
       "R:0.5 Ab5:0.25 Bb5:0.25 Eb6:0.75! C6:0.25 Bb5:0.5 Ab5:0.5 F5:0.5 Eb5:0.5",
       "F5:0.75 G5:0.25 Bb5:0.5 G5:0.5 F5:0.25 D5:0.25 C5:1.5_"]
SOLO = ["R:0.25 C6:0.25' R:0.25 C6:0.25' C6:0.5! F6:0.5 E6:0.5 C6:0.5 A5:1", "R:0.25 Bb5:0.25' R:0.25 Bb5:0.25' Bb5:0.5! G5:0.5 A5:0.5 D6:0.5 F6:1",
        "R:0.25 A5:0.25' R:0.25 A5:0.25' A5:0.5! E6:0.5 D6:0.5 A5:0.5 F5:1", "G5:0.5 Bb5:0.5 D6:0.5 F6:0.5 G6:2_"]
FALL = "F6:1! Eb6:0.25 C6:0.25 Ab5:0.25 F5:0.25 Db5:2"                                        # 流れ星: 一気にすべり落ちる
WALK = ["A4:0.25' A4:0.25' A4:0.25' D5:0.25 F5:0.5 R:0.5 A4:0.25' A4:0.25' A4:0.25' E5:0.25 F5:1",
        "Bb4:0.25' Bb4:0.25' Bb4:0.25' D5:0.25 A5:0.5 R:0.5 D5:0.25' D5:0.25' D5:0.25' F5:0.25 C6:1",
        "C5:0.25' C5:0.25' C5:0.25' F5:0.25 A5:0.5 R:0.5 C5:0.25' C5:0.25' C5:0.25' G5:0.25 A5:1",
        "G5:0.25' G5:0.25' G5:0.25' C6:0.75! R:0.5 Bb5:0.5 G5:0.5 F5:1",
        "A4:0.25' A4:0.25' A4:0.25' D5:0.25 F5:0.5 R:0.5 A4:0.25' A4:0.25' A4:0.25' E5:0.25 F5:1",
        "Bb4:0.25' Bb4:0.25' Bb4:0.25' D5:0.25 A5:0.5 R:0.5 D5:0.25' D5:0.25' D5:0.25' F5:0.25 C6:1",
        "C5:0.25' C5:0.25' C5:0.25' F5:0.25 A5:0.5 R:0.5 C5:0.25' C5:0.25' C5:0.25' G5:0.25 A5:1",
        "G5:0.25' G5:0.25' G5:0.25' D6:0.75! R:0.5 C6:0.5 Bb5:0.5 G5:1",
        "Ab5:0.25' Ab5:0.25' Ab5:0.25' F6:0.75! R:0.5 Eb6:0.5 C6:0.5 Ab5:1", "G5:2 R:2"]
HUM = ["R:0.25 C6:0.25' R:0.25 C6:0.25' C6:0.5! A5:0.25 G5:0.25 E6:0.5/ D6:0.25 C6:0.25 R:0.5 G5:0.25 A5:0.25",
       "Bb5:0.75 G5:0.25 R:0.5 F5:0.25 G5:0.25 A5:1.5_ R:0.25 C6:0.25",
       "R:0.25 D6:0.25' R:0.25 D6:0.25' D6:0.5! F6:0.25 E6:0.25 A6:0.5/ G6:0.25 E6:0.25 R:0.5 D6:0.25 E6:0.25",
       "F6:0.75 Eb6:0.25 R:0.5 C6:0.25 Ab5:0.25 Bb5:1.5_ R:0.5",
       "R:0.25 A5:0.25' R:0.25 A5:0.25' A5:0.5! C6:0.25 E6:0.25 F6:0.5' E6:0.25 C6:0.25 R:0.5 A5:0.25 G5:0.25",
       "G5:0.5 F5:0.25 G5:0.25 R:0.5 D6:0.75/ C6:0.25 A5:1_ R:0.5",
       "R:0.25 F5:0.25' R:0.25 F5:0.25' F5:0.5! E5:0.25 F5:0.25 A5:0.5 C6:0.5 E6:1_",
       "Eb6:0.75 C6:0.25 Ab5:0.5 F5:0.5 R:0.5 Eb5:0.25 F5:0.25 Ab5:1",
       "R:0.25 C6:0.25' R:0.25 C6:0.25' C6:0.5! A5:0.25 G5:0.25 E6:0.5/ D6:0.25 C6:0.25 R:0.5 G5:0.25 A5:0.25",
       "Bb5:0.75 G5:0.25 R:0.5 F5:0.25 G5:0.25 A5:1.5_ R:0.25 C6:0.25",
       "R:0.25 F6:0.25' R:0.25 F6:0.25' F6:0.5! E6:0.25 D6:0.25 A5:0.5' C6:0.25 D6:0.25 R:0.5 E6:0.5",
       "Eb6:0.5 C6:0.25 Bb5:0.25 Ab5:0.5 F5:0.5 Eb5:2_"]
OMOI = ["R:0.25 D6:0.25 F6:0.5' A5:0.75 Bb5:0.25 R:0.5 G5:0.25 A5:0.25 D6:1",
       "R:0.25 E6:0.25 G6:0.5' B5:0.75 C6:0.25 R:0.5 A5:0.25 B5:0.25 E6:1",
       "R:0.25 F6:0.25 A6:0.5' C6:0.75 D6:0.25 R:0.5 Bb5:0.25 C6:0.25 F6:1",
       "R:0.25 Eb6:0.25 F6:0.5' C6:0.75 Bb5:0.25 R:0.5 Ab5:0.25 Bb5:0.25 Eb6:1",
       "R:0.25 D6:0.25 F6:0.5' A5:0.75 Bb5:0.25 R:0.5 F5:0.5 G5:1",
       "F5:0.5 G5:0.25 Bb5:0.25 C6:3_"]
CLOUD = ["R:1 A5:1 F5:1 E5:1", "D5:3 R:1", "R:1 G5:1 F5:1 D5:1", "E5:2 C5:2", "R:1 A5:1 C6:1 D6:1", "Bb5:3 R:1",
         "R:1 D6:1 C6:1 A5:1", "C6:3 R:1", "R:1 Ab5:1 F5:1 Eb5:1", "D5:3 R:1", "R:1 Bb4:1 C5:1 D5:1", "C5:3 R:1",
         "R:1 A5:1 F5:1 D5:1", "D5:2 F5:2", "Eb5:2 F5:2", "G5:3 R:1"]
LAST = ["R:2 C6:2_", "Bb5:4", "R:2 A5:2_", "G5:4<"]


def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s, t=0, oct_=0):
    assert abs(beats(s) - 4) < 1e-3, (tr.role, b, s, beats(s))
    tr.bar(b, " ".join(tok(x, t + 12 * oct_) for x in s.split()))
def soft(s): return " ".join(x if x.startswith("R") or "," in x else x.replace("!", "") + "," for x in s.split())


# ================= 音色 =================
STAR = S.track("星のまたたき（この曲だけの音・矩形波のプラック）", "lead", patch="kfbSquarePluck", volume=0.048, pan=0.3, reverb=0.25, fx=[LP(6000), DL(0.75, 0.22, 0.3)])
EPR = [S.track(f"電子ピアノ（右手・主題）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.06, pan=(0.12, 0.22, 0.3)[i], reverb=0.24, fx=[LP(6200)]) for i in range(3)]
EPE = [S.track(f"電子ピアノ（右手・こだま）{i + 1}", "keys", patch="kfbDxGlassEp", volume=0.04, pan=(-0.3, -0.22, -0.14)[i], reverb=0.28, fx=[LP(6000), {"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.25}]) for i in range(3)]
EPL = [S.track(f"電子ピアノ（左手）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.06, pan=(-0.12, -0.05)[i], reverb=0.2, fx=[LP(3200)]) for i in range(2)]
LEAD = S.track("まるい音のシンセ（主役）", "lead", patch="kfbDreamLead", volume=0.07, pan=0.0, reverb=0.28, fx=[LP(5600), DL(0.75, 0.14, 0.25)])
PAD = [S.track(f"夜のパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.026, pan=(-0.35, 0.35, 0)[i], reverb=0.45, fx=[LP(5000)]) for i in range(3)]
CUT = [S.track(f"16分で切る和音{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.04, pan=(-0.2, 0.2, 0)[i], reverb=0.15, duck=0.25, fx=[LP(5800)]) for i in range(3)]
CHOP = S.track("声のかけら（チョップ・フックに答える）", "lead", patch="kfbChopAh", volume=0.04, pan=-0.15, reverb=0.3, fx=[LP(6000), DL(0.5, 0.12, 0.2)])
BASS = S.track("シンセベース", "bass", patch="surgeBassWarmSquare", volume=0.058, pan=0, fx=[LP(1800)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.09, pan=0)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.045, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.038, -0.15, 0.4)])

SCL = {5, 7, 9, 10, 0, 2, 4, 3}                                                               # ヘ長調＋♭7（変ホ）


def motif(b, k, tr=EPR, shift=0, thin=False):
    """主題の1小節: 上の音（MOT）に、和音の下の2音を同じリズムで重ねる（右手の和音ではずむ）"""
    top = MOT[k % 2].split(); v = sorted(voice(S.chords[b], 62, 3))
    for j, t in enumerate(tr):
        out = []
        for q, x in enumerate(top):
            if x.startswith("R"): out.append(x); continue
            n_, d = x.split(":", 1)
            if thin and j > 0 and q % 3: out.append(f"R:{_re.match(r'[0-9.]+', d)[0]}"); continue
            m_ = midi(n_) + shift if j == 0 else [p for p in v if p < midi(n_) + shift][-j] if len([p for p in v if p < midi(n_) + shift]) >= j else None
            out.append(f"{N(m_)}:{d}" if m_ is not None else f"R:{_re.match(r'[0-9.]+', d)[0]}")
        t.bar(b, " ".join(out))


def lh(b, k=0):
    """左手: 根音と、和音の上の2音（2つの型を交互に）"""
    ch = S.chords[b]; r = low_root(ch, 41); v = sorted(voice(ch, 57, 2))
    EPL[0].bar(b, (f"{N(r)}:1 {N(v[0])}:1 {N(v[1])}:2", f"{N(r)}:1.75 {N(r)}:0.75 {N(v[0])}:0.25 {N(v[1])}:1.25")[k % 2])
    EPL[1].bar(b, (f"R:1 {N(v[1])}:1 R:2", f"R:2.5 {N(v[1])}:1.5")[k % 2])


def star(b, n, soft_=True):
    """星のまたたき: 裏・裏・表の3つを同じ高さで。n＝その小節の星の数（場面ごとに増える）"""
    top = sorted(voice(S.chords[b], 86, 4))[-1]; m = "," if soft_ else ""
    one = f"R:0.25 {N(top)}:0.25'{m} R:0.25 {N(top)}:0.25'{m} {N(top)}:0.5"
    slots = {0: "R:4", 1: f"{one} R:3", 2: f"{one} R:1 {one} R:1", 3: f"{one} {one} R:1 {one}", 4: f"{one} {one} {one} {one}"}
    STAR.bar(b, slots[min(n, 4)])


BLINK = ["R:2.25 X:0.25' R:0.25 X:0.25' X:0.25 X:0.25 X:0.5", "R:0.25 X:0.25' R:0.25 X:0.25' Y:1 R:2",
         "R:0.25 X:0.25' R:0.25 X:0.25' X:0.5 R:0.5 X:0.25 X:0.25 X:0.25 X:0.25 R:1", "X:0.25 R:0.5 X:0.25 R:0.75 X:0.25' R:0.25 X:0.25' X:0.5 R:1"]
def blink(b, k):
    """前奏の星（下書きのままのカーソルの点滅と同じ置き方）: 1小節ごとにちがう刻み。X＝和音のいちばん上、Y＝その上の音"""
    top = sorted(voice(S.chords[b], 82, 4))[-1]; up = next(m for m in range(top + 1, top + 4) if m % 12 in SCL)
    STAR.bar(b, " ".join(x.replace("X:", f"{N(top)}:").replace("Y:", f"{N(up)}:") for x in BLINK[k % 4].split()))
def sbass(b, k):
    r = low_root(S.chords[b], 29); BASS.bar(b, (f"{N(r)}:4", f"{N(r)}:2.5 {N(r)}:0.5 {N(r - 5)}:1", f"{N(r)}:2 {N(r + 7)}:0.25 {N(r + 7)}:0.25 {N(r + 7)}:0.5 R:0.75 {N(r - 1)}:0.25")[k % 3])
def chop_ans(b):
    """声のかけら: 芯（裏・裏・表）を和音の上の音で答える（今の曲の声ネタのチョップのように）"""
    v = sorted(voice(S.chords[b], 76, 4)); a, c = v[-1], v[-2]
    CHOP.bar(b, f"R:2 R:0.25 {N(a)}:0.25' R:0.25 {N(a)}:0.25' {N(c)}:0.5 R:0.25 {N(a + 12 if a + 12 < 88 else a)}:0.25' R:0.5")
def lead(b, s, t=0, o=0): put(LEAD, b, s, t, o)
def cut(b, pat, center=70): chord_tracks(S, CUT, b, pat, center)
def pad(b, center=64, s="x---------------"): chord_tracks(S, PAD, b, s, center)
def sub(b, pat="x---------------"): r = low_root(S.chords[b], 29); SUB.bar(b, grid(pat, lambda i: r))
def bass(b, pat, steps): walk(S, BASS, b, pat, steps, 29, SCL)
BF = (("x--x--x-x--x-x--", "0 0 4 0 2 4 a"), ("x-x--x---x-x--x-", "0 7 6 4 2 a"), ("x--x--x---x--x-x", "0 0 4 2 0 4"), ("x-x--x-x--x---x-", "0 4 2 0 a 0 2"))


# ================= ドラム（Naked・あと乗りのはねる16分）=================
DR = {
    "night": [dict(k="X.......x.x.....", s="....X.....o.X...", h="xXxxxXxxxXxxxXxx"), dict(k="X..x......x.....", s="....X..o....X..o", h="xXxxxXxxxXxxxXxO")],
    "bounce": [dict(k="X.....x...X.....", s="....X..o....X.o.", h="x.X.x.X.x.X.x.X."), dict(k="X.....x...X...x.", s="....X.......X..o", h="x.X.x.X.x.X.x.XO")],
    "funk": [dict(k="X..x....X.x...x.", s="....X..o.o..X..o", h="x.xxx.xxx.xxx.xO"), dict(k="X......xX.x.....", s="....X..o....X.o.", h="x.xxx.xxx.xxx.xx")],
    "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.xO")],
    "run": [dict(k="X...X...X...X...", s="..X...X...X...X.", h="xxxxxxxxxxxxxxxx"), dict(k="X...X...X..xX...", s="..X...X...X..XX.", h="xxxxxxxxxxxxxxxx")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": "C" + NO[1:] if crash_ else NO}
    if crash_: bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "stop": D.set(b, D.K[b][:8] + "........", D.S[b][:8] + "........", D.H[b][:8] + "........")


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "雨あがり":                                   # 下書きのままと同じ置き方: 星の刻みだけ → 右手の主題と左手（3小節め）→ ベース（5小節め）→ ドラム（7小節め）
        blink(b, i)
        if i >= 2: motif(b, i - 2); lh(b, i)
        if i >= 4: sbass(b, i)
        if i >= 6: dr(b, "night", i, crash_=i == 6, fill="short" if last else None); pad(b, 63)
        if i == 5: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "窓をあける":                               # 窓をあける: 2小節の句。主題は間引いて合間に
        lead(b, WIN[i]); lh(b, i); sub(b, "x-------x-------" if i % 2 else "x---------------"); bass(b, *BF[(i + 1) % 4])
        if i % 2 == 1: motif(b, i, thin=True)
        dr(b, "bounce", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
        star(b, 2 if i % 2 == 0 else 0)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("街の灯り", "星がふえる"):                  # ドロップ: 主題を右と左（こだま）で、和音を16分で切る、ベースが跳ねる
        two = n == "星がふえる"
        motif(b, i, shift=12 if two and i >= 8 else 0); motif(b, i + 1, tr=EPE, shift=12)
        cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 70); lh(b, i); bass(b, *BF[i % 4]); sub(b, "X-..X-..X-..X-..")
        dr(b, "funk", i, crash_=i in (0, 4, 8), fill="cresc" if last else "short" if i % 4 == 3 else None)
        star(b, (min(4, 1 + i // 3) if two else 2), soft_=not two)
        if two and i >= 4: lead(b, HUM[i - 4] if i < 10 else (HUM[0], HUM[1])[i - 10], o=0)
        if two and i % 2 == 1: chop_ans(b)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if two and i in (2, 6, 10): FXB.add(b, 0, "kira", 1)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "雲が切れる":                               # サビ: 高い所から下りる旋律。パッドが広がる
        lead(b, CH[i]); pad(b, 64); lh(b, i); bass(b, *BF[i % 4]); sub(b, "x-------x-------")
        cut(b, "x-----x---x-----", 72)
        dr(b, "night", i, crash_=i in (0, 4), fill="cresc" if last else None)
        star(b, 1 if i % 2 == 0 else 2, soft_=True)
    elif n == "星のソロ":                                 # 星のベルが旋律を弾く（星が主役になる4小節）
        put(STAR, b, SOLO[i]); lh(b, i); pad(b, 63); sub(b); dr(b, "half", i, fill="short" if last else None)
    elif n == "流れ星":                                   # ドロップ: 最後に旋律が一気にすべり落ちる
        motif(b, i); cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 70); lh(b, i); bass(b, *BF[i % 4]); sub(b, "X-..X-..X-..X-..")
        if i == 4: lead(b, FALL); FXB.add(b, 1, "down", 2)
        dr(b, "funk", i, crash_=i == 0, fill="stop" if last else None)
        star(b, 3 if i < 4 else 0, soft_=False)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "夜道を歩く":                               # 倍の速さに感じるドラム。同じ音を連打してから跳ぶ
        lead(b, WALK[i]); lh(b, i); bass(b, *BF[(i + 2) % 4]); sub(b, "x-------x-------")
        dr(b, "run" if i < 8 else "bounce", i, crash_=i == 0, fill="cresc" if last else None)
        if i % 2 == 1: star(b, 1)
        if i == 8: FXB.add(b, 0, "riser", 8)
    elif n == "口ずさむ":                                 # 歌のないフック: 句は 3・3・2、句の最後が次の句に食いこむ
        lead(b, HUM[i]); chop_ans(b) if i % 2 == 1 else None; motif(b, i, tr=EPE, shift=12, thin=True); lh(b, i); pad(b, 64); bass(b, *BF[i % 4]); sub(b, "x-------x-------")
        cut(b, "x-----x---x-----" if i % 2 else "x.......x.......", 70)
        dr(b, "bounce", i, crash_=i in (0, 8), fill="cresc" if last else "short" if i in (2, 5) else None)
        star(b, 2)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "ふと思い出す":                             # 新しい旋律、高い所から下りる。ドラムは半分
        lead(b, OMOI[i]); lh(b, i); pad(b, 63); sub(b); bass(b, "x-----------x---", "0 4")
        dr(b, "half", i, fill="stop" if last else None)
    elif n == "雲がかかる":                               # 静かな場面: 星は消える。電子ピアノとパッドだけ、3小節の句
        lead(b, soft(CLOUD[i])); lh(b, i); pad(b, 62); sub(b)
        if i >= 9: motif(b, i, thin=True)                                            # 入りと終わりは右手を残して、急にうすくしない
        if i >= 12: dr(b, "half", i, fill="short" if last else None)
        if i == 13: FXB.add(b, 0, "riser", 8)
    elif n == "星がひとつ":                               # 休みから入ってのばす → 始まりと同じ「星ひとつ」で終わる
        if i < 4:
            lead(b, LAST[i]); lh(b, i); pad(b, 63); motif(b, i, thin=True); sub(b); bass(b, *BF[i % 4]) if i < 2 else None
            dr(b, "night" if i < 2 else "half", i, crash_=i == 0)
            star(b, 2 if i < 2 else 1)
        else:
            star(b, 1, soft_=i == 4)
            if i == 4: pad(b, 63)

FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。シティポップ × エレクトロの夜・100・ヘ長調（Ⅰ ⇄ ♭Ⅶ）。雨あがりの夜、星がひとつずつ出てくる。"
          "下書きのままの作り方をまねた: 小さな音（星のまたたき）だけで始めて楽器が順に加わる・星の音が物語の役を持つ（増える・雲で消える・最後はひとつ）"
          "・電子ピアノの右手の和音ではずむ主題・Naked のドラムのあと乗りの16分。最後は始まりと同じ星ひとつで終わる。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"雨あがり": 1.0, "窓をあける": 0.4, "雲が切れる": 1.4, "星のソロ": 1.3, "雲がかかる": 1.0, "星がひとつ": 1.5}, swing=0.12, feel="laidback", human=0.38)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
