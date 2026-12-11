# U16-05「ブルー・スプリント」（仮）— 2026-12-11 人間「次眠れない辞書みたいな曲をテンポ170で作って。コンセプトは爽快な空のした。かける自転車」（BGM と歌入りの両方）
# 眠れない辞書のシンプルさ（主役のシンセ・左右のギター・指弾きのベース・Naked Drums・目立たないピアノと広がり、転調なし）を見本に、170 で書いた新しい曲。
# 物語: 朝、自転車で海ぞいの坂をくだる。昨日までの悩みはかごに入れて置いていき、信号が青になった瞬間にこぎだす。空と風といっしょに、どこまでも。
# この曲だけの音: 「自転車のベル」（高いグロッケンの「チリンチリン」）。始まりはベルだけ、サビの句の終わりに鳴り、最後は全員でのばした和音の上でベルが鳴る。
# 形: はじまり（ベル→ギターとドラムが順に）→ サビ頭（サビから始まる）→ 前奏 → A1 → B1 → サビ1 → 間奏 → A2 → サビ2（2番は B なし）→ Cメロ（タムのグルーヴ）→ ソロ → 落ちサビ → サビ3 → 大サビ → 後奏（全員で和音をのばして終わる）
# これまでの曲と変えたところ: 始まり（ベルの音だけ）・終わり（全員で和音をのばしてベル）・A は3-3-2のキック・サビは頭打ちのオープンハイハット・ホ長調・♭VII（D）と ♭VI（C）で空へ抜ける
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("99", "u16-05-sprint", "ブルー・スプリント（仮）", "Blue Sprint", 170, 4, "E", "major", "歌もののポップロック（170・眠れない辞書の形を見本に）")
S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.42

HK = ["E", "B/D#", "C#m7", "A", "E", "B/D#", "Amaj7", "D"]
CHO = ["E", "D", "A/C#", "Am6", "E/G#", "C#m7", "F#m7", "B", "E", "D", "A/C#", "C", "D", "E/G#", "A", "B"]
CH = {"はじまり": ["E"] * 4, "サビ頭": CHO[:8], "前奏": HK,
      "A1": ["E", "E/G#", "A", "Bsus4", "C#m7", "G#m7", "Amaj7", "B", "E", "E/G#", "A", "F#m7", "C#m7", "D", "A", "B7sus4"],
      "B1": ["F#m7", "G#m7", "Amaj7", "B", "F#m7", "G#m7", "C", "D"], "サビ1": CHO, "間奏": HK}
CH["A2"] = CH["A1"]; CH["サビ2"] = CHO                       # 2番は B を飛ばして、A2 からそのままサビへ
CH["Cメロ"] = ["C#m7", "B/D#", "E", "Amaj7", "F#m7", "G#m7", "A", "Bsus4"]; CH["ソロ"] = HK * 2
CH["落ちサビ"] = CHO[:8]; CH["サビ3"] = CHO; CH["大サビ"] = CHO[8:]; CH["後奏"] = HK + ["E"] * 8
KIND = {"はじまり": "intro", "サビ頭": "chorus", "前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "サビ2": "chorus",
        "Cメロ": "bridge", "ソロ": "solo", "落ちサビ": "bridge", "サビ3": "chorus", "大サビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {4, 6, 8, 9, 11, 1, 3}

# ================= 旋律（歌の高さで書く）=================
M_A = ["R:0.5 B4:0.5 B4:0.5 G#4:0.5 B4:1 C#5:1", "B4:0.5 G#4:0.5 E4:1 R:2",
       "C#5:0.5 C#5:0.5 B4:0.5 C#5:0.5 E5:0.5 F#5:0.5 E5:0.5 R:0.5", "B4:1 A4:1 R:2",
       "R:0.5 E4:0.5 G#4:0.5 B4:0.5 C#5:1 B4:1", "D#5:1 C#5:0.5 B4:0.5 G#4:1 R:1",
       "A4:0.5 A4:0.5 C#5:0.5 E5:0.5 D#5:0.5 C#5:0.5 B4:0.5 R:0.5", "B4:1.5 C#5:0.5 D#5:1 R:1",
       "R:0.5 E5:0.5 E5:0.5 D#5:0.5 B4:1 G#4:1", "A4:0.5 B4:0.5 G#4:1 E4:1 R:1",
       "R:0.5 C#5:0.5 B4:0.5 A4:0.5 C#5:0.5 E5:1.5", "C#5:1 A4:0.5 F#4:0.5 A4:1 R:1",
       "R:0.5 G#4:0.5 B4:0.5 C#5:0.5 E5:0.5 C#5:0.5 B4:1", "A4:1 D5:1 C#5:0.5 A4:0.5 R:1",
       "R:0.5 C#5:0.5 E5:0.5 C#5:0.5 B4:0.5 A4:0.5 B4:1", "E5:1 D#5:1 B4:1 R:1"]
M_B = ["R:1 A4:0.5 A4:0.5 B4:0.5 C#5:0.5 C#5:1", "B4:0.5 C#5:0.5 D#5:1 C#5:0.5 B4:0.5 R:1",
       "R:0.5 C#5:0.5 E5:0.5 E5:0.5 E5:0.5 D#5:0.5 C#5:1", "D#5:1 E5:1 F#5:1 R:1",
       "R:1 A4:0.5 C#5:0.5 E5:0.5 F#5:0.5 E5:1", "D#5:0.5 E5:0.5 D#5:0.5 B4:0.5 G#4:1 R:1",
       "R:0.5 G4:0.5 C5:0.5 E5:0.5 D5:1 C5:1", "D5:1 E5:1 F#5:2"]
M_C = ["E5:1.5 B4:0.5 E5:1 F#5:1", "F#5:1 E5:0.5 D5:0.5 A4:1 R:1",
       "R:0.5 C#5:0.5 E5:0.5 C#5:0.5 E5:1 F#5:1", "E5:1.5 C5:0.5 A4:1 R:1",
       "R:0.5 G#4:0.5 B4:0.5 E5:0.5 E5:0.5 D#5:0.5 E5:1", "F#5:1 E5:0.5 C#5:0.5 B4:1 R:1",
       "R:0.5 A4:0.5 C#5:0.5 E5:0.5 F#5:1 E5:1", "D#5:2 B4:1 R:1",
       "E5:1.5 B4:0.5 E5:1 F#5:1", "F#5:0.5 E5:0.5 D5:0.5 E5:0.5 F#5:1 R:1",
       "R:0.5 E5:0.5 E5:0.5 C#5:0.5 A4:1 C#5:1", "E5:1 D5:0.5 C5:0.5 G4:1 R:1",
       "R:0.5 A4:0.5 D5:0.5 F#5:0.5 E5:1 D5:1", "E5:1.5 B4:0.5 G#4:1 B4:1",
       "R:0.5 C#5:0.5 E5:0.5 F#5:0.5 E5:0.5 C#5:0.5 E5:1", "F#5:2 E5:1 R:1"]
M_CM = ["R:1 E4:0.5 G#4:0.5 B4:1 G#4:1", "F#4:1 D#4:1 F#4:1 R:1", "R:0.5 G#4:0.5 B4:0.5 E5:0.5 D#5:1 B4:1", "C#5:1 B4:1 R:2",
        "R:1 A4:0.5 C#5:0.5 E5:1 C#5:1", "B4:1 D#5:1 F#5:1 R:1", "E5:1.5 C#5:0.5 A4:1 C#5:1", "E5:1 F#5:1 E5:2"]
HOOK = ["B5:0.5 G#5:0.5 E5:0.5 G#5:0.5 B5:1 C#6:1", "B5:1 F#5:1 D#5:1 F#5:1", "R:0.5 E5:0.5 G#5:0.5 B5:0.5 C#6:1 B5:1", "A5:1 G#5:0.5 E5:0.5 C#5:2",
        "B5:0.5 G#5:0.5 E5:0.5 G#5:0.5 B5:1 C#6:1", "B5:0.5 C#6:0.5 D#6:1 B5:1 F#5:1", "R:0.5 C#6:0.5 B5:0.5 G#5:0.5 E5:1 C#5:1", "D5:1 F#5:1 A5:1 D6:1"]
SOLO = ["R:0.5 E5:0.5 G#5:0.5 B5:0.5 E6:1 D#6:1", "C#6:0.5 B5:0.5 F#5:1 D#5:1 F#5:1", "G#5:1 B5:0.5 C#6:0.5 E6:1 C#6:1", "B5:1 A5:0.5 G#5:0.5 E5:2",
        "E5:0.5 F#5:0.5 G#5:0.5 B5:0.5 G#5:0.5 F#5:0.5 E5:1", "D#5:1 F#5:1 B5:1 D#6:1", "C#6:1.5 B5:0.5 G#5:1 E5:1", "F#5:1 A5:1 D6:1 R:1"] + HOOK
def vary(l, k):                                             # この曲のリズムの形（つっこむ 3/4+1/4・のばしを長く・前に食う）を小節ごとに入れる
    t = [[x.split(":")[0], float(x.split(":")[1])] for x in l.split()]
    nt = [j for j, x in enumerate(t) if x[0] != "R"]
    if k % 3 == 0:
        for j in range(len(t) - 1):
            if t[j][0] != "R" and t[j + 1][0] != "R" and t[j][1] == 0.5 and t[j + 1][1] == 0.5: t[j][1], t[j + 1][1] = 0.75, 0.25; break
    elif k % 3 == 1:
        if len(t) >= 2 and t[-1][0] != "R" and t[-2][0] != "R" and t[-1][1] == 1 and t[-2][1] == 1: t[-2][1], t[-1][1] = 1.5, 0.5
        elif t[0][0] == "R" and t[0][1] == 0.5 and t[1][1] == 0.5: t[0][1], t[1][1] = 0.25, 0.75
    else:
        if len(t) >= 2 and t[-1][0] == "R" and t[-1][1] == 1 and t[-2][1] == 1: t[-2][1], t[-1][1] = 1.5, 0.5
        elif t[0][0] == "R" and t[0][1] == 1 and t[1][1] == 0.5: t[0][1], t[1][1] = 0.5, 1.0
    return " ".join(f"{n}:{d:g}" for n, d in t)
M_A = [vary(l, i) for i, l in enumerate(M_A)]; M_B = [vary(l, i + 1) for i, l in enumerate(M_B)]; M_C = [vary(l, i + 2) for i, l in enumerate(M_C)]; M_CM = [vary(l, i) for i, l in enumerate(M_CM)]
MEL = {"はじまり": ["R:4"] * 4, "サビ頭": M_C[:8], "前奏": HOOK, "A1": M_A, "B1": M_B, "サビ1": M_C, "間奏": HOOK, "A2": M_A, "サビ2": M_C,
       "Cメロ": M_CM, "ソロ": SOLO, "落ちサビ": M_C[:8], "サビ3": M_C, "大サビ": M_C[8:], "後奏": HOOK + ["E5:4", "R:4", "R:4", "R:4", "R:4", "R:4", "R:4", "R:4"]}
for _k, _v in MEL.items():
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1].rstrip("!,")) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名の言葉なし）
LYR = {"サビ頭": ["かけだせ", "そらへと", "ぺだるこぐ", "あしが", "かるくなるよ", "そらがね", "わらうから", "ほら"],
       "A1": ["あさのかぜ", "をきる", "ぺだるふみこむ", "さか", "くだりみち", "ひろがる", "どこまでもあお", "そらだ",
              "きのうまで", "なやみも", "かごにいれ", "わすれて", "まえだけみて", "はしるよ", "あのまちまで", "すこし"],
       "A2": ["せみのこえ", "とおく", "ひかるひたいの", "あせ", "いきをすい", "はきだす", "ちいさなことは", "かぜに",
              "ちぎれてく", "くもまで", "のびてゆく", "わたしの", "こえがそらを", "つきぬけ", "かぜになれる", "はずさ"],
       "B1": ["しんごうが", "あおになる", "そのしゅんかん", "ちから", "こめてこぐ", "むねのおく", "なにかがね", "はじく"],
       "サビ1": ["かけだせ", "そらへと", "ぺだるこぐ", "あしが", "かるくなるよ", "そらがね", "わらうから", "ほら",
               "かけだせ", "あのくもへ", "とどくまで", "きょうこそ", "どこへでも", "ゆけるよ", "かぜとともに", "ゆけ"],
       "サビ2": ["まえだけ", "みつめて", "ひざしあび", "ひかる", "みずたまりも", "とびこえ", "ゆびさした", "あお",
               "かけだせ", "そらのはて", "みえるまで", "いまこそ", "とめないで", "このあし", "ひかりのほう", "へと"],
       "Cメロ": ["ときには", "ころぶ", "それでいい", "ほら", "おきたら", "すすむ", "このみち", "ゆこう"],
       "落ちサビ": ["きたみち", "ながくて", "とおくまで", "きたね", "まだまださき", "があるね", "だいじょうぶ", "ゆく"],
       "サビ3": ["かけだせ", "そらへと", "ぺだるこぐ", "あしが", "かるくなるよ", "そらがね", "わらうから", "ほら",
               "かけだせ", "いつまでも", "このそらと", "ともにね", "あしたへと", "かけぬけ", "かぜのむこう", "ゆけ"],
       "大サビ": ["かけだせ", "どこまでも", "はてまでも", "いまこそ", "ひかりへと", "こぎだせ", "あおいそらへ", "ゆけ"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

def phrase(s, mode):
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "verse" and not on and L == 0.5: out += [f"{n}:0.375,", "R:0.125"]; pos += L; first = False; continue
        if mode == "chorus" and (first or L >= 1.5): mk = "!"
        elif mode in ("verse", "soft") and not on: mk = mk or ","
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "chorus", "solo": "chorus", "bridge": "soft", "outro": "soft"}

# ================= 楽器 =================
LEAD = S.track("主役（すっきりしたポップのリード）", "lead", patch="popLeadClear", volume=0.16,     # はじめは kfbOdinEdmLead（区間の点数で PQ が 6.4 → 7.2。ひずんだ音が点を下げていた）
               pan=0.0, reverb=0.2,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.6}, {"type": "eq", "low": -2, "mid": 1, "midHz": 1500, "high": -2}, {"type": "pingpong", "beats": 0.75, "mix": 0.12, "feedback": 0.2}])
LEAD2 = S.track("主役の重ね（はじく音）", "lead", patch="kfbDxPluck", volume=0.05, pan=0.0, reverb=0.2, fx=[{"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6}])
BELL = S.track("自転車のベル（グロッケン）", "bell", patch="kfbGlocken", volume=0.08, pan=0.2, reverb=0.3, fx=[{"type": "pingpong", "beats": 0.5, "mix": 0.15, "feedback": 0.2}])
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.2})
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k not in ("guitarTone", "fx")}, "amp": "loudrock", "ampDrive": 0.35, "chorus": 0, "sustain": 1.6, "release": 0.5,
                     "fx": [{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.7}, {"type": "filter", "kind": "lowpass", "freq": 7500, "q": 0.6}, {"type": "eq", "low": 0, "mid": 2, "midHz": 2500, "high": 1}]}
CSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.22, "humanPitch": 0, "sustain": 2.0, "release": 0.5,
                     "fx": [{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.7}]}
GL = [S.track(f"Lギター（クリーンのかき鳴らし）{i + 1}弦め", "guitar", **CSP(0.065, -0.6)) for i in range(6)]     # はじめは明るい歪み（点数が下がったので、眠れない辞書と同じ左右クリーンに）
GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.065, 0.6)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1651), G2.Strummer(GR, S, 1652)
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.04, pan=0.0, reverb=0.28) for i in range(3)]
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadVerbPad", volume=0.012, pan=(-0.3, 0.3, 0.0)[i], reverb=0.4, fx=[{"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6}]) for i in range(3)]
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.03, pan=0, reverb=0.3)

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
TRI = [None]
def strum(b, pl, pr):
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=66, top_hi=74, groups=((2, 3, 4), (3, 4, 5)))
    SL.bar(b, pl, sh_open(b)); SR.bar(b, pr, TRI[0])
ARP_R = ("0-3-1-4-2---3-1-", "0---4-2-3-0---2-")          # 右のエレキ: 間をあけた分散和音（上下になぞるだけにしない並び）
ST_A = ("D-------D-u---u-", "D---D-u---u-D-u-")         # A: アコギはやわらかく、すき間を残す
ST_B = ("D-u-D-u-D-u-D-u-", "D---D-u-D-u-D-U-")
ST_C = ("D-u-D-U-D-u-D-u-", "D-u-D-u-D-U-D-u-", "D---D-u-D-u-D-u-", "D-u-D---D-u-D-U-")
def bline(b, pat, steps, lo=28):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); r = lo + ((PCX[bn] - lo) % 12)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
BV = (("x-----x-----x---", "0 0 4"), ("x---------x---x-", "0 4 2"), ("x-----x---x-----", "0 7 4"), ("x-------x-----x-", "0 2 a"))   # この曲の型（A: 付点で歩く）
BC = (("x-----x-x-------", "0 0 4"), ("x-----x-x---x---", "0 0 4 2"), ("x-----x-x-----x-", "0 7 4 2"), ("x-----x---x-x---", "0 0 2 a"))   # サビ: 付点のあとに8分
BB = (("x---x-----x-x---", "0 0 4 2"), ("x---x-----x-x-x-", "0 0 7 4 a"))
LIB = Library(seed=1651); TR = _rnd.Random(1651)
GR_ = {"verse": [dict(k="X.....x...X.....", s="........X.......", h="x.xxx.xxx.xxx.xx"), dict(k="X.....x.....x...", s="........X.....o.", h="x.xxx.xxx.xxx.xO")],   # A: 半分の重さに、はずむ16分
       "pre": [dict(k="X.......X..x....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X..x....X.......", s="....X..o....X..o", h="x.x.x.x.x.x.x.xO")],    # B: 8ビートで坂をのぼる
       "ride": [dict(k="X.....x.X.......", s="....X.......X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x.X..x....", s="....X..o....X...", h=NO, c="r.r.u.r.r.r.u.r.")],   # サビ: ライドでゆったり
       "open": [dict(k="X.....x.X.x.....", s="....X.......X...", h="x.O.x.O.x.O.x.O."), dict(k="X.....x.X..x..x.", s="....X..o....X.o.", h="x.O.x.O.x.O.x.Ox")],   # サビ3の後半: オープンハイハット
       "still": [dict(k="X...............", s=NO, h="........x.......", t=NO, c=NO), dict(k="X.......x.......", s=NO, h="........x...x...", t=NO, c=NO)]}     # Cメロ: ほとんど鳴らさない
LIN4 = ["SK1K", "1K4K", "S1S4", "K2K4"]; LIN8 = ["SK1K2K44", "S1S2K4K4", "SSK1K2K4", "1K2KSN44"]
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
        f = LIB.gmd_fill_bar(bpm=170, energy=(0.5, 0.95))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    return "lin4" if i % 4 == 3 else None


# ================= この曲のリズム（ほかの曲と形を変える）=================
ARP_R = ("0-2-1-3-0-2-1-3-", "0-3-1-2-0-3-2-1-")          # 右のクリーン: 8分で動く分散和音（上下になぞるだけにしない）
ST_A = ("D---D-u---u-D-u-", "D-u---u-D---D-u-")         # A: すき間のあるかき鳴らし
ST_B = ("D-u-D-u-D-u-D-u-", "D-u-D-U-D-u-D-U-")
ST_C = ("D-u-D-u-D-u-D-U-", "D-u-D-U-D-u-D-u-", "D-u-D-u-D-U-D-u-", "D-U-D-u-D-u-D-u-")
BV = (("x--x--x---x--x--", "0 0 4 0 2"), ("x--x--x---x-----", "0 0 7 0"), ("x--x--x---x--x--", "0 0 4 7 4"), ("x--x--x-----x---", "0 2 4 a"))   # A: 3-3-2 のキックといっしょ
BC = (("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 4 2"), ("x-x-x-x-x-x-x-x-", "0 0 0 0 7 7 4 4"), ("x-x-x-x-x-x-x-x-", "0 0 0 7 0 0 4 2"), ("x-x-x-x-x-x-x-x-", "0 0 2 4 7 4 2 a"))   # サビ: 8分で走る
BB = (("x---x---x---x---", "0 0 0 4"), ("x---x---x-x-x-x-", "0 0 4 2 a 7"))
GR_ = {"verse": [dict(k="X..x..x...X..x..", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X..x..x...X.....", s="....X.......X..o", h="x.x.x.x.x.x.x.xO")],   # A: 3-3-2 のキック
       "pre": [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.......X.x.....", s="....X.......X.x.", h="x.x.x.x.x.x.x.x.")],
       "pre2": [dict(k="X...X...X...X...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X...X...", s="....X...X.x.X.x.", h="x.x.x.x.x.x.x.x.")],   # B の後半: 4分のキックでのぼる
       "cho": [dict(k="X.x.....X.x...x.", s="....X.......X...", h="x.x.x.x.x.x.x.O."), dict(k="X.x...x.X.x.....", s="....X.......X..o", h="x.x.x.x.x.x.O.x.")],   # サビ: 8分のハイハットで走り、小節の終わりだけ開く
       "solo": [dict(k="X.x.....X.x...x.", s="....X.......X...", h=NO, c="r.u.r.u.r.u.r.u."), dict(k="X.x...x.X.x.....", s="....X..o....X...", h=NO, c="r.u.r.u.r.u.r.u.")],
       "tom": [dict(k="X.......X.......", s=NO, h="..x...x...x...x.", t="......4.....4..."), dict(k="X.......X..x....", s="............X...", h="..x...x...x...x.", t="......4...4.4...")],   # Cメロ: タムのグルーヴ
       "still": [dict(k="X...............", s=NO, h="x...x...x...x...", t=NO, c=NO), dict(k="X.......X.......", s=NO, h="x...x...x...x...", t=NO, c=NO)]}

# ================= 自転車のベル: 高いグロッケンの「チリンチリン」 =================
RING = "E6:0.25 E6:0.25 R:0.25 E6:0.25 E6:0.5"
def bell(b, at, twice=True):
    s = RING + (" R:0.5 " + RING if twice else "")
    L_ = sum(float(x.split(":")[1]) for x in s.split())
    rest = 4 - at - L_
    BELL.bar(b, (f"R:{at:g} " if at else "") + s + (f" R:{rest:g}" if rest > 1e-6 else ""))
def lo_of(b): return G2.low_shape(simple(S.chords[b]), with_third=True)
# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:                               # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        pl = phrase(ln, MODE[kd]); LEAD.bar(b, pl); LEAD2.bar(b, pl)
    if n == "はじまり":                                   # ベルだけ → クリーンのギター → キックとスネアがのぼって前奏へ
        if i == 0: bell(b, 0)
        if i >= 1: SR.bar(b, "D-------D-u-D-u-" if i < 3 else "D-u-D-u-D-u-D-u-", sh_open(b))
        if i == 2: put_bar(D, b, dict(k="X...X...X...X...", s=NO, h=NO, t=NO, c=NO))
        if i == 3: put_bar(D, b, dict(k="X...X...X...X...", s="x.x.x.x.xxxxXXXX", h=NO, t=NO, c=NO)); RIS.bar(b, "D4:4")
    elif n in ("前奏", "間奏"):                           # 全員で走りだす。主役のフック
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); held(PAD, b, 64, "?:4"); bline(b, *BC[i % 4])
        drum(b, "cho", fill=fill_at(i, L), crash_=i % 4 == 0, i=i)
    elif kd == "verse":                                  # A: 3-3-2 のキック。歪みはすき間のあるかき鳴らし、クリーンは8分で動く
        SL.bar(b, ST_A[i % 2], lo_of(b)); SR.arp(b, ARP_R[i % 2], sh_open(b))
        drum(b, "verse", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i == 0, i=i); bline(b, *BV[i % 4])
        if n == "A2" and i >= 8: held(PIANO, b, 67, "R:1 ?:1, R:1 ?:1,")
    elif kd == "pre":                                    # B: のぼっていく。後半は4分のキック、最後は ♭VI・♭VII（C・D）で空へ
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2])
        drum(b, "pre" if i < 4 else "pre2", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BB[i % 2])
        held(PAD, b, 62 + i // 2, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
    elif kd == "chorus":                                 # サビ: 頭打ちのオープンハイハットで走る。8小節ごとの句の終わりにベル
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); held(PAD, b, 64, "?:4"); held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
        drum(b, "cho", fill=fill_at(i, L), crash_=i % 4 == 0, i=i); bline(b, *BC[i % 4])
        if i % 8 == 7: bell(b, 2.5, twice=False)
    elif n == "ソロ":                                     # 主役のシンセのソロ。ライドのベルで
        strum(b, ST_B[i % 2], ST_C[i % 4]); held(PAD, b, 64, "?:4"); bline(b, *BC[(i + 1) % 4])
        drum(b, "solo", fill=fill_at(i, L) if i % 8 == 7 else None, crash_=i % 8 == 0, i=i)
    elif n == "Cメロ":                                    # タムのグルーヴ。歪みは休み、クリーンの分散和音とピアノ
        SR.arp(b, ARP_R[i % 2], sh_open(b)); held(PAD, b, 62, "?:4"); held(PIANO, b, 64, "R:2 ?:2,")
        bline(b, "x-------x-------", "0 4"); drum(b, "tom", fill="lin8" if last else None, crash_=i == 0, i=i)
        if last: RIS.bar(b, "D4:4")
    elif n == "落ちサビ":                                 # 歌とクリーンのギターとピアノだけ。ハイハットが4分で刻む
        SR.bar(b, "D-------D-------", sh_open(b)); held(PIANO, b, 64, "?:2, ?:2,")
        drum(b, "still", i=i)
        if last: put_bar(D, b, dict(k="X...............", s="........x.x.xxXX", h=NO, t=NO, c=NO)); RIS.bar(b, "D4:4")
    elif n == "後奏":                                     # フックのあと、全員で E をのばして、その上でベル
        if i < 8:
            strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); held(PAD, b, 64, "?:4"); bline(b, *BC[i % 4])
            drum(b, "cho", fill=fill_at(i, 8) if i == 7 else ("lin4" if i % 4 == 3 else None), crash_=i % 4 == 0, i=i)
        elif i == 8:
            SL.bar(b, "D---------------", lo_of(b)); SR.bar(b, "D---------------", sh_open(b)); held(PAD, b, 64, "?:16")
            bline(b, "x---------------", "0"); put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="C..............."))
        elif i == 10: bell(b, 0)
        elif i == 12: bell(b, 1, twice=False)
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0
S.desc = ("仮: 眠れない辞書のシンプルさを見本に、170 で書いた歌もののポップロック。ホ長調・転調なし。コンセプト「爽快な空の下・駆ける自転車」。この曲だけの音「自転車のベル」（高いグロッケンのチリンチリン）。"
          "ベルだけで始まり、A は3-3-2 のキック、サビは頭打ちのオープンハイハットで走り、B の終わりは ♭VI・♭VII（C・D）で空へ抜ける。Cメロはタムのグルーヴ、最後は全員で E をのばしてベル。左右ともクリーン（左はかき鳴らし、右は分散和音）。自作")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path)
for _st in (SL, SR): _st.velocity(js)
save(path, js)
final_gain(path, {"はじまり": 2.8, "サビ頭": 1.8, "前奏": 1.6, "A1": 2.0, "B1": 1.75, "サビ1": 1.7, "間奏": 1.5, "A2": 1.0, "サビ2": 1.9, "ソロ": 1.6, "Cメロ": 1.8, "落ちサビ": 1.8, "サビ3": 2.1, "大サビ": 2.2, "後奏": 1.6})
scene_gain(path, S, {"A1": 0.85, "A2": 0.88, "サビ1": 1.12, "サビ2": 1.15, "Cメロ": 0.92, "落ちサビ": 0.85, "サビ3": 1.2, "大サビ": 1.25, "後奏": 1.05}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.3; js["guitarWobble"] = False; js["swing16"] = 0.0; js["grooveFeel"] = "pushed"
MIXDB = {"指弾き": -4.0, "ピアノ": 6.0, "ギター": 3.0, "主役": 6.7, "主役の重ね": -4, "うしろの広がり": -0.5, "ベル": 2.0}     # ミックスダウン（サビ1 44+16）で測って決めた: 主役 +1.7
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろの広がり"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":                                     # A: 風を切って、軽く。裏の音は弱く、句の終わりは短く切る
            if x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                     # B: ペダルに力をこめる。句の頭は強く、上がる線をしゃくる
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
            if x["tail"] and L_ >= 2: mk += "~"
        elif k == "chorus":                                  # サビ: 空へ。高い E5・F#5 はしゃくって強く、句の頭は強く、のばしはゆらす
            if x["midi"] >= 76: mk += "!/"
            elif x["head"]: mk += "!"
            elif L_ <= 0.5 and x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "bridge":                                  # Cメロ・落ちサビ: ころんでも、の語りかけ。短い音は弱く、のばしはゆらす
            if L_ <= 0.5: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 18, "bridge": 12, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.1, slash=0.35, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.1, "pre": 0.04, "chorus": 0.14, "bridge": -0.18}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("大サビ", 0, 8, Key("E", "major", 4))], steps=2, vol=0.28)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
