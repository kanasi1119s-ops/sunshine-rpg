# PM 01「針のない時計塔」（仮）The Handless Clock Tower — 重音テト（クリア）のプログレッシブメタル。150・ホ短調 → 最後のサビで嬰ヘ短調。182小節・約4分51秒。
# 2026-12-02 人間「pm01一から作り直し。ちょっとプログレメタル学んできて。」→ 調べたことは docs/sound/prog-metal-guide.md。前の版（v1〜v3）は git の履歴にある。
#   前の版の弱い所: 変拍子を 4/4 の上に重ねただけ／器楽の山場（ソロの掛け合い・ユニゾン・崩し）がない／歪みギターの音で点数が下がった。
# 作り方（この版）:
#   ・変拍子は「16分の流れ」で書く。小節線をまたいで、7/8＝16分14個（2+2+3）、5/8＝16分10個（3+2）の周期で、キック・スネア・リフ・鐘をそろえる。
#     楽器は Track.at（絶対の拍）で置く。区間の合計が 4 拍の倍数になるように小節数を決めた（7/8×8＝28拍＝4/4 の7小節）。
#   ・序曲の終わりは Dream Theater の分析で知った「ABAC の足し算」（8分で 7・8・7・10）。器楽の山場の終わりは「崩し」（リフを 14→12→10→8→4 と削る）。
#   ・歌は 4/4 の区間だけ。5/8 の区間は、楽器だけが 3+2 で回り、ハイハットと歌は 4/4（ポリメーター）。「時計塔の中」は付点4分の脈（12/8 の感じ）に切りかえる。
#   ・器楽の山場: 鍵盤のソロ（7/8・フリジアン・ドミナント）→ ギターのソロ（4/4 の上の5つ割り）→ 1小節ずつの掛け合い → 6連のユニゾン → 崩し → 1小節止まる。
#   ・最後のサビで全音上に転調。終わりは序曲のリフがもどって崩れていき、ピアノの1音だけが残る。
# 形: くじ（form_dice.py --skeleton 1502 300 150 --min-chorus 3）。始まり＝いちばん静かな場面から。くじの 9〜13番め（A・止まる・にせ・A・ドロップ）を器楽の山場に組み直した。
# 物語: 止まった時計塔に、ひとりで住んでいる。振り子だけがゆれる（振り子）。歯車が回りだし（序曲）、塔をのぼる（B）。てっぺんで、さびた歯車を自分の鼓動で回す（サビ）。
#   塔の中で、光のつぶと、自分の中でまだ動いている小さな音に気づく（時計塔の中）。あせらなくていい、自分の速さで（サビ別）。最後は、ゆっくりでいい、それがわたし。
# この曲だけのもの: 「鐘」— 変拍子の1周ごとに、壊れた時計塔の鐘が鳴って、拍子の区切りを耳で教える。
# 歌詞: 曲名の言葉（はりのない・とけいとう）は歌わない。「っ」「ー」は言葉どおり。りゃ・きゃは使わない。テトの音域は A3〜F#5。
from vocalo_lib import *
from kp10_lib import put_bar, FxBus, low_root, voice, grid, rock_gtr_spec
import gtr2_lib as G2
import os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("147", "tokei", "針のない時計塔（仮）", "The Handless Clock Tower", 150, 4, "E", "minor", "プログレッシブメタル（ボカロ）")
S.kit = "crocell-punch"; S.flags = "--bass finger --piano salamander --ref-tone glossy-jrock " + S.flags + " --space room --space-wet 0.08"
KE = Key("E", "minor"); KF = Key("F#", "minor"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
VERSE = ["Em9", "Cmaj7#11", "Am11", "B7sus4", "Em9", "Cmaj7#11", "Fmaj7#11", "B7sus4", "Em9", "B7sus4"]
CHO = ["Cmaj9", "D6", "Bm7", "Em9", "Am11", "D6", "Gmaj7", "B7sus4"]
scene("振り子", 12, "break", ["Em9", "Cmaj7#11", "Am11", "B7sus4", "Em9", "Fmaj7#11", "Cmaj7", "B7sus4", "Em9", "Cmaj7#11", "Am11", "B7sus4"])
scene("序曲", 12, "intro", ["E5"] * 11 + ["B7sus4"])
scene("A", 10, "verse", VERSE)
scene("サビ半", 12, "chorus", CHO + ["Cmaj9", "D6", "Em9", "Em9"])
scene("塔の窓", 10, "verse", ["Am11", "Am11", "Fmaj7#11", "Fmaj7#11", "Dm9", "Dm9", "Cmaj7#11", "Cmaj7#11", "B7sus4", "B7sus4"])
scene("B", 16, "pre", ["Am11", "Bm7", "Cmaj9", "D6"] * 3 + ["Fmaj7#11", "Fmaj7#11", "B7sus4", "B7"])
scene("サビ", 8, "chorus", CHO)
scene("時計塔の中", 16, "bridge", ["Gmaj7#11", "A6", "Gmaj7#11", "Bm7", "Gmaj7#11", "A6", "F#m7", "Bm7", "Cmaj7#11", "D6", "Gmaj7#11", "Em9", "Cmaj7#11", "D6", "B7sus4", "B7"])
scene("鍵盤のソロ", 7, "solo", ["E5"] * 7)
scene("ギターのソロ", 8, "solo", ["Em9", "Cmaj7#11", "Am11", "B7sus4", "Em9", "Cmaj7#11", "Fmaj7#11", "B7"])
scene("掛け合い", 4, "solo", ["Em9", "Fmaj7#11", "Em9", "Fmaj7#11"])
scene("ユニゾン", 4, "solo", ["Em9", "Em9", "B7", "B7"])
scene("崩し", 3, "solo", ["E5"] * 3)
scene("止まる", 1, "break", ["B7"])
scene("サビ別", 8, "chorus", ["Fmaj7#11", "G6", "Em9", "Am11", "Fmaj7#11", "G6", "Cmaj7", "B7"])
scene("サビ2", 8, "chorus", CHO)
scene("A3", 10, "verse", ["Em9", "Cmaj7#11", "Am11", "B7sus4", "Em9", "Cmaj7#11", "Am11", "B7sus4", "Em9", "C#7sus4"])
scene("最後のサビ", 12, "chorus", ["Dmaj9", "E6", "C#m7", "F#m9", "Bm11", "E6", "Amaj7", "C#7sus4", "Dmaj9", "E6", "F#m9", "F#m9"])
scene("静か", 6, "break", ["F#m9", "Dmaj7#11", "Bm11", "C#7sus4", "F#m9", "F#m9"])
scene("終わり", 15, "outro", ["F#5"] * 15)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
NB16 = S.nb * 16

# ================= 楽器 =================
V = Voice(S, vol=0.16, delay=0.2, bright=0.0, patch="kfbDreamLead", low=False)           # 歌なし版の旋律。歌の版ではパートごと外す
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DLY = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k != "guitarTone"}, "guitarTone": "electro-rock", "sustain": 2.2, "release": 0.5}
RL = S.track("歪みの左ギター（リフ）", "distGuitar", **GSP(0.125, -0.66)); RR = S.track("歪みの右ギター（リフ）", "distGuitar", **GSP(0.12, 0.66))
VL = S.track("歪みの左ギター（歌の下・小さく）", "distGuitar", **GSP(0.085, -0.6)); VR = S.track("歪みの右ギター（歌の下・小さく）", "distGuitar", **GSP(0.082, 0.6))
LG = S.track("ソロのギター（warm-lead-a）", "leadGuitar", volume=0.19, pan=0.12, reverb=0.18, guitarTone="warm-lead-a")
CG = [S.track(f"クリーンギター（分散和音）{i + 1}弦め", "guitar", volume=0.1, pan=-0.3, reverb=0.25, amp="crystal", chorus=0, humanPitch=0, noScoop=True) for i in range(6)]
KB = S.track("キーボード（ソロ・ユニゾン・掛け合い）", "lead", patch="kfbHardcoreLead", volume=0.05, pan=-0.15, reverb=0.16, fx=[LP(6000), DLY(0.75, 0.1, 0.2)])
PIA = [S.track(f"ピアノ{i + 1}", "piano", volume=0.055, pan=(-0.15, 0, 0.15, 0.08)[i], reverb=0.24, sustain=1.6) for i in range(4)]
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.016, pan=(-0.45, 0.45, 0)[i], reverb=0.32, duck=0.35, fx=[LP(4200)]) for i in range(3)]   # v5: 楽器を1つずつ消して確かめたら、のこぎり波のパッドと明るいベルが点を下げていた（両方消すと 6.56→7.45）
BELL = S.track("鐘（変拍子の1周ごと）", "keys", patch="kfbGlocken", volume=0.026, pan=0.28, reverb=0.4, fx=[LP(4800), DLY(0.75, 0.12, 0.2)])          # v5: 明るいベル → やわらかいグロッケン
BASS = S.track("ベース（指弾き・明るい）", "bass", volume=0.19, pan=0, duck=0.06, fx=[{"type": "eq", "low": 1, "mid": 2.5, "midHz": 1000, "high": 2}])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音1（上がる・当たる・下がる）", 0.05, 0.12, 0.35), FXT("効果音2（グリッチ・逆回し・低く落ちる）", 0.045, -0.12, 0.3)])
CSG = G2.Strummer(CG, S, 1471); CSG.gap = 0.0
D = S.drumkit(); LY = Lyrics(S)

# ---- 16分の流れ（小節に関係なく、絶対の位置で書く）----
KK = ["."] * NB16; SS = ["."] * NB16; HH = ["."] * NB16
def dset(arr, pos, c):
    if 0 <= pos < NB16: arr[pos] = c
def stream(tr, beat, cells, step=0.25):
    """cells: MIDI の数か None（休み）か "-"（前の音をのばす）の並び。beat から step ずつ置く"""
    out = []; i = 0
    while i < len(cells):
        c = cells[i]; L = 1
        while i + L < len(cells) and cells[i + L] == "-": L += 1
        out.append(("R" if c is None or c == "-" else nm(c)) + f":{L * step:g}"); i += L
    tr.at(beat, " ".join(out))
def chord_tracks_(tracks, b, pat, center, n):
    v = sorted(voice(S.chords[b], center, n))
    for j in range(n): tracks[j].bar(b, grid(pat, lambda i, j=j: v[j]))
def piano(b, pat="x-------x-------", c=64): chord_tracks_(PIA, b, pat, c, 4)
def pad(b, c=64):                                                                      # v5: パッドは静かな場面だけ（にぎやかな場面ではほかの楽器で十分）
    if S.scene_of(b)[3] in ("break", "bridge", "verse", "intro"): chord_tracks_(PAD, b, "x---------------", c, 3)
def root(b, lo): return low_root(S.chords[b].split("|")[0], lo)
def arp(b, pat="0--1--2--1--3--2"): G2.arp(CSG, b, pat, G2.open_shape(S.chords[b]))
def bell(beat, m=76, L=1.5): BELL.at(beat, f"{nm(m)}:{L:g}")
def crash_at(beat, which="C2", L=3): D.C.at(beat, f"{which}:{L:g}")
def tom_run(beat, n16):                                                                 # 16分でタムを高い方から回す（メロディのように）
    names = ["C4", "B3", "A3", "G3", "F3", "D3"]
    D.T.at(beat, " ".join(f"{names[min(5, k * 6 // max(1, n16))]}:0.25" + ("!" if k % 4 == 0 else "") for k in range(n16)))

# ================= 歌 =================
BAD = []
def put(name, bars_s, segs, key=KE):
    b0 = S.sc(name)[0]; lines = [x.strip() for x in bars_s.split("|")]; bars = list(range(b0, b0 + len(lines)))
    assert len(lines) <= len(S.sc(name)), (name, len(lines), len(S.sc(name)))
    for x in lines: assert abs(sum(float(y.split(":")[1]) for y in x.split()) - 4) < 1e-6, (name, x)
    nn = sum(1 for x in " ".join(lines).split() if not x.startswith("R")); mm = sum(mora(t) for t in segs)
    if nn != mm: BAD.append((name, nn, mm, [mora(t) for t in segs]))
    ml = [x if x == "R:4" else key.mel(x, oct=4) for x in lines]
    for b, m in zip(bars, ml):
        if m != "R:4": V.bar(b, m)
    LY.flow(bars, ml, "/".join(segs), name)

put("振り子", "3:0.5 3:0.5 3:0.5 7:1.5 R:1 | 6:0.5 5:0.5 3:0.5 5:1 6:0.5 R:1 | R:4 | 3:0.5 3:0.5 3:0.5 1':1 7:0.5 R:1 | 6:0.5 5:0.5 4:0.5 3:1.5 R:1 | R:4 | "
    "5:0.5 5:0.5 5:0.5 2':1 1':0.5 R:1 | 7:0.5 6:0.5 5:0.5 6:1 5:0.5 R:1 | R:4 | 3:0.5 4:0.5 5:0.5 1':1 7:0.5 R:1 | 6:1.5 5:1.5 R:1 | R:4",
    ["ふりこが", "ゆれている", "もじばんに", "かぜだけ", "ひとりきり", "とうのうえ", "いまなんじ", "かな"])                        # 同じ音を連打してから跳ぶ（付点4分＝6/8 の感じ）
put("A", "R:2 5:0.5 5:0.5 6:0.5 7:0.5 | 1':1 7:0.5 6:0.5 5:1 R:1 | R:2 3:0.5 3:0.5 4:0.5 5:0.5 | 6:1 5:0.5 4:0.5 3:1 R:1 | R:2 5:0.5 6:0.5 7:0.5 1':0.5 | "
    "2':1 1':0.5 7:0.5 6:1 R:1 | R:2 6:0.5 6:0.5 5:0.5 4:0.5 | 3:1 4:0.5 2:0.5 3:1 R:1 | R:2 5:0.5 5:0.5 #6:0.5 7:0.5 | 1':1 7:0.5 6:0.5 5:2",
    ["とまったときのなか", "ほこりのまうへや", "まだここにいるの", "なにもきこえない", "でもねむれないの"])                     # 小節のまん中から入る
CHL = ["こどうでまわせ", "とまったはぐるま", "わたしのじかんを", "わたしがきざむ"]
put("サビ半", "R:3 5:1 | 1':0.5 1':0.5 7:0.5 1':0.5 2':2 | 1':2 R:2 | R:3 7:1 | 6:0.5 5:0.5 6:0.5 7:0.5 1':2 | 7:2 R:2 | R:3 3:1 | 4:0.5 5:0.5 6:0.5 7:0.5 1':1 2':1 | 1':2 R:2 | "
    "R:3 5:1 | 1':0.5 7:0.5 6:0.5 5:0.5 6:2 | 5:4", CHL)                                                             # 1拍早く入る・ハーフ
put("塔の窓", "2':0.5 1':0.5 7:0.5 6:0.5 5:0.5 4:0.5 3:0.5 R:0.5 | 4:2 R:2 | 1':0.5 7:0.5 6:0.5 5:0.5 4:1 3:0.5 R:0.5 | 3:2 R:2 | 2':0.5 2':0.5 1':0.5 7:0.5 6:1 5:0.5 R:0.5 | 5:2 R:2 | "
    "1':0.5 7:0.5 6:0.5 5:0.5 4:0.5 3:0.5 2:1 | R:4",
    ["たかいところから", "みおろすまちは", "ちいさなもけい", "うごかないまま"])                                                # 高い所から下りる（楽器は 5/8）
put("B", "3:0.5 4:0.5 5:0.5 6:0.5 7:1 R:1 | 1':1 7:0.5 6:0.5 5:1 R:1 | 4:0.5 5:0.5 6:0.5 7:0.5 1':1 R:1 | 2':1 1':1 7:1 R:1 | R:4 | "
    "5:0.5 6:0.5 7:0.5 1':0.5 R:2 | 2':1 1':1 7:1 R:1 | 6:0.5 7:0.5 1':0.5 2':0.5 R:2 | 1':1.5 7:1.5 R:1 | R:4 | "
    "6:1 7:1 1':1 R:1 | 2':1 1':1 7:1 R:1 | 1':1 2':1 1':1 R:1 | 7:1 1':1 2':2 | R:4 | R:4",
    ["らせんのかいだんを", "ひとつずつのぼる", "まどからみえる", "くもがはやい", "あとすこしで", "てっぺんにつく"])               # 5小節の句
put("サビ", "5,:0.5 3:1 3:0.5 4:0.5 5:0.5 6:0.5 R:0.5 | 5:0.5 3:1.5 R:2 | 6,:0.5 4:1 4:0.5 5:0.5 6:0.5 R:1 | 7:0.5 1':1.5 R:2 | 5,:0.5 5:1 6:0.5 7:0.5 1':1.5 | "
    "R:2 2':0.5 1':0.5 7:0.5 6:0.5 | 5:4 | R:4", ["さびたはぐるまに", "わたしのおとを", "ひびかせて", "うごきだす"])             # 低い所から6度以上跳ぶ
put("時計塔の中", "3:0.5 5:0.5 7:0.5 #6:1.5 R:1 | 1':0.5 7:1 5:2 R:0.5 | 5:0.5 7:0.5 2':0.5 1':1.5 R:1 | #6:0.5 5:1 3:2 R:0.5 | 3:0.5 5:0.5 7:0.5 #6:1.5 R:1 | 7:1.5 5:2 R:0.5 | "
    "5:0.5 7:0.5 2':0.5 1':1.5 R:1 | 7:0.5 1':0.5 2':0.5 1':2 R:0.5 | 1':0.5 1':0.5 7:0.5 #6:1.5 R:1 | #6:0.5 7:1 3:2 R:0.5 | 3:0.5 5:0.5 7:0.5 #6:1.5 R:1 | 1':0.5 7:1 5:2 R:0.5 | "
    "5:0.5 7:0.5 2':0.5 1':1.5 R:1 | 1':0.5 7:1 #6:2 R:0.5 | 7:0.5 1':0.5 2':0.5 2':1.5 R:1 | 7:0.5 #6:1 7:2 R:0.5",
    ["ひかりのつぶが", "おどってるみたい", "とまったへやで", "むねにてをあてた", "とくんとくんと", "ちいさなおとが", "わたしのなかで", "まだうごいてる"])   # 付点4分の脈・リディアの ♯6（C#）
put("サビ別", "R:1 3:0.5 4:0.5 5:0.5 6:0.5 7:1 | 6:1 5:1 R:2 | R:1 5:0.5 6:0.5 7:0.5 1':0.5 2':0.5 1':0.5 | 7:1 6:1 R:2 | R:1 3:0.5 4:0.5 5:0.5 6:0.5 7:0.5 6:0.5 | 5:1 4:1 R:2 | "
    "R:1 6:0.5 7:0.5 1':0.5 2':0.5 1':1 | 7:1 1':1 R:2", ["もうおびえない", "あせらなくていい", "じぶんのはやさで", "あるいてゆける"])   # 2小節の句
put("サビ2", "3:0.5 3:0.5 3:0.5 1':1.5 R:1 | 7:1 6:1 R:2 | 5:0.5 5:0.5 5:0.5 2':1.5 R:1 | 1':1 7:0.5 6:0.5 R:2 | 4:0.5 4:0.5 4:0.5 1':1.5 R:1 | 7:2 R:2 | "
    "3:0.5 3:0.5 3:0.5 2':1.5 R:1 | 1':4", ["ならせかねを", "とうのうえから", "まちじゅうに", "とどくまで"])                   # 同じ音を連打してから跳ぶ
put("A3", "5:0.5 5:0.5 6:0.5 7:1.5 R:1 | 6:1.5 5:2.5 | 3:4 | R:4 | 5:0.5 5:0.5 6:0.5 1':1.5 R:1 | 7:1.5 6:2.5 | 5:4 | R:4",
    ["たいせつなもの", "ずっとここにあった"])                                                                            # 4小節のばす長い句（6/8 の感じ）
put("最後のサビ", "5:0.5 5:0.5 6:0.5 7:0.5 1':1 R:1 | 7:1 6:1 R:2 | R:4 | 3:0.5 4:0.5 5:0.5 6:0.5 7:1 R:1 | 6:1 5:1 R:2 | R:4 | 5:0.5 6:0.5 7:0.5 1':0.5 1':1 R:1 | "
    "7:1 6:0.5 5:0.5 R:2 | R:4 | 1':0.5 7:0.5 6:0.5 5:0.5 6:1 R:1 | 7:1 5:3 | R:4", CHL, key=KF)                          # 3小節の句・全音上（嬰ヘ短調）
put("静か", "R:3 5:1 | 4:0.5 3:0.5 4:1 5:2 | 3:4 | R:3 1:1 | 2:0.5 3:0.5 4:1 5:2 | 1:4", ["ゆっくりでいい", "それがわたし"], key=KF)   # 1拍早く入る
assert not BAD, BAD

# ================= 器楽の材料 =================
E2 = 40
CELL = [0, None, 0, 0, 1, None, 0, 0, 3, None, 0, 5, 4, None]                           # 7/8（2+2+3）の序曲のリフ（E フリジアン・ドミナントの F・G#）
CELLB = CELL + [12, None]                                                                # 8/8（B）
CELLC = CELL + [7, None, 5, None, 3, 1]                                                  # 10/8（C）
def riff_cells(cells, root_, oct_=0): return [None if c is None else root_ + c + oct_ for c in cells]
def riff_at(beat, cells, root_, gtr=None, bass=True, keys=False):
    gtr = gtr or (RL, RR)
    stream(gtr[0], beat, riff_cells(cells, root_)); stream(gtr[1], beat, riff_cells(cells, root_))
    if bass: stream(BASS, beat, riff_cells(cells, root_ - 12))
    if keys: stream(KB, beat, riff_cells(cells, root_ + 24))
def drums_7(p16, n, dbl=False, crash_each=4, bell_m=76):                                 # 7/8 のグルーヴ（16分 14 個。2+2+3: キック 0・4・12、スネア 8＝3つの組の頭、ハイハット 8分）
    for c in range(n):
        o = p16 + c * 14
        for i in range(14):
            if dbl: dset(KK, o + i, "x" if i % 2 == 0 or i in (11, 13) else ".")
            elif i in (0, 4, 12): dset(KK, o + i, "X" if i == 0 else "x")
            if i == 8: dset(SS, o + i, "X")
            if i in (6, 13): dset(SS, o + i, "o")
            if i % 2 == 0: dset(HH, o + i, "X" if i in (0, 4, 8) else "x")
        if c % crash_each == 0: crash_at(o / 4, "C2" if c % 8 == 0 else "B2", 2)
        bell(o / 4, bell_m, 1.5)
def drums_cells(p16, cells, snare_at=()):                                               # リフにキックを合わせる（ABAC と崩し）
    for i, c in enumerate(cells):
        if c is not None: dset(KK, p16 + i, "x")
        if i % 2 == 0: dset(HH, p16 + i, "x")
    for s in snare_at: dset(SS, p16 + s, "X")

# ---- 鍵盤のソロ（7/8・8周）: E フリジアン・ドミナント ----
PD = [52, 53, 56, 57, 59, 60, 62, 64, 65, 68, 69, 71, 72, 74, 76, 77, 80, 81, 83, 84, 86, 88]
def i_(k): return PD[max(0, min(len(PD) - 1, k))]
KSOLO = [[i_(7 + k) for k in range(14)],                                                  # 1: 駆け上がる
         [i_(20 - k) for k in range(14)],                                                 # 2: 駆け下りる
         [i_(8 + g + d) for g in (0, 1, 2) for d in (0, 2, 1, 3)][:12] + [i_(13), "-"],   # 3: 4つの音の組をずらしていく（2+2+3 の上で）
         [i_(18), "-", "-", "-", i_(17), "-", "-", "-", i_(15), "-", "-", "-", "-", "-"],  # 4: のばして歌う
         [i_(k) for k in (7, 9, 11, 14, 9, 11, 14, 16, 11, 14, 16, 18, 21, 18)],           # 5: E の和音の分散（スウィープの形）
         [i_(17) if k % 2 == 0 else i_(16) for k in range(12)] + [i_(14), "-"],           # 6: トリル
         [i_(7 + (k * 3) % 15) for k in range(14)],                                       # 7: 3つ飛びの並び
         [i_(14), i_(13), i_(11), i_(10), i_(9), i_(7), i_(10), "-", i_(11), "-", "-", "-", "-", "-"]]   # 8: E5 に下りて着地
# ---- ギターのソロ（4/4 の上で、5つの音の組を回す → のばす → 下りる）----
PENT = [59, 62, 64, 67, 69, 71, 74, 76, 79, 81, 83, 86]
def gsolo():
    out = [PENT[2 + (k % 5) + (k // 10) % 3] for k in range(64)]                          # 4小節: 5つ組が 4拍子の上でずれていく
    out += [83, "-", "-", "-", "-", "-", 81, "-", 79, "-", "-", "-", 76, "-", "-", "-"]
    out += [84, "-", "-", "-", 83, "-", 81, "-", 79, "-", "-", "-", "-", "-", "-", "-"]
    out += [PENT[11 - (k % 12)] for k in range(16)] + [PENT[8 - (k % 8)] for k in range(12)] + [64, "-", "-", "-"]
    return out
# ---- 6連のユニゾン（E ハーモニック・マイナーを上下）----
HM = [52, 54, 55, 57, 59, 60, 63, 64, 66, 67, 69, 71, 72, 75, 76, 78, 79]
UNI = [HM[k] for k in range(17)] + [HM[16 - k] for k in range(1, 17)] + [HM[k] for k in range(4, 17)] + [HM[16 - k] for k in range(1, 13)] + [HM[k] for k in range(4, 17)]
UNI = (UNI + [64] * 96)[:90] + [64, 67, 71, 76, 78, 79]

# ================= 場面ごと =================
def drive(b, i, crash_=False, dbl=False, open_=False, half=False):
    p = b * 16
    for j in range(16):
        if dbl: dset(KK, p + j, "x")
        elif half: dset(KK, p + j, "x" if j in (0, 10) else ".")
        else: dset(KK, p + j, "x" if j in ((0, 6, 8) if i % 2 == 0 else (0, 8, 10, 13)) else ".")
        dset(SS, p + j, "X" if (j == 8 if half else j in (4, 12)) else ("o" if j in (7, 15) and not dbl else "."))
        dset(HH, p + j, ("O" if open_ and j % 4 == 2 else "x") if j % 2 == 0 else ".")
    if crash_: crash_at(b * 4, "C2", 3)
def fill16(b, beats=1):
    p = b * 16 + 16 - beats * 4
    for j in range(beats * 4): dset(SS, p + j, "."); dset(HH, p + j, "."); dset(KK, p + j, ".")
    tom_run(b * 4 + 4 - beats, beats * 4)
def power(b, pat, lo=40, gtr=None):
    r = root(b, lo); r = r if r < lo + 7 else r - 12
    for g in (gtr or (VL, VR)): g.bar(b, grid(pat, lambda j: r))

# ベース: 根音の8分の刻みだけにしない（似た曲が多かった）。5度・オクターブ・♭7・次の和音への経過音（a）を、小節ごとに型を回して歌わせる
BLINE = {"drive": ["r-r-8-r-5-r-8-a-", "r-.r-r8-5-7-8-5a", "r-r-5-8-r-7-5-a-", "r--r--r-8-5-r-a-"],
         "half": ["r-------8-----5a", "r-----5-r-----7a", "r-------5-8---a-", "r---------r-5-a-"],
         "dbl": ["rrr.rrr.8r5rrr7a", "r-r-8-8-r-5-7-a-", "rr.rr.rr8.5.7.a.", "r-rr-r8-5-r-7-a-"]}
def bline(b, i, kind="drive", lo=28):
    r = root(b, lo); nb_ = b + 1 if b + 1 < S.nb else b; nr = root(nb_, lo); pat = BLINE[kind][i % 4]; out = []; j = 0
    off = {"r": 0, "8": 12, "5": 7, "7": 10}
    while j < 16:
        c = pat[j]; L = 1
        while j + L < 16 and pat[j + L] == "-": L += 1
        if c == ".": out.append(f"R:{L * 0.25:g}")
        else:
            m = (nr - 1 if nr > r else nr + 2) if c == "a" else r + off[c]
            out.append(f"{nm(m)}:{L * 0.25:g}")
        j += L
    BASS.bar(b, " ".join(out))

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1; t = b * 4
    if n == "振り子":                                                                   # いちばん静か: ピアノ＋クリーンの分散和音（3つずつの組）
        piano(b, "x-----x-----x---", 62); arp(b, "0--1--2--1--3--2")
        if i >= 6: D.R.at(t, "D2:1.5 D2:1.5 D2:1")                                       # 付点4分のライド
        if i >= 4: pad(b, 60)
        if last: FXB.add(b, 2, "riser", 2)
    elif n == "A":                                                                       # A: リフの頭を8分ずらす（ずらし）。歌の下は小さいギター
        r = root(b, 40); r = r if r < 47 else r - 12
        cells = [0, None, 0, None, 3, None, 0, 0, 5, None, 3, None, 0, None, 1, None]
        riff_at(t + (0.5 if i % 4 < 2 else 0), cells[:14] if i % 4 < 2 else cells, r, gtr=(VL, VR))
        drive(b, i, crash_=i == 0); piano(b, "x---------------", 62)
        if last: fill16(b, 2); FXB.add(b, 2, "riser", 2)
    elif n == "サビ半":
        power(b, "x-------x-------"); bline(b, i, "half"); pad(b, 64); piano(b, "x--x--x---x-----", 66)
        drive(b, i, crash_=i % 4 == 0, half=True, open_=True)
        if i % 4 == 3: fill16(b, 1)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "塔の窓":                                                                  # 楽器は 5/8（3+2）、ハイハットと歌は 4/4
        if i == 0:
            p0 = b * 16; cells5 = [0, None, None, 7, None, 0, None, 10, None, 12]
            for c in range(L * 16 // 10):
                o = p0 + c * 10; r = root(o // 16, 40); r = r if r < 47 else r - 12
                stream(VL, o / 4, riff_cells(cells5, r)); stream(VR, o / 4, riff_cells(cells5, r)); stream(BASS, o / 4, riff_cells(cells5, r - 12))
                dset(KK, o, "X"); dset(SS, o + 6, "X"); dset(KK, o + 3, "x")
                if c % 4 == 0: bell(o / 4, 76, 1)
            for j in range(L * 16): dset(HH, p0 + j, "x" if j % 4 == 0 else ".")
        pad(b, 62)
        if last: fill16(b, 1)
    elif n == "B":                                                                       # B: 上がっていく（キックが 8分→16分）
        power(b, "x-x-x-x-x-x-x-x-" if i < 12 else "xxxxxxxxxxxxxxxx"); bline(b, i, "drive" if i < 12 else "dbl"); pad(b, 62)
        drive(b, i, crash_=i in (0, 5, 10), dbl=i >= 12)
        if i in (4, 9): fill16(b, 1)
        if i == 12: FXB.add(b, 0, "riser", 16)
        if last: fill16(b, 2)
    elif n in ("サビ", "サビ2", "サビ別"):                                               # サビ: ダブルバス・パワーコードの8分・ピアノ・パッド
        power(b, "x-x-x-x-x-x-x-x-"); bline(b, i + (2 if n == "サビ2" else 0), "dbl" if n != "サビ別" else "drive"); pad(b, 64); piano(b, "x--x--x---x-----", 66)
        drive(b, i, crash_=i % 2 == 0, dbl=n != "サビ別" or i >= 4, open_=True)
        if i == 0: FXB.add(b, 0, "impact", 2)
        if i % 2 == 1: D.C.at(t + 3.5, "B2:0.5")                                          # チャイナでアクセント
        if last: fill16(b, 1 if n != "サビ2" else 2)
    elif n == "時計塔の中":                                                              # 付点4分の脈（12/8 の感じ）・リディア
        p = b * 16; s0 = S.sc(n)[0] * 16
        for j in range(16):
            g = (p + j - s0) % 24
            dset(KK, p + j, "X" if g == 0 else ("x" if g == 15 else ".")); dset(SS, p + j, "X" if g == 12 else ".")
            dset(HH, p + j, "x" if (p + j) % 2 == 0 and g not in (0, 12) else ".")
            if g % 6 == 0: D.R.at((p + j) / 4, "D2:1.5")
        arp(b, "0-1-2-0-1-2-3-2-"); pad(b, 64); BASS.bar(b, f"{nm(root(b, 28))}:1.5 {nm(root(b, 28))}:2.5")
        if i in (0, 8): crash_at(t, "C2", 4)
        if last: fill16(b, 2); FXB.add(b, 2, "riser", 2)
    elif n == "A3":                                                                      # 6/8 の感じで静かに
        piano(b, "x-----x-----x---", 62); arp(b, "0--1--2--1--3--2"); D.R.at(t, "D2:1.5 D2:1.5 D2:1")
        if i >= 4: BASS.bar(b, f"{nm(root(b, 28))}:4")
        if last: fill16(b, 2); FXB.add(b, 0, "riser", 4)
    elif n == "最後のサビ":                                                              # 全音上: ダブルバス・チャイナ
        power(b, "x-x-x-x-x-x-x-x-", 42); bline(b, i + 1, "dbl", 30); pad(b, 66); piano(b, "x--x--x---x-----", 68)
        drive(b, i, crash_=i % 2 == 0, dbl=True, open_=True)
        if i % 3 == 2: D.C.at(t + 3.5, "B3:0.5")
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0.5, "kira", 1)
        if last: fill16(b, 2); FXB.add(b, 2, "down", 2)
    elif n == "静か":                                                                    # ピアノと歌だけ
        piano(b, "x-------x-------" if i % 2 == 0 else "x---------------", 64)

# ---- 序曲（7/8×8 → ABAC）----
p = S.sc("序曲")[0] * 16
for c in range(8): riff_at((p + c * 14) / 4, CELL, E2, keys=c >= 4)
drums_7(p, 8); q = p + 8 * 14
for k, cells in enumerate([CELL, CELLB, CELL, CELLC]):                                  # ABAC の足し算（8分で 7・8・7・10）
    riff_at(q / 4, cells, E2, keys=True); drums_cells(q, cells, snare_at=(8,)); crash_at(q / 4, "B2" if k % 2 else "C2", 1.5); bell(q / 4, 76, 1); q += len(cells)
pad(S.sc("序曲")[0], 60); FXB.add(S.sc("序曲")[0], 0, "impact", 2)
assert q == p + 11 * 16, (q - p)
bl = q // 16; tom_run(q / 4 + 2, 8); crash_at(q / 4, "B3", 2)                            # 最後の1小節: B の一撃 → 2拍のタム回し
for g in (RL, RR): g.bar(bl, "B2:0.5 R:0.5 B2:0.5 R:2.5")
BASS.bar(bl, "B1:0.5 R:0.5 B1:0.5 R:2.5"); dset(KK, q, "X"); dset(KK, q + 2, "X"); dset(SS, q, "X")
# ---- 器楽の山場 ----
p = S.sc("鍵盤のソロ")[0] * 16
for c in range(8):
    riff_at((p + c * 14) / 4, CELL, E2, gtr=(VL, VR)); stream(KB, (p + c * 14) / 4, KSOLO[c])
drums_7(p, 8)
pg = S.sc("ギターのソロ")[0]
stream(LG, pg * 4, gsolo())
for k in range(8):
    b = pg + k; drive(b, k, crash_=k % 4 == 0, open_=True); bline(b, k + 1, "drive"); pad(b, 62)
    for j in range(16):
        if (k * 16 + j) % 5 == 0: dset(KK, b * 16 + j, "X")                               # 5つ割りのキックのアクセント
pt = S.sc("掛け合い")[0]
for k in range(4):
    b = pt + k; drive(b, k, crash_=True)
    line = [i_(14 + (j * 2) % 7) if j % 2 == 0 else i_(12 + (j * 3) % 6) for j in range(16)]
    stream(KB if k % 2 == 0 else LG, b * 4, line)                                         # 鍵盤 → ギター → 鍵盤 → ギター
    bline(b, k, "dbl")
pu = S.sc("ユニゾン")[0]
for tr_ in (KB, LG): stream(tr_, pu * 4, UNI, 1 / 6)
stream(BASS, pu * 4, [m - 24 for m in UNI], 1 / 6); stream(RL, pu * 4, [m - 12 for m in UNI], 1 / 6)
for k in range(4): drive(pu + k, k, crash_=k == 0, dbl=True)
crash_at(pu * 4 + 15.5, "B3", 0.5)
pl = S.sc("崩し")[0] * 16; q = pl
for k, ln in enumerate((14, 12, 10, 8, 4)):                                              # 崩し: リフを削っていく
    cells = CELL[:ln]; riff_at(q / 4, cells, E2, keys=k < 3); drums_cells(q, cells, snare_at=(min(ln - 2, 8),)); bell(q / 4, 76 - 2 * k, 1); q += ln
assert q == pl + 48
FXB.add(S.sc("止まる")[0], 0, "down", 2)
# ---- 終わり（嬰ヘ短調: 7/8×8 → ABAC → 崩し → ピアノの1音）----
p = S.sc("終わり")[0] * 16; F2 = 42
for c in range(8): riff_at((p + c * 14) / 4, CELL, F2, keys=c >= 2)
drums_7(p, 8, bell_m=78); q = p + 8 * 14
for k, cells in enumerate([CELL, CELLB, CELL, CELLC]):
    riff_at(q / 4, cells, F2, keys=True); drums_cells(q, cells, snare_at=(8,)); crash_at(q / 4, "B2" if k % 2 else "C2", 1.5); bell(q / 4, 78, 1); q += len(cells)
for k, ln in enumerate((14, 12, 10, 8, 4)):
    cells = CELL[:ln]; riff_at(q / 4, cells, F2, keys=k < 2); drums_cells(q, cells, snare_at=(min(ln - 2, 8),)); q += ln
assert q == p + 14 * 16, (q - p)
PIA[0].at(q / 4, "F#4:4")                                                               # ピアノの1音だけ残る

# ---- 16分の流れを小節に入れる ----
for b in range(S.nb):
    s16 = slice(b * 16, b * 16 + 16); D.set(b, "".join(KK[s16]), "".join(SS[s16]), "".join(HH[s16]))
FXB.write()
S.fade_out = 0
S.desc = ("仮: 重音テト（クリア）のプログレッシブメタル（150・ホ短調→嬰ヘ短調・約4分51秒）。止まった時計塔で、自分の鼓動で時間を動かす物語。"
          "7/8（2+2+3）の序曲と ABAC の足し算、5/8 のポリメーター、付点4分の脈への切りかえ、鍵盤とギターのソロの掛け合い・6連のユニゾン・リフの崩し。いちばん静かな場面から始まり、ピアノの1音で終わる。形はくじ（種 1502）")
finish(S, LY, V, 0, flat=True)

from vt3x_lib import *
path = sys.argv[1]
if VOCAL:
    backing(path, 0.9)
    remark(path, S, std_mark(("chorus",)))
    vocal_polish(path, S, {"intro": 8, "verse": 8, "pre": 12, "chorus": 16, "bridge": 6, "outro": 10, "break": 6, "drop": 8, "solo": 8}, scoop=0.05, slash=0.2, vib_min_beats=1.5, vib_start=0.45, auto=0.6, breaths=0.0)
    voice_by_scene(path, S, {}, default="clear")
    sing_ends(path, S, human=0.3)
js = load(path); drum_center(js)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbDreamLead")]
save(path, js)
final_gain(path, {"振り子": 3.0, "静か": 2.0, "時計塔の中": 0.5})                      # v7: いちばん静かな始まりが -21 と小さすぎたので上げた
