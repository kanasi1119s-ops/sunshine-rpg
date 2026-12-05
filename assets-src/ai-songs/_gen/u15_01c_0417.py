# U15-01「0417（仮）」作り直し（2回目）— 2026-12-05
# 人間: 1回目の作り直し（ポストロック・ニ長調・鉄琴など）は「原曲のジャンルと違いすぎるし、使ってる楽器も変えすぎ」。
#   → ジャンルは元と同じ「歌ものロック・104・ロ短調」、楽器も元と同じ「主役のシンセ（modernLead）・歪みギター・ベース・ドラム」。
#   ピアノとうすい広がりは「少しだけ足してよい」（目立たない程度）。旋律は「元の形を土台に作り直す」。
# 旋律: 元の打ち込み（user15/打ち込み_0417）の形を土台に、1オクターブ上で作り直した。
#   A  … 元の「F#→D の連打」「C#-D のゆれ」「F#-G-F# の山」を残し、リズムをそろえて後半で A5 まで広げる
#   B  … 元の「下りていく線」を3回の上がる階段にし、最後に元の特徴「A#（B♭）→ A への大きな跳び」
#   サビ… 元の「G-F#-F#-E ／ C# のばし → A へ跳ぶ」を頭に、B5・C#6 まで上げる。7小節めだけ Cmaj7 で色を変える
#   落ち… 元の 73〜78小節の「16分で刻む言葉のような線」を残す
#   サビ3の終わり… 元の 67〜68小節の「いちばん高い所」を C#6 で
# 形: 前奏（ギターとベースだけ→3小節めで全員、5小節めから主役がサビの後半）→ A1 → B1 → サビ1 → 間奏（c4: 前半は KFB のドロップ）→ A2 → B2 → サビ2
#     → 落ち（ピアノ・分散和音・16分の線）→ 登る → サビ3 → 終わり（最初の動機に戻り、全員で鳴らしきる）
# ミックスダウン: mixdown.py --json で測って gainDb で上げ下げ（2026-12-05 の決まり）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = False

S = Song("99", "u15-0417c", "0417（仮）", "0417", 104, 4, "B", "minor", "歌ものロック（インスト・人間の打ち込みの形から作り直し）")
S.kit = "crocell-punch"; S.flags = "--bass finger --ref-tone glossy-jrock " + S.flags   # c7: ドラムは TRiDENT の音（crocell-punch・部屋の響きなし）
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.55

VA = ["Bm9", "Gmaj7", "Dmaj7/F#", "Em9", "Bm", "Gmaj7", "A7", "F#7"]
VB = ["Bm9", "Gmaj7", "Dmaj7/F#", "Em9", "Bm", "Gmaj7", "A6", "A7sus4"]
PRE = ["Gmaj7", "A", "Bm7", "Bm7/A", "Gmaj7", "A6", "F#7sus4", "F#7"]
CHO = ["Gmaj7", "A6", "F#m7", "Bm9", "Em9", "F#7sus4", "Cmaj7", "F#7", "Gmaj7", "A6", "F#m7", "Bm9", "Em9", "F#7sus4", "Gmaj7", "Bm"]
CH = {"前奏": CHO[4:8] * 2, "A1": VA + VB, "B1": PRE, "サビ1": CHO, "間奏": CHO[4:8] + CHO[0:4], "A2": VB, "B2": PRE, "サビ2": CHO,
      "落ち": ["Bm", "Bm/A", "Gmaj7", "Gm6", "Bm", "F#/A#", "Gmaj7", "Gm6"], "登る": ["Em9", "F#m7", "Gmaj7", "A7sus4"], "サビ3": CHO,
      "終わり": ["Gmaj7", "A6", "Bm9", "Bm9", "Gmaj7", "Bm"]}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "落ち": "bridge", "登る": "build", "サビ3": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {11, 1, 2, 4, 6, 7, 9, 10}

# ================= 旋律（元の形を土台に作り直した）=================
M_V1 = ["F#5:0.5 D5:0.75 D5:0.75 R:0.5 D5:0.5 E5:0.5 F#5:0.5",              # 元7: F#→D の連打
        "G5:0.75 F#5:0.25 E5:0.5 A4:0.5 D5:0.5 C#5:0.5 D5:0.5 C#5:0.5",       # 元8: G-F#-E、低い A から C#-D のゆれ
        "C#5:0.25 D5:0.25 C#5:0.5 B4:0.5 R:0.5 B4:0.5 B4:0.5 D5:0.5 C#5:0.5",  # 元9
        "C#5:0.25 D5:0.75 C#5:0.5 D5:1.5 R:0.5 F#5:0.5",                       # 元10
        "F#5:0.5 D5:0.5 D5:1 R:0.5 B4:0.5 D5:0.5 F#5:0.5",
        "A5:0.75 G5:0.25 F#5:0.5 D5:1 R:0.5 E5:0.5 F#5:0.5",                   # 元12 の山を A5 まで広げる
        "G5:0.5 F#5:0.5 E5:0.5 C#5:1 R:0.5 C#5:0.5 D5:0.5",
        "E5:1 C#5:0.5 A#4:0.5 F#4:2"]
M_V2 = M_V1[:3] + ["C#5:0.25 D5:0.75 C#5:0.5 D5:1 E5:0.5 F#5:0.5 A5:0.5",
                   "B5:1 A5:0.5 F#5:0.5 D5:1 R:0.5 C#5:0.5",
                   "D5:0.5 B4:0.5 G5:1.5 F#5:0.5 E5:0.5 D5:0.5",
                   "E5:0.75 F#5:0.25 E5:0.5 C#5:1.5 R:0.5 B4:0.25 C#5:0.25",
                   "D5:1.5 C#5:0.5 B4:1 A4:1"]
M_PRE = ["B4:0.75 A4:0.25 B4:0.5 D5:0.5 B4:1 A4:1",
         "C#5:0.75 B4:0.25 C#5:0.5 E5:0.5 C#5:1 A4:1",
         "D5:0.75 C#5:0.25 D5:0.5 F#5:0.5 D5:1 B4:1",
         "B4:2.5 R:0.5 D5:0.5 D5:0.5",
         "D5:0.25 C#5:0.75 B4:0.5 B4:0.25 C#5:0.5 A4:0.5 F#5:0.75 R:0.5",     # 元27
         "E5:0.5 C#5:0.5 A4:0.5 C#5:0.5 E5:0.5 F#5:0.5 G5:0.5 A5:0.5",
         "B5:1.5 A5:0.5 F#5:1 E5:1",
         "C#5:0.5 E5:0.5 A#4:0.5 C#5:0.25 A#4:0.25 A5:1.5! F#5:0.5"]           # 元28: A#（B♭）→ A への跳び
M_CHO = ["G5:0.75! F#5:0.5 F#5:0.5 E5:0.75 R:0.5 E5:0.5 E5:0.5",            # 元29: G-F#-F#-E
         "F#5:0.25 D5:0.5 C#5:0.75 C#5:1.5 R:0.25 A5:0.75!",                    # 元30: C# のばし → A へ跳ぶ
         "A5:0.75 G5:0.25 F#5:0.5 E5:0.5 F#5:1.5 A5:0.5",
         "B5:1.5 A5:0.5 F#5:1 D5:0.5 E5:0.5",
         "G5:0.75! F#5:0.5 F#5:0.5 E5:0.75 R:0.5 E5:0.5 G5:0.5",
         "B5:0.25 A5:0.5 F#5:0.75 E5:1.5 R:0.25 C#6:0.75!",
         "B5:1 G5:0.5 E5:0.5 G5:0.75 F#5:0.25 E5:1",                           # Cmaj7 で色を変える
         "F#5:0.5 E5:0.5 C#5:0.5 A#4:0.5 C#5:2"]
M_CHO2 = M_CHO[:4] + [M_CHO[4], "B5:0.25 A5:0.5 F#5:0.75 E5:1.5 R:0.25 A5:0.75", "G5:0.75 F#5:0.25 E5:0.5 D5:0.5 C#5:1 E5:1", "D5:1 C#5:0.5 A#4:0.5 B4:2"]
M_CHO3_END = ["R:1 G5:0.5 C#6:0.25! B5:0.75 A5:0.5 F#5:1", "B5:2.5 R:1.5"]       # 元67〜68: いちばん高い所
M_OCHI = ["D5:0.25 C#5:0.5 C#5:0.25 B4:0.25 A#4:0.25 B4:0.75 A4:0.75 F#5:0.5 A4:0.25 B4:0.25",   # 元73〜78: 16分で刻む線
          "B4:0.25 A4:0.75 F#5:0.5 F#5:0.5 F#5:0.25 E5:0.75 F#5:0.5 A4:0.25 B4:0.25",
          "R:3 F#5:0.25 R:0.25 A4:0.25 B4:0.25",
          "D5:0.25 A#4:1 A4:0.25 R:2 C#5:0.25 D5:0.25",
          "R:0.25 C#5:0.75 B4:0.25 A#4:0.25 B4:0.75 A4:0.75 F#5:0.5 A4:0.25 D5:0.25",
          "C#5:0.25 C#5:0.75 F#5:0.25 E5:0.25 F#5:0.5 F#5:0.25 A#4:0.75 B4:0.25 E5:0.25 C#5:0.25 D5:0.25",
          "D5:0.5 R:2.5 E5:0.5 A4:0.25 B4:0.25",
          "A#4:0.25 C#5:2 R:0.5 A5:0.25 R:0.25 A5:0.75"]
M_NOBORU = ["G5:0.25 R:0.5 D5:0.5 D5:0.25 R:0.25 E5:0.5 R:0.5 E5:0.75 E5:0.5",   # 元81〜84
            "F#5:0.25 D5:0.5 C#5:0.5 C#5:0.5 C#5:1.25 A5:1",
            "G5:0.25 R:0.5 D5:0.5 R:0.5 E5:1.5 F#5:0.75",
            "D5:1.5 B4:1.5 A5:0.25 F#5:0.5 A5:0.25"]
MEL = {"前奏": ["R:4"] * 4 + M_CHO[4:8], "A1": M_V1 + M_V2, "B1": M_PRE, "サビ1": M_CHO + M_CHO2, "間奏": ["R:4"] * 4 + M_CHO[0:4],
       "A2": M_V2, "B2": M_PRE, "サビ2": M_CHO + M_CHO2, "落ち": M_OCHI, "登る": M_NOBORU, "サビ3": M_CHO + M_CHO2[:6] + M_CHO3_END,
       "終わり": ["F#5:0.5 D5:0.75 D5:0.75 R:2", "R:4", "F#5:0.5 D5:0.75 D5:2.75", "R:4", "R:4", "B5:3! R:1"]}

# ================= 楽器（元と同じ4種＋目立たないピアノと広がり）=================
LEAD = S.track("主役（モダンな音）", "lead", patch="modernLead", volume=0.085, pan=0.0, reverb=0.22,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.6}, {"type": "pingpong", "beats": 0.75, "mix": 0.12, "feedback": 0.22}])
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.3})
# c7（人間「ギターの音参考のに変えよう」「参考の11のやつに変えよう」）: ギターの見本の11番（kfb_05_dusk と同じ。guitarTone electro-rock・ampGate 0.5・コーラスなし）
GSP = lambda v, pn: {"volume": v, "pan": pn, "guitarTone": "electro-rock", "ampGate": 0.5, "chorus": 0, "humanPitch": 0, "noScoop": True, "powerChord": False, "sustain": 3.0, "release": 0.9, "gainDb": -13}   # 11番は大きく鳴るので -13dB から（c7 は -10 で音割れ 12 点）
GL = [S.track(f"Lギター{i + 1}弦め", "distGuitar", **GSP(0.1, -0.62)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "distGuitar", **GSP(0.095, 0.62)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 4170), G2.Strummer(GR, S, 4180)
# c8: 静かな場面の分散和音は、同じ11番で歪みを浅く（見本の曲 kfb_05 と同じ。むき出しの深い歪みで点が下がる）
GQ = [S.track(f"Rギター（静か）{i + 1}弦め", "distGuitar", **{**GSP(0.015, 0.55), "ampDrive": 0.2, "release": 0.3, "gainDb": 0}) for i in range(6)]
SQ = G2.Strummer(GQ, S, 4190)
for _st in (SL, SR): _st.gap = 0.0
# c3（人間「刻みを入れてもっとシンセに緩急とかメロディを強く」）: ブリッジミュートの刻み（ミュートはやわらかめ light）を左右に
# c9: 刻みだけは c5 までの音のまま（11番で刻むと、A メロの点が 7.68 → 7.34 に下がった。刻みを戻すと 7.63）
GSP_OLD = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k != "guitarTone"}, "sustain": 3.0, "release": 0.9}
GML = [S.track(f"Lギター（刻み）{i + 1}", "distGuitar", **{**GSP_OLD(0.12, -0.7), "palmMute": "light"}) for i in range(3)]
GMR = [S.track(f"Rギター（刻み）{i + 1}", "distGuitar", **{**GSP_OLD(0.115, 0.7), "palmMute": "light"}) for i in range(3)]
LEAD2 = S.track("主役の下支え（1オクターブ下）", "lead", patch="modernLead", volume=0.07, pan=0.0, reverb=0.16,
                fx=[{"type": "filter", "kind": "lowpass", "freq": 3200, "q": 0.6}])
# c4（人間「0417にkawaii Future bassの要素を入れましょう」）: ロックの骨組みはそのまま、KFB の音を4つ重ねる
#   ① KFB の和音（スーパーソウ・キックでうねる duck）を、サビで16分の切り刻み（KFB のお決まりのリズム）に
#   ② 矩形波のプラックが和音を16分で駆け上がる「ピロピロピーン」（前奏・Bの最後の止まる所・サビの切れ目・終わり）
#   ③ 声のようなチョップ（kfbChopAh）が主役に答える
#   ④ 間奏を KFB のドロップに: ギターが抜けて、和音のうねりとチョップとハーフタイムのドラム
from cc4_lib import rack_supersaw, DUCK
FBC = [S.track(f"KFB の和音（切り刻み）{i + 1}", "lead", patch="kfbSupersaw", volume=0.02, pan=0.0, reverb=0.16, duck=DUCK, fx=rack_supersaw(200, 4300)) for i in range(3)]
PLK = S.track("矩形波のプラック（ピロピロピーン）", "lead", patch="kfbSquarePluck", volume=0.05, pan=0.25, reverb=0.2,
              fx=[{"type": "filter", "kind": "lowpass", "freq": 5600, "q": 0.6}, {"type": "pingpong", "beats": 0.75, "mix": 0.3, "feedback": 0.38}])
CHOP = S.track("声のようなチョップ", "lead", patch="kfbChopAh", volume=0.05, pan=-0.2, reverb=0.3, fx=[{"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.6}, {"type": "pingpong", "beats": 0.5, "mix": 0.2, "feedback": 0.25}])
TFX = S.track("つなぎの効果音（KFB）", "pad", patch="kfbTransitionFx", volume=0.03, pan=0.0, reverb=0.3)
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.045, pan=0.0, reverb=0.35) for i in range(3)]
PNL = S.track("ピアノ（左手）", "piano", volume=0.045, pan=0.0, reverb=0.35)
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="kfbShimmerPad", volume=0.014, pan=0.0, reverb=0.4, fx=[{"type": "filter", "kind": "lowpass", "freq": 4500, "q": 0.6}]) for i in range(3)]
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.024, pan=0, reverb=0.3)

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
TRI = [None]
def shapes(b):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))); return lo, TRI[0]
def gtr(b, pl, pr=None, left=True, right=True):
    lo, hi = shapes(b)
    if left: SL.bar(b, pl, lo)
    if right: SR.bar(b, pr or pl, hi)
def garp(b, pat, quiet=False):
    c = simple(S.chords[b]); sh = G2.open_shape(c) or G2.low_shape(c, with_third=True); (SQ if quiet else SR).arp(b, pat, sh)
RNG = _rnd.Random(4171)
def chug(b, pat_l, pat_r=None):
    """刻み: 低い2〜3本だけ。左右で少しずらした型にして、壁にならないようにする"""
    sh = G2.low_shape(simple(S.chords[b]), with_third=False)
    G2.palm(GML, S, b, pat_l, sh, RNG); G2.palm(GMR, S, b, pat_r or pat_l, sh, RNG)
CH_A = ("M-m-m-mmM-m-m-m-", "M-m-mm-mM-m-M---")
CH_B = ("M-mmM-mmM-mmM-mm", "M-mmM-mmMmmmMMMM")
CH_S = ("M--mM--mM-m-M---", "M--mM--mMmm-M-m-")
CH_C = ("M-m-M-m-M-m-M-m-", "M-m-M-m-M-mmM-m-")

def phrase(s, mode, i):
    """シンセの緩急: A は短く切って弱く（語るように）、B は後半ほど強く、サビは頭とのばす音を強く、落ちはそっと。
    音の長さ（切る・のばす）と強さ（! 強く・, 弱く）で、同じ旋律でも息づかいを変える"""
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "verse":
            if not on and L in (0.5, 0.75): out += [f"{n}:{L - 0.25:g},", "R:0.25"]; pos += L; first = False; continue
            mk = mk or ("," if not on else "")
        elif mode == "pre":
            mk = mk or ("!" if (on and i >= 4) else ("," if (not on and i < 4) else ""))
        elif mode == "chorus":
            if first or L >= 1.5: mk = "!"
            elif not on and L <= 0.5: mk = mk or ","
        elif mode == "soft":
            mk = "," if mk != "!" else ""
            if L <= 0.25 and not on: out += [f"{n}:0.25,"]; pos += L; first = False; continue
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "chorus", "solo": "chorus", "bridge": "soft", "build": "pre", "outro": "verse"}
def fbchop(b, pat, lo=62):
    """KFB の和音を pat の x の所で切り刻む。次の x までのばす（最大 0.5拍）。X は強く"""
    v = sorted(voice(S.chords[b], lo, 3)); hits = [q for q, c in enumerate(pat) if c in "xX"]; outs = [[] for _ in FBC]; pos = 0
    for k, o in enumerate(hits):
        nx = hits[k + 1] if k + 1 < len(hits) else 16; L = min(nx - o, 2)
        for j in range(3):
            if o > pos: outs[j].append(f"R:{(o - pos) / 4:g}")
            outs[j].append(f"{N(v[j])}:{L / 4:g}{'!' if pat[o] == 'X' else ''}")
        pos = o + L
    for j in range(3):
        if pos < 16: outs[j].append(f"R:{(16 - pos) / 4:g}")
        FBC[j].bar(b, " ".join(outs[j]))
def piro(b, start=8, n=8, lo=72):
    """ピロピロピーン: 和音の音を16分で駆け上がり、最後の音をのばす（やまびこで残る）"""
    cp = {x % 12 for x in voice(S.chords[b], 60, 4)}; ts = [m for m in range(lo, lo + 24) if m % 12 in cp][:n]
    out = [f"R:{start / 4:g}"] if start else []
    for k, m in enumerate(ts): out.append(f"{N(m)}:{(0.25 if k < len(ts) - 1 else (16 - start - 0.25 * 4 * (len(ts) - 1) / 1) / 4):g}")
    tot = sum(float(x.split(":")[1]) for x in out)
    if abs(tot - 4) > 1e-6: out[-1] = out[-1].split(":")[0] + f":{float(out[-1].split(':')[1]) + 4 - tot:g}"
    PLK.bar(b, " ".join(out))
FBP = ("X--x--x---x--x--", "X--x--x---x-x-x-", "X--x--x-x---x---", "X-xx--x---x--xx-")
G8 = ("D-u-D-u-D-U-d-u-", "D-u-d-U-D-u-d-U-", "D---D-U---U-D-u-", "D-u-D-U---U-D-U-")
G8R = ("D-U-d-u-D-U-d-u-", "D---d-U-D-u-d-U-", "D-u-D-u-d-U-D-U-", "D-U---U-D-U-d-u-")
RIFF = ("D---D-u-D---D-u-", "D---D-u---u-D-U-")                                     # 前奏: 頭をそろえて打つ
HALF = ("D-------D-u-D---", "D-------D---d-U-")

def bline(b, pat, steps, lo=28):
    """ベース: 分数和音は下の音を根にして、音階の上を歩く（新しく書いた型。前の曲の型は使わない）"""
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); r = lo + ((PCX[bn] - lo) % 12)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
BV = (("x-----x---x-----", "0 0 4"), ("x-------x-x-----", "0 4 2"), ("x-----x-x-------", "0 0 7"), ("x---------x---x-", "0 4 a"))
BC = (("x-x-x-x-x-x-x-x-", "0 0 0 4 0 0 7 4"), ("x-x-x-x-x-x-x-x-", "0 0 2 0 4 0 2 0"), ("x-x-x---x-x-x-x-", "0 0 4 0 0 7 6"), ("x-x---x-x-x-x-x-", "0 0 2 4 4 2 0"))
B8 = ("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 0 0")

# ---- ドラム ----
LIB = Library(seed=4170); TR = _rnd.Random(4170)
GR_ = {"rock": [dict(k="X.....x.X.x.....", s="....X.......X..o", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.X.....x.", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
       "ride": [dict(k="X.....x.X.x.....", s="....X..o....X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x...x.X...", s="....X.......X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
       "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.")],
       "laid": [dict(k="X.........X.....", s="........X.......", h="x...x...x...x..."), dict(k="X.......x.X.....", s="........X...o...", h="x...x...x...x...")],
       "rim": [dict(k="X...........x...", s=NO, h=NO, c="r...r...r...r..."), dict(k="X.......x.......", s=NO, h=NO, c="r...r...r...r...")],
       "push": [dict(k="X...X...X...X...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X.X.X...", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
       "floor": [dict(k="X.......X.......", s=NO, h=NO, t="4...4...4...4..."), dict(k="X.......X.......", s="............x.x.", h=NO, t="4...4...4.4.4...")]}
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "SKS1K2K4"]; LIN4 = ["SK1K", "1K4K", "SS4K", "K2K4"]
def put_lin(bar, seq):
    st = 16 - len(seq); L = {k: list(bar[k]) for k in "kshtc"}
    for j, ch in enumerate(seq):
        p = st + j
        for k in "kshtc": L[k][p] = "."
        if ch == "S": L["s"][p] = "X" if j == 0 else "x"
        elif ch == "K": L["k"][p] = "x"
        elif ch == "N": L["c"][p] = "N"; L["k"][p] = "X"
        else: L["t"][p] = ch
    for k in "kshtc": bar[k] = "".join(L[k])
def drum(b, kind, fill=None, crash_=False, i=0):
    g = GR_[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "gmd":
        f = LIB.gmd_fill_bar(bpm=104, energy=(0.5, 1.0))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    elif fill == "stop": bar = {k: bar[k][:8] + "." * 8 for k in "kshtc"}
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    return "lin4" if i % 4 == 3 else None

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    LEAD.bar(b, phrase(MEL[n][i], MODE[kd], i))
    if kd in ("chorus", "intro", "solo") and MEL[n][i] != "R:4":                     # サビ: 1オクターブ下を重ねて、旋律を太く強く
        LEAD2.bar(b, " ".join(x if x.startswith("R") else tr(x.split(":")[0], -12) + ":" + x.split(":")[1] for x in MEL[n][i].split()))
    if n == "前奏":                                       # ギターとベースだけで頭をそろえて打つ → 3小節めで全員
        gtr(b, RIFF[i % 2] if i < 4 else G8[i % 4], RIFF[i % 2] if i < 4 else G8R[i % 4])
        bline(b, *B8) if i < 2 else bline(b, *BC[i % 4])
        if i == 1: put_bar(D, b, dict(k=NO, s="............xXxX", h=NO, t=NO, c=NO))
        if i >= 2: drum(b, "rock", fill=fill_at(i, L) if i != 2 else None, crash_=i in (2, 4), i=i)
        if i in (2, 3): chug(b, *CH_C)                                                # 全員が入る所で刻みが加わる（曲の頭は刻みにしない）
        if i == 3: piro(b, 8)                                                             # 主役が入る前にピロピロピーン
        if i >= 4: fbchop(b, FBP[i % 4])
        if i >= 4: held(PAD, b, 64, "?:4")
    elif kd == "verse":                                  # A: 右はほどいた和音、左は頭だけ。後半から8分
        drum(b, "laid" if (n == "A1" and i < 8) else "half", fill=fill_at(i, L) if i % 4 == 3 else None, i=i)
        garp(b, ("0-1-2-3-2-1-2-3-", "0-2-1-3-2-4-3-1-")[i % 2], quiet=(n == "A1" and i < 8))
        SL.bar(b, "D-------D-------" if (i >= 8 or n == "A2") else "D---------------", G2.low_shape(simple(S.chords[b]), with_third=True))
        bline(b, *BV[i % 4]) if (n == "A1" and i < 8) else bline(b, *BC[i % 4])
        if n == "A2": PNL.bar(b, f"{N(low_root(S.chords[b], 40))}:4,")
        if (n == "A1" and i >= 4) or n == "A2": chug(b, CH_A[i % 2], CH_A[(i + 1) % 2])     # A: 4小節めから刻み
    elif kd == "pre":                                    # B: 8分で押し上げる。最後の2拍は全員止めて、A#→A の跳びを聞かせる
        gtr(b, G8[i % 4], G8R[i % 4] if not last else "D---D---........")
        drum(b, "push" if i >= L - 3 else "rock", fill="stop" if last else fill_at(i, L), crash_=i == 0, i=i)
        if last: BASS.bar(b, f"{N(low_root(S.chords[b], 28))}:1! {N(low_root(S.chords[b], 28))}:1 R:2")
        else: bline(b, *B8) if i >= L - 3 else bline(b, *BC[i % 4])
        if i == L - 3: RIS.bar(b, "D4:12")
        if not last: chug(b, CH_B[0] if i < L - 3 else CH_B[1])                          # B: 16分の刻みで押し上げる
        if last: piro(b, 8, 8, 74)                                                        # 全員が止まった2拍で、ピロピロピーンだけが駆け上がる
    elif kd == "chorus":                                 # サビ: 全員。左右で違うかき鳴らし。うすい広がり
        big = n == "サビ3"
        gtr(b, G8[i % 4], G8R[(i + 1) % 4]); held(PAD, b, 64, "?:4")
        drum(b, "push" if (big and i % 4 == 3) else "rock", fill=fill_at(i, L), crash_=i % 4 == 0, i=i)
        bline(b, *BC[(i + 2) % 4])
        if i >= 8 or big: chug(b, CH_C[i % 2])                                           # サビ後半（サビ3は全部）は8分の刻みを足す
        fbchop(b, FBP[i % 4])                                                                # KFB の和音の切り刻み
        if i in (7, 15) and not (big and i == 15): piro(b, 8)                                 # 切れ目でピロピロピーン
        if i % 4 == 1: CHOP.bar(b, f"R:3 {N(max(v_ for v_ in voice(S.chords[b], 72, 3)))}:0.5 {N(min(v_ for v_ in voice(S.chords[b], 72, 3)))}:0.5,")
        if i == 0: TFX.bar(b, "C4:4")
    elif kd == "solo":                                   # 間奏: ライド。左右は半分の刻み
        # 間奏 = KFB のドロップ: 前半はギターが抜けて、和音のうねり（16分の切り刻み）・チョップ・ハーフタイム。後半はギターが戻る
        if i < 4:
            fbchop(b, ("X-xx-x-xX-x-xx-x", "X-x-xx-xX-xx-x-x")[i % 2]); drum(b, "half", fill="lin4" if i == 3 else None, crash_=i == 0, i=i); bline(b, *B8)
            CHOP.bar(b, ["R:0.5 F#5:0.25 E5:0.25 R:1 D5:0.5 C#5:0.5 R:1", "R:0.5 A5:0.25 F#5:0.25 R:1 E5:0.25 D5:0.25 R:1.5", "R:0.5 G5:0.25 E5:0.25 R:1 D5:0.5 B4:0.5 R:1", "R:2 F#5:0.25 F#5:0.25 A5:0.5 C#6:1"][i])
            if i == 3: piro(b, 8)
        else:
            gtr(b, HALF[i % 2], HALF[(i + 1) % 2]); drum(b, "ride", fill=fill_at(i, L), crash_=i == 4, i=i); bline(b, *BV[i % 4]); chug(b, CH_S[i % 2]); fbchop(b, FBP[i % 4])
    elif n == "落ち":                                    # 落ち: ピアノと分散和音と16分の線。後半からライドとベース
        held(PIANO, b, 62, "R:0.5 ?:3.5,"); PNL.bar(b, f"{N(low_root(S.chords[b], 38))}:4,")
        garp(b, "0---2-1-3---4-2-" if i < 4 else "0-1-2-3-4-3-2-1-", quiet=True); held(PAD, b, 62, "?:4")
        if i >= 4: drum(b, "rim", fill="lin4" if last else None, i=i); bline(b, *(("x-------x-------", "0 4"), ("x-----------x---", "0 2"))[i % 2])
    elif n == "登る":                                    # 登る: フロアタム → スネアの連打で押し上げる
        gtr(b, G8[i % 4], G8R[i % 4]); held(PAD, b, 64, "?:4"); bline(b, *B8)
        if i < 2: drum(b, "floor", i=i)
        elif i == 2: put_bar(D, b, dict(k="X...X...X...X...", s="..x...x.x.x.xxxx", h=NO, t=NO, c=NO))
        else: put_bar(D, b, dict(k="X...X...X.X.X...", s="xxxxxxxxXxXxXXXX", h=NO, t=NO, c=NO))
        if i == 0: RIS.bar(b, "D4:16")
        chug(b, CH_B[1] if i >= 2 else CH_B[0])
    elif n == "終わり":                                  # 終わり: 最初の動機に戻る。最後は全員で1拍めを打って鳴らしきる
        if i == 4: piro(b, 8)
        if not last:
            gtr(b, HALF[i % 2], HALF[(i + 1) % 2]); drum(b, "half", fill="lin4" if i == L - 2 else None, crash_=i == 0, i=i); bline(b, *BV[i % 4]); held(PAD, b, 64, "?:4")
        else:
            lo, hi = shapes(b); SL.bar(b, "D---------------", lo); SR.bar(b, "D---------------", hi)
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="C..............."))
            BASS.bar(b, f"{N(low_root(S.chords[b], 28))}:4!"); held(PAD, b, 64, "?:4")
for _st in (SL, SR, SQ): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0
S.desc = ("仮: 人間の打ち込み（4/17）の形を土台に作り直した歌ものロック（インスト）。104・ロ短調。楽器は元と同じ（主役のシンセ・歪みギター・ベース・ドラム）＋目立たないピアノと広がり。"
          "サビの「G-F#-F#-E → C# のばし → A へ跳ぶ」、B の「A#→A の跳び」、落ちの16分の線など、元の特徴を残した。")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain
path = _sys.argv[1]
js = load(path); SL.velocity(js); SR.velocity(js); SQ.velocity(js); save(path, js)
final_gain(path, {"前奏": 1.2, "A1": 0.4, "B1": 0.8, "サビ1": 1.6, "間奏": 1.2, "A2": 0.6, "B2": 0.9, "サビ2": 1.9, "落ち": 1.5, "登る": 1.2, "サビ3": 2.3, "終わり": 2.0})
from vt3x_lib import scene_gain
scene_gain(path, S, {"前奏": 1.15, "A1": 0.85, "B1": 1.0, "サビ1": 1.2, "間奏": 1.15, "A2": 0.9, "B2": 1.05, "サビ2": 1.25, "落ち": 0.8, "登る": 1.1, "サビ3": 1.35, "終わり": 0.9},
           only=lambda p: "主役" in p["role"])                                     # シンセの緩急: 場面ごとの強さ
js = load(path)                     # c7: ドラムは TRiDENT の音に（真ん中に寄せる処理 drum_center をやめる）
js["human"] = 0.35; js["guitarWobble"] = False; js["diGuitar"] = "emily"; js["swing16"] = 0.0; js["grooveFeel"] = "tight"
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85
# ミックスダウン（dB）: c1 のサビ2・A1 を mixdown.py --json で測った。
#   ベースがドラムより -7.7dB（サビ）／-4.6dB（A）で小さい → +5（アンプを通るので効きは半分ほど）。
#   ギターの低中域がベースより +10dB 以上でこもる → 左右とも -3。広がり -2。主役はサビで伴奏の中域より +3.5dB なのでそのまま
MIXDB = {"指弾き": 5, "Lギター": -3, "Rギター": -3, "うしろの広がり": -2, "主役（": 0, "下支え": -7, "（刻み）": 1,
         "KFB の和音": 6, "プラック": 6, "チョップ": 6}   # c5: KFB の音が主役より 12dB 小さく聞こえにくかった → +6。主役は伴奏より +13dB と強すぎたので +3 をやめる   # c3: 主役 +3（旋律を強く）
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
