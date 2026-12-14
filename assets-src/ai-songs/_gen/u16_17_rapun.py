# U16-17「祈りを編む人」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…各キャラクター事に作りましょう。」→ 7曲め（ラプンツェル）
#   夜明け前、眠る仲間のために手をあわせる → 痛い記憶を膝で眠らせる → 光の糸で盾を結ぶ → いたずらな素顔と、もう会えない仲間 → 自分が崩れても歌は残る → 夜をつなぎなおして朝を連れてくる。
#   名前・ゲームの言葉は入れない。歌詞と表を見せたあと 2026-12-14 人間「声を3種類重ねて深み出して、さらに歌手っぽくして。あれなら声にエフェクトかけたバージョンも作ってみて」
#   （歌詞の「そっと」「もっと」「なって」は「っ」が入るので「ふわり」「とても」「変わり」に直した）
# 眠れない辞書が主体（バンドとピアノは nikke_tone・ギターは辞書のクリーン）。シンセは Kawaii future bass（しゃくって入りキックでポンプする和音・透き通るベルのリード・声のような広がり）。
# 今までの NIKKE 曲とちがう所: 86 のバラードで、NIKKE 曲で初めての長調の主役（変イ長調）。サビだけドラムが倍の細かさ。遠い鐘と広がりだけで始まり、最後は Ⅳ→Ⅰ の「アーメン終止」と鐘で閉じる。
# この曲だけの音（オリジナルの FX・曲の中に重ねる）: ①祈りの鐘（低い鐘の一打）②光の盾（逆回しでふくらむ光）③癒やしの粒（下から上へ舞い上がる鈴）
# 歌: ウィスパーを本線に、クリアとキュートを同じ旋律で重ねて深みを出す（3種の声の重ね）。VB_FX=1 で、声にエフェクトをかけた版（Cメロは遠くの無線のような声・サビは1オクターブ下の声を重ねる・間奏に声のかけら）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
VFX = _os.environ.get("VB_FX") == "1"

S = Song("99", "u16-17-rapun", "祈りを編む人（仮）", "Weaver of Prayers", 86, 4, "Ab", "major", "眠れない辞書の曲調＋Kawaii のシンセ（86・変イ長調のバラード）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.28

INTRO = ["Dbmaj9", "Ab/C", "Bbm9", "Ebsus4"]
AC = ["Abmaj9", "Abmaj9", "Db/Ab", "Db/Ab", "Fm9", "Fm9", "Dbmaj9", "Ebsus4", "Abmaj9", "Cm7", "Fm9", "Fm9", "Dbmaj9", "Bbm9", "Ebsus4", "Eb"]
A2C = ["Abmaj9", "Cm7", "Dbmaj9", "Ab/C", "Bbm9", "Cm7", "Dbmaj9", "Eb"]
BC = ["Dbmaj9", "Eb", "Cm7", "Fm9", "Bbm9", "Cm7", "Dbmaj9", "Ebsus4"]
CHO = ["Dbmaj9", "Eb", "Cm7", "Fm9", "Bbm9", "Eb", "Abmaj9", "Ab7", "Dbmaj9", "Eb", "Cm7", "Fm9", "Bbm9", "Ebsus4", "Dbmaj9", "Eb"]
CH = {"前奏": INTRO, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": ["Dbmaj9", "Ab/C", "Bbm9", "Ebsus4"], "A2": A2C, "B2": BC, "サビ2": CHO,
      "Cメロ": ["Fm9", "Dbmaj9", "Abmaj9", "Ab/C", "Fm9", "Dbmaj9", "Bbm9", "Ebsus4"], "ラスサビ": CHO[:15] + ["Dbmaj9"], "後奏": ["Db", "Ab", "Ab"]}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "Cメロ": "bridge", "ラスサビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {8, 10, 0, 1, 3, 5, 7}

# ---- 歌の旋律: 高さは1行ずつ手で決め、リズムは型から選ぶ（バラードなので長い音とのばしを多めに） ----
T = {3: ["x:1.5 x:0.5 x:2", "R:1 x:1 x:1 x:1", "R:0.5 x:0.5 x:1 x:2"],      # 祈りの歌: 付点（0.75＋0.25）とのばし（1.5・2）を多く。さすらい盃と旋律のリズムが 60% → 型を変えた
     4: ["x:1.5 x:0.5 x:1 x:1", "R:1 x:0.5 x:0.5 x:1 x:1", "x:0.75 x:0.25 x:1 x:2"],
     5: ["x:1.5 x:0.5 x:0.5 x:0.5 x:1", "R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "x:0.75 x:0.25 x:1 x:0.5 x:1.5", "R:0.5 x:1 x:0.5 x:0.25 x:0.25 x:1.5"],
     6: ["x:0.75 x:0.25 x:0.5 x:0.5 x:1 x:1", "R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "x:1 x:0.5 x:0.5 x:0.75 x:0.25 x:1", "R:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:1 x:1"],
     7: ["x:0.75 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "R:0.5 x:0.5 x:0.25 x:0.5 x:0.25 x:0.5 x:0.5 x:1", "x:0.5 x:0.5 x:0.5 x:0.5 x:1 x:0.5 x:0.5",
         "x:1 x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:1"]}
def line(pitches, k, seed):
    ps = pitches.split(); t = T[len(ps)]; tmpl = t[(k * 3 + seed) % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, seed): return [line(p, k, seed) for k, p in enumerate(rows)]
P_A1 = ["Eb4 F4 Ab4 Ab4 Bb4 C5 Bb4", "Ab4 F4 Eb4 F4 Ab4 Ab4", "C5 Bb4 Ab4 F4 Ab4 Bb4", "C5 Db5 C5 Bb4 Ab4 Bb4",
        "Eb4 F4 Ab4 C5 Bb4 Ab4", "F4 Ab4 Bb4 C5 Bb4 Ab4 F4", "Eb4 F4 Ab4 Bb4 Ab4", "Bb4 C5 Db5 C5 Bb4 Ab4",
        "Ab4 Bb4 C5 Eb5 Db5 C5", "Bb4 Ab4 F4 Ab4 Bb4", "Db5 C5 Bb4 Ab4 F4 Ab4", "G4 Ab4 Bb4 C5 Bb4",
        "C5 C5 Db5 Eb5 Db5 C5", "Bb4 C5 Ab4 F4 Ab4", "Bb4 C5 Db5 C5", "Bb4 Ab4 F4 Ab4 Bb4 G4 Ab4"]
P_B1 = ["F4 Ab4 C5 Bb4 Ab4 C5", "Db5 C5 Bb4 Ab4 Bb4 C5 Db5", "Eb5 Db5 C5 Bb4 C5 Db5 Eb5", "F5 Eb5 Db5 C5 Bb4",
        "Ab4 Bb4 C5 Db5 C5 Bb4 Ab4", "Bb4 C5 Eb5 Db5 C5", "Db5 C5 Bb4 C5 Db5", "Db5 Eb5 F5 Eb5"]
P_C = ["Ab4 C5 Eb5 F5 Eb5 Db5 C5", "Db5 Eb5 F5 F5 Eb5 Db5 Eb5", "C5 Db5 Eb5 C5 Bb4 Ab4 Bb4", "C5 Bb4 Ab4 Bb4 C5",
       "Ab4 C5 Eb5 F5 Eb5 Db5 C5", "Db5 Eb5 F5 Eb5 Db5 C5 Bb4", "Eb5 Db5 C5", "Bb4 C5 Db5 C5 Bb4 Ab4",
       "Ab4 Bb4 C5 Eb5 F5 Eb5 Db5", "C5 Db5 Eb5 Db5 C5 Bb4", "C5 Db5 Eb5 F5 Eb5 Db5 Eb5", "F5 Eb5 Db5 C5 Bb4",
       "Db5 C5 Bb4 Ab4 Bb4 C5", "Db5 Eb5 F5 Eb5 Db5 C5 Bb4", "C5 Bb4 Ab4 Bb4 C5", "Db5 C5 Bb4 G4 Ab4"]
P_A2 = ["C5 C5 Bb4 Ab4 Bb4 C5 Eb5", "Db5 C5 Bb4 Ab4 Bb4", "Ab4 Ab4 C5 Eb5 Db5 C5 Bb4", "C5 Db5 C5 Bb4 Ab4",
        "F4 Ab4 Bb4 C5 Db5 C5 Bb4", "C5 Bb4 Ab4 F4 Ab4", "Bb4 C5 Eb5 Db5", "C5 Bb4 Ab4 G4 Ab4"]
P_B2 = ["F4 Ab4 C5 Bb4 Ab4 C5 Db5", "Eb5 Db5 C5 Bb4 Ab4 Bb4", "Db5 C5 Bb4 Ab4 Bb4 C5 Db5", "Eb5 F5 Eb5 Db5 C5 Bb4",
        "Ab4 Bb4 C5 Db5 C5 Bb4", "C5 Db5 Eb5 F5 Eb5 Db5 C5", "Db5 C5 Bb4", "C5 Db5 Eb5 F5 Eb5"]
P_CM = ["Eb4 F4 Ab4 Ab4 Bb4 Ab4 F4", "Ab4 Bb4 C5 Bb4 Ab4", "C5 C5 Db5 Eb5 Db5 C5 Bb4", "C5 Bb4 Ab4 F4 G4",
        "Ab4 Bb4 C5 Eb5 F5 Eb5 Db5", "C5 Db5 Eb5 Db5 C5 Bb4", "Ab4 Bb4 C5 Db5", "Eb5 Db5 C5 Bb4 C5"]
P_L = list(P_C); P_L[15] = "C5 Bb4 Ab4 Bb4 Ab4"                     # 最後の「ねがうから」は主音に下りきらず、Bb をはさんで主音へ（アーメン終止の前）
HOOK = ["R:1 Eb5:0.5 F5:0.5 Ab5:1.5 G5:0.5", "F5:1 Eb5:1 Db5:2", "R:1 C5:0.5 Db5:0.5 Eb5:1 F5:0.5 Eb5:0.5", "Bb4:3 R:1"]
MEL = {"前奏": ["R:4"] * 4, "A1": mel(P_A1, 0), "B1": mel(P_B1, 2), "サビ1": mel(P_C, 1), "間奏": HOOK, "A2": mel(P_A2, 3), "B2": mel(P_B2, 1),
       "サビ2": mel(P_C, 2), "Cメロ": mel(P_CM, 0), "ラスサビ": mel(P_L, 3), "後奏": ["R:4"] * 3}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

CH1 = ["ひかりのいとで", "むすんだたては", "だれのなみだも", "こぼさない", "ほつれたそらを", "つくろうように", "うたを", "かさねてゆく",
       "とどけこのこえ", "よるをこえて", "とおくはなれた", "あなたまで", "わらいあえる", "あしたのために", "なんどでも", "ねがうから"]
LYR = {"A1": ["あさのかねより", "すこしはやく", "めをさまして", "てをあわせる", "きずだらけの", "みんなのねがお", "ひとつずつ", "かぞえながら",
              "ながいかみを", "ほどいたら", "かぜがふわり", "くすぐるの", "きょうもどうか", "このばしょが", "やさしく", "ありますように"],
       "B1": ["こわいゆめも", "いたいきおくも", "わたしのひざで", "ねむらせて", "ほらなかないで", "だいじょうぶ", "あさはまた", "くるから"],
       "サビ1": CH1, "サビ2": CH1,
       "A2": ["いたずらずきと", "いわれても", "ひみつのかおは", "みせないの", "せいじょのふりも", "わるくない", "みんなが", "わらうなら"],
       "B2": ["むかしのそらは", "とてもあおく", "となりにいつも", "なかまがいた", "もうあえない", "なまえをむねに", "きょうも", "めをとじる"],
       "Cメロ": ["もしもわたしが", "くずれても", "このうただけは", "のこしてね", "ほどいたかみが", "かぜにかわり", "あなたを", "つつむから"],
       "ラスサビ": CH1[:4] + ["ほどけたよるを", "つなぎなおして", "あさを", "つれてくるよ", "とどけこのこえ", "そらをこえて"] + CH1[10:]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("いのり" in w or "あむ" in w or "あみ" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

# ================= 楽器 =================
LEAD = S.track("主役 Kawaii の透き通るベル", "lead", patch="kfbOdinEtherealBells", volume=0.075, pan=0.0, reverb=0.45,
               fx=[{"type": "filter", "kind": "highpass", "freq": 250, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.5},
                   {"type": "hshelf", "freq": 6000, "gain": -3}, {"type": "plate", "mix": 0.34, "size": 3.2, "tone": -0.25}, {"type": "widen", "mix": 0.5}])
PAD = [S.track(f"うしろの声のような広がり{i + 1}", "pad", patch="kfbVowelChoir", volume=0.012, pan=0.0, reverb=0.6,
               fx=[{"type": "filter", "kind": "highpass", "freq": 200, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4600, "q": 0.6},
                   {"type": "plate", "mix": 0.34, "size": 3.4, "tone": -0.3}, {"type": "widen", "mix": 0.65}]) for i in range(3)]
# 2026-12-14 人間「ラプンツェルはシンセに可愛いフューチャーベースを要素を入れて欲しい」→ Kawaii future bass のいちばんの要素を入れる:
#   しゃくって入る（下からすべり上がる）スーパーソーの和音を、キックに合わせてポンプさせる（duck）。サビは休符まじりのリズムで、間奏は短い和音の刻み、Bの最後はふくらませて飛びこむ
FB = [S.track(f"Kawaii のしゃくる和音（ポンプ）{i + 1}", "lead", patch="kfbSupersawWide", volume=0.016, pan=0.0, reverb=0.22, duck=0.58,
              fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4300, "q": 0.5},
                  {"type": "hshelf", "freq": 5500, "gain": -3}, {"type": "plate", "mix": 0.24, "size": 2.6, "tone": -0.3}, {"type": "widen", "mix": 0.7}]) for i in range(3)]
FBR = ("?:1.5/ ?:0.5' R:0.5 ?:1.5/", "R:0.5 ?:1/ ?:0.5' R:0.5 ?:1.5/", "?:1/ R:0.5 ?:0.5' ?:2/", "R:1 ?:0.5' ?:0.5' ?:2/")
KL, KR = NT.piano(S)
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2171), G2.Strummer(GR, S, 2172)
# ①祈りの鐘: 低い鐘の一打を大きな残響で（遠くの礼拝堂）
BELL = S.track("FX: 祈りの鐘", "keys", patch="kfbBellStack", volume=0.03, pan=0.0, reverb=0.65,
               fx=[{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.5},
                   {"type": "plate", "mix": 0.45, "size": 3.8, "tone": -0.3}, {"type": "widen", "mix": 0.4}])
# ②光の盾: 逆回しでふくらむ光（サビの前で広がる）
SHIELD = S.track("FX: 光の盾", "guitar", patch="kfbReverseSwell", volume=0.03, pan=0, reverb=0.45, modulate=False,
                 fx=[{"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.6}, {"type": "plate", "mix": 0.38, "size": 3.2, "tone": -0.3}, {"type": "widen", "mix": 0.75}])
# ③癒やしの粒: 和音の音を下から上へ、まばらに舞い上がらせる
HEAL = S.track("FX: 癒やしの粒", "keys", patch="kfbGlocken", volume=0.014, pan=-0.25, reverb=0.55,
               fx=[{"type": "filter", "kind": "highpass", "freq": 1000, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6200, "q": 0.5},
                   {"type": "plate", "mix": 0.35, "size": 3.0, "tone": -0.3}, {"type": "widen", "mix": 0.75}])
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.014, pan=0, reverb=0.3)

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
def bline(b, pat, steps, lo=33):
    ch = S.chords[b]; r = bnote(b, lo)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x") + pat.count("X")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
def ev(events, total=16):
    out = []; pos = 0
    for p, m, L in sorted(events):
        if p > pos: out.append(f"R:{(p - pos) / 4:g}")
        L = min(L, total - p); out.append(f"{N(m)}:{L / 4:g}"); pos = p + L
    if pos < total: out.append(f"R:{(total - pos) / 4:g}")
    return " ".join(out)
def tones(b, lo):
    cs = sorted(set(x % 12 for x in voice(S.chords[b], 60, 4)))
    return sorted(lo + ((c - lo) % 12) for c in cs)
FZR = _rnd.Random(2170)
def heal(b, n=5, start=4):                                       # 癒やしの粒: 下の音から上へ、不ぞろいに舞い上がる
    t = tones(b, 79); lad = t + [x + 12 for x in t]; pos = start; evs = []
    for k in range(n):
        if pos >= 16: break
        evs.append((pos, min(96, lad[k % len(lad)]), 2)); pos += FZR.choice((1, 2, 2, 3))
    HEAL.bar(b, ev(evs))
def bell(b, pos=0, hi=False): BELL.bar(b, ev([(pos, 56, 16 - pos), (pos, 63, 16 - pos)] + ([(pos, 68, 16 - pos)] if hi else [])))
def kl_bal(b): KL.bar(b, f"{N(bnote(b, 40))}:2 {N(bnote(b, 40) + 7)}:2")

ARP = ("0-2-4-3-1-3-4-2-", "0---3-2-4---1-3-", "1-4-2---3-0-2-4-")
ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D---D-u-D-u-")
ST_SP = ("D-------D-u-----", "D-----u-----D---")
ST_CH = ("D---D-u---u-D-u-", "D-u---u-D---D-u-")
BB = (("x-------x-------", "0 4"), ("x-----x-x-------", "0 4 2"))
BCH = (("x-----x-x---x---", "0 4 7 4"), ("x---x---x-x---x-", "0 4 7 4 2"))
BA2 = (("x--x----x-x-----", "0 4 0 2"), ("x-----x---x-x---", "0 7 4 2"))         # A2: いたずらな場面だけ、軽く跳ねる
DV = {"half": [dict(k="X.........x.....", s="........X.......", h="x...x...x...x...", t=NO, c=NO), dict(k="X.....x.........", s="........X.....o.", h="x...x...x...x...", t=NO, c=NO)],
      "dbl": [dict(k="X.....x.X.......", s="....X.......X...", h="xxxxxxxxxxxxxxxx", t=NO, c=NO), dict(k="X.....x...X.x...", s="....X..o....X...", h="xxxxxxxxxxxxxxxx", t=NO, c=NO),
              dict(k="X.......X.x.....", s="....X.......X..o", h="x.xxx.xxx.xxx.xx", t=NO, c=NO), dict(k="X.....x.X.....x.", s="....X.......X...", h="xxxxxxxxxxxxxxxx", t=NO, c=NO)],
      "ride": [dict(k="X.......X.......", s="....X.......X...", h=NO, t=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....x.X.......", s="....X.......X..o", h=NO, t=NO, c="r.r.r.r.r.r.r.r.")],
      "skip": [dict(k="X.....x...x.....", s="....o.......X...", h="x.xx..x.x.xx..x.", t=NO, c=NO), dict(k="X.........x.....", s="....X..o....o...", h="x.x..xx.x.x..xx.", t=NO, c=NO)]}
FILLS = [dict(k="X.......X.......", s="....X...X.x.X.XX", h=NO, t="............3.4.", c=NO), dict(k="X.......X.......", s="....X.......o.o.", h=NO, t="........1.2.3.4.", c=NO),
         dict(k="X...............", s="........X.X.X.XX", h=NO, t="....1...2...3...", c=NO)]
DRR = _rnd.Random(2173)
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
    if n == "前奏":                                           # 遠い鐘と、声のような広がりとピアノの和音とギターの分散和音。2小節めからベース
        held(PAD, b, 60, "?:4"); held(KR, b, 60, "?:4"); KL.bar(b, f"{N(bnote(b, 40))}:4"); SR.arp(b, ARP[i % 3], sh_open(b))   # v4: 前奏の頭が -36dB → ピアノを弱くせず、ギターもはじめから
        if i in (0, 2): bell(b, 0, hi=True)
        if i >= 1: BASS.bar(b, f"{N(bnote(b))}:4")
        if i == 1 or last: heal(b, 4, 8)
    elif n == "A1":                                           # 祈るように: 広がり・ピアノ・ベースの上で歌う。3小節めからギターの分散和音、後半でベースが動く
        held(PAD, b, 60, "?:4"); KL.bar(b, f"{N(bnote(b, 40))}:4")
        held(KR, b, 62, "?:2 ?:2") if i % 2 == 0 else held(KR, b, 62, "R:1 ?:3")
        BASS.bar(b, f"{N(bnote(b))}:4") if i < 8 else bline(b, *BB[i % 2])
        if i >= 2: SR.arp(b, ARP[i % 3], sh_open(b))
        if i == 0: bell(b)
        if i == 7: heal(b, 4, 6)
        if last: SHIELD.bar(b, "Ab4:4")
    elif n in ("B1", "B2"):                                   # ギターの分散和音とベース、ハーフタイムのドラムでふくらむ。最後に光の盾
        held(PAD, b, 62, "?:4"); SR.arp(b, ARP[i % 3], sh_open(b)); strum(b, ST_SP[i % 2], None); bline(b, *BB[i % 2]); held(KR, b, 64, "?:2, ?:2,"); kl_bal(b)
        drum(b, "half", i, L, fill_every=99)
        if i == L - 2: SHIELD.bar(b, "Ab4:8")
        if last: held(FB, b, 62, "R:1 ?:3/")                                  # B の最後: しゃくる和音がふくらんでサビへ飛びこむ
        if last: RIS.bar(b, "C4:4")
    elif n in ("サビ1", "サビ2", "ラスサビ"):                    # ドラムが倍の細かさに。頭で鐘と癒やしの粒。サビ2 の前半はライド
        strum(b, ST_CH[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); held(PAD, b, 64, "?:4"); held(KR, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,"); kl_bal(b)
        drum(b, "ride" if n == "サビ2" and i < 8 else "dbl", i, L, crash_first=True)
        if i in (0, 8): heal(b, 5, 4)
        if i == 0: bell(b, 0, hi=True)
        held(FB, b, 64, FBR[(i + (n == 'サビ2')) % 4])                  # Kawaii のしゃくる和音（休符まじり・ポンプ）
        if n == "ラスサビ" and last:                              # Ⅳ（Db）で全員が1打のばして、後奏の Ⅰ へ
            SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", TRI[0] or sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:4")
            put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="c..............."))
    elif n == "間奏":                                         # 透き通るベルのリードのフック。ドラムはライドで軽く
        held(PAD, b, 64, "?:4"); SR.arp(b, ARP[i % 3], sh_open(b)); bline(b, *BB[i % 2]); kl_bal(b)
        drum(b, "ride", i, L, crash_first=True)
        if i == 2: heal(b, 5, 2)
        held(FB, b, 64, ("R:0.5 ?:0.5' R:0.5 ?:0.5' ?:1/ R:1", "?:0.5' R:0.5 ?:0.5' R:1 ?:1.5/")[i % 2])   # 間奏: 短い和音の刻み
    elif n == "A2":                                           # いたずらな場面: ピアノが軽く跳ね、ドラムはスキップ
        held(PAD, b, 60, "?:4"); bline(b, *BA2[i % 2]); strum(b, ST_8[i % 2], None)
        held(KR, b, 64, "R:0.5 ?:0.5, R:1 ?:0.5, R:0.5 ?:1,"); KL.bar(b, f"{N(bnote(b, 40))}:1 R:1 {N(bnote(b, 40) + 7)}:1 R:1")
        drum(b, "skip", i, L)
    elif n == "Cメロ":                                         # 音を減らして、歌と鐘と広がりだけ。後半にピアノ
        held(PAD, b, 60, "?:4")
        if i in (0, 4): bell(b)
        if i >= 4: held(KR, b, 60, "?:4,"); KL.bar(b, f"{N(bnote(b, 40))}:4"); BASS.bar(b, f"{N(bnote(b))}:4")
        if last: SHIELD.bar(b, "Ab4:4"); RIS.bar(b, "C4:4")
    elif n == "後奏":                                         # アーメン終止: Ⅳ（Db）→ Ⅰ（Ab）を広がりとピアノで。鐘が鳴って閉じる
        held(PAD, b, 60, "?:4"); held(KR, b, 60, "?:4,"); KL.bar(b, f"{N(bnote(b, 40))}:4")
        if i == 1: bell(b, 0, hi=True); BASS.bar(b, f"{N(bnote(b))}:4")
        if i == 2: heal(b, 4, 2)
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の7曲め（夜明け前に祈り、光の糸で仲間を守る人）。86・変イ長調のバラード。バンドとピアノは辞書の音色、"
          "シンセは Kawaii future bass（透き通るベルのリード・声のような広がり）。オリジナルの FX「祈りの鐘」「光の盾」「癒やしの粒」。"
          "遠い鐘と広がりだけで始まり、最後は Ⅳ→Ⅰ のアーメン終止と鐘で閉じる。自作")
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
FG = {"前奏": 3.0, "A1": 2.6, "B1": 2.2, "サビ1": 1.8, "間奏": 2.1, "A2": 2.2, "B2": 2.2, "サビ2": 1.9, "Cメロ": 2.8, "ラスサビ": 2.0, "後奏": 2.6}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 1.0, "A2": 0.95, "サビ1": 1.2, "サビ2": 1.22, "ラスサビ": 1.3}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
MIXDB = {"Kawaii のしゃくる": -1.0, "指弾き": -4.5, "ピアノ": 1.0, "ギター": -1.5, "主役": 1.5, "FX: 祈り": 1.0, "FX: 光": 1.0, "FX: 癒やし": 0.0, "うしろ": 0.5, "上がっていく": -0.6}
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろ"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声: ウィスパーを本線に、歌手らしく（緋色のしんがり v4 の考え方を、祈りの歌のやわらかさに合わせる）
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, chops, TETO_VOICES
    import copy as _copy
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        on = abs(x["pos"] % 1) < 1e-6; down = x["prev"] is not None and x["midi"] < x["prev"]
        if k == "verse":                                      # 祈り: 句の頭はやわらかくしゃくる・裏の短い音は軽く・長い音は遅れてゆれる・句の終わりは息を抜くように
            if x["head"]: mk += "/"
            elif L_ <= 0.5 and not on: mk += "?"
            if L_ >= 1.5: mk += "~"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                      # ふくらむ: 長い音はクレッシェンドしながらビブラート
            if x["head"]: mk += "/"
            if L_ >= 1: mk += "~"
            elif L_ <= 0.5 and not on: mk += "?"
        elif k == "chorus":                                   # 張る: 跳ね上がる音はしゃくり、拍の頭は強く、長い音は深く遅いビブラート、句の終わりは「ふわっ」と抜く
            if x["head"]: mk += "!/"
            elif up and x["midi"] >= x["prev"] + 3: mk += "/"
            elif on and x["pos"] % 2 < 1e-6: mk += "!"
            elif L_ <= 0.25: mk += "?"
            if L_ >= 1.5: mk += "~"
        elif k == "bridge":
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.3: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 12, "pre": 16, "chorus": 24, "bridge": 12, "outro": 12, "intro": 12, "solo": 10},
                 scoop=0.3, slash=0.55, vib_min_beats=1.0, vib_start=0.38, auto=0.3, breaths=0.0, head_fade=0.05,
                 humanPitch=0.7, legato=0.05, glide=1.4, vibratoRate=5.0, endDecay=3.0)
    base = {"verse": -0.15, "pre": -0.02, "chorus": 0.2, "bridge": -0.22}
    dyn = []; _hr = _rnd.Random(2178)
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.26 if k_ in ("pre", "bridge") else 0.08); w = _hr.uniform(-0.03, 0.03)
            dyn += [[st, base[k_] + lift - 0.1 + w], [st + 2, base[k_] + lift + 0.06 + w], [st + 4.5, base[k_] + lift + 0.12 + w], [st + 7.5, base[k_] + lift - 0.08 + w]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.25} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ in LYR]
    save(path, js)
    voice_by_scene(path, S, {}, default="whisper")
    sing_ends(path, S, human=0.75)
    # 3種の声の重ね（人間「声を3種類重ねて深み出して」）: ウィスパーの本線に、同じ旋律のクリア（左に少し）とキュート（右に少し）を小さく重ねる。
    #   ゆれの速さと人間らしい高さのずれを声ごとに変え、きっちり重なりすぎないようにする（3人で歌っているように聞こえる）
    js = load(path); main = js["vocals"][0]
    for v_, vol_, pan_, rate_, hp_ in (("clear", 0.38, -0.22, 5.4, 0.85), ("cute", 0.3, 0.22, 5.9, 0.95)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_])); lay.update({"volume": vol_, "pan": pan_, "vibratoRate": rate_, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.3})
        js["vocals"].append(lay)
    print("  声の重ね: ウィスパー（本線）＋クリア 0.38（左）＋キュート 0.3（右）")
    save(path, js)
    harmony(path, S, [("ラスサビ", 8, 15, Key("Ab", "major", 4))], steps=2, vol=0.2)
    if VFX:                                                                        # 声にエフェクトをかけた版
        js = load(path); main = js["vocals"][0]
        cm0 = S.sc("Cメロ")[0] * S.beats; cm1 = (S.sc("Cメロ")[-1] + 1) * S.beats
        # ①Cメロ（前半4小節）: 遠くの無線のような声（300Hz から下と 4kHz から上を切り、1.5kHz を前に）。本線と重ねの声はその間だけ休む
        def cut(notes, a, b_, keep):
            out = []; t = 0.0
            for tok in notes.split():
                L_ = float(tok.split(":")[1]); inside = a - 1e-6 <= t < b_ - 1e-6
                out.append(tok if (inside == keep or tok.startswith("R")) else f"R:{L_:g}"); t += L_
            return " ".join(out)
        radio = _copy.deepcopy(main); radio["notes"] = cut(main["notes"], cm0, cm0 + 4 * S.beats, True)
        radio.update({"eq": [["hp", 380, 0.7, 0], ["peak", 1500, 1.0, 6], ["hshelf", 4000, 0.7, -14]], "reverb": 0.18, "volume": 0.95, "air": 0.0})
        for v in js["vocals"]: v["notes"] = cut(v["notes"], cm0, cm0 + 4 * S.beats, False)
        js["vocals"].append(radio)
        # ②サビ: 1オクターブ下の声（クールの声）をうすく重ねて、深い土台にする
        low = _copy.deepcopy(main); low.update(_copy.deepcopy(TETO_VOICES["cool"]))
        rngs = [((b0) * S.beats, (b0 + L_) * S.beats) for n_, b0, L_, k_ in S.scenes if k_ == "chorus"]
        out = []; t = 0.0
        for tok in main["notes"].split():
            m = _re.match(r"^([A-G][b#]?)(-?\d)([^:]*):([0-9.]+):(.+)$", tok); L_ = float(tok.split(":")[1])
            if m and any(a - 1e-6 <= t < b_ for a, b_ in rngs): out.append(f"{m.group(1)}{int(m.group(2)) - 1}{m.group(3).replace('/', '').replace('!', '')}:{m.group(4)}:{m.group(5)}")
            else: out.append(f"R:{L_:g}")
            t += L_
        low.update({"notes": " ".join(out), "volume": 0.22, "pan": 0.0, "reverb": 0.35, "vibrato": 10, "vibratoMap": [], "dynamics": []})
        js["vocals"].append(low)
        # ③本線の残響を深く（空間系。エコーは使わない）
        js["vocals"][0]["reverb"] = 0.34
        save(path, js)
        # ④間奏に声のかけら（1オクターブ上に上げた短い「あ」）
        ib = S.sc("間奏")
        chops(path, S, {ib[1]: "R:2 Eb5:0.5:あ R:0.5 F5:0.5:あ Ab5:0.5:あ", ib[3]: "R:1 Db5:0.5:あ R:0.5 C5:0.5:あ R:0.5 Bb4:1:あ"}, vol=0.22, pan=0.3, chopFx={"pitch": 12, "gate": 0.8})
        print("  声のエフェクト: Cメロ前半は無線の声・サビは1オクターブ下の声を重ねる・残響を深く・間奏に声のかけら")
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and not p_.get("role", "").startswith("歌の役")]
save(path, js)
