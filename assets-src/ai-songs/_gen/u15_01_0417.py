# U15-01「0417」（仮）— 人間の打ち込み（作曲ソフト・耳コピ 4/17）を曲にした。歌ものロック（インスト・TRiDENT の音）。104・ロ短調。約4分2秒。
# 2026-12-05 人間「全部曲にしてみて」「聴けるように旋律を整えてアレンジも入れて」（15曲の表に OK）
# 元: 91小節・3分30秒。歌の旋律＋歪みギター5本＋ベース＋ドラム。音の大きさが最初から最後までほとんど変わらず、山がなかった。
# 旋律を整える（user15/ulib.py clean_melody）: 短すぎる音をまとめる／一瞬のとび（オクターブの誤り）を直す／調から外れた短い音を近い音へ
#   （半音で通りぬける音は残す）／16分の升目にそろえ、重なりを切る。旋律の形・並び・リズムはそのまま。主役のシンセで1オクターブ上を鳴らす。
# 和音: 元の伴奏の音と旋律の音から、小節ごとに選びなおした（Bm7・Gmaj9・Em9・A7sus4・F#m7 など）。
# 形（元の流れを生かして、前と後ろを足した）: 前奏（新しく: サビの旋律でつかむ）→ A1 → B1 → サビ1 → A2 → B2 → サビ2 → 静か → 登る → サビ3 → サビ3の続き（足した）→ 終わり（全員で切る）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "user15"))
import ulib
VOCAL = False

SRC = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "user15", "打ち込み_0417.ai-song.json")
J, P = ulib.load(SRC)
BM = {11, 1, 2, 4, 6, 7, 9}
LEADEV = [p for p in P if p["role"].startswith("Vocal")][0]["ev"]
MEL = ulib.clean_melody(LEADEV, BM, lo=55, hi=79, keep_pcs={10})                # A♯（導音）は残す
MB, MP = ulib.bars_of(MEL, 0, 91, shift=12)                                        # 主役のシンセは1オクターブ上
BASSEV = [p for p in P if p["role"] == "Bass"][0]["ev"]
BMEL = ulib.clean_melody(BASSEV, BM, min_len=0.1, lo=28, hi=55, keep_pcs={10})   # ベースも人間の打ち込みを整えて使う（ベースの線を大事に）
BB, _ = ulib.bars_of(BMEL, 0, 91)
ACC = ulib.pitch_profile([p["ev"] for p in P if "Guitar" in p["role"] or p["role"] == "Bass"], 0, 91)
PAL = ["Bm7", "Bm9", "Gmaj7", "Gmaj9", "A", "Asus4", "A7sus4", "Em7", "Em9", "F#m7", "Dmaj7", "D", "F#7", "Cmaj7"]
CH0 = ulib.choose([ulib.merge(a, b) for a, b in zip(MP, ACC)], PAL)

S = Song("99", "u15-0417", "0417（仮）", "0417", 104, 4, "B", "minor", "歌ものロック（インスト・人間の打ち込みから）")
S.kit = "crocell-punch"; S.flags = "--bass finger --ref-tone glossy-jrock " + S.flags + " --space room --space-wet 0.08"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
SC = []; SRCBAR = {}                                                                # SRCBAR: 曲の小節 → 元の小節（旋律を持ってくる所）
def scene(name, kind, src):
    """src: 元の小節の番号（0 から）の並び。None はその小節は旋律なし（和音は前の小節）"""
    chs = []
    for k, s in enumerate(src):
        chs.append(CH0[s] if s is not None else (chs[-1] if chs else "Bm7"))
    b0 = sum(len(x) for x in SRCBAR.values()) if SRCBAR else 0
    SRCBAR[name] = src; SC.append(name); S.scene(name, len(chs), kind, chs)
R = lambda a, b: list(range(a - 1, b))                                             # 元の小節（1 から数えた a〜b）
scene("前奏", "intro", R(29, 36))                                                   # 新しく: サビの旋律で始める（前奏で耳に残す）
scene("A1", "verse", R(7, 22))
scene("B1", "pre", R(23, 28))
scene("サビ1", "chorus", R(29, 38))
scene("間奏", "solo", R(33, 36))                                                   # 足した: 前奏のつかみをもう一度（ドラムはライド）
scene("A2", "verse", R(39, 46))
scene("B2", "pre", R(47, 52))
scene("サビ2", "chorus", R(53, 62))
scene("静か", "bridge", R(63, 71))
scene("登る", "pre", R(72, 80))
scene("サビ3", "chorus", R(81, 89))
scene("サビ3続き", "chorus", R(81, 88))                                            # 足した: サビ3をもう一度（いちばん強く）
scene("終わり", "outro", [88, None])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)

# ================= 楽器（左右のギター・指弾きのベース・ドラム・主役のシンセ・ピアノ）=================
LEAD = S.track("主役（人間の打ち込んだ線・モダンな音）", "lead", patch="modernLead", volume=0.085, pan=0.0, reverb=0.22, fx=[{"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6},
                                                                                                      {"type": "pingpong", "beats": 0.75, "mix": 0.12, "feedback": 0.22}])
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.3})
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k != "guitarTone"}, "sustain": 3.0, "release": 0.9}
GL = [S.track(f"Lギター{i + 1}弦め", "distGuitar", **GSP(0.1, -0.62)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "distGuitar", **GSP(0.095, 0.62)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 417), G2.Strummer(GR, S, 418)
for _st in (SL, SR): _st.gap = 0.0
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.05, pan=(-0.1, 0.0, 0.1)[i], reverb=0.35) for i in range(3)]
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="kfbShimmerPad", volume=0.018, pan=(-0.4, 0.4, 0.0)[i], reverb=0.4, fx=[{"type": "filter", "kind": "lowpass", "freq": 4500, "q": 0.6}]) for i in range(3)]
IMP = S.track("インパクト", "impactHit", volume=0.045, pan=0.0, reverb=0.35)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.026, pan=0, reverb=0.3)


def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))


def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
TRI = [None]
def shapes(b):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))); return lo, TRI[0]
def gtr(b, pl, pr=None, feel=8, left=True, right=True):
    lo, hi = shapes(b)
    if left: SL.bar(b, pl, lo, feel=feel)
    if right: SR.bar(b, pr or pl, hi, feel=feel)
def garp(b, pat):
    c = simple(S.chords[b]); sh = G2.open_shape(c) or G2.low_shape(c, with_third=True); SR.arp(b, pat, sh)
G8 = ("D-u-D-u-D-U-d-u-", "D-u-d-U-D-u-d-U-", "D---D-U---U-D-u-", "D-u-D-U---U-D-U-")
G8R = ("D-U-d-u-D-U-d-u-", "D---d-U-D-u-d-U-", "D-u-D-u-d-U-D-U-", "D-U---U-D-U-d-u-")
HALF = ("D-------D-u-D---", "D-------D---d-U-")
SCL = BM
UB = [None]
def bwalk(b, pat=None, steps=None):
    """ベースは人間の打ち込み（整えたもの）を弾く。元が休みの小節だけ、根音でつなぐ"""
    line = UB[0]
    if line and line.replace("R:4", "").strip(): BASS.bar(b, line)
    elif pat: walk(S, BASS, b, pat, steps, 28, SCL)
BW8 = (("x-x-x-x-x-x-x-x-", "0 2 4 7 6 4 2 1"), ("x-x-x-x-x-x-x-x-", "0 7 6 4 2 4 6 7"), ("x---x-x-x-x-x-x-", "0 4 5 4 2 a 0"), ("x-x-x-x-x---x-x-", "0 0 7 6 4 2 1"))
BW4 = (("x---x---x---x---", "0 4 2 4"), ("x-------x---x-x-", "0 4 5 7"), ("x---x-----x-x---", "0 7 6 4"), ("x-----x-x---x---", "0 2 4 5"))
BWQ = (("x---------------", "0"), ("x-------x-------", "0 4"), ("x-----------x-x-", "0 2 4"))
ROOT8 = ("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 0 0")

# ---- ドラム（場面の型＋フィル）----
LIB = Library(seed=417); TR = _rnd.Random(417)
GR_ = {"rock": [dict(k="X.....x.X.x.....", s="....X.......X..o", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.X.....x.", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
       "ride": [dict(k="X.....x.X.x.....", s="....X..o....X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x...x.X...", s="....X.......X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
       "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.")],
       "laid": [dict(k="X.........X.....", s="........X.......", h="x...x...x...x..."), dict(k="X.......x.X.....", s="........X...o...", h="x...x...x...x...")],
       "rim": [dict(k="X...........x...", s=NO, h=NO, c="r...r...r...r..."), dict(k="X.......x.......", s=NO, h=NO, c="r...r...r...r...")],
       "push": [dict(k="X...X...X...X...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X.X.X...", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")]}
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "SKS1K2K4"]; LIN4 = ["SK1K", "1K4K", "SS4K", "K2K4"]
def bar_of(kind, i):
    g = GR_[kind][i % 2]; return {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": g.get("c", NO)}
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
    bar = bar_of(kind, i)
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "gmd":
        g = LIB.gmd_fill_bar(bpm=104, energy=(0.5, 1.0))
        if g: bar.update({k: g[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    elif fill == "stop": bar = {k: bar[k][:8] + "." * 8 for k in "kshtc"}
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    if i % 4 == 3: return "lin4"
    return None


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; src = SRCBAR[n][i]
    if src is not None and n != "終わり": LEAD.bar(b, MB[src]); UB[0] = BB[src]
    if n == "前奏":                                       # 右のギター1本＋旋律 → 5小節めで全員（クラッシュ）
        gtr(b, G8[i % 4], left=i >= 4)
        if i >= 4: drum(b, "rock", fill=fill_at(i, L), crash_=i == 4, i=i); bwalk(b, *BW8[i % 4])
        else: BASS.bar(b, "R:4") if i < 2 else bwalk(b, *BWQ[1])
        if i == 3: RIS.bar(b, "C4:4")
        if i == 4: IMP.bar(b, "C2:4")
    elif kd == "verse":                                  # A: ハーフ。右はほどいた和音、左は頭だけ（後半から8分）
        drum(b, "laid" if (n == "A1" and i < 8) else "half", fill=fill_at(i, L) if i % 4 == 3 else None, i=i)
        garp(b, ("0-1-2-3-2-1-2-3-", "0-2-1-3-2-4-3-1-")[i % 2]); SL.bar(b, "D-------D-------" if i >= 8 or n == "A2" else "D---------------", G2.low_shape(simple(S.chords[b]), with_third=True))
        bwalk(b, *(BW4[i % 4] if i < 8 else BW8[i % 4]))
    elif kd == "pre":                                    # B・登る: 8分で押し上げる。最後の 2 拍は全員止める
        gtr(b, G8[i % 4], G8R[i % 4] if not last else "D---D---........")
        drum(b, "push" if i >= L - 3 else "rock", fill="stop" if last else fill_at(i, L), crash_=i == 0, i=i)
        if last: BASS.bar(b, f"{N(low_root(S.chords[b], 28))}:1! {N(low_root(S.chords[b], 28))}:1 R:2")
        else: bwalk(b, *ROOT8) if i >= L - 3 else bwalk(b, *BW8[i % 4])
        if i == L - 3: RIS.bar(b, "D4:12")
        held(PAD, b, 62, "?:4") if n == "登る" else None
    elif kd == "chorus":                                 # サビ: 全員。左右で違うかき鳴らし。後ろの広がり
        big = n in ("サビ3", "サビ3続き")
        gtr(b, G8[i % 4], G8R[(i + 1) % 4]); held(PAD, b, 64, "?:4")
        drum(b, "push" if (big and i % 4 == 3) else "rock", fill=fill_at(i, L) if not (n == "サビ3続き" and last) else "stop", crash_=i % 4 == 0, i=i)
        bwalk(b, *BW8[(i + 2) % 4])
        if i == 0: IMP.bar(b, "C2:4")
    elif kd == "solo":                                   # 間奏: 前奏のつかみ。ライドで少し引く
        gtr(b, HALF[i % 2], HALF[(i + 1) % 2]); drum(b, "ride", fill=fill_at(i, L), crash_=i == 0, i=i); bwalk(b, *BW4[i % 4])
    elif n == "静か":                                    # 静か: ピアノとほどいた和音だけ。後半からライド
        v = sorted(voice(S.chords[b], 62, 3))
        for j_, tr in enumerate(PIANO): tr.bar(b, f"R:{0.5 * j_:g} {N(v[j_])}:{4 - 0.5 * j_:g}")
        garp(b, "0---2-1-3---4-2-" if i < 5 else "0-1-2-3-4-3-2-1-") if i >= 2 else None; held(PAD, b, 62, "?:4")
        if src is not None and not MB[src].replace("R:4", "").strip():            # 元の旋律が休みの小節: 主役がサビの形をそっと（間をつなぐ）
            LEAD.bar(b, " ".join(x if x.startswith("R") else x.split(":")[0] + ":" + x.split(":")[1].replace("!", "") + "," for x in MB[28 + (i % 4)].split()))
        if i >= 5: drum(b, "rim", fill="lin4" if last else None, i=i)
        bwalk(b, *BWQ[i % 3]) if i >= 2 else None
    elif n == "終わり":                                  # 全員で 1 拍目を打って切る
        if i == 0:
            lo, hi = shapes(b); SL.bar(b, "D---------------", lo); SR.bar(b, "D---------------", hi)
            drum(b, "rock", crash_=True); D.set(b, "X...............", "X...............", NO); BASS.bar(b, f"{N(low_root(S.chords[b], 28))}:2! R:2")
            LEAD.bar(b, "B5:2! R:2"); IMP.bar(b, "C2:4")
SL.end(S.nb); SR.end(S.nb)
S.fade_out = 0
S.desc = ("仮: 人間の打ち込み（4/17）から作った歌ものロック（インスト）。104・ロ短調。旋律は整えて（短すぎる音・一瞬のとび・調から外れた短い音・升目）主役のシンセで。"
          "和音は元の伴奏と旋律の音から選びなおした。前奏をサビの旋律で始め、場面ごとに強弱の山を作った。最後は全員で切る。")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain
path = _sys.argv[1]
js = load(path); SL.velocity(js); SR.velocity(js); save(path, js)
final_gain(path, {"前奏": 0.6, "A1": 0.0, "B1": 0.4, "サビ1": 1.4, "間奏": 1.0, "A2": 0.3, "B2": 0.6, "サビ2": 1.7, "静か": 1.6, "登る": 0.8, "サビ3": 2.0, "サビ3続き": 2.3, "終わり": 2.3})
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["diGuitar"] = "emily"; js["swing16"] = 0.0; js["grooveFeel"] = "tight"
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
