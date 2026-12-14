# U16-13「満開ボリューム」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。FXもたして味を出してもらいたいのと、場合によってはオリジナルのFXを
#   作るようにしてください。また、シンセ系の音は音色の調整もしてください。各キャラクター事に作りましょう。」→ 3曲め（火力が大好きで、いつも元気いっぱい。もっと大きく、もっと派手に）。
#   名前・ゲームの言葉は入れない。歌詞を見せて「次」。表は「眠れない辞書の曲調で作るの忘れてないよね？」で作り直し、「次」。
# 眠れない辞書の曲調（nikke_tone の音色）。126・ニ長調・転調なし。声はクリア1種類。
# この曲だけの音（オリジナルの FX）: ①導火線（ジリジリ燃える高いノイズ）②打ち上げの笛（上がっていく細い音）③花火が開く「ドン」（低い808とタムとシンバル、残響は空間系）
#   ④パチパチ散る残り（高い鈴の粒）。始まり: 導火線とクリーンギターの分散和音 →「ドン」で全員。終わり: 最後の花火のあと分散和音に戻り、火花の残りとフェードアウト。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("99", "u16-13-neon", "満開ボリューム（仮）", "Full-Bloom Volume", 126, 4, "D", "major", "眠れない辞書の曲調の歌もの（126・ニ長調・花火の FX）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32

HOOKC = ["Dmaj9", "Gmaj9", "Cmaj7", "G", "Bm9", "Gmaj9", "Em9", "Asus4"]
AC = ["Dmaj9", "Dmaj9", "Gmaj9", "Gmaj9", "Bm9", "Bm9", "F#m7", "Gmaj9", "Em9", "F#m7", "Gmaj9", "Asus4", "Dmaj9", "Bm9", "Cmaj7", "Asus4"]
BC = ["Gmaj9", "A", "Bm9", "Bm9", "Gmaj9", "A", "Bbmaj7", "Asus4"]
CHO = ["Gmaj9", "A", "F#m7", "Bm9", "Em9", "Cmaj7", "Gmaj9", "Asus4", "Gmaj9", "A", "F#m7", "Bm9", "Em9", "Gmaj9", "Cmaj7", "Asus4"]
CBIG = CHO[:15] + ["Dmaj9"]
CH = {"導火線": ["Dmaj9"] * 2, "前奏": HOOKC, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": HOOKC, "B2": BC, "サビ2": CHO, "ソロ": CHO[:8],
      "Cメロ": ["Bm9", "F#m7", "Gmaj9", "Dmaj9", "Em9", "Bm9", "Cmaj7", "Asus4"], "落ちサビ": CHO[:8], "大サビ": CBIG, "後奏": HOOKC}
KIND = {"導火線": "intro", "前奏": "solo", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "B2": "pre", "サビ2": "chorus", "ソロ": "solo",
        "Cメロ": "bridge", "落ちサビ": "bridge", "大サビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {2, 4, 6, 7, 9, 11, 1}

# ================= 旋律（歌の高さ）。跳ねるように上がる。A は短い言葉、B は長い音でためる、サビは大きく跳び上がって高い所でのばす =================
M_A = ["R:0.5 D4:0.25 E4:0.25 F#4:0.5 A4:0.5 R:0.5 B4:0.5 A4:0.5 F#4:0.5", "E4:0.5 F#4:0.25 A4:0.25 B4:0.75 A4:0.25 F#4:1 R:1",
       "R:0.5 D4:0.25 E4:0.25 F#4:0.5 A4:0.5 R:0.5 D5:0.5 C#5:0.5 B4:0.5", "A4:0.5 B4:0.5 D5:0.75 B4:0.25 A4:1 R:1",
       "R:0.5 B4:0.25 B4:0.25 A4:0.5 F#4:0.5 A4:0.25 B4:0.25 D5:1 R:0.5", "C#5:0.5 B4:0.25 A4:0.25 F#4:0.5 A4:0.5 B4:1 R:1",
       "R:0.5 F#4:0.25 G4:0.25 A4:0.5 B4:0.5 D5:0.5 E5:0.5 D5:0.5 R:0.5", "F#5:0.5 E5:0.25 D5:0.25 B4:0.5 D5:0.5 E5:1.5 R:0.5",
       "R:0.5 G4:0.25 G4:0.25 A4:0.5 B4:0.5 R:0.25 B4:0.25 A4:1 R:0.5", "A4:0.5 C#5:0.25 E5:0.25 C#5:0.5 A4:0.5 F#4:1 R:1",
       "R:0.5 B4:0.25 B4:0.25 B4:0.5 D5:0.5 F#5:0.5 E5:0.5 D5:0.5 R:0.5", "E5:0.5 E5:0.25 D5:0.25 D5:0.5 E5:0.5 G5:0.5 E5:1 R:0.5",
       "R:0.5 F#4:0.25 A4:0.25 D5:0.5 C#5:0.5 D5:0.5 E5:0.5 F#5:0.5 R:0.5", "F#5:0.5 E5:0.25 D5:0.25 B4:0.5 A4:0.5 B4:1 R:1",
       "R:1 G4:0.5 B4:0.5 C5:0.5 E5:0.5 D5:0.5 R:0.5", "E5:1.5 D5:0.5 E5:2"]
M_B1 = ["D5:0.5 D5:0.25 D5:0.25 E5:0.5 F#5:0.5 E5:0.5 D5:0.5 B4:0.5 R:0.5", "C#5:1 E5:1 A5:0.5 F#5:0.5 E5:1",
        "D5:0.5 D5:0.25 C#5:0.25 B4:0.5 D5:0.5 F#5:0.5 E5:0.5 D5:0.5 R:0.5", "F#5:1 E5:0.5 D5:0.5 C#5:0.5 B4:1 R:0.5",
        "R:0.5 B4:0.5 D5:0.5 F#5:0.5 G5:0.5 F#5:0.5 D5:0.5 B4:0.5", "A5:1 G5:0.5 F#5:0.5 E5:0.5 C#5:1 R:0.5",
        "D5:0.5 F5:0.5 F5:0.5 D5:0.5 Bb4:1.5 R:0.5", "A4:0.5 D5:0.5 E5:0.5 A5:2.5"]
M_B2 = [M_B1[0], M_B1[1], "D5:0.5 C#5:0.5 B4:0.5 D5:0.5 F#5:0.5 E5:0.5 D5:0.5 R:0.5", M_B1[3], M_B1[4],
        "A5:1 G5:0.5 F#5:0.5 E5:0.5 D5:0.5 C#5:1", "D5:1 F5:1 D5:1 Bb4:1", "A4:1 D5:1 A5:2"]
C1 = ["B4:0.5 D5:0.5 G5:0.75 F#5:0.25 D5:1.5 R:0.5", "R:0.5 C#5:0.25 E5:0.25 A5:0.5 G5:0.5 E5:0.5 C#5:0.5 E5:0.5 R:0.5",
      "A5:0.5 A5:0.25 G5:0.25 F#5:0.5 E5:0.5 F#5:0.5 C#5:0.5 R:1", "R:0.5 B4:0.5 D5:0.5 F#5:0.5 A5:0.25 G5:0.25 F#5:1.5",
      "G5:0.5 G5:0.25 F#5:0.25 E5:0.5 D5:0.5 E5:0.5 B4:0.5 R:1", "R:0.5 C5:0.25 E5:0.25 G5:0.5 E5:0.5 D5:0.5 C5:0.5 B4:0.5 R:0.5",
      "D5:0.5 F#5:0.5 A5:1.5 G5:0.5 R:1", "E5:0.5 D5:0.5 E5:0.5 G5:0.5 A5:1.5 R:0.5",
      "B4:0.5 D5:0.25 D5:0.25 G5:0.5 F#5:0.5 D5:0.5 B4:0.5 R:1", "R:0.5 C#5:0.25 E5:0.25 A5:0.5 G5:0.5 F#5:0.5 E5:0.5 C#5:0.5 R:0.5",
      "A5:0.5 A5:0.25 G5:0.25 F#5:0.5 C#5:0.5 E5:0.5 F#5:0.5 R:1", "R:0.25 B4:0.25 D5:0.25 F#5:0.25 A5:0.5 G5:0.5 F#5:0.5 D5:0.5 F#5:1",
      "G5:0.5 G5:0.25 F#5:0.25 E5:0.5 D5:0.5 E5:0.5 G5:0.5 R:1", "R:0.5 F#5:0.5 E5:0.25 D5:0.25 B4:0.5 D5:1.5 R:0.5",
      "E5:1 D5:0.5 C5:1.5 R:1", "A4:0.5 D5:0.5 E5:1 D5:2"]
C2 = list(C1)
C2[5] = "R:0.5 C5:0.5 E5:0.5 G5:0.5 E5:0.5 D5:1 R:0.5"; C2[9] = "R:0.5 C#5:0.5 E5:0.5 A5:0.5 G5:0.5 F#5:0.5 E5:0.5 R:0.5"
C2[10] = "A5:0.5 A5:0.25 G5:0.25 F#5:0.5 E5:0.5 C#5:0.5 E5:0.5 F#5:0.5 R:0.5"; C2[11] = "R:0.5 B4:0.5 D5:0.5 F#5:0.5 G5:0.5 F#5:1.5"
C2[13] = "R:0.5 F#5:0.5 E5:0.25 D5:0.25 B4:0.5 D5:0.5 E5:1 R:0.5"; C2[14] = "E5:2 D5:2"; C2[15] = "A4:0.5 D5:0.5 E5:0.5 F#5:0.5 D5:2"
CB = list(C1)
CB[10] = "A5:1.5 G5:0.5 F#5:2"; CB[11] = "R:0.5 F#5:0.5 E5:0.5 D5:0.5 B4:0.5 D5:1.5"
CB[13] = "R:0.5 F#5:0.5 E5:0.25 D5:0.25 B4:0.5 D5:0.5 E5:1 R:0.5"; CB[15] = "D5:0.5 E5:0.5 F#5:0.5 A5:0.5 F#5:2"
M_CM = ["R:0.5 F#4:0.5 A4:0.5 B4:0.5 D5:0.5 C#5:0.5 B4:0.5 A4:0.5", "C#5:0.5 C#5:0.25 A4:0.25 F#4:0.5 A4:0.5 C#5:0.5 E5:0.5 C#5:0.5 R:0.5",
        "R:0.5 D5:0.5 D5:0.25 B4:0.25 G4:0.5 B4:0.5 D5:0.5 F#5:1", "E5:1 D5:0.5 C#5:0.5 A4:0.5 F#4:1 R:0.5",
        "R:0.5 G4:0.5 B4:0.5 D5:0.25 E5:0.25 G5:0.5 F#5:0.5 E5:1", "D5:0.5 F#5:0.5 A5:1 G5:0.5 F#5:0.5 D5:1",
        "R:1 E5:1 G5:1 C5:1", "D5:0.5 E5:0.5 G5:0.5 E5:0.5 D5:2"]
M_OC = ["R:1 B4:0.5 D5:0.5 D5:0.25 B4:0.25 D5:0.5 F#5:0.5 G5:0.5", "A5:1 E5:0.5 C#5:0.5 E5:0.5 A4:1 R:0.5",
        "R:0.5 F#4:0.5 A4:0.5 C#5:0.5 E5:0.5 C#5:0.5 A4:0.5 C#5:0.5", "D5:1 F#5:0.5 E5:0.5 D5:0.5 B4:1 R:0.5",
        "R:0.5 G4:0.5 B4:0.5 D5:0.5 E5:0.5 G5:0.5 F#5:0.5 E5:0.5", "E5:1 D5:0.5 C5:0.5 B4:0.5 G4:1 R:0.5",
        "R:1 D5:1 B4:2", "A4:1 B4:0.5 D5:0.5 E5:2"]
HOOK = ["R:0.5 A5:0.25 F#5:0.25 D5:0.5 E5:0.5 F#5:0.5 A5:0.5 E5:1", "R:0.5 B5:0.5 A5:0.25 F#5:0.25 D5:0.5 B4:1 R:1",
        "R:0.5 G5:0.25 E5:0.25 C5:0.5 D5:0.5 E5:0.5 G5:0.5 D5:1", "B4:1.5 D5:0.5 B4:1 R:1",
        "R:0.5 F#5:0.25 D5:0.25 B4:0.5 C#5:0.5 D5:0.5 F#5:0.5 C#5:1", "R:0.5 A5:0.5 G5:0.25 F#5:0.25 D5:0.5 B4:1 R:1",
        "R:0.5 G5:0.25 E5:0.25 B4:0.5 D5:0.5 E5:0.5 G5:0.5 F#5:1", "E5:2 D5:0.5 E5:1.5"]
HOOK2 = ["R:2 A5:0.25 F#5:0.25 D5:0.5 E5:1", "R:4", "R:2 G5:0.25 E5:0.25 C5:0.5 D5:1", "R:4",       # 間奏: 主役は短く言い、ギターが答え、笛と花火
         "R:2 F#5:0.25 D5:0.25 B4:0.5 C#5:1", "R:4", HOOK[6], HOOK[7]]
SOLO = ["R:0.5 B5:0.5 A5:0.5 F#5:0.5 D5:1 R:1", "R:2 C#5:0.5 E5:0.5 A5:1", "A5:0.5 F#5:0.5 C#5:1 R:2", "R:0.5 D5:0.5 F#5:0.5 A5:0.5 B5:1 A5:1",
        "G5:1 E5:0.5 B4:0.5 R:2", "R:0.5 C5:0.5 E5:0.5 G5:0.5 B5:1 G5:1", "R:2 D5:0.5 F#5:0.5 A5:1", "G5:1 E5:1 A5:2"]
MEL = {"導火線": ["R:4"] * 2, "前奏": HOOK, "A1": M_A, "B1": M_B1, "サビ1": C1, "間奏": HOOK2, "B2": M_B2, "サビ2": C2, "ソロ": SOLO,
       "Cメロ": M_CM, "落ちサビ": M_OC, "大サビ": CB, "後奏": HOOK}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

CH1 = ["うちあげて", "よぞらをそめて", "このてのねつを", "ぜんぶこめて", "ひかえめなんて", "にあわないから", "まぶしく", "さかせよう"]
LYR = {"A1": ["めざましよりも", "さきにおきて", "まどをあけたら", "そらがよぶ", "ちいさいおとじゃ", "ものたりない", "むねのおくまで", "ひびかせたい",
              "わらわれても", "かまわないよ", "おおきなゆめは", "おおきなこえで", "いちばんまえで", "ふりかざすの", "とびきりの", "ひかり"],
       "B1": ["あこがれのせなか", "おいかけて", "ころんだかずなら", "まけないよ", "ちずにないみち", "えらぶたび", "わくわくが", "はじまる"],
       "サビ1": CH1 + ["まようじかんも", "ひばなにかえて", "どかんとならす", "はじまりのあいず", "えがおがひとつ", "ふえるなら", "それで", "じゅうぶん"],
       "B2": ["おとなしくしてと", "いわれても", "こころのはりは", "ふりきれて", "だれかのための", "おおきなおと", "とどけに", "ゆくよ"],
       "サビ2": ["うちあげて", "よぞらをさいて", "くすぶるきもち", "ふきとばして", "とおくのまちの", "まどまでも", "あかるく", "てらすから",
               "ちいさなゆうき", "ふくらませて", "はなびらみたいに", "ちらばるひ", "みあげたかおが", "かがやくなら", "もう", "こわくない"],
       "Cメロ": ["ほんとはわかる", "つよいひかりほど", "すぐにきえてく", "はかなさを", "だからこそいま", "このせつなを", "もやし", "つくしたい"],
       "落ちサビ": ["しずかなよるに", "ひとつだけ", "ちいさなひばな", "ともしたら", "となりのきみが", "わらうから", "また", "あしたも"],
       "大サビ": CH1 + ["まようじかんも", "ひばなにかえて", "ひびけ", "どこまでも", "みんなのこえと", "かさなりあい", "そらを", "うめつくせ"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("まんかい" in w or "ぼりゅ" in w) for v in LYR.values() for w in v)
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

# ================= 楽器（眠れない辞書と同じ音色。この曲では主役を少し明るく: 5.4kHz まで・1.4kHz +1.0dB） =================
LEAD = NT.lead(S, lp=5400, bright=1.0)
KL, KR = NT.piano(S)
PAD = NT.pad(S)
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2131), G2.Strummer(GR, S, 2132)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.02, pan=0, reverb=0.3)
# オリジナルの FX ①導火線: ノイズの高い所だけ（3.2〜8kHz）を細く、少し左から
FUSE = S.track("FX: 導火線", "pad", patch="fxRiser", volume=0.02, pan=-0.3, reverb=0.15,
               fx=[{"type": "filter", "kind": "highpass", "freq": 3200, "q": 0.9}, {"type": "filter", "kind": "lowpass", "freq": 8000, "q": 0.7},
                   {"type": "peq", "freq": 5200, "gain": 3, "q": 2.5}])
# ②打ち上げの笛: 上がっていく音を 900Hz〜3.5kHz に細くしぼる
WHIS = S.track("FX: 打ち上げの笛", "pad", patch="fxRiser", volume=0.022, pan=0.2, reverb=0.35,
               fx=[{"type": "filter", "kind": "highpass", "freq": 900, "q": 1.2}, {"type": "filter", "kind": "lowpass", "freq": 3500, "q": 1.2},
                   {"type": "plate", "mix": 0.3, "size": 2.4, "tone": -0.2}])
# ③花火が開く「ドン」: 低い808（残響は空間系。エコーは使わない）
BOOM = S.track("FX: 花火が開くドン", "bass", patch="sub808", volume=0.05, pan=0, reverb=0.5,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 500, "q": 0.6}, {"type": "plate", "mix": 0.35, "size": 3.0, "tone": -0.4}, {"type": "reverb", "mix": 0.35}])
# ④パチパチ散る残り: 高い鈴の粒（とがる所は 7kHz で切る）
SPARK = S.track("FX: パチパチ散る火花", "keys", patch="kfbBrightBells", volume=0.02, pan=0.2, reverb=0.45,
                fx=[{"type": "filter", "kind": "highpass", "freq": 1200, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.5},
                    {"type": "reverb", "mix": 0.3}, {"type": "widen", "mix": 0.8}])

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
    KL.bar(b, {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(f)}:2", "skip": f"{N(r)}:0.75 R:0.25 {N(f)}:1 R:0.5 {N(r + 12)}:0.5 {N(f)}:1"}[kind])
def ev(events, total=16):
    """[(16分の位置, midi, 16分の長さ)] → 1小節の文字列"""
    out = []; pos = 0
    for p, m, L in sorted(events):
        if p > pos: out.append(f"R:{(p - pos) / 4:g}")
        L = min(L, total - p); out.append(f"{N(m)}:{L / 4:g}"); pos = p + L
    if pos < total: out.append(f"R:{(total - pos) / 4:g}")
    return " ".join(out)
def tones(b, lo):
    cs = sorted(set(x % 12 for x in voice(S.chords[b], 60, 4)))
    return sorted(lo + ((c - lo) % 12) for c in cs)
def _pl_run_old(b, starts, lo=72, steps=6):
    """泡のプラック: 和音の音を16分で駆け上がり、最後の音だけのばす（ピロピロピーン）"""
    t = tones(b, lo); lad = t + [x + 12 for x in t] + [x + 24 for x in t]; evs = []
    for s0 in starts:
        for k in range(steps):
            p = s0 + k
            if p >= 16: break
            evs.append((p, lad[k], 1 if k < steps - 1 else max(1, min(6, 16 - p))))
    PL.bar(b, ev(evs))
FZR = _rnd.Random(2130)
def sparks(b, dens, fall=False):
    t = tones(b, 86); evs = []
    for p in range(16):
        d = dens * (1 - p / 20) if fall else dens
        if FZR.random() < d:
            m = FZR.choice(t) + FZR.choice((0, 12)); evs.append((p, m if m <= 98 else m - 12, 1))    # 高すぎる音（C#8 など）は1オクターブ下げる
    if evs: SPARK.bar(b, ev(evs))
def boom(b, beat=0):
    BOOM.bar(b, f"R:{beat}" + f" D1:{4 - beat}" if beat else "D1:4")

ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D---D-u-D-u-")
ST_SP = ("D-------D-u-----", "D---D-------D-u-")
ST_C = ("D---D-u---u-D-u-", "D-u---u-D---D-u-")
ARP = ("0-3-1-4-2-4-3-1-", "1---4-2-3---0-3-", "0---3-1---4-2-3-")
BA = (("x-------x---x---", "0 0 4"), ("x-----x-x-------", "0 2 4"))
BB = (("x---x---x---x---", "0 0 0 2"), ("x---x---x---x-x-", "0 0 2 4 2"))
BCH = (("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 4 4"), ("x-x-x-x-x-x-x-x-", "0 0 0 0 7 7 4 2"))
LIB = Library(seed=2130)
DR = {}
def fitd(name, n, kind, **c):
    try: DR[name] = LIB.fit(n, kind=kind, bpm=126, sources=["GMD"], **c)
    except Exception: DR[name] = LIB.fit(n, kind=kind, bpm=126, **c)
fitd("前奏", 8, "chorus", energy=(0.5, 0.8)); fitd("A1", 16, "verse", need_ride=True, dynamics="soft"); fitd("B1", 8, "pre", feel="half"); fitd("B2", 8, "pre", feel="half")
fitd("サビ1", 16, "chorus"); fitd("サビ2", 16, "chorus"); fitd("間奏", 8, "verse", need_ride=True); fitd("ソロ", 8, "chorus", energy=(0.55, 0.85))
fitd("大サビ", 16, "chorus", dynamics="hard"); fitd("後奏", 8, "verse", need_ride=True, dynamics="soft", end_fill=False)
def crash(bar): return {**bar, "c": "c" + bar["c"][1:]}

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, phrase(ln, MODE[kd]))
    if n in DR: put_bar(D, b, DR[n][i])
    if n == "導火線":                                       # 導火線がジリジリ燃えて近づき、クリーンギターの分散和音
        FUSE.bar(b, "A4:4"); SR.arp(b, ARP[i % 2], sh_open(b)); held(PAD, b, 62, "?:4")
        if i == 1: KL.bar(b, f"{N(bnote(b, 38))}:4"); WHIS.bar(b, "R:2 D4:2")
    elif n in ("前奏", "後奏"):                              # 主役のフック。前奏の頭と後奏の頭で花火が開く
        bline(b, *BCH[i % 2]) if n == "前奏" else bline(b, *BA[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        strum(b, ST_8[i % 2] if n == "前奏" else None, None); SR.arp(b, ARP[i % 3], TRI[0] or sh_open(b)) if n == "後奏" else None
        sparks(b, 0.1 if n == "前奏" else 0.18, fall=(n == "後奏"))
        if i == 0: put_bar(D, b, crash(DR[n][0])); boom(b); sparks(b, 0.35, fall=True)
    elif n == "A1":                                         # ライドで軽く、すき間を広く。前半はギターの分散和音、後半でかき鳴らし
        bline(b, *BA[i % 2]); kl(b, "half" if i >= 4 else "long")
        if i < 8: SR.arp(b, ARP[i % 3], sh_open(b))
        else: strum(b, ST_SP[i % 2], None); SR.arp(b, ARP[(i + 1) % 3], sh_open(b))
        if i >= 12: held(KR, b, 64, "R:1 ?:1, R:1.5 ?:0.5,")
    elif n in ("B1", "B2"):                                 # ハーフタイムでためる。最後に笛
        strum(b, ST_SP[i % 2], ST_8[i % 2]); bline(b, *BB[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
        if last:                                            # v2: 止め・間がなかった → 1拍めだけ全員で鳴らして止まり、笛だけが上がっていく（サビ頭の「ドン」へ）
            WHIS.bar(b, "D4:4"); SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", TRI[0] or sh_open(b))
            BASS.bar(b, f"{N(bnote(b))}:1 R:3"); KL.bar(b, f"{N(bnote(b, 45))}:1 R:3"); put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))
    elif n in ("サビ1", "サビ2", "大サビ"):                    # 8ビートにオープンハイハット。いちばん明るく。頭で花火が開く
        strum(b, ST_C[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 66, "?:4")
        held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,")
        if i == 0: put_bar(D, b, crash(DR[n][0])); boom(b); sparks(b, 0.3, fall=True)
        elif i == 8: boom(b); sparks(b, 0.2, fall=True)
        if last and n != "大サビ": WHIS.bar(b, "R:1 D4:3")
    elif n == "間奏":                                       # 主役が短く言い、ギターが答え、笛と花火が交互に
        bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4"); strum(b, ST_SP[i % 2], None)
        if i % 2 == 1: SR.arp(b, ARP[i % 3], TRI[0] or sh_open(b))
        if i % 4 == 1: WHIS.bar(b, "R:1 D4:3")
        if i % 4 == 2: boom(b); sparks(b, 0.3, fall=True)
    elif n == "ソロ":                                       # 主役のソロ。ギターは8分のかき鳴らしで支える
        strum(b, ST_8[i % 2], ST_C[i % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        if i == 0: put_bar(D, b, crash(DR[n][0]))
        if last: RIS.bar(b, "C4:4")
    elif n == "Cメロ":                                       # ドラムが抜けて、ギターの分散和音と声。後半でライドとベースが戻る
        SR.arp(b, ARP[i % 3], sh_open(b)); held(PAD, b, 62, "?:4"); kl(b, "long")
        if i >= 4: BASS.bar(b, f"{N(bnote(b))}:2 {N(bnote(b))}:2"); put_bar(D, b, dict(k="X.......X.......", s=NO, h=NO, t=NO, c="r...r...r...r..."))
        if last: RIS.bar(b, "C4:4")
    elif n == "落ちサビ":                                     # ピアノと小さな火花。後半にキックとライドがうすく
        held(KR, b, 64, "?:2, ?:2,"); kl(b, "long"); sparks(b, 0.12); held(PAD, b, 64, "?:4")
        if i >= 4: BASS.bar(b, f"{N(bnote(b))}:4"); put_bar(D, b, dict(k="X.........X.....", s=NO, h=NO, t=NO, c="r...r...r...r..."))
        if last: WHIS.bar(b, "D4:4"); put_bar(D, b, dict(k="X.......X.......", s="........X.X.XXXX", h=NO, t="............1.2.", c="r...r..........."))
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の3曲め（火力が大好きで元気いっぱい。花火）。126・ニ長調・転調なし。辞書と同じ音色（主役は少し明るく調整）。"
          "オリジナルの FX「導火線」「打ち上げの笛」「花火が開くドン」「パチパチ散る火花」。導火線とクリーンギターの分散和音で始まり、ドンで全員。"
          "最後の花火のあと分散和音に戻り、火花の残りとフェードアウト。自作")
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
FG = {"導火線": 2.6, "前奏": 1.6,   # v2: いちばんの山が前奏になっていた → 前奏を下げ、サビを上げる
      "A1": 2.4, "B1": 2.1, "サビ1": 1.8, "間奏": 2.0, "B2": 2.1, "サビ2": 1.9, "ソロ": 1.8, "Cメロ": 2.8,
      "落ちサビ": 2.5, "大サビ": 2.0, "後奏": 2.0}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 0.85, "サビ1": 1.16, "サビ2": 1.2, "落ちサビ": 0.9, "大サビ": 1.25}, only=lambda p: "主役" not in p["role"])
scene_gain(path, S, {"導火線": 2.0})
js = load(path)                                                                    # 終わり: 後奏の後半4小節で、ゆっくりフェードアウト（急に下げない）
for p_ in js["parts"]:
    g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
    for k, f in enumerate((0.85, 0.65, 0.45, 0.25)): g[S.nb - 4 + k] = round(g[S.nb - 4 + k] * f, 4)
    p_["barGain"] = g[:S.nb]
save(path, js)
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
MIXDB = {"指弾き": -4.0, "ピアノ": 0.0, "ギター": -1.5, "主役": 3.4, "FX: 導火線": 3.0, "FX: 打ち上げ": 2.0, "FX: 花火": 0.0, "FX: パチパチ": 1.0, "うしろ": -1.0, "上がっていく": -0.4}
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろ"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）: クリアの声で、元気に跳ねる。A は軽く、B はのばしで少しずつ強く、サビは跳び上がりをしゃくって高い所でのばす
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":
            if x["pos"] % 1 and L_ <= 0.25: mk += "?"
            if up and x["midi"] >= x["prev"] + 4: mk += "/"
        elif k == "pre":
            if L_ >= 1: mk += "~"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
        elif k == "chorus":
            if x["head"]: mk += "!"
            elif up and x["midi"] >= x["prev"] + 5: mk += "/"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "bridge":
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.3: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 10, "chorus": 15, "bridge": 10, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.12, slash=0.35, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.05, "pre": 0.02, "chorus": 0.14, "bridge": -0.16}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.18 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("大サビ", 8, 15, Key("D", "major", 4))], steps=2, vol=0.22)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
