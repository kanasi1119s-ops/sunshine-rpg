# U16-12「しゅわしゅわの午後」（仮・曲名は「ぬるくなる前に」）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。FXもたして味を出してもらいたいのと、
#   場合によってはオリジナルのFXを作るようにしてください。また、シンセ系の音は音色の調整もしてください。各キャラクター事に作りましょう。」→ 2曲め（明るいムードメーカー。炭酸が好きでずぼら。
#   昔は三人で歌っていた。明るい顔の下に冷めた現実主義）。名前・ゲームの言葉は入れない。歌詞を見せて「次」、曲を決める表を見せて「良い」。
# 100・変ロ長調。16分を少しはねる、ゆるいグルーヴ。声はキュート1種類。
# この曲だけの音（オリジナルの FX）: ①缶を開ける「プシュ」（ノイズを高い所だけ通して短く）②泡のはじける粒（高い鈴の音を、ランダムな16分でうすく）
#   ③ぬるくなる仕掛け（最後の4小節でテンポが落ち、和音が半音ずつ沈み、テープが止まる音と、3秒かけてこもっていく和音）④置く音「コトッ」（高いタムを1打だけ弱く）
# 始まり: 缶を開ける音と泡だけ → サビの頭を歌だけで1行（サビから始まる）→ 全員。終わり: ぬるくなって止まり、缶を置く音。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("99", "u16-12-anis", "ぬるくなる前に（仮）", "Before It Goes Flat", 100, 4, "Bb", "major", "ゆるくはねる炭酸のポップ（100・16分を少しはねる・眠れない辞書の形を見本に）")
S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32

HOOKC = ["Bbmaj7", "D7", "Gm9", "Gbmaj7", "Ebmaj7", "Ebm6", "Bb/D", "C7"]
AC = ["Bbmaj7", "Bbmaj7", "Gm9", "Gm9", "Ebmaj7", "Ebm6", "Dm7", "Gm7", "Cm7", "Cm7", "F7sus4", "F7", "Ebmaj7", "Db6", "Cm7", "F7sus4"]
BC = ["Cm7", "Dm7", "Ebmaj7", "Gm7", "Abmaj7", "Gm7", "Gbmaj7", "F7"]
CHO = ["Bbmaj7", "D7", "Gm9", "Bb7", "Ebmaj7", "Ebm6", "Dm7", "G7", "Cm7", "F7", "Dm7", "Gm7", "Ebmaj7", "Gbmaj7", "Cm7", "C7"]
CBIG = CHO[:15] + ["F7sus4"]
CH = {"缶": ["Bbmaj7"] * 2, "先どり": ["Bbmaj7", "Gm9"], "前奏": HOOKC, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": HOOKC[:4], "B2": BC, "サビ2": CHO,
      "Cメロ": ["Gbmaj7", "Abmaj7", "Bbmaj7", "Gm7", "Ebm6", "Dm7", "Gbmaj7", "F7sus4"], "落ちサビ": CHO[:8], "ため": ["Cm7", "F7"], "大サビ": CBIG,
      "ぬるくなる": ["Bbmaj7", "Gm9", "Gbmaj7", "Bbmaj7"], "コトッ": ["Bbmaj7"]}
KIND = {"缶": "intro", "先どり": "intro", "前奏": "solo", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "B2": "pre", "サビ2": "chorus",
        "Cメロ": "bridge", "落ちサビ": "bridge", "ため": "pre", "大サビ": "chorus", "ぬるくなる": "outro", "コトッ": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {10, 0, 2, 3, 5, 7, 9}

# ================= 旋律（歌の高さで書く）。話しかけるような短い言葉と休符。サビだけ音域を広く跳ねる =================
M_A = ["R:0.5 F4:0.25 F4:0.25 G4:0.5 Bb4:0.5 R:0.25 C5:0.25 Bb4:0.5 G4:0.5 R:0.5", "F4:0.5 G4:0.25 Bb4:0.25 D5:0.75 C5:0.25 Bb4:1 R:1",
       "R:0.5 F4:0.25 F4:0.25 G4:0.5 Bb4:0.5 R:0.25 D5:0.25 C5:0.5 Bb4:0.5 R:0.5", "C5:0.5 Bb4:0.25 G4:0.25 F4:0.5 G4:1.5 R:1",
       "R:0.25 D5:0.25 D5:0.25 C5:0.25 Bb4:0.5 G4:0.25 G4:0.25 F4:0.5 G4:0.5 Bb4:0.5 R:0.5", "Bb4:0.5 C5:0.5 D5:0.25 C5:0.25 Bb4:1 R:1.5",
       "R:0.5 F4:0.5 G4:0.25 Bb4:0.25 Bb4:0.5 C5:0.5 D5:0.5 R:1", "Eb5:0.25 D5:0.25 C5:0.25 Bb4:0.25 C5:0.5 D5:0.25 C5:0.25 Bb4:1 R:1",
       "R:0.5 G4:0.25 G4:0.25 Bb4:0.5 G4:0.25 F4:0.25 G4:0.5 Bb4:0.25 D5:0.75 R:0.5", "C5:0.5 Bb4:0.25 C5:0.25 D5:0.5 F5:0.5 Eb5:0.5 D5:1 R:0.5",
       "R:0.5 D5:0.25 D5:0.25 C5:0.5 Bb4:0.5 C5:0.25 Bb4:0.25 G4:0.5 R:1", "F4:0.5 G4:0.5 Bb4:0.25 C5:0.25 Bb4:0.5 G4:1 R:1",
       "R:0.5 G4:0.25 F4:0.25 G4:0.5 Bb4:0.5 C5:0.25 Bb4:0.25 G4:0.5 F4:0.5 R:0.5", "Eb4:0.5 F4:0.25 G4:0.25 Bb4:0.5 Ab4:0.5 G4:0.25 F4:0.25 Eb4:1 R:0.5",
       "R:1 F4:0.5 G4:0.5 Bb4:0.5 C5:1 R:0.5", "D5:0.75 C5:0.25 Bb4:0.5 C5:2.5"]
M_B1 = ["Eb4:0.5 G4:0.5 G4:0.25 Bb4:0.25 C5:0.5 C5:0.5 Bb4:0.5 C5:0.5 R:0.5", "D5:0.5 F5:0.5 Eb5:0.5 D5:0.5 C5:1 R:1",
        "Eb4:0.5 G4:0.5 Bb4:0.25 C5:0.25 Eb5:0.5 D5:0.5 C5:0.5 D5:0.5 R:0.5", "Eb5:0.5 F5:0.5 G5:0.5 F5:0.5 D5:1 R:1",
        "R:0.5 Eb5:0.5 Eb5:0.25 D5:0.25 C5:0.5 Eb5:0.5 G5:0.5 F5:0.5 R:0.5", "F5:0.5 Eb5:0.25 D5:0.25 Bb4:1 D5:1 R:1",
        "R:0.5 Db5:0.5 C5:0.25 Db5:0.25 C5:0.5 Bb4:1 R:1", "C5:0.5 Bb4:0.5 A4:1 R:2"]
M_B2 = ["Eb4:0.5 G4:0.5 Bb4:0.25 C5:0.25 C5:0.5 Bb4:0.5 C5:0.5 R:1", "D5:0.5 Eb5:0.5 F5:0.5 Eb5:0.5 D5:1 R:1",
        "Eb4:0.5 G4:0.5 Bb4:0.5 C5:0.25 Eb5:0.25 D5:0.5 C5:0.5 R:1", "Eb5:0.5 F5:0.5 G5:0.5 F5:0.5 D5:1 R:1",
        M_B1[4], M_B1[5], "R:0.5 Db5:0.5 C5:0.25 Db5:0.25 Eb5:0.5 F5:1 R:1", "D5:0.5 C5:1.5 R:2"]
C1 = ["Bb4:0.5 F5:0.75 D5:0.25 Eb5:0.5 D5:1.5 R:0.5", "R:0.5 A4:0.5 C5:0.25 D5:0.25 F#5:1 D5:1 R:0.5",
      "G5:0.25 F5:0.25 G5:0.5 D5:1 R:2", "R:0.25 Bb4:0.25 C5:0.25 D5:0.25 F5:0.5 Ab5:0.5 G5:0.5 F5:1 R:0.5",
      "G5:0.5 G5:0.25 F5:0.25 Eb5:0.5 D5:0.5 Eb5:0.5 Bb4:0.5 R:1", "R:0.5 Gb5:0.5 F5:0.25 Eb5:0.25 Db5:0.5 C5:1.5 R:0.5",
      "D5:0.5 F5:0.5 A5:1 G5:0.5 R:1.5", "F5:0.75 D5:0.25 B4:0.5 D5:2 R:0.5",
      "C5:0.5 Eb5:0.5 G5:0.25 G5:0.25 F5:0.5 Eb5:0.5 F5:0.5 R:1", "Eb5:0.5 D5:0.5 C5:0.5 A4:0.5 C5:1 R:1",
      "R:0.5 D5:0.5 F5:0.5 A5:0.5 G5:0.25 F5:0.25 D5:1 R:0.5", "D5:0.5 F5:0.5 G5:0.5 F5:0.5 D5:1.5 R:0.5",
      "R:0.5 Bb4:0.25 C5:0.25 D5:0.5 Eb5:0.5 G5:0.5 F5:0.5 Eb5:0.5 R:0.5", "Db5:0.5 F5:0.5 Gb5:0.5 F5:0.5 Db5:1 R:1",
      "Eb5:1 D5:0.5 C5:1.5 R:1", "Bb4:0.5 C5:0.5 E5:0.5 G5:2.5"]
C2 = list(C1)
C2[2] = "G5:0.25 F5:0.25 G5:0.25 F5:0.25 D5:0.5 F5:0.5 D5:1 R:1"; C2[3] = "R:0.5 Bb4:0.5 D5:0.5 F5:0.5 Ab5:0.5 G5:1 R:0.5"
C2[8] = "C5:0.5 Eb5:0.25 Eb5:0.25 G5:0.25 G5:0.25 F5:0.5 Eb5:0.5 F5:0.5 R:1"; C2[13] = "Db5:0.5 F5:0.5 Gb5:0.25 Gb5:0.25 F5:0.5 Db5:1 R:1"
CB = list(C1)
CB[11] = "D5:0.5 F5:0.5 G5:0.5 F5:0.25 Eb5:0.25 D5:1.5 R:0.5"; CB[15] = "Eb5:0.5 F5:0.5 Eb5:0.5 C5:2.5"
M_CM = ["R:0.5 Db5:0.5 Db5:0.25 C5:0.25 Bb4:0.5 C5:0.5 Db5:0.5 F5:0.5 R:0.5", "Eb5:0.5 Eb5:0.25 C5:0.25 Ab4:0.5 C5:0.5 Eb5:0.5 G5:0.5 Eb5:0.5 R:0.5",
        "R:0.5 F5:0.25 F5:0.25 D5:0.5 Bb4:0.5 D5:0.25 F5:0.25 A5:1 G5:0.5", "F5:0.5 D5:0.5 Bb4:0.5 D5:0.5 G4:1.5 R:0.5",
        "R:0.5 Gb4:0.5 Bb4:0.5 C5:0.25 Eb5:0.25 Gb5:0.5 F5:0.5 Eb5:1", "D5:0.5 F5:0.5 A5:0.5 G5:0.25 F5:0.25 D5:0.5 C5:1 R:0.5",
        "R:1 Db5:1 F5:1 Bb4:1", "C5:0.5 Eb5:0.5 F5:0.5 Eb5:0.5 C5:2"]
M_OC = ["R:1 D5:0.5 F5:0.5 Eb5:0.5 D5:0.5 C5:1", "C5:1 A4:0.5 F#4:1.5 R:1",
        "R:0.5 Bb4:0.25 Bb4:0.25 D5:0.5 F5:0.5 A5:0.5 G5:0.5 F5:0.5 R:0.5", "Ab5:1 F5:0.5 D5:0.5 F5:2",
        "R:0.5 G5:0.5 F5:0.25 Eb5:0.25 D5:0.5 Eb5:0.5 F5:0.5 Bb4:0.5 R:0.5", "Gb5:0.5 F5:0.5 Eb5:0.5 C5:0.5 Bb4:1.5 R:0.5",
        "R:1 A4:1 C5:0.5 D5:1.5", "F5:0.5 D5:0.5 B4:0.5 D5:0.5 G5:2"]
PRE = ["Bb4:0.5 F5:0.75 D5:0.25 Eb5:0.5 D5:1.5 R:0.5", "R:0.5 Bb4:0.5 C5:0.25 D5:0.25 F5:1 D5:1 R:0.5"]      # サビの頭を先に（歌だけで1行）
HOOK = ["R:0.5 F5:0.25 G5:0.25 Bb5:0.5 F5:0.5 R:0.5 D5:0.5 Eb5:0.5 F5:0.5", "R:0.5 F#5:0.5 A5:0.5 F#5:0.25 D5:0.25 C5:1 R:1",
        "R:0.5 Bb4:0.25 D5:0.25 F5:0.5 A5:0.5 R:0.5 G5:0.5 F5:0.5 D5:0.5", "R:0.5 Db5:0.5 F5:0.5 Bb5:0.5 Ab5:0.5 F5:0.5 Db5:1",
        "R:0.5 G5:0.25 F5:0.25 Eb5:0.5 Bb4:0.5 R:0.5 Eb5:0.5 F5:0.5 G5:0.5", "Gb5:1 F5:0.5 Eb5:0.5 C5:1.5 R:0.5",
        "R:0.5 D5:0.5 F5:0.5 Bb5:0.5 A5:0.25 G5:0.25 F5:1 R:0.5", "E5:0.5 G5:0.5 Bb5:0.5 G5:0.5 E5:0.5 C5:1.5"]
HOOK2 = ["R:2 F5:0.25 G5:0.25 Bb5:0.5 F5:1", "R:4",                                              # 間奏（v2: 8→4小節。5分をこえたため）: 主役は短く、ギターが答える
         "R:0.5 D5:0.5 F5:0.5 Bb5:0.5 A5:0.25 G5:0.25 F5:1 R:0.5", "R:0.5 Db5:0.5 F5:0.5 Bb5:0.5 Ab5:0.5 F5:0.5 Db5:1"]
FLAT = ["F5:1 D5:1 Bb4:2", "A4:1 F4:1 D4:2", "Db5:2 Bb4:2", "D5:4"]                             # ぬるくなる: 長い音で沈んでいく
MEL = {"缶": ["R:4"] * 2, "先どり": PRE, "前奏": HOOK, "A1": M_A, "B1": M_B1, "サビ1": C1, "間奏": HOOK2, "B2": M_B2, "サビ2": C2,
       "Cメロ": M_CM, "落ちサビ": M_OC, "ため": ["R:4"] * 2, "大サビ": CB, "ぬるくなる": FLAT, "コトッ": ["R:4"]}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名の言葉（ぬるく）なし）
CH1 = ["のみほして", "にがいひも", "しゅわしゅわ", "わらいにかえて", "さめたふりして", "ほんとうは", "だれより", "あついの"]
LYR = {"先どり": ["のみほして", "にがいひも"],
       "A1": ["ふたをあけたら", "はじけるつぶ", "のどをぬけてく", "なつのあじ", "ぬぎすてたくつした", "そのまんま", "きょうもへやは", "ちらかりほうだい",
              "わらいのまんなか", "わたしがいれば", "みんなすこしは", "いきができる", "ほんとはわかるよ", "せかいのつめたさ", "それでも", "わらうの"],
       "B1": ["むかしはひかりの", "まんなかで", "さんにんのこえを", "かさねてた", "さいごのまくは", "とじぬまま", "さよならも", "いえず"],
       "サビ1": CH1 + ["くちのわるさは", "てれかくし", "きみのせなか", "みてるから", "とびきりあまい", "ひとくちを", "わけて", "あげるね"],
       "B2": ["ふたりのこえが", "またきこえ", "こわくてみみを", "ふさいでた", "あくいのなかに", "ひとつだけ", "おかえりの", "こえ"],
       "サビ2": ["のみほして", "ふるいうた", "もういちどだけ", "くちずさむ", "つまずいたひの", "あしどりも", "いまなら", "おどれる",
               "さんにんのかげが", "ならんだら", "まぶしすぎて", "めをほそめ", "さいごのまくを", "じぶんのてで", "あけて", "みせるよ"],
       "Cメロ": ["ためいきひとつ", "かんにとじこめて", "あしたのあさには", "からにして", "つよがりなんて", "おみとおしでしょ", "だから", "そばにいて"],
       "落ちサビ": ["ありがとう", "なんて", "らしくないけど", "いわせて", "はじけるつぶが", "きえるまで", "ここに", "いるからね"],
       "大サビ": CH1 + ["あきかんふたつ", "ならべたら", "かえりみちは", "ゆうやけいろ", "とびきりあまい", "ひとくちを", "きみに", "あげるね"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any("ぬるく" in w for v in LYR.values() for w in v)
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


# ================= 楽器 =================
# 主役: 柔らかいのこぎり波（kfbDreamLead）を甘く少しとぼけた音に調整。低い所を削り、とがる高い所は 5.8kHz で切り、1.1kHz を少し前に、短いプレート
LEAD = S.track("主役（甘く柔らかいのこぎり波）", "lead", patch="kfbDreamLead", volume=0.1, pan=0.0, reverb=0.2,
               fx=[{"type": "filter", "kind": "highpass", "freq": 240, "q": 0.6}, {"type": "eq", "low": -2, "mid": 1.0, "midHz": 1100, "high": -2.5},
                   {"type": "filter", "kind": "lowpass", "freq": 5800, "q": 0.5}, {"type": "plate", "mix": 0.18, "size": 1.0, "tone": -0.2},
                   {"type": "widen", "mix": 0.2}])
# 泡のプラック: 短い矩形波で駆け上がる。炭酸用に高い所を丸め（4.8kHz）、残響は広め（エコーは使わない）
PL = S.track("泡のプラック（矩形波の駆け上がり）", "keys", patch="kfbSquarePluck", volume=0.05, pan=0.2, reverb=0.35,
             fx=[{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.5},
                 {"type": "plate", "mix": 0.28, "size": 1.8, "tone": -0.25}, {"type": "widen", "mix": 0.45}])
KL = S.track("ピアノ（左手）", "keys", patch="surgeKeysFmPiano1", volume=0.05, pan=-0.05, reverb=0.22, fx=[{"type": "reverb", "mix": 0.12}])
KR = [S.track(f"ピアノ（右手）{i + 1}", "keys", patch="surgeKeysFmPiano1", volume=0.04, pan=0.1, reverb=0.24, fx=[{"type": "reverb", "mix": 0.12}]) for i in range(3)]
PAD = [S.track(f"うしろのうすい広がり{i + 1}", "pad", patch="kfbShimmerPad", volume=0.009, pan=(-0.5, 0.5, 0.0)[i], reverb=0.5,
               fx=[{"type": "filter", "kind": "highpass", "freq": 250, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.6},
                   {"type": "reverb", "mix": 0.25}, {"type": "widen", "mix": 0.4}]) for i in range(3)]
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.08})
CSP = lambda v, pn, sus: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.2, "humanPitch": 0, "sustain": sus, "release": 0.4,
                          "fx": [{"type": "filter", "kind": "highpass", "freq": 130, "q": 0.7}, {"type": "reverb", "mix": 0.1}]}
GL = [S.track(f"Lギター（クリーンのかき鳴らし）{i + 1}弦め", "guitar", **CSP(0.055, -0.6, 1.0)) for i in range(6)]
GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.05, 0.6, 2.0)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 2121), G2.Strummer(GR, S, 2122)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.02, pan=0, reverb=0.3)
# オリジナルの FX ①缶を開ける「プシュ」: ノイズの頭だけを、低い所を大きく切って（2.6kHz より上）、9kHz で丸めて鳴らす
CAN = S.track("FX: 缶を開ける音", "pad", patch="fxRiser", volume=0.03, pan=0.1, reverb=0.15,
              fx=[{"type": "filter", "kind": "highpass", "freq": 2600, "q": 0.8}, {"type": "filter", "kind": "lowpass", "freq": 9000, "q": 0.6},
                  {"type": "eq", "low": -6, "mid": 3, "midHz": 5200, "high": -2}])
# オリジナルの FX ②泡のはじける粒: 高い鈴の音をランダムな16分でうすく。高すぎる所は 7.5kHz で切り、左右に散らす
FIZZ = S.track("FX: 泡のはじける粒", "keys", patch="kfbBrightBells", volume=0.022, pan=-0.2, reverb=0.4,
               fx=[{"type": "filter", "kind": "highpass", "freq": 900, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 7500, "q": 0.5},
                   {"type": "reverb", "mix": 0.3}, {"type": "widen", "mix": 0.7}])
# オリジナルの FX ③ぬるくなる仕掛け: テープが止まる音（kfbTransitionFx の F4）と、3秒かけてこもっていく和音（kfbFilterDive）
TAPE = S.track("FX: テープが止まる", "pad", patch="kfbTransitionFx", volume=0.035, pan=0, reverb=0.2)
DIVE = S.track("FX: 冷めてこもる和音", "pad", patch="kfbFilterDive", volume=0.02, pan=0, reverb=0.35,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.5}, {"type": "widen", "mix": 0.4}])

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
def pl_run(b, starts, lo=72, steps=6):
    """泡のプラック: 和音の音を16分で駆け上がり、最後の音だけのばす（ピロピロピーン）"""
    t = tones(b, lo); lad = t + [x + 12 for x in t] + [x + 24 for x in t]; evs = []
    for s0 in starts:
        for k in range(steps):
            p = s0 + k
            if p >= 16: break
            evs.append((p, lad[k], 1 if k < steps - 1 else max(1, min(6, 16 - p))))
    PL.bar(b, ev(evs))
FZR = _rnd.Random(2120)
def fizz(b, dens):
    t = tones(b, 84); evs = []
    for p in range(16):
        if FZR.random() < dens: evs.append((p, FZR.choice(t) + FZR.choice((0, 12)), 1))
    if evs: FIZZ.bar(b, ev(evs))

# ギター（カッティングは少なめ。8分のかき鳴らしを場面でときどき）
ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D---D-u-D-u-")                 # 見本の1つめ（8分のかき鳴らし）
ST_SP = ("D-------D-u-----", "D---D-------D-u-")                # すき間の多いかき鳴らし
ST_C = ("D---D-u---u-D-u-", "D-u---u-D---D-u-")                 # サビ: 間をあけて乗る
ARP = ("0-3-1-4-2-3-1---", "1---4-2-3---0-3-")
BA = (("x---x--x--x-----", "0 4 2 0"), ("x-----x---x--x--", "0 2 4 a"))                         # A: 休符の多いはねるベース
BB = (("x-x-x-x-x-x-x-x-", "0 0 2 2 4 4 2 2"), ("x-x-x-x-x-x-x-xx", "0 0 2 4 4 2 2 4 2"))
BCH = (("x--x--x-x-x--x--", "0 0 4 2 0 7 4"), ("x-x--x-xx--x-x--", "0 7 4 0 4 2 0"),
       ("x--x--x-x--x-xx-", "0 0 4 7 0 4 2 a"), ("x-x--x--x-x--x-x", "0 4 2 0 0 7 4 2"))
LIB = Library(seed=2120); TR = _rnd.Random(2120)
def soft_h(bar):                                                 # ハイハットの強い音を少し弱める（A の前半）
    return {**bar, "h": bar["h"].replace("X", "x")}
def kick_hat(bar):                                               # A の前半: スネアを抜いて、ゴーストだけ残す
    return {**bar, "s": "".join(c if c in "go" else "." for c in bar["s"]), "t": NO, "c": NO}
DR = {}
def fitd(name, n, kind, **c):
    try: DR[name] = LIB.fit(n, kind=kind, bpm=100, sources=["GMD"], **c)
    except Exception: DR[name] = LIB.fit(n, kind=kind, bpm=100, **c)
fitd("前奏", 8, "chorus", energy=(0.45, 0.8)); fitd("A1", 16, "verse", feel="half", dynamics="soft"); fitd("B1", 8, "pre"); fitd("B2", 8, "pre")
fitd("サビ1", 16, "chorus"); fitd("サビ2", 16, "chorus"); fitd("間奏", 4, "verse", feel="half", need_ride=True); fitd("大サビ", 16, "chorus", dynamics="hard")
fitd("ぬるくなる", 4, "verse", feel="half", dynamics="soft", end_fill=False)


# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:                                 # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4" and n not in ("ぬるくなる",):
        LEAD.bar(b, phrase(ln, MODE[kd]))
    if n in DR: put_bar(D, b, DR[n][i] if n != "A1" or i >= 8 else kick_hat(soft_h(DR[n][i])))
    if n == "缶":                                          # 缶を開ける音と、泡だけ
        if i == 0: CAN.bar(b, "R:0.5 A4:0.25 R:3.25")
        fizz(b, 0.32 if i == 0 else 0.42); held(PAD, b, 65, "?:4")
        if i == 1: pl_run(b, [10], steps=6)
    elif n == "先どり":                                     # サビの頭を歌だけで1行。うしろは泡のプラックと粒だけ
        fizz(b, 0.3); pl_run(b, [0, 8], lo=67, steps=5); held(PAD, b, 65, "?:4")
        KL.bar(b, f"{N(bnote(b, 46))}:4")
        if last: put_bar(D, b, dict(k="........X.......", s="..........o.oXxX", h=NO, t="............1.2.", c=NO)); RIS.bar(b, "C4:4")
    elif n in ("前奏", "間奏"):                               # 主役のフックと泡のプラック。間奏は主役が短く言い、ギターが答える
        bline(b, *BCH[i % 4]); kl(b, "skip"); held(PAD, b, 65, "?:4")
        if n == "前奏":
            strum(b, ST_C[i % 2], None); fizz(b, 0.12)
            if i % 2 == 0: pl_run(b, [12], steps=4)
        else:
            strum(b, ST_SP[i % 2], None); fizz(b, 0.18)
            if i % 2 == 1: SR.arp(b, ARP[i // 2 % 2], TRI[0] or sh_open(b))            # ギターの答え
            if i % 4 == 3: pl_run(b, [8], steps=6)
        if i == 0: put_bar(D, b, {**DR[n][0], "c": "c" + DR[n][0]["c"][1:]})
    elif n == "A1":                                         # 前半: ベースとドラムだけ（すき間）。後半: ギターの分散和音とピアノ
        bline(b, *BA[i % 2])
        if i >= 8:
            SR.arp(b, ARP[i % 2], sh_open(b)); kl(b, "half")
            if i >= 12: held(KR, b, 64, "R:1 ?:1, R:1.5 ?:0.5,")
        fizz(b, 0.06 if i < 8 else 0.1)
        if i in (3, 11): pl_run(b, [12], steps=4)
    elif n in ("B1", "B2"):                                 # B: 泡のプラックが加わって中くらい。8分のかき鳴らし（見本の1つめ）
        strum(b, ST_8[i % 2], None); bline(b, *BB[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        pl_run(b, [0, 8] if i % 2 == 0 else [4], lo=70, steps=4 if i % 2 == 0 else 7); fizz(b, 0.1)
        if i == L - 2: RIS.bar(b, "D4:8")
        if last:                                            # 「いえず」「こえ」のあと全員止まる（2拍めの裏から）
            SL.bar(b, "D---D-u---------", sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:1.5 R:2.5")
            put_bar(D, b, dict(k="X...............", s="....X...........", h="x.x.x...........", t=NO, c=NO))
    elif n in ("サビ1", "サビ2", "大サビ"):                    # いちばん明るく強い
        strum(b, ST_C[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 4]); kl(b, "skip"); held(PAD, b, 65, "?:4")
        held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,")
        if i % 4 == 3: pl_run(b, [10], steps=6)
        fizz(b, 0.14 if n != "大サビ" else 0.2)
        if i == 0: put_bar(D, b, {**DR[n][0], "c": "c" + DR[n][0]["c"][1:]})
        if n == "サビ2" and last:                          # v3: Cメロ（ピアノと声）へ -10dB 急に下がった → 3拍めで全員止まり、ひと息あけてから入る
            SL.bar(b, "D---D-u---------", sh_open(b)); SR.bar(b, "D---D-u---------", TRI[0] or sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:1.5 R:2.5")
            put_bar(D, b, dict(k="X.......X.......", s="....X...........", h="x.x.x.x.........", t=NO, c="c..............."))
        if n == "大サビ" and last:
            SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", TRI[0] or sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:4")
            put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="c..............."))
    elif n == "Cメロ":                                       # ピアノと声だけで本音。後半でベースが戻る
        held(KR, b, 64, "?:2, ?:1.5, ?:0.5,") if i % 2 == 0 else held(KR, b, 64, "R:0.5 ?:1.5, ?:2,"); kl(b, "long")
        held(PAD, b, 62, "?:4"); fizz(b, 0.08)                     # v3: 広がりと泡ははじめから敷く（音の種類は減らすが、急に小さくしない）
        if i < 6: BASS.bar(b, f"{N(bnote(b))}:4")
        if i >= 6: BASS.bar(b, f"{N(bnote(b))}:2 {N(bnote(b))}:2"); put_bar(D, b, dict(k="X.......X.......", s=NO, h=NO, t=NO, c="r...r...r...r..."))
        if last: RIS.bar(b, "C4:4")
    elif n == "落ちサビ":                                     # ピアノと泡の粒。後半にライドとキックがうすく
        held(KR, b, 64, "?:2, ?:2,"); kl(b, "long"); fizz(b, 0.16); held(PAD, b, 64, "?:4")
        if i >= 4: BASS.bar(b, f"{N(bnote(b))}:2 {N(bnote(b))}:2"); put_bar(D, b, dict(k="X.........X.....", s=NO, h=NO, t=NO, c="r...r...r...r..."))
    elif n == "ため":                                         # 大サビの前: 8分→16分で詰めて全員が戻る
        held(PAD, b, 64, "?:4"); kl(b, "half"); strum(b, ST_8[0], None)
        BASS.bar(b, " ".join([f"{N(bnote(b))}:0.5"] * 8))
        put_bar(D, b, dict(k="X...X...X...X...", s=("....X.......X.X.", "X.X.X.X.XxXxXXXX")[i], h=NO, t=NO, c="r.r.r.r.r.r.r.r." if i == 0 else NO))
        if i == 0: RIS.bar(b, "D4:8")
    elif n == "ぬるくなる":                                  # テンポが落ち、和音が沈み、テープが止まる（主役は長い音で下がっていく）
        LEAD.bar(b, FLAT[i]); KL.bar(b, f"{N(bnote(b, 45))}:4"); held(KR, b, 64, "?:4,")
        if i == 0: held([DIVE], b, 70, "?:8")
        if i < 2: bline(b, *BA[i % 2]); strum(b, ST_SP[i % 2], None)
        else: BASS.bar(b, f"{N(bnote(b))}:4")
        if i == 2: TAPE.bar(b, "F4:4")
        fizz(b, 0.2 - 0.05 * i)
    elif n == "コトッ":                                       # 缶を置く音
        put_bar(D, b, dict(k=NO, s=NO, h=NO, t="..a.............", c=NO))
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の形を見本にした NIKKE の曲の2曲め（明るいムードメーカー。炭酸。昔は三人で歌っていた）。100・変ロ長調。16分を少しはねるゆるいグルーヴ。"
          "オリジナルの FX「缶を開ける音」「泡のはじける粒」「ぬるくなる仕掛け」「置く音」。主役は柔らかいのこぎり波を甘く調整、泡のプラックは高い所を丸めた矩形波。"
          "缶を開ける音と泡だけで始まり、サビの頭を歌だけで1行。最後はテンポが落ちて和音が沈み、テープが止まり、缶を置く音で終わる。自作")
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
js["rit"] = {"bar": S.nb - 4, "bars": 4, "to": 0.55}       # ぬるくなる: 最後の4小節でテンポを 0.55 倍まで落とす
save(path, js)
FG = {"缶": 2.6, "先どり": 2.4, "前奏": 1.9, "A1": 2.5, "B1": 2.0, "サビ1": 1.8, "間奏": 2.0, "B2": 2.0, "サビ2": 1.9, "Cメロ": 3.0,
      "落ちサビ": 2.4, "ため": 2.0, "大サビ": 2.0, "ぬるくなる": 2.3, "コトッ": 2.0}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 0.85, "サビ1": 1.1, "サビ2": 1.13, "Cメロ": 1.0, "落ちサビ": 0.85, "大サビ": 1.2}, only=lambda p: "主役" not in p["role"])
scene_gain(path, S, {"缶": 3.6, "先どり": 2.0})   # v2: 前奏の最初の4秒が -8.8dB → さらに上げる              # 前奏の最初はパートの音量で上げる（仕上げで上げると、あとで急に下がるため）
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.14
MIXDB = {"指弾き": -4.0, "ピアノ": 2.5, "ギター": -3.0, "主役": 7.0, "泡のプラック": 1.0, "FX: 缶": 4.0, "FX: 泡": 1.0, "FX: テープ": 2.0, "FX: 冷めて": 0.0, "うしろ": -1.0, "上がっていく": -0.4}
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろ", "泡のプラック"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）: キュートの声で、軽く話しかけるように。サビは跳ねる所をしゃくり、Cメロ・落ちサビは近く小さく
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":                                     # A: しゃべるように。裏の短い音は軽く、句のおしまいは少し下ろして投げる
            if x["pos"] % 1 and L_ <= 0.5: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                     # B: 少しずつ上へ。跳ぶ所をしゃくる
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "chorus":                                  # サビ: 頭を強く。跳び上がりをしゃくる。「しゅわしゅわ」の短い音は軽く
            if x["head"]: mk += "!"
            elif up and x["midi"] >= x["prev"] + 5: mk += "/"
            elif L_ <= 0.25: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k in ("bridge", "intro"):                       # Cメロ・落ちサビ・先どり: 小さく近く。のばしだけゆらす
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.3: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 6, "pre": 9, "chorus": 14, "bridge": 10, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.12, slash=0.35, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.05)
    base = {"intro": -0.1, "verse": -0.1, "pre": 0.0, "chorus": 0.12, "bridge": -0.18}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.18 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    harmony(path, S, [("大サビ", 8, 15, Key("Bb", "major", 4))], steps=2, vol=0.22)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
