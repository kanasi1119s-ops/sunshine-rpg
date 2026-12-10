# U16-03「天國の手紙」（仮。はじめは「天國ゆきの手紙」→ 2026-12-11 人間「曲名のゆきはなしでいいかな」で「ゆき」を取った）— 2026-12-11 人間「次眠れない辞書みたいな曲をテンポ145で作って。コンセプトは天國」（BGM と歌入りの両方）
# 眠れない辞書のシンプルさ（主役のシンセ・クリーンギター左右・指弾きのベース・Naked Drums・目立たないピアノと広がり、転調なし）を見本に、145 で書いた新しい曲。
# 物語: 空の上にいるきみへ、言えなかった「ありがとう」を便せんに書いては消して、紙ひこうきにして風に乗せる。返事はいらない。きみのぶんも笑って生きていく。
# この曲だけの音: 「空の鈴」。高く澄んだベルが、歌の句の終わりに上へ答える。最後のサビでは主役と鈴が同じ旋律をいっしょに鳴らす。終わりは鈴だけが上へ昇って消える。
# 形: はじまり（広がりだけでサビの頭）→ 前奏 → A1 → B1 → サビ1（4つ打ち）→ 間奏 → A2 → B2 → サビ2 → 間奏2（ソロ）→ Cメロ（タムだけ・D♭とE♭）→ 落ちサビ → サビ3 → 昇る
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("99", "u16-03-tengoku", "天國の手紙（仮）", "A Letter to Heaven", 145, 4, "F", "major", "歌もののポップロック（145・眠れない辞書の形を見本に）")
S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.14"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.45

CHO = ["Bbmaj7", "C", "Am7", "Dm7", "Gm7", "C7sus4", "Fmaj7", "A7", "Bbmaj7", "C", "Am7", "D7", "Gm7", "Dbmaj7", "Bb/C", "C7"]
HK = ["Fmaj7", "Am7", "Bbmaj7", "C"]
CH = {"はじまり": CHO[:4], "前奏": HK * 2,
      "A1": ["Fmaj7", "C/E", "Dm7", "F7", "Bbmaj7", "Bbm6", "Am7", "D7", "Gm7", "C7", "Fmaj7", "Dm7", "Bbmaj7", "C/Bb", "Gm7", "C7sus4"],
      "B1": ["Gm7", "Am7", "Bbmaj7", "C", "Gm7", "Am7", "Dbmaj7", "C7sus4"], "サビ1": CHO, "間奏": ["Dm7", "Am7", "Bbmaj7", "C"] + HK}
CH["A2"] = CH["A1"]; CH["B2"] = CH["B1"]; CH["サビ2"] = CHO; CH["間奏2"] = ["Dm7", "Bbmaj7", "F/A", "C"] * 2
CH["Cメロ"] = ["Dbmaj7", "Eb6", "Fmaj7", "Dm7", "Dbmaj7", "Eb6", "Csus4", "C7"]
CH["落ちサビ"] = CHO[:8]; CH["サビ3"] = CHO; CH["昇る"] = ["Fmaj7", "Am7", "Bbmaj7", "Bbm6", "Fmaj7", "Fmaj7", "Fmaj9", "Fmaj9"]
KIND = {"はじまり": "intro", "前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "間奏2": "solo", "Cメロ": "bridge", "落ちサビ": "bridge", "サビ3": "chorus", "昇る": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {5, 7, 9, 10, 0, 2, 4}

# ================= 旋律（歌の高さで書く）=================
M_A = ["R:0.5 A4:0.5 A4:0.5 C5:0.5 A4:0.75 G4:0.25 F4:1", "E4:0.5 G4:0.5 C5:1 B4:0.5 G4:0.5 R:1",
       "R:0.5 F4:0.5 A4:0.5 C5:0.5 D5:1.5 C5:0.5", "C5:0.5 A4:0.5 Eb5:0.75 D5:0.25 C5:0.5 A4:0.5 R:1",
       "R:0.5 D5:0.5 D5:0.5 C5:0.5 Bb4:0.5 A4:0.5 F4:0.5 G4:0.5", "G4:0.5 Bb4:0.5 Db5:1 C5:0.5 Bb4:0.5 R:1",
       "R:0.5 C5:0.5 E5:0.5 D5:0.5 C5:0.5 A4:0.5 G4:1", "F#4:0.5 A4:0.5 C5:0.5 D5:0.5 C5:1 R:1",
       "R:0.5 Bb4:0.5 D5:0.5 F5:0.5 F5:1 D5:1", "E5:0.75 D5:0.25 C5:0.5 Bb4:0.5 G4:1 R:1",
       "A4:0.5 C5:0.5 E5:1.5 D5:0.5 R:1", "R:0.5 C5:0.5 A4:0.5 F4:0.5 A4:1 C5:1",
       "R:0.5 D5:0.5 F5:0.5 D5:0.5 C5:0.5 A4:0.5 Bb4:1", "C5:1 E5:0.5 D5:0.5 C5:1 Bb4:1",
       "R:0.5 Bb4:0.5 A4:0.5 G4:0.5 F4:0.5 D5:1.5", "C5:0.5 Bb4:0.5 C5:0.5 D5:0.5 F5:1 R:1"]
M_B = ["R:1 D5:0.5 D5:0.5 C5:0.5 Bb4:0.5 A4:0.5 Bb4:0.5", "C5:0.75 C5:0.25 E5:0.5 D5:0.5 C5:1 G4:0.5 R:0.5",
       "R:0.5 F4:0.5 A4:0.5 C5:0.5 D5:0.5 F5:0.5 D5:0.5 C5:0.5", "E5:1 D5:0.5 C5:0.5 G4:1 R:1",
       "R:0.5 Bb4:0.5 D5:0.5 F5:0.5 F5:0.5 E5:0.5 D5:1", "C5:0.5 E5:0.5 F5:1 E5:0.5 D5:0.5 C5:1",
       "R:0.5 F5:0.5 Eb5:0.5 Db5:0.5 C5:0.5 Ab4:0.5 C5:1", "Bb4:1 C5:1 F5:2"]
M_C = ["R:0.5 D5:0.5 F5:1 D5:0.5 C5:0.5 A4:1", "R:0.5 E5:0.5 F5:1 E5:0.5 D5:0.5 C5:1",
       "C5:0.5 C5:0.5 E5:0.5 D5:0.5 C5:0.5 A4:0.5 G4:1", "A4:0.5 C5:0.5 D5:1.5 C5:0.5 R:1",
       "R:0.5 Bb4:0.5 D5:0.5 F5:0.5 F5:0.5 D5:0.5 C5:1", "Bb4:0.5 C5:0.5 F5:1 E5:0.5 C5:0.5 R:1",
       "R:0.5 A4:0.5 C5:0.5 E5:0.5 F5:0.5 E5:0.5 C5:1", "C#5:0.5 E5:0.5 D5:0.5 C#5:1.5 R:1",
       "R:0.5 D5:0.5 F5:1 D5:0.5 C5:0.5 A4:1", "R:0.5 C5:0.5 F5:1 F5:0.5 E5:0.5 D5:1",
       "C5:0.5 E5:0.5 E5:0.5 D5:0.5 C5:1 A4:1", "D5:1.5 C5:0.5 A4:1 R:1",
       "R:0.5 G4:0.5 Bb4:0.5 D5:0.5 F5:0.5 D5:0.5 C5:1", "R:0.5 Ab4:0.5 C5:0.5 F5:0.5 Eb5:0.5 Db5:0.5 C5:1",
       "R:0.5 D5:0.5 C5:0.5 Bb4:0.5 A4:0.5 Bb4:0.5 C5:1", "E5:1 D5:1 C5:2"]
M_CM = ["F4:1 Ab4:0.5 C5:0.5 Db5:1 C5:1", "G4:1 Bb4:0.5 C5:0.5 Eb5:1 C5:1", "A4:1 C5:0.5 E5:0.5 F5:1 E5:1", "D5:1.5 C5:0.5 C5:1 R:1",
        "R:0.5 Ab4:0.5 C5:0.5 F5:0.5 F5:1 Eb5:1", "R:0.5 Bb4:0.5 Eb5:0.5 F5:0.5 F5:1 Eb5:1", "F5:0.5 F5:0.5 E5:0.5 F5:0.5 C5:1 F5:1", "E5:1 D5:0.5 C5:0.5 Bb4:2"]
HOOK = ["R:0.5 C5:0.5 F5:0.5 A5:0.5 G5:1 F5:1", "E5:1.5 C5:0.5 A4:1 C5:1", "R:0.5 D5:0.5 F5:0.5 Bb5:0.5 A5:1 F5:1", "G5:2 R:2",
        "R:0.5 C5:0.5 F5:0.5 A5:0.5 G5:1 F5:1", "E5:1 G5:1 C6:2", "R:0.5 D5:0.5 F5:0.5 Bb5:0.5 A5:1 F5:1", "G5:1 A5:0.5 G5:0.5 F5:2"]
SOLO = ["R:1 A5:0.5 F5:0.5 D5:1 F5:1", "D5:1.5 C5:0.5 Bb4:1 D5:1", "C5:0.5 F5:0.5 A5:1 G5:0.5 F5:0.5 C5:1", "E5:2 G5:2",
        "R:0.5 D5:0.5 F5:0.5 A5:0.5 C6:1 A5:1", "Bb5:1 A5:0.5 F5:0.5 D5:2", "C5:1 F5:1 A5:1 C6:1", "Bb5:1 G5:1 E5:2"]
MEL = {"はじまり": M_C[:4], "前奏": HOOK, "A1": M_A, "B1": M_B, "サビ1": M_C, "間奏": HOOK[4:] + HOOK[:4], "A2": M_A, "B2": M_B, "サビ2": M_C, "間奏2": SOLO,
       "Cメロ": M_CM, "落ちサビ": M_C[:8], "サビ3": M_C[:15] + ["E5:1 D5:1 C5:1 R:1"], "昇る": HOOK[:4] + ["R:4"] * 4}
for _k, _v in MEL.items():
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1].rstrip("!,")) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名なし。「ありがとう」はそのままの言葉で、空・雲・紙ひこうきはたとえで）
LYR = {"A1": ["そらのうえに", "あるという", "きみのすむ", "まちのはなし", "くものかいだん", "のぼるさき", "いつもはれて", "いるのかな",
              "びんせんに", "かくことば", "けしては", "またかいて", "かみひこうき", "にしてみる", "とどくかな", "かぜにのせ"],
       "A2": ["きみのいない", "はるがきた", "さくらさく", "いつものみち", "ふたりでみてた", "ゆうやけも", "ひとりならば", "まださむい",
              "わらうこえ", "おもいだす", "たびにね", "なみだより", "さきにほほが", "ゆるむんだ", "ふしぎだね", "きみのせい"],
       "B1": ["ほんとうはね", "わかるんだよ", "とどかないのも", "それでも", "かいてしまう", "きみあてのね", "ちいさなこと", "ばかり"],
       "B2": ["そらがあおい", "そんなひには", "となりにいると", "おもえる", "めをとじれば", "きこえるんだ", "なつかしいね", "こえが"],
       "サビ1": ["そらのうえ", "くものうえ", "きみがいるばしょ", "そこまで", "とどけたいよ", "ありがとう", "いえないまま", "さよなら",
               "そらのうえ", "くものうえ", "わらうきみが", "みえる", "こちらはまだ", "いきていくよ", "きみのぶんも", "わらう"],
       "サビ2": ["ゆめのなか", "あえたよね", "いつものえがお", "そのまま", "めがさめても", "ぬくもりが", "てのひらにね", "のこるよ",
               "ゆめのなか", "またあおう", "つぎはきみに", "はなす", "きょうのことや", "あしたのこと", "ぜんぶきかせ", "たいよ"],
       "Cメロ": ["さよならは", "いわないよ", "いつかまた", "あえる", "そのひまで", "このまちで", "きみのすきな", "うたうよ"],
       "落ちサビ": ["ひこうきは", "そらたかく", "かぜをつかまえ", "きえてく", "とどいたなら", "よんでみて", "へんじなんて", "いらない"],
       "サビ3": ["そらのうえ", "くものうえ", "きみがいるばしょ", "そこまで", "とどけたいよ", "ありがとう", "いえないまま", "さよなら",
               "そらのうえ", "くものうえ", "わらうきみが", "みえる", "そらをみあげ", "こえにだして", "ありがとうと", "いうよ"]}
LYR["はじまり"] = LYR["サビ1"][:4]
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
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
LEAD = S.track("主役（夢のようなシンセ）", "lead", patch="kfbDreamLead", volume=0.2, pan=0.0, reverb=0.26,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.6}, {"type": "eq", "low": -2, "mid": 1, "midHz": 1400, "high": -2}, {"type": "pingpong", "beats": 0.75, "mix": 0.14, "feedback": 0.25}])
LEAD2 = S.track("主役の重ね（澄んだきらめき）", "lead", patch="kfbDxCrystal", volume=0.06, pan=0.0, reverb=0.25, fx=[{"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6}])
BELL = S.track("空の鈴", "bell", patch="kfbOdinGlassybell", volume=0.07, pan=0.3, reverb=0.45, fx=[{"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.6}, {"type": "pingpong", "beats": 0.75, "mix": 0.22, "feedback": 0.3}])
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.15})
CSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.24, "humanPitch": 0, "sustain": 2.2, "release": 0.6,
                     "fx": [{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.7}]}
GL = [S.track(f"Lギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.07, -0.55)) for i in range(6)]
GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.07, 0.55)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1631), G2.Strummer(GR, S, 1632)
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.04, pan=0.0, reverb=0.32) for i in range(3)]
PNL = S.track("ピアノ（左手）", "piano", volume=0.04, pan=0.0, reverb=0.32)
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadNeverending", volume=0.014, pan=(-0.3, 0.3, 0.0)[i], reverb=0.45, fx=[{"type": "filter", "kind": "lowpass", "freq": 4500, "q": 0.6}]) for i in range(3)]
VOX = [S.track(f"声のようなパッド{i + 1}", "pad", patch="kfbVowelChoir", volume=0.01, pan=(-0.4, 0.4, 0.0)[i], reverb=0.5, fx=[{"type": "filter", "kind": "lowpass", "freq": 4500, "q": 0.6}]) for i in range(3)]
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
def strum(b, pl, pr):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=66, top_hi=74, groups=((2, 3, 4), (3, 4, 5)))
    SL.bar(b, pl, lo); SR.bar(b, pr, TRI[0])
ARP_R = ("0-3-2---4-3-1---", "0---3-2-4---2-1-")          # A: 間をあけた分散和音（なぞるだけにしない並び）
ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D-U-D-u-D-U-")
ST_B = ("D-------D-u-D-u-", "D---D-u-D-u-D---")
ST_C = ("D-u-D-u-D-u-D-u-", "D---D-u-D-u-D-u-", "D-u-D-U-D-u-D-u-", "D-u-D---D-u-D-U-")
def bline(b, pat, steps, lo=28):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); r = lo + ((PCX[bn] - lo) % 12)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
BV = (("x-------x-x-----", "0 0 4"), ("x-----x---x-----", "0 4 2"), ("x-------x---x---", "0 7 4"), ("x-----x-----x---", "0 2 a"))   # この曲の型（ハーフタイムの A）
BC = (("x---x---x---x---", "0 0 0 0"), ("x---x---x---x-x-", "0 0 0 4 2"), ("x---x---x---x---", "0 7 0 4"), ("x---x---x-x-x---", "0 0 4 2 a"))   # 4つ打ちに合わせた4分
BB = (("x-x---x-x-x---x-", "0 0 0 0 4 2"), ("x-x---x-x-x---x-", "0 0 7 0 4 a"))
LIB = Library(seed=1631); TR = _rnd.Random(1631)
GR_ = {"half16": [dict(k="X.........x.....", s="........X.......", h="xxx.xxx.xxx.xxx."), dict(k="X.......x.x.....", s="........X.....o.", h="xxx.xxx.xxxxx.x.")],   # A: ハーフタイムに16分
       "eight": [dict(k="X.......X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X..x....X.......", s="....X.......X...", h="x.x.x.x.x.x.x.xO")],  # B
       "four": [dict(k="X...X...X...X...", s="....X.......X...", h="..O...O...O...O."), dict(k="X...X...X...X.x.", s="....X..o....X...", h="x.O.x.O.x.O.x.O.")],   # サビ: 4つ打ち
       "four2": [dict(k="X...X...X...X...", s="....X.......X...", h="xxOxxxOxxxOxxxOx"), dict(k="X...X...X...X.x.", s="....X..o....X.o.", h="xxOxxxOxxxOxxxOx")],
       "ride": [dict(k="X.......x.X.....", s="....X.......X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X..x....X.......", s="....X..o....X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
       "tom": [dict(k="X.......X.......", s=NO, h=NO, t="4.....4...4.....", c=NO), dict(k="X.......X.......", s=NO, h=NO, t="4.....4...4.4.4.", c=NO)]}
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
        f = LIB.gmd_fill_bar(bpm=145, energy=(0.45, 0.9))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    return "lin4" if i % 4 == 3 else None

# ================= 空の鈴: 歌（旋律）が2拍以上休む所で、和音の音を上へ3つ =================
def rests_of(line):
    out, t = [], 0.0
    for x in line.split():
        L = float(x.split(":")[1].rstrip("!,"))
        if x.startswith("R"): out.append((t, t + L))
        t += L
    return out
def bell_answer(b, line, k):
    r = [x for x in rests_of(line) if x[1] - x[0] >= 1 - 1e-6 and x[0] >= 2 - 1e-6]
    if not r: return
    a = r[-1][0]; ts = [m for m in range(79, 98) if m % 12 in {v % 12 for v in voice(S.chords[b], 60, 4)}]
    sh = [(0, 1, 2), (1, 2, 3), (0, 2, 3), (1, 3, 4)][k % 4]; ns = [ts[min(q, len(ts) - 1)] for q in sh]
    L = r[-1][1] - a
    BELL.bar(b, f"R:{a:g} {N(ns[0])}:{L / 4:g} {N(ns[1])}:{L / 4:g} {N(ns[2])}:{L / 2:g}" + (f" R:{4 - a - L:g}" if 4 - a - L > 1e-6 else ""))
def lo_of(b): return G2.low_shape(simple(S.chords[b]), with_third=True)
# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:                               # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        pl = phrase(ln, MODE[kd]); LEAD.bar(b, pl); LEAD2.bar(b, pl)
    if n == "サビ3" and VOCAL is False: pass
    if n == "サビ3": BELL.bar(b, phrase(ln, "chorus").replace("!", "")) if not VOCAL else None   # 最後のサビ（BGM）: 主役と鈴が同じ旋律
    elif kd in ("chorus", "verse") and ln != "R:4": bell_answer(b, ln, i)
    if n == "はじまり":                                   # 広がりの音だけでサビの頭
        held(PAD, b, 62, "?:4"); held(VOX, b, 64, "?:4")
        if VOCAL: held(PIANO, b, 67, "?:2, R:0.5 ?:1.5,")   # 歌入り: 歌の下に薄いピアノの和音を置いて、始まりが細くなりすぎないように
        if VOCAL: bell_answer(b, ln, i)                       # 歌が休む所に空の鈴（ここで音がやせて聞こえないように）
        if last: RIS.bar(b, "D4:4"); put_bar(D, b, dict(k=NO, s="........x.x.xxXX", h=NO, t=NO, c=NO))
    elif n in ("前奏", "間奏"):                           # バンドが入り、鈴のフック（主役）
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); held(PAD, b, 64, "?:4"); bline(b, *BC[i % 4])
        drum(b, "four", fill=fill_at(i, L), crash_=i == 0, i=i)
        held(PIANO, b, 69, "R:0.5 ?:0.5, R:1 ?:0.5, R:1.5")
    elif kd == "verse":                                  # A: 右は間をあけた分散和音、左は頭だけ。ハーフタイムに16分のハイハット
        SR.arp(b, ARP_R[i % 2], sh_open(b))
        if i >= 8 or n == "A2": SL.bar(b, "D-------D-------" if i % 2 else "D---------------", lo_of(b))
        drum(b, "half16", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i == 0, i=i); bline(b, *BV[i % 4])
        if n == "A2" and i >= 8: held(PIANO, b, 64, "R:1 ?:1, R:1 ?:1,")
    elif kd == "pre":                                    # B: 8ビートで少しずつ上がる
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2]) if i < 4 else strum(b, ST_8[i % 2], ST_8[(i + 1) % 2])
        drum(b, "eight", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BB[i % 2])
        held(PAD, b, 62 + i // 2, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
    elif kd == "chorus":                                 # サビ: 4つ打ちで明るく。サビ2 は声のようなパッド、サビ3 は16分のハイハット
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); held(PAD, b, 64, "?:4"); held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
        if n == "サビ2": held(VOX, b, 66, "?:4")
        drum(b, "four2" if n == "サビ3" and i >= 8 else "four", fill=fill_at(i, L), crash_=i % 4 == 0, i=i); bline(b, *BC[(i + 1) % 4])
    elif n == "間奏2":                                   # 主役のシンセのソロ。ライド
        SL.bar(b, ST_8[i % 2], lo_of(b)); SR.arp(b, ARP_R[i % 2], sh_open(b)); bline(b, *BB[i % 2])
        drum(b, "ride", fill=fill_at(i, L), crash_=i % 4 == 0, i=i); held(PAD, b, 64, "?:4")
    elif n == "Cメロ":                                   # ドラムはタムだけ。調の外の和音（D♭・E♭）で空へ浮く
        SR.arp(b, ARP_R[i % 2], sh_open(b)); held(PAD, b, 62, "?:4"); held(VOX, b, 65, "?:4")
        PNL.bar(b, f"{N(low_root(S.chords[b], 40))}:4,"); bline(b, "x-------x-------", "0 4")
        drum(b, "tom", fill="lin8" if last else None, crash_=i == 0, i=i)
        if last: RIS.bar(b, "D4:4")
    elif n == "落ちサビ":                                # ギターと歌だけ。後半にピアノ
        SR.arp(b, ARP_R[i % 2], sh_open(b))
        if i >= 4: held(PIANO, b, 62, "R:1 ?:3,")
        if last: put_bar(D, b, dict(k=NO, s="........x.x.xXxX", h=NO, t=NO, c=NO)); RIS.bar(b, "D4:4")
    elif n == "昇る":                                    # バンドが1つずつ抜け、鈴だけが上へ昇って消える
        if i < 2: strum(b, ST_C[i], ST_C[i + 2]); bline(b, *BC[i]); drum(b, "four", crash_=i == 0, i=i)
        elif i < 4: SR.arp(b, ARP_R[i % 2], sh_open(b)); bline(b, "x---------------", "0"); drum(b, "half16", i=i)
        elif i < 6: SR.arp(b, ARP_R[i % 2], sh_open(b))
        if i < 6: held(PAD, b, 64, "?:4")
        if i >= 4:
            ts = [m for m in range(77, 103) if m % 12 in {5, 9, 0, 4, 7}]                    # F・A・C・E・G（Fmaj9）を上へ
            st = (i - 4) * 4
            BELL.bar(b, " ".join(f"{N(ts[min(st + q, len(ts) - 1)])}:1" for q in range(4)) if i < 7 else f"{N(ts[-1])}:2 R:2")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0
S.desc = ("仮: 眠れない辞書のシンプルさを見本に、145 で書いた歌もののポップロック。ヘ長調・転調なし。コンセプト「天國」。空の鈴（高く澄んだベル）が句の終わりに上へ答え、最後のサビ（BGM）では主役と同じ旋律、終わりは鈴だけが上へ昇って消える。"
          "広がりの音だけでサビの頭から始まり、A はハーフタイムに16分、サビは4つ打ち、Cメロはタムだけで D♭・E♭ の和音。自作")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path)
for _st in (SL, SR): _st.velocity(js)
save(path, js)
final_gain(path, {"はじまり": 3.0 if not VOCAL else 3.6, "前奏": 2.0 if not VOCAL else 2.5, "A1": 2.2, "B1": 1.2, "サビ1": 1.8, "間奏": 1.5, "A2": 1.0, "B2": 1.2, "サビ2": 2.0, "間奏2": 1.6, "Cメロ": 1.8, "落ちサビ": 1.6, "サビ3": 2.3, "昇る": 1.6})
scene_gain(path, S, {"A1": 0.85, "A2": 0.88, "サビ1": 1.15, "サビ2": 1.18, "Cメロ": 0.95, "落ちサビ": 0.85, "サビ3": 1.25, "昇る": 1.0}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.32; js["guitarWobble"] = False; js["swing16"] = 0.0; js["grooveFeel"] = "laid"
MIXDB = {"指弾き": -4.0, "ピアノ": 6.0, "ギター": 2.0, "主役": 5.0, "主役の重ね": -4, "うしろの広がり": -0.5, "空の鈴": 4.0}     # ミックスダウン（最初のサビ）で測って決めた: 主役 −3、鈴とピアノは埋もれていたので上げる
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろの広がり"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
    MIXDB.update({"空の鈴": 6.0, "うしろの広がり": 1.5, "ピアノ": 7.0})   # 歌入り: 鈴・ピアノ・広がりを上げて、歌の休みで音がやせないように（v5 で 7.48 → 7.50）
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
        if k == "verse":                                     # A: 便せんに向かうひとりごと。裏の音は弱く、句の終わりはそっと下げる
            if x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                     # B: 気持ちが上がっていく。句の頭は強く、上がる線をしゃくる
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
            if x["tail"] and L_ >= 2: mk += "~"
        elif k == "chorus":                                  # サビ: 空へ向けて。高い F5 はしゃくって強く、句の頭は強く、のばしはゆらす
            if x["midi"] >= 77: mk += "!/"
            elif x["head"]: mk += "!"
            elif L_ <= 0.5 and x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k in ("bridge", "intro"):                       # はじまり・Cメロ・落ちサビ: そっと語りかける。短い音は弱く、のばしはゆらす
            if L_ <= 0.5: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 18, "bridge": 12, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.1, slash=0.35, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.05)
    base = {"intro": 0.02, "verse": -0.14, "pre": 0.02, "chorus": 0.12, "bridge": -0.18}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("サビ3", 0, 32, Key("F", "major", 4))], steps=2, vol=0.28)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
