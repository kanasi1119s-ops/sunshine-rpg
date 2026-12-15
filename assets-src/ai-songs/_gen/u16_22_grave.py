# U16-22「オーバーホール」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…各キャラクター事に作りましょう。」→ 12曲め（グレイブ）
#   2026-12-15 歌詞と表を見せたら「辞書崩してないよね？」→ 表を辞書の曲調に合わせて直し、「作って」
#   限界の体を自分の手で組み直し、燃やして撃ちつくし、放熱して、また動き出す。
# 眠れない辞書の曲調に戻す（ドロシー・シンデレラ・セイレーンはリズムとジャンルが辞書から離れていた。この3曲は人間の判断で今のまま残す）:
#   歌もののポップロック・まっすぐな8分（跳ねない）・104（辞書は100）・嬰ハ短調（サビはホ長調）。
#   楽器と音色は辞書と同じ（nikke_tone: 主役のモダンな音＋声のような重ね・左右のクリーンギター・指弾きのベース・目立たないピアノ・辞書の広がり・Naked Drums・部屋の響き）。
#   形も辞書の流れ: 前奏 → A1 → B1 → サビ1 → 間奏 → A2 → B2 → サビ2 → 落ち → 登る → ラスサビ → 終わり
# この曲だけの音（少しだけ）: ①ボルトを締める「ガチン」（前奏で楽器が加わる所と、場面の変わり目） ②放熱の蒸気（落ちと終わりだけ、小さく）
# 始まり: 辞書と同じくギターの分散和音だけ →「ガチン」ごとにベース、ドラムが組みつけられる。
# 終わり: ラスサビの最後でバンドがぷつりと止まり（弾切れ）、「またうごく」を歌が残す → 分散和音が静かに戻り、ピアノの1音で終わる。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")

S = Song("99", "u16-22-grave", "オーバーホール（仮）", "Overhaul", 104, 4, "E", "major", "眠れない辞書の曲調の歌もの（104・嬰ハ短調／ホ長調）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

INTRO = ["C#m9", "Amaj7", "E/G#", "F#m7", "C#m9", "Amaj7", "B6", "B"]
AC = ["C#m9", "C#m9", "Amaj7", "Amaj7", "E/G#", "E/G#", "F#m9", "B", "C#m9", "G#m7", "Amaj7", "E/G#", "F#m9", "D#m7b5", "G#7sus4", "G#7"]
BC = ["Amaj7", "B", "E/G#", "C#m9", "F#m9", "G#m7", "Amaj7", "Bsus4"]
CHO = ["E", "B/D#", "C#m9", "Amaj7", "E", "B/D#", "Cmaj7", "Bsus4", "Amaj7", "B", "G#m7", "C#m9", "F#m9", "B", "Cmaj7", "Bsus4"]
LCHO = CHO[:15] + ["E"]
CH = {"前奏": INTRO, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": INTRO, "A2": ["E/G#", "Amaj7", "C#m9", "B", "Amaj7", "G#m7", "F#m9", "Bsus4"], "B2": BC,
      "サビ2": CHO, "落ち": ["C#m9", "Amaj7", "E/G#", "F#m9", "C#m9", "Amaj7", "Bsus4", "B"], "登る": ["Amaj7", "B", "C#m9", "B/D#"], "ラスサビ": LCHO,
      "終わり": ["C#m9", "Amaj7", "E/G#", "F#m7", "Bsus4", "E"]}
if PREVIEW: CH = {k: v for k, v in CH.items() if k in PREVIEW.split(",")}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "落ち": "bridge", "登る": "pre", "ラスサビ": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {1, 3, 4, 6, 8, 9, 11}

# ================= 旋律 =================
# A は低く短く、ぶっきらぼう（表拍から入って短く切る）。サビは「燃やせ」で高く短く叫び、そこから長くのばす。まっすぐな8分
T = {2: ["x:1 x:3", "R:2 x:1 x:1"],
     3: ["x:0.5 x:0.5 R:1 x:2", "R:1 x:1 x:0.5 x:1.5", "R:2 x:0.5 x:0.5 x:1"],
     4: ["x:0.5 x:0.5 R:0.5 x:0.5 x:2", "R:1 x:0.5 x:0.5 x:1 x:1", "x:1 R:0.5 x:0.5 x:0.5 x:1.5"],
     5: ["x:0.5 x:0.5 R:0.5 x:0.5 x:0.5 x:1.5", "R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "x:1 x:0.5 x:0.5 R:0.5 x:0.5 x:1"],
     6: ["x:0.5 x:0.5 x:0.5 R:0.5 x:0.5 x:0.5 x:1", "R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.5 x:0.5 x:1 R:0.5 x:0.5 x:0.5 x:0.5"],
     7: ["x:0.5 x:0.5 x:0.5 R:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.5 x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:0.5",
         "x:0.75 x:0.25 x:0.5 x:0.5 R:0.5 x:0.5 x:0.5 x:0.5"],
     8: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.75 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5"]}
SHOUT = "R:0.5 {0}:0.5 {1}:0.5 {2}:2.5"                     # 「燃やせ」: 高く短く叫び、最後をのばす
def line(pitches, k, seed):
    ps = pitches.split()
    if pitches.startswith("!"): ps = pitches[1:].split(); return SHOUT.format(*ps)
    t = T[len(ps)]; tmpl = t[(k * 3 + seed) % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, seed): return [line(p, k, seed) for k, p in enumerate(rows)]
P_A1 = ["C#4 C#4 E4 F#4 E4 C#4 B3", "C#4 E4 F#4 G#4 F#4 E4 C#4", "E4 E4 G#4 A4 G#4 E4 C#4", "B3 C#4 E4 F#4 E4 C#4 C#4",
        "G#4 G#4 F#4 E4 D#4 E4 F#4 G#4", "B4 A4 G#4 F#4 E4 F#4 G#4", "A4 G#4 F#4 C#4", "D#4 E4 F#4 A4 G#4 F#4",
        "C#4 C#4 E4 G#4 E4 C#4 B3", "D#4 F#4 G#4 B4 G#4 F#4 D#4", "E4 G#4 A4 C#5 B4", "B4 A4 G#4 E4 F#4 G#4",
        "A4 C#5 B4 A4 F#4", "F#4 A4 C#5 A4 F#4 D#4 F#4", "G#4 C#5 D#5 C#5 G#4", "G#4 C5 D#5 C5 G#4"]
P_B1 = ["C#5 C#5 B4 A4 G#4 A4 B4", "B4 B4 A4 G#4 F#4 D#4", "B4 B4 C#5 D#5 E5 D#5 B4 G#4", "G#4 B4 C#5 E5 C#5",
        "A4 A4 C#5 E5 F#5 E5 C#5", "B4 D#5 F#5 E5 D#5 B4 G#4", "E5 C#5", "B4 C#5 E5 F#5 E5"]
P_C = ["!B4 E5 F#5", "F#5 E5 D#5 B4 D#5 E5", "C#5 D#5 E5 F#5 E5 C#5", "A4 B4 C#5 E5 C#5",
       "B4 B4 E5 F#5 E5 D#5 B4", "F#5 E5 D#5 B4 D#5", "E5 E5 C5 B4 G4 B4", "F#4 A4 B4 E5 F#5 E5 C#5 B4",
       "C#5 C#5 B4 A4 C#5 E5 F#5 E5", "F#5 E5 D#5 B4 D#5 F#5", "E5 E5 D#5 B4 G#4 B4 D#5", "E5 E5 D#5 C#5 B4 C#5 E5",
       "!A4 C#5 F#5", "F#5 E5 D#5 B4 D#5 E5", "E5 C5 B4 G4 B4", "B4 C#5 E5 F#5 E5"]
P_L = P_C[:8] + ["C#5 C#5 B4 A4 C#5 E5 F#5", "F#5 E5 D#5 B4 D#5 F#5", "E5 D#5 B4 G#4 B4 D#5", "E5 D#5 C#5 B4 C#5",
                 "!A4 C#5 F#5", "F#5 E5 D#5 B4 D#5", "C5 E5", "B4 C#5 E5 D#5 E5"]
P_A2 = ["G#4 G#4 B4 C#5 B4 G#4 E4", "A4 B4 C#5 E5 C#5 A4", "E4 G#4 B4 C#5 E5 C#5 B4", "D#5 C#5 B4 F#4 B4",
        "A4 C#5 E5 C#5 B4", "G#4 B4 D#5 F#5 E5 D#5 B4", "A4 C#5 E5 F#5 E5 C#5", "D#5 E5 F#5 E5 B4"]
P_B2 = ["E4 E4 F#4 G#4 A4 B4 C#5", "B4 A4 G#4 F#4 G#4 B4", "G#4 B4 E5 D#5 B4", "C#5 E5 C#5 B4 G#4",
        "A4 C#5 E5 F#5 E5", "B4 D#5 F#5 E5 D#5 B4", "C#5 E5 F#5", "F#5 E5 D#5 B4"]
P_O = ["E4 E4 G#4 B4 A4 G#4 E4", "C#4 E4 A4 G#4 E4", "B3 E4 G#4 B4 C#5 B4 G#4", "F#4 A4 C#5 B4 A4 F#4",
       "E4 G#4 B4 C#5 B4 G#4", "A4 C#5 E5 C#5 B4 A4", "B4 E5", "D#5 F#5 E5 D#5"]
_last = mel(P_L, 1); _last[-1] = "B4:0.5 C#5:0.5 E5:0.5 D#5:0.5 E5:2"   # 「またうごく」: バンドが止まった所で、歌だけが残る
# 主役のフック（辞書の主役の音。間奏と、前奏の後半）
HOOK = ["R:0.5 C#5:0.5 E5:0.5 G#5:0.5 F#5:1 E5:1", "R:0.5 E5:0.5 C#5:0.5 B4:0.5 C#5:2", "R:0.5 B4:0.5 E5:0.5 G#5:0.5 B5:1 G#5:1", "F#5:1.5 E5:0.5 C#5:2",
        "R:0.5 C#5:0.5 E5:0.5 G#5:0.5 A5:1 G#5:1", "R:0.5 F#5:0.5 D#5:0.5 B4:0.5 D#5:2", "R:0.5 C#5:0.5 E5:0.5 A5:0.5 G#5:1 E5:1", "F#5:2 D#5:1 B4:1"]
MEL = {"前奏": ["R:4"] * 4 + HOOK[:4], "A1": mel(P_A1, 0), "B1": mel(P_B1, 1), "サビ1": mel(P_C, 0), "間奏": HOOK, "A2": mel(P_A2, 2), "B2": mel(P_B2, 0),
       "サビ2": mel(P_C, 2), "落ち": mel(P_O, 1), "登る": ["R:4"] * 4, "ラスサビ": _last, "終わり": ["R:4"] * 6}
MEL = {k: v for k, v in MEL.items() if k in CH}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v), len(CH[_k]))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

CH1 = ["もやせ", "やけつくまで", "このからだが", "とまるまで", "うちつくしても", "かまわない", "からになれば", "またひやせばいい",
       "なかまのせなかを", "まもれるなら", "ふるいこのてで", "まだたたかえる", "もやせ", "あついままで", "たちあがる", "なんどでも"]
LYR = {"A1": ["かがみにうつる", "つぎはぎのはだ", "ふるいきずあと", "かぞえきれない", "もううごかないと", "いわれたうでを", "ひとりで", "ほどいてみる",
              "おぼえてるのは", "あぶらのにおい", "よあけまで", "まわしたねじ", "とおいひに", "なくしたなまえ", "てのなかで", "ねつをもつ"],
       "B1": ["ひとつはずして", "ひとつたして", "きのうのわたしを", "くみかえる", "きしむおとさえ", "うたにきこえる", "まだ", "おわれない"],
       "サビ1": CH1, "サビ2": CH1,
       "A2": ["ねむるなかまの", "ゆめをまもる", "がらすのくつが", "またひかる", "すこしだけ", "よゆうができて", "わらうかおを", "おもいだす"],
       "B2": ["かめんのしたの", "ふるいきずも", "かくさずに", "つれていく", "てんさいの", "あのころより", "いまの", "てがすき"],
       "落ち": ["ねつをにがして", "いきをして", "しずかなよるに", "みみをすます", "こわれかけの", "こどうがいう", "まだ", "いけると"],
       "ラスサビ": CH1[:8] + ["なかまのあすを", "てらせるなら", "このきずごと", "つれていけ", "もやせ", "さいごまで", "ほら", "またうごく"]}
BAD = [(_k, _j, _w) for _k, _v in LYR.items() if _k in MEL for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("おーばー" in w or "ほーる" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

def phrase(s, mode):
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "chorus" and (first or L >= 1.5): mk = "!"
        elif mode == "soft" and not on: mk = mk or ","
        out.append(f"{n}:{m[2]}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "soft", "pre": "soft", "chorus": "chorus", "intro": "fan", "solo": "fan", "bridge": "soft", "outro": "soft"}

# ================= 楽器（眠れない辞書と同じ音色。この曲では主役を少しだけ太く: 4.6kHz まで・1.4kHz +0.3dB） =================
LEAD = NT.lead(S, lp=4600, bright=0.3)
KL, KR = NT.piano(S)
PAD = NT.pad(S)
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2221), G2.Strummer(GR, S, 2222)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.018, pan=0, reverb=0.3)
# オリジナルの FX ①ボルトを締める「ガチン」: FM のベルを低く短く（金属の当たり）＋ざらっとした頭。響きは始まりを少し遅らせ、低い所は響かせない
CLANK = S.track("FX: ボルトを締めるガチン", "keys", patch="kfbFmBellPluck", volume=0.03, pan=0.15, reverb=0.25,
                fx=[{"type": "filter", "kind": "highpass", "freq": 350, "q": 0.7}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6},
                    {"type": "room", "mix": 0.3, "size": 0.8, "predelay": 12, "lowcut": 400}])
CLANK2 = S.track("FX: ボルトを締めるガチン（頭）", "keys", patch="kfbCrushStab", volume=0.016, pan=0.15, reverb=0.15,
                 fx=[{"type": "filter", "kind": "highpass", "freq": 900, "q": 0.7}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.6}])
# ②放熱の蒸気: ノイズの高い所だけを細く（落ちと終わりだけ・小さく）
STEAM = S.track("FX: 放熱の蒸気", "pad", patch="fxRiser", volume=0.014, pan=-0.25, reverb=0.35,
                fx=[{"type": "filter", "kind": "highpass", "freq": 2600, "q": 0.8}, {"type": "filter", "kind": "lowpass", "freq": 7500, "q": 0.7},
                    {"type": "plate", "mix": 0.3, "size": 2.4, "tone": -0.3, "predelay": 20, "lowcut": 1500}, {"type": "widen", "mix": 0.7}])
def clank(b, beat=0):
    CLANK.bar(b, (f"R:{beat} " if beat else "") + f"C3:{4 - beat}"); CLANK2.bar(b, (f"R:{beat} " if beat else "") + f"C4:0.25 R:{3.75 - beat}")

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
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=75, groups=((2, 3, 4), (3, 4, 5)))
    if pl: SL.bar(b, pl, sh_open(b), feel=fe)
    if pr: SR.bar(b, pr, TRI[0], feel=fe)
def bnote(b, lo=33):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); return lo + ((PCX[bn] - lo) % 12)
def bline(b, pat, steps, lo=33):
    ch = S.chords[b]; r = bnote(b, lo)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x") + pat.count("X")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
def kl(b, kind):
    r = bnote(b, 45); f = r + 7
    KL.bar(b, {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(f)}:2", "push": f"{N(r)}:1.5 {N(f)}:1 R:0.5 {N(r)}:1"}[kind])
ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D---D-u-D-u-")
ST_SP = ("D-------D-u-----", "D---D-------D-u-")
ST_C = ("D---D-u---u-D-u-", "D-u---u-D---D-u-")
ARP = ("0-2-1-3-2-4-3-1-", "0---2-1-3---2-4-", "1-3-0-2-4---3-1-")
BA = (("x-----x-x---x---", "0 0 4 0"), ("x---x-----x-x---", "0 2 0 a"))
BB = (("x---x-x---x-x---", "0 0 2 4 2"), ("x-x---x-x---x-x-", "0 4 0 0 2 4"))
BCH = (("x--xx-x-x--xx-x-", "0 0 0 4 0 0 2 0"), ("x--xx-x-x-x-x-x-", "0 0 4 4 2 0 a 0"))
LIB = Library(seed=2220)
DR = {}
def fitd(name, n, kind, **c):
    if name not in CH: return
    try: DR[name] = LIB.fit(n, kind=kind, bpm=104, sources=["GMD"], **c)
    except Exception: DR[name] = LIB.fit(n, kind=kind, bpm=104, **c)
fitd("A1", 16, "verse", dynamics="soft"); fitd("B1", 8, "pre"); fitd("B2", 8, "pre"); fitd("A2", 8, "verse", need_ride=True)
fitd("サビ1", 16, "chorus"); fitd("サビ2", 16, "chorus"); fitd("間奏", 8, "chorus", energy=(0.5, 0.8)); fitd("ラスサビ", 16, "chorus", dynamics="hard")
def crash(bar): return {**bar, "c": "c" + bar["c"][1:]}

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, phrase(ln, MODE[kd]))
    if n in DR and not (n == "ラスサビ" and last): put_bar(D, b, DR[n][i])
    if n == "前奏":                                         # ギターの分散和音だけ →「ガチン」でベース → もう一度「ガチン」でドラムと主役
        SR.arp(b, ARP[i % 3], sh_open(b)); held(PAD, b, 62, "?:4")             # v2: 最初の4秒が本体より -10.5dB → 左のギターも分散和音で重ね、広がりを最初から
        if i < 4: SL.arp(b, ARP[(i + 2) % 3], sh_open(b))
        if i == 0: clank(b, 0)
        if i == 2: clank(b, 0)
        if i >= 2: bline(b, *BA[i % 2])
        if i == 4: clank(b, 0); put_bar(D, b, dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c="c..............."))
        elif i > 4: put_bar(D, b, dict(k="X.......X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO) if i < 7 else dict(k="X.......X.......", s="....X...X.X.XXXX", h=NO, t=NO, c=NO))
        if i >= 4: strum(b, ST_SP[i % 2], None); kl(b, "half")
    elif n in ("A1", "A2"):                                 # 低く重く: 前半は分散和音、後半はかき鳴らし。A2 は少し明るく、ピアノが答える
        bline(b, *BA[i % 2]); kl(b, "half" if i >= 4 or n == "A2" else "long")
        if i < 8 and n == "A1": SR.arp(b, ARP[i % 3], sh_open(b))
        else: strum(b, ST_SP[i % 2], None); SR.arp(b, ARP[(i + 1) % 3], sh_open(b))
        if n == "A2": held(PAD, b, 64, "?:4"); held(KR, b, 66, "R:1 ?:1, R:1.5 ?:0.5,")
        if n == "A1" and i == 8: clank(b, 0)
    elif n in ("B1", "B2"):                                 # 組みかえる: だんだん強く。最後に上がっていく音
        strum(b, ST_SP[i % 2] if i < 4 else ST_8[i % 2], ST_8[(i + 1) % 2] if i >= 4 else None); bline(b, *BB[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        if i == L - 2: RIS.bar(b, "E4:8")
        if last: clank(b, 3)
    elif n in ("サビ1", "サビ2", "ラスサビ"):                    # いちばん熱く: 8分のかき鳴らし・押すベース・ピアノの和音
        if n == "ラスサビ" and last:                         # 弾切れ: 1拍めだけ全員で鳴らして、ぷつりと止まる（「またうごく」は歌だけ）
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))
            SL.bar(b, "D---------------", sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:0.5 R:3.5"); KL.bar(b, f"{N(bnote(b, 45))}:0.5 R:3.5")
            continue
        strum(b, ST_C[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "push"); held(PAD, b, 66, "?:4")
        held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,")
        if i == 0: put_bar(D, b, crash(DR[n][0]))
        if i == 8: clank(b, 0)
    elif n == "間奏":                                       # 主役のフック。ギターが答える
        bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4"); strum(b, ST_SP[i % 2], None)
        if i % 2 == 1: SR.arp(b, ARP[i % 3], TRI[0] or sh_open(b))
        if i == 0: put_bar(D, b, crash(DR[n][0]))
    elif n == "落ち":                                       # 放熱: ドラムとベースが抜けて、ギターの分散和音と歌。頭で蒸気が小さく抜ける
        SR.arp(b, ARP[i % 3], sh_open(b)); held(PAD, b, 62, "?:4")             # v2: 最初の4秒が本体より -10.5dB → 左のギターも分散和音で重ね、広がりを最初から
        if i < 4: SL.arp(b, ARP[(i + 2) % 3], sh_open(b)); kl(b, "long")
        if i == 0: STEAM.bar(b, "A4:3 R:1")
        if i >= 6: BASS.bar(b, f"{N(bnote(b))}:2 {N(bnote(b))}:2")
    elif n == "登る":                                       # 登る: スネアの8分が詰まっていき、ラスサビへ
        strum(b, ST_8[i % 2], ST_8[(i + 1) % 2]); bline(b, *BB[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        put_bar(D, b, [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c="c..............."),
                       dict(k="X.......X.......", s="....X...X...X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO),
                       dict(k="X...X...X...X...", s="..X.X.X.X.X.X.X.", h=NO, t=NO, c=NO),
                       dict(k="X...X...X...X...", s="X.X.X.X.XXXXXXXX", h=NO, t="............1.2.", c=NO)][i])
        if i == 2: RIS.bar(b, "E4:8")
    elif n == "終わり":                                     # 分散和音が静かに戻り、ピアノの1音で終わる（また動く）
        if i == 0: STEAM.bar(b, "A4:3 R:1")
        if i < 5: SR.arp(b, ARP[i % 3], sh_open(b)); held(PAD, b, 62, "?:4")
        if i == 5: KR[1].bar(b, "E4:4")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の12曲め（限界の体を自分の手で組み直し、燃やして、また動き出す）。104・嬰ハ短調（サビはホ長調）・まっすぐな8分のポップロック。"
          "辞書と同じ音色。オリジナルの FX「ボルトを締めるガチン」「放熱の蒸気」（少しだけ）。ギターの分散和音で始まり、ガチンごとにベースとドラムが加わる。"
          "ラスサビの最後でぷつりと止まり（弾切れ）、歌だけが「またうごく」。分散和音が戻ってピアノの1音で終わる。自作")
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
FG = {"前奏": 3.0, "A1": 2.3, "B1": 2.1, "サビ1": 1.8, "間奏": 1.9, "A2": 2.2, "B2": 2.1, "サビ2": 1.85, "落ち": 2.8, "登る": 2.1, "ラスサビ": 1.9, "終わり": 2.8}
FG = {k: v for k, v in FG.items() if k in CH}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
if not PREVIEW: scene_gain(path, S, {"A1": 0.88, "サビ1": 1.15, "サビ2": 1.18, "落ち": 0.9, "ラスサビ": 1.25}, only=lambda p: "主役" not in p["role"])
js = load(path)                                                                    # v2: 前奏の最初（分散和音だけの所）が小さすぎた → 頭の2小節を×2、次の2小節を×1.4（そこからはなめらかにつながる）
if "前奏" in CH and SC[0] == "前奏":
    for p_ in js["parts"]:
        g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
        for k, f in enumerate((2.0, 2.0, 1.4, 1.4)): g[k] = round(g[k] * f, 4)
        p_["barGain"] = g[:S.nb]
    save(path, js)
js = load(path)                                                                    # v3（2026-12-15 人間「シンセに空間FX入れよう」）: 主役のシンセ2つと、うしろの広がりに空間系の FX（残響＋左右の広がり）
for p_ in js["parts"]:                                                             #   エコー（主役の pingpong）は外す（空間系＝残響と広がり。2026-12-12 の決まり）
    r = p_.get("role", "")
    if "主役" in r:
        fx = [f for f in p_.get("fx", []) if f.get("type") not in ("pingpong", "delay")]
        p_["fx"] = fx + [{"type": "plate", "mix": 0.3, "size": 2.6, "tone": -0.25, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": 0.55}]
    elif "うしろの広がり" in r:
        p_["fx"] = p_.get("fx", []) + [{"type": "plate", "mix": 0.38, "size": 3.2, "tone": -0.3, "predelay": 15, "lowcut": 250}, {"type": "widen", "mix": 0.75}]
save(path, js)
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
MIXDB = {"指弾き": -4.0, "ピアノ": 0.0, "ギター": -1.5, "主役": 3.4, "うしろ": -1.0, "上がっていく": -0.4, "FX: ボルト": 1.0, "FX: 放熱": 0.0}
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろ"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL and not PREVIEW:                                                          # 調声: クールの1種類。低めで芯があり、A はぶっきらぼうに短く、サビの「燃やせ」は強く張ってのばす
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        on = abs(x["pos"] % 1) < 1e-6; down = x["prev"] is not None and x["midi"] < x["prev"]
        if k == "verse":
            if x["head"] and on: mk += "!"
            elif L_ <= 0.5 and not on: mk += "?"
            if x["tail"] and L_ >= 1.5 and down: mk += "\\"
        elif k == "pre":
            if L_ >= 1: mk += "~"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
        elif k == "chorus":
            if x["head"]: mk += "!"
            elif up and x["midi"] >= x["prev"] + 4: mk += "/"
            if L_ >= 2: mk += "!~"
        elif k == "bridge":
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.3: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 18, "bridge": 10, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.15, slash=0.4, vib_min_beats=1.5, vib_start=0.45, auto=0.45, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.08, "pre": 0.02, "chorus": 0.18, "bridge": -0.2}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.18 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.22} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ in LYR]
    save(path, js)
    voice_by_scene(path, S, {}, default="cool")
    harmony(path, S, [("ラスサビ", 8, 14, Key("E", "major", 4))], steps=2, vol=0.2)
    sing_ends(path, S, human=0.6)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
