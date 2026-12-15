# U16-19「エンジェル・スマイル」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…各キャラクター事に作りましょう。」→ 9曲め（ドロシー）
#   2026-12-15 歌詞と表を見せて「良い」（B1 の「止まったまま」は「っ」が入るので「動かないまま」に直した）
#   天使のようにほほえむ人の、笑顔の裏。白いドレスでやさしく笑う → 胸の奥で黒い種が芽をだす → 置いていかれた日から時計が止まった → 落とされた約束を拾い集めて自分の庭で咲かせる
#   → 信じていた頃の夢 → 扉に鍵をかけた手 → 本当は泣いていた → 甘い毒ほどよく効く、だからほほえむ
# 眠れない辞書（バンドとピアノは nikke_tone・クリーンギター）＋ Kawaii future bass（オルゴール・天使の声のようなリード・ガラスのベル・すべる 808・甘い声のかけら）。
# 今までの NIKKE 曲とちがう所: 初めてのトラップ（細かいハイハットの連打・すべる 808・ハーフタイム）。112・ヘ短調で、前奏とサビの一部・A2 だけヘ長調（笑顔と裏の顔）。
#   オルゴールだけで始まり1音ずれて暗くなる。最後は全員が止まり、オルゴールが前奏の旋律を鳴らして最後の音だけ暗い音（短3度）で終わる。
# この曲だけの音（オリジナルの FX）: ①オルゴールのぜんまい ②止まった時計の音 ③扉に鍵がかかる音 ④花が咲く音（逆回しでふくらむ）
# ギターは辞書のクリーン（見本を使わないので、テクニック版はなし）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")                         # 場面だけ先に聞く用: PREVIEW=前奏,間奏1 のように場面の名前を書く（2026-12-15 人間「部分調整する時、時間がかからないように」）

S = Song("99", "u16-19-doro", "エンジェル・スマイル（仮）", "Angel Smile", 112, 4, "F", "minor", "眠れない辞書＋Kawaii future bass・トラップ（112・ヘ短調）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.25

INTRO = ["F", "Dm7", "Bbmaj7", "C", "Fm9", "Dbmaj7", "Bbm9", "C7"]
AC = ["Fm9", "Fm9", "Dbmaj7", "Dbmaj7", "Bbm9", "Bbm9", "C7sus4", "C7", "Fm9", "Abmaj7", "Dbmaj7", "Gbmaj7", "Bbm9", "C7", "Fm9", "C7"]
BC = ["Dbmaj7", "C7", "Bbm9", "Abmaj7", "Gbmaj7", "Fm9", "Dbmaj7", "C7"]
CHO = ["Dbmaj7", "Eb", "Cm7", "Fm9", "Dbmaj7", "Eb", "F", "F7", "Bbm9", "C7", "Abmaj7", "Dbmaj7", "Gbmaj7", "C7", "Fm9", "Fm9"]
A2C = ["F", "Am7", "Bbmaj7", "C", "Dm7", "Am7", "Bbmaj7", "C7"]
BRK = ["Fm9", "Dbmaj7", "Bbm9", "C7"] * 2
CH = {"前奏": INTRO, "A1": AC, "B1": BC, "サビ1": CHO, "間奏1": BRK, "A2": A2C, "B2": BC, "サビ2": CHO, "間奏2": BRK,
      "Cメロ": ["Fm9", "Dbmaj7", "Abmaj7", "Eb", "Fm9", "Dbmaj7", "Bbm9", "C7"], "ラスサビ": CHO, "後奏": ["Fm9", "F", "Dm7", "Bbmaj7", "C", "Fm"]}
if PREVIEW: CH = {k: v for k, v in CH.items() if k in PREVIEW.split(",")}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏1": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus", "間奏2": "solo",
        "Cメロ": "bridge", "ラスサビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {5, 7, 8, 10, 0, 1, 3}

# 歌: 甘くなめらかに、半音でぬるりと下りる。リズムは「ささやき」の型（のばしと付点を多め・裏から入る）
T = {3: ["R:1 x:1 x:1 x:1", "x:1.5 x:0.5 x:2", "R:2 x:0.5 x:0.5 x:1"],
     4: ["R:1 x:0.5 x:0.5 x:1 x:1", "x:1.5 x:0.5 x:1 x:1", "R:0.5 x:0.5 x:1 x:0.5 x:1.5"],
     5: ["R:0.5 x:0.5 x:0.5 x:0.5 x:1 x:1", "x:0.75 x:0.25 x:0.5 x:0.5 x:2", "R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "x:1 x:0.5 x:0.5 x:0.5 x:1.5"],
     6: ["R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "x:0.75 x:0.25 x:0.5 x:0.5 x:1 x:1", "x:1 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "R:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:1 x:1"],
     7: ["R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.75 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "x:0.5 x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:0.5",
         "R:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:1 x:0.5 x:0.5"],
     8: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1"]}
def line(pitches, k, seed):
    ps = pitches.split(); t = T[len(ps)]; tmpl = t[(k * 3 + seed) % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, seed): return [line(p, k, seed) for k, p in enumerate(rows)]
P_A1 = ["C5 C5 Bb4 Ab4 G4 Ab4 F4", "Ab4 Bb4 C5 Db5 C5 Bb4 Ab4", "G4 Ab4 Bb4 Ab4 G4", "F4 G4 Ab4 C5 Bb4 Ab4 G4 Ab4",
        "C5 Db5 C5 B4 C5 Ab4", "Bb4 Ab4 G4 Gb4 F4 G4", "Ab4 Ab4 Bb4 C5 Eb5 Db5", "C5 Bb4 Ab4 G4 Ab4 Bb4 C5",
        "Eb5 Db5 C5 Bb4 C5 Ab4", "G4 Ab4 Bb4 C5", "Db5 C5 Bb4 Ab4 Bb4 C5 Db5", "C5 Bb4 Ab4 G4 F4 G4",
        "Ab4 G4 F4 E4 F4 G4", "Ab4 Bb4 B4 C5 Db5 C5", "F4 F4 G4 Ab4 G4 F4", "E4 F4 G4 Ab4 F4"]
P_B1 = ["C5 C5 Db5 C5 Bb4 Ab4 G4", "Ab4 Bb4 C5 Bb4 Ab4", "F4 G4 Ab4 Bb4 C5 Db5 C5", "Bb4 Ab4 G4 Ab4 Bb4 Ab4 G4",
        "C5 Db5 Eb5 Db5 C5 Bb4 Ab4", "Bb4 C5 Db5 C5 Bb4", "Ab4 Bb4 C5", "Db5 Eb5 F5 Eb5 E5"]
P_C = ["C5 C5 F5 F5 E5 F5 G5 F5", "Eb5 Db5 C5 Bb4 C5", "Ab4 Bb4 C5 Db5 F5 Eb5 Db5", "C5 Bb4 Ab4 G4 Ab4 C5",
       "Db5 Db5 C5 Bb4 Ab4 Bb4 C5 Db5", "Eb5 F5 Eb5 Db5 C5", "C5 C5 F5 E5 F5 G5 F5", "Eb5 Db5 C5 Bb4 Ab4 Bb4 C5",
       "Db5 Db5 C5 Bb4 C5 Db5 Eb5", "F5 Eb5 Db5 C5 Db5", "Bb4 C5 Db5 C5 Bb4 Ab4 G4", "Ab4 G4 F4 E4 F4",
       "C5 Db5 Eb5 F5 Eb5 Db5 C5", "Bb4 Ab4 G4 Ab4 Bb4 C5", "Db5 C5 Bb4 Ab4", "G4 Ab4 Bb4 G4 E4 F4"]
P_L = P_C[:8] + ["Db5 Db5 C5 Bb4 C5 Db5 Eb5", "F5 Eb5 Db5 C5 Db5 C5", "Bb4 C5 Db5 C5 Bb4 Ab4 G4", "Ab4 G4 F4 E4 F4",
                 "C5 Db5 Eb5 F5 Eb5 Db5 C5", "Bb4 Ab4 G4 Ab4 Bb4", "C5 Db5 C5", "Bb4 G4 E4 G4 F4"]
P_A2 = ["A4 A4 Bb4 C5 D5 C5 A4", "G4 A4 Bb4 A4 G4", "F4 G4 A4 C5 Bb4 A4 G4", "A4 Bb4 C5 D5 C5 A4",
        "C5 C5 Bb4 A4 Bb4 C5 D5", "C5 Bb4 A4 G4 A4", "F4 G4 A4 Bb4 C5 A4 G4", "Ab4 G4 F4 E4 G4 F4"]
P_B2 = ["C5 C5 Db5 C5 Bb4 Ab4 G4", "Ab4 Bb4 C5 Bb4 Ab4", "F4 G4 Ab4 Bb4 C5 Db5 C5", "Bb4 Ab4 G4 Ab4 Bb4 C5",
        "C5 Db5 Eb5 Db5 C5 Bb4 Ab4", "Bb4 C5 Db5 C5 Bb4", "Ab4 Bb4 C5 Db5 Eb5 E5", "F5 Eb5 Db5 C5"]
P_CM = ["C4 Eb4 F4 G4 F4", "Ab4 G4 F4 Eb4 F4 G4", "Ab4 Ab4 Bb4 C5 Bb4 Ab4 G4", "F4 G4 Ab4 G4 F4 E4",
        "F4 G4 Ab4 C5 Db5 C5 Bb4", "Ab4 G4 F4 G4 Ab4", "Bb4 C5 Db5", "C5 Bb4 Ab4 G4"]
# オルゴールの旋律（ヘ長調で甘く。前奏の4小節めの最後の音だけ A でなく Ab にずれて、暗い短調へ落ちる）
MB = ["C6:1 A5:0.5 F5:0.5 G5:1 A5:1", "Bb5:1 A5:0.5 G5:0.5 F5:2", "A5:1 C6:0.5 D6:0.5 C6:1 A5:1", "G5:1 F5:0.5 E5:0.5 G5:1 Ab5:1"]
MB_END = ["R:4", "C6:1 A5:0.5 F5:0.5 G5:1 A5:1", "Bb5:1 A5:0.5 G5:0.5 F5:2", "A5:1 C6:0.5 D6:0.5 C6:1 A5:1", "G5:1 F5:0.5 E5:0.5 F5:1 Ab5:1", "F5:2 Ab5:2"]
# 天使の声のようなリードのフック（暗いドロップの上で、高く澄んで）
HOOK = ["F5:1.5 Ab5:0.5 G5:1 C5:1", "Db5:1.5 F5:0.5 Eb5:1 Db5:0.5 C5:0.5", "Bb4:1 Db5:0.5 F5:0.5 Ab5:1 G5:1", "E5:2 G5:1 E5:1"]
MEL = {"前奏": ["R:4"] * 4 + HOOK, "A1": mel(P_A1, 0), "B1": mel(P_B1, 1), "サビ1": mel(P_C, 2), "間奏1": HOOK * 2, "A2": mel(P_A2, 3), "B2": mel(P_B2, 2),
       "サビ2": mel(P_C, 1), "間奏2": HOOK * 2, "Cメロ": mel(P_CM, 0), "ラスサビ": mel(P_L, 3), "後奏": ["R:4"] * 6}
MEL = {k: v for k, v in MEL.items() if k in CH}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v), len(CH[_k]))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

CH1 = ["ほほえんであげる", "さいごまで", "きれいなこえで", "うたをあげる", "あなたがおとした", "やくそくを", "ひとつのこらず", "ひろいあつめて",
       "そらのむこうは", "もうみない", "わたしのにわで", "さかせるの", "あまいかおりに", "かくしたまま", "だれにも", "きづかせない"]
LYR = {"A1": ["しろいどれすの", "すそをつまんで", "だれにでも", "やさしくわらうの", "はなにみずを", "あげるように", "あなたのても", "ほどいてあげる",
              "こわくないよ", "ほらみて", "そらはこんなに", "きれいでしょう", "だけどむねの", "おくのおくで", "くろいたねが", "めをだすの"],
       "B1": ["おいていかれた", "あのひから", "とけいのはりは", "うごかないまま", "ゆるしてあげる", "ふりをして", "いまも", "かぞえてる"],
       "サビ1": CH1, "サビ2": CH1,
       "A2": ["ちいさないぬが", "あしもとで", "くるくるまわる", "ゆめをみたの", "まだあのころは", "しんじてた", "みんなでかえる", "みちのことを"],
       "B2": ["とびらをしめた", "てのひらは", "つめたいかぎの", "かたちのまま", "それでもいいの", "わたしには", "このえがおが", "あるから"],
       "Cメロ": ["ほんとうは", "ないていたの", "だれよりさきに", "しんじたから", "だけどなみだは", "みずにして", "はなに", "あげたの"],
       "ラスサビ": CH1[:8] + ["そらのむこうへ", "いけなくても", "わたしのにわは", "かれないの", "あまいどくほど", "よくきくの", "だから", "ほほえむの"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() if _k in MEL for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("えんじぇる" in w or "すまいる" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

# ================= 楽器 =================
LEAD = S.track("主役 Kawaii の天使の声のようなリード", "lead", patch="kfbOdinFemaleAah", volume=0.09, pan=0.0, reverb=0.45,
               fx=[{"type": "filter", "kind": "highpass", "freq": 250, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.5},
                   {"type": "hshelf", "freq": 6000, "gain": -3}, {"type": "plate", "mix": 0.36, "size": 3.2, "tone": -0.25}, {"type": "widen", "mix": 0.6}])
MBOX = S.track("Kawaii のオルゴール", "keys", patch="kfbMusicBox", volume=0.05, pan=0.0, reverb=0.4,
               fx=[{"type": "filter", "kind": "highpass", "freq": 400, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.5},
                   {"type": "hshelf", "freq": 7000, "gain": -3}, {"type": "plate", "mix": 0.3, "size": 2.6, "tone": -0.2}, {"type": "widen", "mix": 0.4}])
BELL = [S.track(f"Kawaii のガラスのベルの和音{i + 1}", "keys", patch="kfbOdinGlassybell", volume=0.012, pan=0.0, reverb=0.45,
                fx=[{"type": "filter", "kind": "highpass", "freq": 500, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.5},
                    {"type": "plate", "mix": 0.32, "size": 3.0, "tone": -0.3}, {"type": "widen", "mix": 0.7}]) for i in range(3)]
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="kfbSparklePad", volume=0.011, pan=0.0, reverb=0.55,
               fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4600, "q": 0.6},
                   {"type": "plate", "mix": 0.34, "size": 3.2, "tone": -0.3}, {"type": "widen", "mix": 0.7}]) for i in range(3)]
CHOP = S.track("甘い声のかけら", "lead", patch="kfbChopAh", volume=0.028, pan=-0.25, reverb=0.35,
               fx=[{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.5}, {"type": "widen", "mix": 0.5}])
KL, KR = NT.piano(S)
BASS = NT.bass(S)
B808 = S.track("すべる 808", "bass", patch="kfb808Slide", volume=0.06, pan=0.0, duck=0.25)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2191), G2.Strummer(GR, S, 2192)
WIND = S.track("FX: オルゴールのぜんまい", "keys", patch="kfbDigiMallet", volume=0.012, pan=0.3, reverb=0.25,
               fx=[{"type": "filter", "kind": "highpass", "freq": 2000, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.5}])
CLOCK = S.track("FX: 止まった時計の音", "keys", patch="kfbDigiMallet", volume=0.016, pan=-0.3, reverb=0.35,
                fx=[{"type": "filter", "kind": "highpass", "freq": 1500, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.5}, {"type": "plate", "mix": 0.3, "size": 2.0, "tone": -0.2}])
LOCK = S.track("FX: 扉に鍵がかかる音", "keys", patch="kfbCrushStab", volume=0.03, pan=0.0, reverb=0.4,
               fx=[{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4000, "q": 0.6}, {"type": "plate", "mix": 0.4, "size": 3.0, "tone": -0.3}])
BLOOM = S.track("FX: 花が咲く音", "guitar", patch="kfbReverseSwell", volume=0.026, pan=0, reverb=0.45, modulate=False,
                fx=[{"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.6}, {"type": "plate", "mix": 0.38, "size": 3.2, "tone": -0.3}, {"type": "widen", "mix": 0.75}])

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
TRI = [None]
def strum(b, pl, pr, fe=8):
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=76, groups=((2, 3, 4), (3, 4, 5)))
    if pl: SL.bar(b, pl, sh_open(b), feel=fe)
    if pr: SR.bar(b, pr, TRI[0], feel=fe)
def bnote(b, lo=33):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); return lo + ((PCX[bn] - lo) % 12)
def b808(b, form):                                                # すべる 808: 根音をのばし、ときどき1オクターブ上へすべる
    r = bnote(b, 29)
    f = (f"{N(r)}:1.5 R:0.5 {N(r)}:1 R:1", f"{N(r)}:2.5 {N(r)}:0.5>{N(r + 12)} {N(r + 12)}:1", f"{N(r)}:1 R:0.5 {N(r)}:0.5 {N(r)}:2", f"R:0.5 {N(r)}:1.5 {N(r + 7)}:0.5>{N(r)} {N(r)}:1.5")
    B808.bar(b, f[form % 4])
def ev(events, total=16):
    out = []; pos = 0
    for p, m, L in sorted(events):
        if p > pos: out.append(f"R:{(p - pos) / 4:g}")
        L = min(L, total - p); out.append(f"{N(m)}:{L / 4:g}"); pos = p + L
    if pos < total: out.append(f"R:{(total - pos) / 4:g}")
    return " ".join(out)
ARP = ("0-2-4-3-1-3-4-2-", "0---3-2-4---1-3-", "1-4-2---3-0-2-4-")
ST_SP = ("D-------D-u-----", "D-----u-----D---")
ST_CH = ("D---D-u---u-D-u-", "D-u---u-D---D-u-")
CHOPR = ("R:1 C6:0.25 C6:0.25 R:0.5 Ab5:0.5 R:0.5 F5:1", "R:2 Eb5:0.5 F5:0.5 R:0.5 G5:0.5", "Ab5:0.5 R:0.5 G5:0.25 G5:0.25 R:0.5 F5:1 R:1", "R:0.5 C6:0.5 R:1 Bb5:0.5 Ab5:0.5 R:1")
# トラップのドラム（ハーフタイム。ハイハットは16分の連打と抜き、ときどき3連のように詰める）
DV = {"trap": [dict(k="X.......X.x.....", s="........X.......", h="x.x.x.x.xxxx.x.x", t=NO, c=NO), dict(k="X.....x...X.....", s="........X.......", h="x.x.x.xxx.x.xxxx", t=NO, c=NO),
               dict(k="X.......X...x...", s="........X......o", h="x.xxx.x.x.x.x.xx", t=NO, c=NO), dict(k="X..x....X.x.....", s="........X.......", h="xxxxx.x.x.x.xxxx", t=NO, c=NO)],
      "thin": [dict(k="X...............", s=NO, h="x...x...x...x...", t=NO, c=NO), dict(k="X.......X.......", s=NO, h="x...x...x...x...", t=NO, c=NO)],
      "big": [dict(k="X.......X.x.....", s="........X.......", h="x.x.x.x.x.x.x.x.", t=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....x.X.x.....", s="........X.....o.", h="x.x.x.x.xxxx.x.x", t=NO, c=NO)]}
FILLS = [dict(k="X.......X.......", s="........X.X.XXXX", h=NO, t=NO, c=NO), dict(k="X...............", s="........o.o.X.X.", h=NO, t="............3.4.", c=NO)]
DRR = _rnd.Random(2193)
def drum(b, style, i, L, fill_every=8, crash_first=False):
    bar = dict(DV[style][(i // 2 + DRR.randrange(2)) % len(DV[style])])
    if i % fill_every == fill_every - 1 or i == L - 1: bar = dict(DRR.choice(FILLS))
    if crash_first and i == 0: bar["c"] = "c" + bar["c"][1:]
    put_bar(D, b, bar)

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, ln)
    if n == "前奏":                                           # オルゴールだけで甘く → 4小節めの最後の音がずれて、暗いドロップへ
        if i < 4:
            MBOX.bar(b, MB[i]); held(PAD, b, 60, "?:4") if i >= 2 else None
            if i == 0: WIND.bar(b, ev([(0, 96, 1), (2, 95, 1), (4, 96, 1), (6, 95, 1)]))
            if i == 3: BLOOM.bar(b, "F4:4")
        else:
            b808(b, i); held(BELL, b, 72, "?:0.5 R:0.5 ?:0.5 R:1 ?:0.5 R:1"); held(PAD, b, 62, "?:4"); SR.arp(b, ARP[i % 3], sh_open(b))
            drum(b, "trap", i - 4, 4, crash_first=True); CHOP.bar(b, CHOPR[i % 4]) if i % 2 == 1 else None
    elif n in ("A1", "A2"):                                   # ウィスパーで近く: トラップの細かいハイハット・808・分散和音。A2（信じていた頃の夢）はヘ長調で、オルゴールが答える
        b808(b, i); SR.arp(b, ARP[(i + 1) % 3], sh_open(b)); held(KR, b, 62, "R:0.5 ?:1, R:1 ?:1.5,"); KL.bar(b, f"{N(bnote(b, 40))}:4")
        drum(b, "trap" if i >= 2 or n == "A2" else "thin", i, L)
        if n == "A2" and i % 2 == 1: MBOX.bar(b, ("R:2 A5:0.5 C6:0.5 F5:1", "R:2 G5:0.5 Bb5:0.5 A5:1")[i // 2 % 2])
        if n == "A1" and i == 7: BLOOM.bar(b, "F4:4")
    elif n in ("B1", "B2"):                                   # 音を減らして、止まった時計の音だけが残る。最後に花が咲く音でサビへ
        held(PAD, b, 60, "?:4"); KL.bar(b, f"{N(bnote(b, 40))}:4"); BASS.bar(b, f"{N(bnote(b))}:4")
        CLOCK.bar(b, ev([(0, 96, 1), (4, 91, 1), (8, 96, 1), (12, 91, 1)]) if i < 6 else ev([(0, 96, 1), (8, 91, 1)]))
        if i >= 4: SR.arp(b, ARP[i % 3], sh_open(b)); drum(b, "thin", i, L, fill_every=99)
        if n == "B2" and i == 6: LOCK.bar(b, "R:3 C3:1")             # 扉に鍵がかかる
        if last: BLOOM.bar(b, "F4:4")
    elif n in ("サビ1", "サビ2", "ラスサビ"):                    # 天使の明るさと黒さが交互に: ベルの和音・ピアノ・かき鳴らし・808・大きいトラップ
        strum(b, ST_CH[i % 2], ST_CH[(i + 1) % 2]); b808(b, i + 1); held(BELL, b, 72, "R:0.5 ?:0.5 R:1 ?:0.5 R:0.5 ?:1"); held(PAD, b, 64, "?:4")
        held(KR, b, 67, "?:1.5, R:0.5 ?:2,"); KL.bar(b, f"{N(bnote(b, 40))}:2 {N(bnote(b, 40) + 7)}:2")
        drum(b, "big", i, L, crash_first=True)
        if n == "ラスサビ" and last:                                  # 全員が止まる
            put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="c..............."))
    elif n in ("間奏1", "間奏2"):                               # 暗いドロップ: 天使の声のリード・甘い声のかけら・ベル・808・トラップ
        b808(b, i); held(BELL, b, 72, "?:0.5 R:0.5 ?:0.5 R:1 ?:0.5 R:1"); held(PAD, b, 62, "?:4"); SR.arp(b, ARP[i % 3], sh_open(b))
        drum(b, "trap", i, L, crash_first=True); CHOP.bar(b, CHOPR[i % 4]) if i % 2 == 1 else None
        if last: BLOOM.bar(b, "F4:4")
    elif n == "Cメロ":                                         # オルゴールと歌だけ（いちばん弱く）。後半でピアノと広がり
        _v = sorted(voice(S.chords[b], 84, 3)); MBOX.bar(b, ev([(0, _v[2], 4), (6, _v[1], 2), (8, _v[0], 4), (14, _v[1], 2)]))
        if i >= 4: held(PAD, b, 60, "?:4"); KL.bar(b, f"{N(bnote(b, 40))}:4"); held(KR, b, 60, "?:4,")
        if last: BLOOM.bar(b, "F4:4")
    elif n == "後奏":                                         # 全員が止まり、オルゴールが前奏の旋律を鳴らして、最後の音だけ暗い音（Ab）で終わる
        MBOX.bar(b, MB_END[i])
        if i == 0: WIND.bar(b, ev([(4, 96, 1), (6, 95, 1), (8, 96, 1), (10, 95, 1)]))
        if i >= 3: held(PAD, b, 60, "?:4")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の9曲め（天使のようにほほえむ人の、笑顔の裏）。112・ヘ短調のトラップ（前奏とサビの一部・A2 だけヘ長調）。"
          "辞書のバンドとピアノに、Kawaii のオルゴール・天使の声のようなリード・ガラスのベル・すべる 808・甘い声のかけら。オリジナルの FX「オルゴールのぜんまい」「止まった時計」「扉に鍵がかかる音」「花が咲く音」。"
          "オルゴールだけで始まり1音ずれて暗くなる。最後はオルゴールの最後の音だけが暗く残る。自作")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path)
def _vel_safe(st, js):
    for s_, tr in enumerate(st.tr):
        want = [v for _, v in sorted(st.vel[s_], key=lambda x: x[0])]
        for p_ in js["parts"]:
            if p_.get("role") != tr.role or not want: continue
            nn = [t for t in p_["notes"].split() if not t.startswith("R") and "%" not in t]
            if len(nn) != len(want): print(f"  強さを付けなかった弦: {tr.role}（{len(nn)} 音 / {len(want)}）"); continue
            out, k = [], 0
            for t in p_["notes"].split():
                if t.startswith("R") or "%" in t: out.append(t); continue
                out.append(f"{t}%{want[k]}"); k += 1
            p_["notes"] = " ".join(out)
for _st in (SL, SR): _vel_safe(_st, js)
save(path, js)
FG = {"前奏": 2.4, "A1": 2.2, "B1": 2.5, "サビ1": 1.8, "間奏1": 1.9, "A2": 2.2, "B2": 2.5, "サビ2": 1.85, "間奏2": 1.9, "Cメロ": 2.8, "ラスサビ": 1.9, "後奏": 2.8}
FG = {k: v for k, v in FG.items() if k in CH}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
if not PREVIEW: scene_gain(path, S, {"A1": 0.92, "A2": 0.92, "サビ1": 1.15, "サビ2": 1.18, "ラスサビ": 1.25}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
MIXDB = {"指弾き": -5.0, "すべる": 0.0, "ピアノ": 2.0, "ギター（クリーン）": 3.0, "主役": 6.0, "オルゴール": 3.0, "ガラスのベル": 1.0, "声のかけら": 0.0, "うしろ": 0.0,
         "FX: オルゴール": 0.0, "FX: 止まった": 1.0, "FX: 扉": 2.0, "FX: 花": 0.5}
if VOCAL:
    for _k in ("ギター", "ピアノ", "ガラスのベル"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL and not PREVIEW:                                                          # 調声: ウィスパーの1種類で、甘く近くささやき、サビで澄んで張る
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, chops
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        on = abs(x["pos"] % 1) < 1e-6; down = x["prev"] is not None and x["midi"] < x["prev"]
        if k == "verse":                                      # ささやき: 頭はやわらかくしゃくる・裏は軽く・半音で下りる所はなめらかに・句の終わりは息を抜く
            if x["head"]: mk += "/"
            elif L_ <= 0.5 and not on: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":
            if x["head"]: mk += "/"
            if L_ >= 1: mk += "~"
            elif L_ <= 0.5 and not on: mk += "?"
        elif k == "chorus":                                   # 澄んで張る: 跳ね上がる音はしゃくり、拍の頭は強く、長い音は遅いビブラート
            if x["head"]: mk += "!/"
            elif up and x["midi"] >= x["prev"] + 3: mk += "/"
            elif on and x["pos"] % 2 < 1e-6: mk += "!"
            elif L_ <= 0.25: mk += "?"
            if L_ >= 1.5: mk += "~"
            if x["tail"] and L_ >= 1.5 and down: mk += "\\"
        elif k == "bridge":
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.3: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 10, "pre": 14, "chorus": 22, "bridge": 10, "outro": 10, "intro": 10, "solo": 10},
                 scoop=0.3, slash=0.55, vib_min_beats=1.0, vib_start=0.4, auto=0.3, breaths=0.0, head_fade=0.05,
                 humanPitch=0.7, legato=0.05, glide=1.35, vibratoRate=5.0, endDecay=3.0)
    base = {"verse": -0.15, "pre": -0.06, "chorus": 0.18, "bridge": -0.25}
    dyn = []; _hr = _rnd.Random(2198)
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.24 if k_ in ("pre", "bridge") else 0.08); w = _hr.uniform(-0.03, 0.03)
            dyn += [[st, base[k_] + lift - 0.1 + w], [st + 2, base[k_] + lift + 0.06 + w], [st + 4.5, base[k_] + lift + 0.12 + w], [st + 7.5, base[k_] + lift - 0.08 + w]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.25} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ in LYR]
    save(path, js)
    voice_by_scene(path, S, {}, default="whisper")
    harmony(path, S, [("ラスサビ", 8, 15, Key("F", "minor", 4))], steps=2, vol=0.2)
    sing_ends(path, S, human=0.75)
    k1 = S.sc("間奏1")                                             # 間奏の甘い声のかけら（テトの声で「ら・ふ」）
    chops(path, S, {k1[1]: "R:2 Ab5:0.5:ら R:0.5 G5:0.5:ら F5:0.5:ふ", k1[5]: "C6:0.25:ら C6:0.25:ら R:1.5 Ab5:0.5:ふ R:0.5 F5:1:あ"}, vol=0.18, pan=0.3, chopFx={"pitch": 12, "gate": 0.7})
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and not p_.get("role", "").startswith("歌の役")]
save(path, js)
