# U15-04「1025（仮）」— 2026-12-06 人間「全部曲にしてみて」「聴けるように旋律を整えてアレンジも入れて」「4曲目も進めよう」
# 元: 打ち込み（耳コピ）10/25 12:40。142 BPM・ハ長調・106小節。ストリングス系の伸びる音（6声）・ナイロン弦のギター（amp crystal）・808・電子ドラム（トラップ寄り）。主旋律なし。
# 0417 から学んだこと: ジャンルと楽器は元のまま。ただしストリングスは「オーケストラの楽器は使わない」決まりに合わせて、弦のようなシンセ（surgePadStringPad）に置きかえる。
# 旋律: 元に主旋律がないので、元の上の声の「A5-B5-C6-D6 と駆け上がる」（元59〜60）、「E5-F5-F5-E5 のゆれ」（元42）、「C6 → G5」（元5）を土台に作った。
# 和音: 元の「F → G → Am → Em → C」をそのまま。
# 物語: 10月の昼下がり。窓ぎわで、遠くへ行った人の手紙を読み返す。
# 形: 前奏（ギターだけ → 弦のシンセ）→ A1（途中から808とハイハット）→ B1 → サビ1 → 間奏（ギター）→ A2 → B2 → サビ2 → ドロップ（ベルのはじく音）→ 落ち（ギターだけ。元81〜88）→ サビ3（ギターを抜く。元89〜）→ 終わり（だんだん小さく）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = False

S = Song("99", "u15-1025", "1025（仮）", "1025", 142, 4, "C", "major", "トラップ寄りのポップ（インスト・人間の打ち込みの形から作り直し）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.35

VA = ["Fadd9", "Gsus4", "Am7", "Em7", "Fadd9", "Gsus4", "Cmaj7", "C"]
PRE = ["Dm7", "Em7", "Fmaj7", "G", "Dm7", "Em7", "Fmaj7", "G7"]
CHO = ["Fadd9", "G", "Am7", "Em7", "Fadd9", "G", "Cmaj7", "C", "Fadd9", "G", "Am7", "Em7", "Fadd9", "G", "Am7", "G"]
CHO3 = CHO[:15] + ["C"]
CH = {"前奏": VA, "A1": VA * 2, "B1": PRE, "サビ1": CHO, "間奏": VA, "A2": VA * 2, "B2": PRE, "サビ2": CHO, "ドロップ": VA + VA[:4],
      "落ち": VA, "サビ3": CHO3, "終わり": VA + ["Fadd9", "Gsus4", "Cmaj7", "Cmaj7"]}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "ドロップ": "drop", "落ち": "bridge", "サビ3": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {0, 2, 4, 5, 7, 9, 11}

# ================= 旋律 =================
M_V = ["A4:0.5 C5:0.5 G5:1 F5:0.5 E5:0.5 C5:1",
       "D5:1.5 C5:0.5 D5:0.5 G4:1.5",
       "R:0.5 E5:0.5 D5:0.5 E5:0.5 G5:1 E5:1",
       "D5:2 B4:1 R:1",
       "A4:0.5 C5:0.5 A5:1 G5:0.5 F5:0.5 E5:1",
       "D5:0.75 E5:0.25 D5:0.5 C5:0.5 G4:2",
       "R:0.5 E5:0.5 G5:0.5 B5:0.5 C6:1 G5:1",                      # 元5: C6 → G5
       "E5:3 R:1"]
M_V2 = M_V[:3] + ["D5:0.5 E5:0.5 D5:0.5 B4:0.5 G4:2"] + M_V[4:6] + ["R:0.5 E5:0.5 G5:0.5 C6:0.5 B5:1 G5:1", "E5:1 D5:1 C5:2"]
M_P = ["F5:0.75 E5:0.25 F5:0.5 A5:0.5 F5:1 D5:1",                     # 元42: E-F-F-E のゆれ
       "E5:0.75 D5:0.25 E5:0.5 G5:0.5 E5:1 B4:1",
       "C5:0.5 E5:0.5 F5:0.5 A5:0.5 C6:1 A5:1",
       "B5:2 G5:1 D5:1",
       "F5:0.75 E5:0.25 F5:0.5 A5:0.5 F5:1 D5:1",
       "G5:0.75 E5:0.25 G5:0.5 B5:0.5 G5:1 E5:1",
       "A5:0.5 C6:0.5 A5:0.5 F5:0.5 E5:1 C5:1",
       "D5:0.5 F5:0.5 G5:0.5 B5:0.5 D6:2"]
M_C = ["C6:1 A5:0.5 G5:0.5 A5:1 C6:1",
       "B5:0.5 A5:0.5 G5:0.5 D5:0.5 G5:2",
       "A5:0.5 B5:0.5 C6:1 D6:0.5 C6:0.5 G5:1",                      # 元59: A-B-C-D と駆け上がる
       "E5:0.5 G5:0.5 B5:1 G5:2",
       "C6:1 A5:0.5 G5:0.5 A5:1 C6:1",
       "D6:0.5 C6:0.5 B5:0.5 G5:0.5 D5:2",
       "E5:0.5 G5:0.5 C6:0.25 B5:0.75 C6:0.5 B5:0.5 G5:1",          # 元60
       "C6:3 R:1"]
M_C2 = M_C[:6] + ["A5:0.5 G5:0.5 E5:0.5 C5:0.5 E5:1 G5:1", "G5:2 D5:2"]
MEL = {"前奏": ["R:4"] * 8, "A1": M_V + M_V2, "B1": M_P, "サビ1": M_C + M_C2, "間奏": ["R:4"] * 8, "A2": M_V2 + M_V, "B2": M_P, "サビ2": M_C + M_C2,
       "ドロップ": ["R:4"] * 12, "落ち": ["R:4"] * 8, "サビ3": M_C + M_C2[:7] + ["C6:4!"], "終わり": M_V[:2] + ["R:4"] * 10}

def phrase(s, mode, i=0):
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "verse" and not on and L in (0.5, 0.75): out += [f"{n}:{L - 0.25:g},", "R:0.25"]; pos += L; first = False; continue
        if mode == "pre": mk = mk or ("!" if (on and i >= 4) else ("," if (not on and i < 4) else ""))
        elif mode == "chorus" and (first or L >= 1.5): mk = "!"
        elif mode == "soft" and not on: mk = mk or ","
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "soft", "solo": "soft", "drop": "chorus", "bridge": "soft", "outro": "soft"}

# ================= 楽器（元と同じ: ナイロンギター・808・電子ドラム。ストリングスは弦のようなシンセ。旋律のシンセを足す）=================
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
LEAD = S.track("主役（明るく抜けるシンセ）", "lead", patch="surgeTropics", volume=0.08, pan=0.0, reverb=0.26, fx=[LP(5000), {"type": "pingpong", "beats": 0.75, "mix": 0.16, "feedback": 0.28}])
# v2（人間「ナイロンを39に変えよう」）: ギターの見本の39番（instrument guitar・amp crystal・コーラスなし。diGuitar は書かない）
NSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.25, "humanPitch": 0, "sustain": 1.8, "release": 0.5,
                     "fx": [{"type": "filter", "kind": "highpass", "freq": 110, "q": 0.7}]}      # 元と同じ: ナイロン弦・crystal・コーラスなし
GN = [S.track(f"クリーンギター（39番）{i + 1}弦め", "guitar", **NSP(0.08, 0.3)) for i in range(6)]
SN = G2.Strummer(GN, S, 1025)
STR = [S.track(f"弦のようなシンセ{i + 1}", "pad", patch="surgePadStringPad", volume=0.022, pan=0.0, reverb=0.4, fx=[LP(4800)]) for i in range(4)]
BASS = S.track("808", "sub808", volume=0.085, pan=0.0)
BELL = S.track("ベルのはじく音（ドロップ）", "lead", patch="kfbFmBellPluck", volume=0.05, pan=0.15, reverb=0.3, fx=[LP(6000), {"type": "pingpong", "beats": 0.75, "mix": 0.22, "feedback": 0.3}])
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="kfbShimmerPad", volume=0.01, pan=0.0, reverb=0.45, fx=[LP(4500)]) for i in range(3)]
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.024, pan=0, reverb=0.3)

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def narp(b, pat):
    c = simple(S.chords[b]); SN.arp(b, pat, G2.open_shape(c) or G2.low_shape(c, with_third=True))
ARP = ("0-2-1-3-2-4-3-1-", "0-1-2-3-4-3-2-1-", "0---2-1-3---2-4-", "0-2-3-1-4-2-3-5-")       # 元のギター: 拍の頭と8分の裏、下りの分散がやや多い

def b808(b, pat, steps="0"):
    """808: 根音をのばす（元: 拍の頭 82%・全音符 42%）。サビは型どおりに動く"""
    r = low_root(S.chords[b], 24); st = (steps.split() * 16); hits = [q for q, c in enumerate(pat) if c == "x"]; out = []; pos = 0
    for k, q in enumerate(hits):
        nx = hits[k + 1] if k + 1 < len(hits) else 16
        if q > pos: out.append(f"R:{(q - pos) / 4:g}")
        out.append(f"{N(r + int(st[k]))}:{(nx - q) / 4:g}"); pos = nx
    BASS.bar(b, " ".join(out))
TR = _rnd.Random(1025)
GR_ = {"trap": [dict(k="X.........X.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....X...X.....", s="........X.......", h="x.x.x.xxx.x.x.xx")],
       "trapful": [dict(k="X.........X..X..", s="........X.......", h="x.xxx.x.x.xxx.x."), dict(k="X.....X...X.....", s="........X.....o.", h="xxx.x.x.xxx.xxxx")],
       "soft": [dict(k="X.........X.....", s=NO, h="x...x...x...x..."), dict(k="X...........X...", s=NO, h="x...x...x.x.x...")],
       "four": [dict(k="X...X...X...X...", s="....X.......X...", h="..x...x...x...x."), dict(k="X...X...X...X...", s="....X.......X...", h="..x...x...x...xx")]}
def drum(b, kind, i=0, crash_=False, roll=False):
    g = GR_[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": NO}
    if roll: bar["s"] = bar["s"][:12] + "xxxx"; bar["h"] = bar["h"][:12] + "...."
    if crash_: bar["c"] = "C" + bar["c"][1:]
    put_bar(D, b, bar)

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    LEAD.bar(b, phrase(MEL[n][i], MODE[kd], i))
    if n == "前奏":                                       # ギターだけ → 5小節めから弦のシンセ（元: 1〜6 ギターだけ、7 から弦）
        narp(b, ARP[i % 4])
        if i >= 4: held(STR, b, 60, "?:4")
    elif kd == "verse":                                  # A: ギターと弦。9小節めから808とハイハット（元: 24 でベースとドラム）
        narp(b, ARP[i % 4]); held(STR, b, 60, "?:4")
        if i >= 8 or n == "A2": b808(b, "x---------------"); drum(b, "soft", i)
        if last: RIS.bar(b, "D4:4")
    elif kd == "pre":                                    # B: 4つ打ちに近いノリで押し上げる
        narp(b, ARP[(i + 1) % 4]); held(STR, b, 62, "?:4"); b808(b, "x-------x-------", "0 0")
        drum(b, "four", i, crash_=i == 0, roll=last)
    elif kd == "chorus":                                 # サビ: トラップのドラム全部・808が動く。サビ3はギターを抜く（元の終わり方）
        if n != "サビ3": narp(b, ARP[i % 4])
        held(STR, b, 62, "?:4"); held(PAD, b, 67, "?:4")
        b808(b, ("x-----x---x-----", "x-----x-x-------", "x---------x---x-", "x-----x---x-x---")[i % 4], ("0 0 12", "0 0 7", "0 12 0", "0 0 7 0")[i % 4])
        drum(b, "trapful" if i % 8 >= 4 else "trap", i, crash_=i % 8 == 0, roll=(i % 8 == 7))
    elif kd == "solo":                                   # 間奏: ナイロンギターが前に。808 は根音だけ
        narp(b, ARP[(i + 2) % 4]); held(STR, b, 60, "R:2 ?:2"); b808(b, "x---------------"); drum(b, "soft", i)
    elif kd == "drop":                                   # ドロップ: ベルのはじく音でサビの旋律、トラップのドラム
        BELL.bar(b, (M_C + M_C2)[i]); held(STR, b, 62, "?:4"); b808(b, "x-----x---x-----", "0 0 12"); drum(b, "trapful", i, crash_=i == 0)
    elif kd == "bridge":                                 # 落ち: ギターだけ（元 81〜88）
        narp(b, ARP[i % 4])
        if last: RIS.bar(b, "D4:4")
    elif kd == "outro":                                  # 終わり: 弦とギターと主役が少し。だんだん小さく
        narp(b, ARP[i % 4]); held(STR, b, 60, "?:4")
        if i < 6: b808(b, "x---------------"); drum(b, "soft", i)
for _st in (SN,): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 10.0
S.desc = ("仮: 人間の打ち込み（10/25 12:40）の形を土台に作り直したトラップ寄りのポップ（インスト）。142・ハ長調。楽器は元と同じ（ナイロンギター crystal・808・電子ドラム）。ストリングスは弦のようなシンセに置きかえ、旋律のシンセを足した。")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path); SN.velocity(js); save(path, js)
final_gain(path, {"前奏": 3.0, "A1": 1.8, "B1": 1.4, "サビ1": 1.8, "間奏": 1.8, "A2": 1.4, "B2": 1.5, "サビ2": 2.0, "ドロップ": 2.0, "落ち": 2.6, "サビ3": 2.3, "終わり": 2.0})
scene_gain(path, S, {"A1": 0.85, "B1": 1.0, "サビ1": 1.2, "A2": 0.9, "B2": 1.05, "サビ2": 1.25, "サビ3": 1.35, "終わり": 0.8}, only=lambda p: "主役" in p["role"])
js = load(path); js["human"] = 0.3; js["guitarWobble"] = False; js["swing16"] = 0.08; js["grooveFeel"] = "laid"
# ミックスダウン（dB）: v1 を mixdown.py --json で測った。808 がドラムより -14dB で小さい → +6。弦のシンセなどの低中域が 808 より +12dB でこもる → -2
MIXDB = {"808": 9, "弦のような": -4, "うしろの広がり": -4}   # v3: 測り直すと 808 はまだドラムより -5.6dB → さらに +3。弦などは -2 ずつ
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
