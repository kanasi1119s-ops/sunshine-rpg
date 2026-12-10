# U16-02「きみの街の天気予報」（仮）— 2026-12-10 人間「次眠れない辞書みたいな曲をテンポ160で作って。コンセプトは会いたいな」（BGM と歌入りの両方）
# 眠れない辞書のシンプルさ（主役のシンセ・クリーンギター左右・指弾きのベース・Naked Drums・目立たないピアノと広がり、転調なし）を見本に、160 で書いた新しい曲。
# 物語: 遠くに住むきみ。毎朝きみの街の天気を見てしまう。きみの街は晴れ、こっちは雨。夜の電話を切れずに、週末まで指を折る。最後は「もう待たない、会いに行く」。
# この曲だけの音: 左のギター＝こっちの街（雨・低く少なめ）、右のギター＝きみの街（晴れ・高い分散和音）。最後のサビで真ん中の2本に寄ってひとつになる（会える）。
# 形: 合図（フィル）→ 前奏（いきなりバンドで「あいたいな」のフック）→ A1 → B1（2ビート）→ サビ1 → 間奏 → A2 → B2 → サビ2 → ソロ → Cメロ（ハーフタイム）→ 落ちサビ → サビ3 → 後サビ → キメで止まる
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("99", "u16-02-tenki", "きみの街の天気予報（仮）", "Weather Report for Your Town", 160, 4, "A", "major", "歌もののポップロック（160・眠れない辞書の形を見本に）")
S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.45

HK = ["A", "E/G#", "F#m7", "C#m7", "Dmaj7", "A/C#", "Bm7", "E7"]
CHO = HK + ["A", "E/G#", "F#m7", "A7", "Dmaj7", "Dm6", "A/E", "E7sus4"]
CH = {"合図": ["A"], "前奏": HK,
      "A1": ["A", "Amaj7", "F#m7", "F#m7/E", "Dmaj7", "C#m7", "Bm7", "E7sus4", "A", "A7", "Dmaj7", "Dm6", "C#m7", "F#7", "Bm7", "E7"],
      "B1": ["Dmaj7", "E", "C#m7", "F#m7", "Bm7", "C#7", "Dmaj7", "E7sus4"], "サビ1": CHO, "間奏": HK}
CH["A2"] = CH["A1"]; CH["B2"] = CH["B1"]; CH["サビ2"] = CHO; CH["ソロ"] = CHO
CH["Cメロ"] = ["Dmaj7", "E", "C#m7", "F#m", "Bm7", "E", "Amaj7", "A7", "Dmaj7", "Dm6", "C#m7", "F#7", "Bm7", "C#m7", "Dmaj7", "E7sus4"]
CH["落ちサビ"] = HK; CH["サビ3"] = CHO; CH["後サビ"] = HK; CH["走り出す"] = ["A", "A"]
KIND = {"合図": "intro", "前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "ソロ": "solo", "Cメロ": "bridge", "落ちサビ": "bridge", "サビ3": "chorus", "後サビ": "chorus", "走り出す": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {9, 11, 1, 2, 4, 6, 8}

# ================= 旋律（歌の高さで書く。8分が基本で 160 でも歌える速さ）=================
# v2: 「休み半拍＋8分5つ＋4分」の小節が多く、旋律のリズムがほかの曲と 64% 似ていた → その小節を4つの形（休み1拍・3つめをのばす・付点・休み1拍半）に回して書き直した
M_A = ["R:1 E4:0.5 A4:0.5 C#5:1 B4:0.5 A4:0.5", "G#4:1 A4:0.5 B4:0.5 C#5:0.5 B4:0.5 R:1",
       "R:1 A4:0.5 A4:0.5 B4:0.5 C#5:0.5 E5:0.5 C#5:0.5", "B4:1 A4:1 F#4:1 R:1",
       "R:0.5 F#4:0.5 A4:0.5 C#5:1 B4:0.5 A4:0.5 F#4:0.5", "E4:0.5 G#4:0.5 B4:1 C#5:1 R:1",
       "R:0.5 D5:0.5 C#5:0.5 B4:0.5 A4:1 F#4:1", "A4:0.5 B4:0.5 A4:0.5 F#4:0.5 E4:1 R:1",
       "R:1 E4:0.5 A4:0.5 C#5:1 E5:0.5 C#5:0.5", "B4:0.5 A4:0.5 G4:0.5 A4:0.5 B4:0.5 C#5:1.5",
       "R:0.5 D5:0.75 C#5:0.25 A4:0.5 F#4:0.5 A4:0.5 C#5:1", "B4:0.5 A4:0.5 F4:0.5 A4:0.5 D5:1 R:1",
       "R:1 E4:0.5 G#4:0.5 B4:1 C#5:0.5 B4:0.5", "A#4:1 C#5:0.5 E5:0.5 C#5:1 A#4:1",
       "R:1.5 B4:0.5 C#5:0.25 D5:0.25 C#5:0.5 B4:0.5 A4:0.5", "G#4:1 B4:0.5 D5:0.5 E5:1 R:1"]
M_B = ["R:1 F#4:0.5 A4:0.5 B4:0.5 C#5:0.5 D5:0.5 C#5:0.5", "R:0.5 B4:0.5 C#5:0.5 D5:1 E5:0.5 D5:0.5 B4:0.5",
       "C#5:0.5 B4:0.5 G#4:0.5 B4:0.5 E5:1 R:1", "C#5:0.5 B4:0.5 A4:1 F#4:1 R:1",
       "R:0.5 D5:0.75 E5:0.25 F#5:0.5 E5:0.5 D5:0.5 B4:1", "R:1.5 G#4:0.5 B4:0.25 C#5:0.25 F5:0.5 C#5:0.5 B4:0.5",
       "R:1 A4:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:0.5", "B4:1 D5:1 E5:2"]
M_C = ["R:0.5 C#5:0.5 E5:0.5 E5:1 C#5:0.5 A4:1", "R:0.5 B4:0.5 E5:0.5 E5:1 B4:0.5 G#4:1",
       "R:0.5 A4:0.5 C#5:0.5 F#5:1 E5:0.5 C#5:0.5 A4:0.5", "B4:1.5 G#4:0.5 E4:1 R:1",
       "R:0.5 F#4:0.75 A4:0.25 D5:0.5 C#5:0.5 D5:0.5 E5:1", "R:0.5 E5:0.5 C#5:0.5 A4:0.5 C#5:1 E5:1",
       "R:1.5 D5:0.5 C#5:0.25 B4:0.25 A4:0.5 B4:0.5 D5:0.5", "D5:0.5 C#5:0.5 B4:1 G#4:1 R:1",
       "R:0.5 C#5:0.5 E5:0.5 E5:1 C#5:0.5 A4:1", "R:0.5 B4:0.5 E5:0.5 F#5:1 E5:0.5 B4:1",
       "R:1 A4:0.5 C#5:0.5 E5:0.5 F#5:0.5 E5:0.5 C#5:0.5", "E5:1 C#5:1 A4:1 R:1",
       "R:0.5 D5:0.5 E5:0.5 F#5:1 E5:0.5 D5:0.5 C#5:0.5", "R:0.5 D5:0.5 F5:0.5 E5:1 D5:0.5 B4:1",
       "C#5:1 E5:1 A4:1 C#5:1", "B4:0.5 A4:0.5 B4:1 E5:1 R:1"]
M_CM = ["F#4:1 A4:0.5 C#5:0.5 E5:1 C#5:1", "B4:1 G#4:0.5 B4:0.5 E5:1 D5:1", "C#5:1 B4:0.5 G#4:0.5 E4:1 G#4:1", "A4:1.5 G#4:0.5 F#4:1 R:1",
        "D5:1 C#5:0.5 B4:0.5 A4:1 F#4:1", "G#4:1 B4:0.5 D5:0.5 E5:1.5 R:0.5", "C#5:1 B4:0.5 A4:0.5 G#4:1 A4:1", "B4:1.5 A4:0.5 G4:1 R:1",
        "R:0.5 F#4:0.5 A4:0.5 D5:0.5 F#5:1 E5:1", "R:0.5 F4:0.5 A4:0.5 D5:0.5 F5:1 E5:1", "R:0.5 E4:0.5 G#4:0.5 C#5:0.5 E5:1 B4:1", "A#4:1.5 C#5:0.5 E5:1 R:1",
        "R:0.5 B4:0.75 C#5:0.25 D5:0.5 E5:0.5 F#5:0.5 D5:1", "R:0.5 E5:0.5 C#5:0.5 B4:0.5 G#4:1 E5:1", "R:1.5 F#4:0.5 A4:0.25 D5:0.25 E5:0.5 F#5:0.5 E5:0.5", "E5:2 D5:1 B4:1"]
SOLO = ["R:1 E5:0.5 F#5:0.5 E5:1 C#5:1", "B4:1.5 G#4:0.5 B4:1 E5:1", "C#5:0.5 E5:0.5 A5:1 G#5:0.5 F#5:0.5 E5:1", "C#5:2 R:2",
        "R:0.5 D5:0.5 F#5:0.5 A5:0.5 G#5:1 F#5:1", "E5:1 C#5:1 A4:1 C#5:1", "D5:1 F#5:0.5 E5:0.5 D5:1 B4:1", "B4:1 D5:1 E5:2",
        "R:1 A5:0.5 B5:0.5 A5:1 E5:1", "G#5:1.5 E5:0.5 B4:1 E5:1", "F#5:0.5 A5:0.5 C#6:1 B5:0.5 A5:0.5 F#5:1", "E5:1 G5:1 C#5:2",
        "R:0.5 F#5:0.5 A5:0.5 F#5:0.5 E5:1 D5:1", "F5:1 D5:1 B4:2", "C#5:1 E5:1 A5:2", "B5:1 A5:0.5 E5:0.5 E5:2"]
HOOK = M_C[:8]
MEL = {"合図": ["R:4"], "前奏": HOOK, "A1": M_A, "B1": M_B, "サビ1": M_C, "間奏": HOOK, "A2": M_A, "B2": M_B, "サビ2": M_C, "ソロ": SOLO,
       "Cメロ": M_CM, "落ちサビ": M_C[:8], "サビ3": M_C, "走り出す": ["R:4", "R:4"]}
MEL["後サビ"] = HOOK[:7] + ["D5:0.5 C#5:0.5 B4:0.5 C#5:0.5 E5:2"]
for _k, _v in MEL.items():
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1].rstrip("!,")) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名なし。「あいたいな」はそのままの言葉で、天気や空はたとえで）
LYR = {"A1": ["けさもまた", "ひらいてる", "きみのまちの", "てんき", "はれのしるし", "こちらは", "あめふりで", "わらえない",
              "おなじそら", "つながるのに", "くもがひとつ", "じゃまをする", "えきまでの", "みちのりで", "なんかいめの", "ためいき"],
       "A2": ["よるになり", "でんわごし", "おやすみいう", "けれど", "きりたくない", "このおと", "まくらもと", "のこるよる",
              "こよみのひ", "ぬりつぶして", "あといくつの", "よるをこえ", "とおいまち", "ゆうやけを", "おもいうかべ", "ねむるよ"],
       "B1": ["きみのこえが", "ききたいのは", "わがままね", "わかるよ", "それでもまた", "すきなきもち", "かくせなくて", "こぼす"],
       "B2": ["ちかづいてく", "しゅうまつまで", "かぞえてる", "きょうから", "まどのそとの", "ちいさなかぜ", "きみのまちへ", "ふけよ"],
       "サビ1": ["あいたいな", "あいたいな", "そらのむこう", "きみに", "はれたひにも", "あめのひも", "となりにいて", "ほしいよ",
               "あいたいな", "いますぐに", "とどかなくて", "いいよ", "こころだけは", "さきにいく", "きみまで", "とんでく"],
       "サビ2": ["あいたいな", "あいたいな", "よるのでんわ", "きれず", "ねむれなくて", "ほしをみる", "おなじほしを", "みてるの",
               "あいたいな", "しゅうまつに", "まどをあけて", "まつよ", "ことばよりも", "はしりだす", "このむね", "ふるえる"],
       "Cメロ": ["とおくても", "へいきだと", "いいきかせ", "てきた", "つよがりの", "よろいを", "ぬいだなら", "なみだ",
               "あいたいと", "いえたこと", "それだけで", "すこし", "つよくなれた", "きがしてる", "だからいまは", "いこう"],
       "落ちサビ": ["あいたいな", "ひとりごと", "まどにかけば", "くもる", "ゆびでなぞる", "きみのなを", "けさないまま", "あさまで"],
       "サビ3": ["あいたいな", "あいたいな", "そらのむこう", "きみに", "はれたひにも", "あめのひも", "となりにいて", "ほしいよ",
               "あいたいな", "いますぐに", "とどかなくて", "いいよ", "もうまたない", "あいにいく", "いまから", "はしるよ"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

def phrase(s, mode):
    """シンセの緩急: A は裏の短い音を切って弱く、サビは頭とのばす音を強く、落ちはそっと"""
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
LEAD = S.track("主役（明るいシンセ）", "lead", patch="brightLead", volume=0.24, pan=0.0, reverb=0.22,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6}, {"type": "eq", "low": -2, "mid": 1, "midHz": 1500, "high": -2}, {"type": "pingpong", "beats": 0.75, "mix": 0.12, "feedback": 0.22}])
LEAD2 = S.track("主役の重ね（やわらかい丸い音）", "lead", patch="picoLeadRound", volume=0.12, pan=0.0, reverb=0.2, fx=[{"type": "filter", "kind": "lowpass", "freq": 4500, "q": 0.6}])
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.15})
CSP = lambda v, pn, hp=140, lp=None, rv=0.22: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": rv, "humanPitch": 0, "sustain": 2.0, "release": 0.5,
                     "fx": [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.7}] + ([{"type": "filter", "kind": "lowpass", "freq": lp, "q": 0.6}] if lp else [])}
GL = [S.track(f"Lギター（こっちの街・雨）{i + 1}弦め", "guitar", **CSP(0.07, -0.6, 120, 3200, 0.26)) for i in range(6)]          # くぐもった雨の音
GR = [S.track(f"Rギター（きみの街・晴れ）{i + 1}弦め", "guitar", **CSP(0.07, 0.6, 180, None, 0.22)) for i in range(6)]           # きらめく晴れの音
GCLt = [S.track(f"真ん中のギター左（会える）{i + 1}弦め", "guitar", **CSP(0.07, -0.18)) for i in range(6)]
GCRt = [S.track(f"真ん中のギター右（会える）{i + 1}弦め", "guitar", **CSP(0.07, 0.18)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1621), G2.Strummer(GR, S, 1622); CL, CR = G2.Strummer(GCLt, S, 1623), G2.Strummer(GCRt, S, 1624)
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.04, pan=0.0, reverb=0.3) for i in range(3)]
PNL = S.track("ピアノ（左手）", "piano", volume=0.04, pan=0.0, reverb=0.3)
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadBright", volume=0.012, pan=0.0, reverb=0.4, fx=[{"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.6}]) for i in range(3)]
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.02, pan=0, reverb=0.3)

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
TRI = [None]
def strum(b, pl, pr, center=False):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=66, top_hi=74, groups=((2, 3, 4), (3, 4, 5)))
    (CL if center else SL).bar(b, pl, lo); (CR if center else SR).bar(b, pr, TRI[0])
ARP_R = ("0-2-3-1-4-3-2-1-", "0-3-1-2-4-2-3-1-")          # 右（きみの街・晴れ）: 高い所で分散和音（なぞるだけにしない並び）
ST_L = ("D-------D---D---", "D---D-------D-u-")          # 左（こっちの街・雨）: 低い和音を少なめに
ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D-U-D-u-D-U-")          # 8分のかき鳴らし
ST_C = ("D-u-D-u-D-u-D-u-", "D---D-u---u-D-u-", "D-u-D-u-D-u-D-U-", "D-u-D---D-u-D-u-")
def bline(b, pat, steps, lo=28):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); r = lo + ((PCX[bn] - lo) % 12)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
BV = (("x---x---x---x-x-", "0 0 4 0 2"), ("x---x---x-x---x-", "0 0 0 4 7"), ("x---x---x---x---", "0 0 4 4"), ("x---x-x---x---x-", "0 0 2 4 a"))   # この曲の型（8分の歩き）
BC = (("x-x-x-x-x-x-x-x-", "0 0 0 0 4 4 7 4"), ("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 4 a"), ("x-x-x-x-x-x-x-x-", "0 0 7 7 4 4 2 0"), ("x-x-x-x-x---x-x-", "0 0 0 0 4 2 a"))
B2 = (("x-------x-------", "0 4"), ("x-------x-------", "0 a"))
LIB = Library(seed=1621); TR = _rnd.Random(1621)
GR_ = {"pop": [dict(k="X.....x.X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.X...x...", s="....X.......X...", h="x.x.x.x.x.x.x.xO")],   # 160 の8ビート（この曲のキック）
       "open": [dict(k="X.....x.X.....x.", s="....X.......X...", h="x.O.x.O.x.O.x.O."), dict(k="X.x...x.X.......", s="....X..o....X...", h="x.O.x.O.x.O.xxO.")],
       "two": [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.......X...x...", s="....X.......X.X.", h="x.x.x.x.x.x.x.x.")],      # 2ビート
       "rimv": [dict(k="X.......X.......", s=NO, h="x.x.x.x.x.x.x.x.", c=NO), dict(k="X.....x.X.......", s=NO, h="x.x.x.x.x.x.xxx.")],
       "half": [dict(k="X.........x.....", s="........X.......", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....x...x.....", s="........X.....o.", h=NO, c="r.r.r.r.r.r.u.r.")],
       "ride": [dict(k="X.....x.X.......", s="....X.......X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x.X.....x.", s="....X..o....X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
       "tom": [dict(k="X.......X.......", s=NO, h=NO, t="4...4...4...4..."), dict(k="X.......X.......", s="............x.x.", h=NO, t="4...4...4.4.4...")]}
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
        f = LIB.gmd_fill_bar(bpm=160, energy=(0.5, 0.95))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    return "lin4" if i % 4 == 3 else None

# ================= 場面ごと =================
def lo_of(b): return G2.low_shape(simple(S.chords[b]), with_third=True)
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if VOCAL and n in LYR:                               # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
        ln = MEL[n][i]; V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif MEL[n][i] != "R:4":
        pl = phrase(MEL[n][i], MODE[kd]); LEAD.bar(b, pl); LEAD2.bar(b, pl)
    if n == "合図":
        put_bar(D, b, dict(k="X.......X.......", s="....x.x.xxXxXXXX", h=NO, t=NO, c=NO))
    elif n in ("前奏", "間奏", "後サビ"):                 # フック: いきなりバンド。左右のギターは離れたまま（後サビは真ん中）
        mid = n == "後サビ"
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4], center=mid); held(PAD, b, 64, "?:4"); bline(b, *BC[i % 4])
        drum(b, "open", fill=fill_at(i, L), crash_=i % 4 == 0, i=i)
        if mid: held(PIANO, b, 69, "R:0.5 ?:0.5, R:1 ?:0.5, R:0.5 ?:1,")
        if n == "間奏" and last: RIS.bar(b, "D4:4")
    elif kd == "verse":                                  # A: 左（雨）は低い和音を少なめ、右（晴れ）は高い分散和音。8ビート
        SL.bar(b, ST_L[i % 2], lo_of(b)); SR.arp(b, ARP_R[i % 2], sh_open(b))
        drum(b, "rimv" if i < 4 and n == "A1" else "pop", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=(i == 4 and n == "A1") or (i == 0 and n == "A2"), i=i)
        bline(b, *BV[i % 4])
        if n == "A2" and i >= 8: held(PIANO, b, 64, "R:1 ?:1, R:1 ?:1,")
    elif kd == "pre":                                    # B: 2ビートで走り出す。左右とも8分のかき鳴らし
        strum(b, ST_8[i % 2], ST_8[(i + 1) % 2]); drum(b, "two", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *B2[i % 2]) if i < 4 else bline(b, *BC[i % 4])
        if i >= 4: held(PAD, b, 62, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
    elif kd == "chorus":                                 # サビ: かき鳴らしとオープンハイハット。サビ3 は真ん中のギターに寄る
        mid = n == "サビ3"
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4], center=mid); held(PAD, b, 64, "?:4"); held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
        drum(b, "open" if (i >= 8 or mid) else "pop", fill=fill_at(i, L), crash_=i % 4 == 0, i=i); bline(b, *BC[(i + 1) % 4])
    elif n == "ソロ":                                    # ソロ: 主役のシンセ。後半8小節は右のギターが分散和音で答える
        SL.bar(b, ST_8[i % 2], lo_of(b)); bline(b, *BC[i % 4]); drum(b, "ride", fill=fill_at(i, L), crash_=i % 8 == 0, i=i)
        if i >= 8: SR.arp(b, ARP_R[i % 2], sh_open(b))
        held(PAD, b, 64, "?:4")
    elif n == "Cメロ":                                   # Cメロ: ハーフタイムとライド。前半は右だけ、後半は左右
        SR.arp(b, ARP_R[i % 2], sh_open(b))
        if i >= 8: SL.bar(b, "D-------D-------", lo_of(b))
        drum(b, "half", fill="lin8" if last else None, crash_=i == 8, i=i); bline(b, *B2[i % 2]) if i < 8 else bline(b, *BV[i % 4])
        held(PAD, b, 62, "?:4"); PNL.bar(b, f"{N(low_root(S.chords[b], 40))}:4,")
        if last: RIS.bar(b, "D4:4")
    elif n == "落ちサビ":                                # 落ちサビ: ギター（右の晴れ）と歌だけ。後半にピアノ
        SR.arp(b, ARP_R[i % 2], sh_open(b))
        if i >= 4: held(PIANO, b, 62, "R:1 ?:3,")
        if last: put_bar(D, b, dict(k=NO, s="........x.x.xXxX", h=NO, t=NO, c=NO)); RIS.bar(b, "D4:4")
    elif n == "走り出す":                                # 全員で3回キメて、ぴたっと止まる
        if i == 0:
            CL.bar(b, "D-----D-----D---", lo_of(b), feel=16); CR.bar(b, "D-----D-----D---", sh_open(b), feel=16)
            BASS.bar(b, f"{N(low_root('A', 33))}:0.75 R:0.75 {N(low_root('A', 33))}:0.75 R:0.75 {N(low_root('A', 33))}:1 R:0"); held(PIANO, b, 69, "?:0.75 R:0.75 ?:0.75 R:0.75 ?:1 R:0")
            put_bar(D, b, dict(k="X.....X.....X...", s="X.....X.....X...", h=NO, t=NO, c="C.....C.....C..."))
for _st in (SL, SR, CL, CR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0
S.desc = ("仮: 眠れない辞書のシンプルさを見本に、160 で書いた歌もののポップロック。イ長調・転調なし。コンセプト「会いたいな」。左のギター＝こっちの街（雨・くぐもる）、右＝きみの街（晴れ・きらめく）が、最後のサビで真ん中に寄る。"
          "ドラムのフィルからいきなりバンドでフック、B は2ビート、Cメロはハーフタイム、最後は全員で3回キメて止まる。自作")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path)
for _st in (SL, SR, CL, CR): _st.velocity(js)
save(path, js)
final_gain(path, {"合図": 1.0, "前奏": 1.6, "A1": 2.2, "B1": 1.2, "サビ1": 1.8, "間奏": 1.5, "A2": 1.0, "B2": 1.2, "サビ2": 2.0, "ソロ": 1.6, "Cメロ": 1.6, "落ちサビ": 1.6, "サビ3": 2.3, "後サビ": 1.8, "走り出す": 1.0})
scene_gain(path, S, {"A1": 0.85, "A2": 0.88, "サビ1": 1.15, "サビ2": 1.18, "Cメロ": 0.9, "落ちサビ": 0.85, "サビ3": 1.25, "後サビ": 1.25}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.3; js["guitarWobble"] = False; js["swing16"] = 0.0; js["grooveFeel"] = "tight"
MIXDB = {"指弾き": -4.0, "ピアノ": 2.0, "ギター": 2.0, "主役": 10.0, "主役の重ね": -4, "うしろの広がり": -0.5}     # ミックスダウン（v1 のサビ1 33+16）: 主役が伴奏より -11dB 埋もれ・ベース − ドラム +0.7 → 主役 +6・ベース -1。足りない分は主役の音量（volume）を約3倍に（gainDb だけでは上がりきらなかった）、ギター・ピアノ -1。4回めで目安の中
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
        if k == "verse":                                     # A: 朝のひとりごと。裏の音は弱く、句の終わりはそっと下げる
            if x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                     # B: 走り出す。句の頭は強く、上がる線をしゃくる
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
            if x["tail"] and L_ >= 2: mk += "~"
        elif k == "chorus":                                  # サビ:「あいたいな」の「た」（同じ高さの2つめ）を強く、高い F#5 はしゃくって強く
            if x["midi"] >= 78: mk += "!/"
            elif x["head"]: mk += "!"
            elif x["prev"] is not None and x["midi"] == x["prev"] and L_ >= 1: mk += "!"
            elif L_ <= 0.5 and x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "bridge":                                  # Cメロ・落ちサビ: 強がりを脱ぐ。全体に弱く、のばしはゆらす
            if L_ <= 0.5: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 18, "bridge": 12, "outro": 10, "intro": 8, "solo": 8},
                 scoop=0.1, slash=0.35, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.14, "pre": 0.02, "chorus": 0.12, "bridge": -0.18}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("サビ3", 0, 32, Key("A", "major", 4))], steps=2, vol=0.28)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
