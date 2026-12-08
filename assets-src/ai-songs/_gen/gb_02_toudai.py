# GB02「灯台の光（仮）」— 2026-12-08 人間「ギターのアルペジオとベースだけで完結する曲をください」→（GB01「凍った湖の二人」を聞いて）
#   「光の川とかギターサウンドめちゃくちゃ良かったのに。アルペジオ自体も酷かったね」「これアルペジオか？」「膨らむような音のアルペジオがいいな」
#   →（膨らむアルペジオの見本 d・e・f を聞いて）「うん。アルペジオの曲頭から作りなおして」。インスト（15曲のシリーズとは別）。GB01 と差しかえる。
# GB01 の悪かった所（自分で楽譜を見直して）: クリーンとアコギがちがう型のアルペジオを同時に弾いてぶつかり、和音のかたまりに聞こえた／
#   どの弦も鳴らしっぱなしで、左右の歪みも重なって、ジャーンとのばした響きに埋もれた／旋律のギターも同じ高さで上に乗っていた。
# この曲の決まり:
#   ・膨らむ音: 弾いた音の頭を `<`（音量が立ち上がる）にして、attack を遅くする（見本で、同じ長さの前半が -21dB → -31dB → -21dB と波になるのを測った）。
#     作曲ソフトのパート項目 swell は %（強さ）のある音で書き方がくずれる（「G2:3.96%96<」）ので、`<` は強さの前に自分で付ける。
#   ・ギターは光の川（bs_02_yoru_vo.py）と同じ作り: --guitar を書かない39番の音。クリーン（crystal・コーラスなし）・アコギ（crystal・bright -0.4）・左右のうすい歪み（overdrive）。
#   ・役割を分ける: クリーン＝膨らむアルペジオの主役／アコギ＝サビ（と A の後半・光のフック2）だけ、クリーンと同じ型を同じ所で重ねる（別の型をぶつけない）／
#     左右のうすい歪み＝高い弦をゆっくり膨らませ、左 → 右と光が回るように／リードギター（クリーン）＝旋律だけ、アルペジオより上の高さ。
#   ・アルペジオの型（16分のマス・数字は押さえ方の低い方からの弦）: 3・3・2 のゆっくり「0--3--4-5--4--3-」と、8分「0-3-4-3-5-3-4-3-」（親指は交互）を場面で使い分ける。
# 物語: 夜の海で、灯台の光がゆっくり回っている。光が近づくと膨らみ、遠ざかると引いていく。真っ暗な海 → 光が回りはじめる → … → 夜が明けて、灯台の光が消える。
# 形: くじ（form_dice.py --skeleton 1215 272 76 --min-chorus 2）。始まり＝曲のいちばん静かな場面から（くじの1番めの前に「暗い海」4小節を足した）／
#   終わり＝旋律の最後の音で、後奏なしに終わる。旋律の芯（くじ）: 跳び下りてから、階段で戻る（7度下・2度上・2度上）。
#   崩し: 芯を1拍ずらして入る／芯をさかさまにして戻す／裏から入って、和音の外の音（4度・2度）をのばしてから解く。
from kp10_lib import *
import gtr2_lib as G2
from vp25_lib import rock_gtr_spec
import os as _os, sys as _sys, re as _re
VOCAL = False

S = Song("99", "gb-02", "灯台の光（仮）", "Lighthouse", 76, 4, "E", "major", "膨らむギターのアルペジオとベース（インスト）")
S.kit = "naked"; S.flags = "--bass bnb " + S.flags + " --space hall --space-wet 0.16"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}
def chk(name, bars):
    for k, s in enumerate(bars):
        t = sum(float(x.split(":")[1].rstrip("!")) for x in s.split())
        assert abs(t - 4) < 1e-6, (name, k, t, s)
    return bars

E7, CS, A7, B, BS, GS, FS, C7, E = "Emaj7", "C#m7", "Amaj7", "B", "Bsus4", "G#m7", "F#m7", "Cmaj7", "E"
SCN = [("暗い海", "verse", [E7, E7, C7, C7]),
       ("光が回りはじめる", "pre", [E7, CS, A7, B, E7, CS, A7, BS]),
       ("光のフック", "drop", [A7, B, GS, CS, A7, B, C7, BS]),
       ("A", "verse", [E7, A7, E7, A7, CS, GS, A7, B]),
       ("サビ", "chorus", [A7, B, GS, CS, A7, B, E7, E7, FS, GS, A7, BS]),
       ("別の和音のサビ", "chorus", [CS, A7, E, B, CS, A7, E, B, FS, GS, A7, C7, CS, A7, BS, B]),
       ("B", "pre", [A7, GS, FS, E7, C7, BS]),
       ("別の和音のサビ2", "chorus", [CS, A7, E, B, FS, GS, A7, B]),
       ("光のフック2", "drop", [A7, B, GS, CS, A7, B, C7, C7, BS, B]),
       ("夜明け", "outro", [E7, A7, E7, CS, A7, C7, E7, E7])]
for n, k, chs in SCN: S.scene(n, len(chs), k, chs)
S.plain_scenes = tuple(n for n, *_ in SCN)
LY = Lyrics(S)
c0 = lambda b: S.chords[b].split("|")[0]

# ================= 旋律（ホ長調。E F# G# A B C# D#）=================
# A（倍の速さ）: 1小節の短い句をたたみかける（倍に感じるのは旋律とアルペジオ。ベースはのばす）。芯＝D#5 → E4（7度下）→ F#4 → G#4。3小節めは1拍ずらし、4小節めはさかさま、6・8小節めは4度をのばして解く
MA = chk("A", ["R:0.5 D#5:0.5 E4:0.5 F#4:0.5 G#4:2", "R:0.5 G#5:0.5 A4:0.5 B4:0.5 C#5:2", "R:1.5 D#5:0.5 E4:0.5 F#4:0.5 G#4:1", "R:0.5 A4:0.5 G#5:0.5 F#5:0.5 E5:2",
               "R:0.5 B5:0.5 C#5:0.5 D#5:0.5 E5:2", "R:0.5 C#5:2.5 B4:1", "R:0.5 E5:0.5 F#4:0.5 G#4:0.5 A4:1 B4:1", "R:0.5 E5:2.5 D#5:1"])
# サビ: 2小節の句。7度下りの芯を句の頭に何度も（v10: 7小節めの D#6 は高すぎて耳に刺さり、その10秒だけ点数 6.7 → B5 から下りる形に）
MCH = chk("サビ", ["R:0.5 G#5:1! A4:0.5 B4:0.5 C#5:1.5", "D#5:2 F#5:1 D#5:1", "R:0.5 F#5:1! G#4:0.5 A#4:0.5 B4:1.5", "C#5:2 E5:1 G#5:1",
                   "R:0.5 G#5:1! A4:0.5 B4:0.5 E5:1.5", "F#5:2 D#5:2", "R:0.5 B5:1! C#5:0.5 D#5:0.5 E5:1.5", "G#5:4",
                   "R:0.5 E5:1! F#4:0.5 G#4:0.5 A4:1.5", "B4:2 D#5:1 F#5:1", "R:0.5 C#5:2.5 B4:1", "E5:3 R:1"])
# 別の和音のサビ: 同じ音を連打してから跳ぶ
MS2 = chk("別の和音のサビ", ["R:0.5 G#4:0.5 G#4:0.5 G#4:0.5 E5:1.5! D#5:0.5", "C#5:2 R:2", "R:0.5 B4:0.5 B4:0.5 B4:0.5 G#5:1.5! F#5:0.5", "F#5:2 R:2",
                             "R:0.5 G#4:0.5 G#4:0.5 G#4:0.5 B5:1.5! G#5:0.5", "E5:1 C#5:1 A4:2", "R:0.5 B4:0.5 B4:0.5 B4:0.5 B5:1.5! G#5:0.5", "F#5:1 D#5:1 B4:2",
                             "R:0.5 A4:0.5 A4:0.5 A4:0.5 F#5:1.5! E5:0.5", "D#5:2 B4:2", "R:0.5 C#5:0.5 C#5:0.5 C#5:0.5 A5:1.5! G#5:0.5", "G5:1.5 E5:0.5 B4:2",
                             "R:0.5 G#4:0.5 G#4:0.5 G#4:0.5 E5:1.5! C#5:0.5", "C#5:2 E5:2", "R:0.5 E5:2.5 F#5:1", "D#5:4"])
MS3 = MS2[:4] + chk("別の和音のサビ2", ["R:0.5 A4:0.5 A4:0.5 A4:0.5 F#5:1.5! E5:0.5", "D#5:2 B4:2", "R:0.5 C#5:0.5 C#5:0.5 C#5:0.5 A5:1.5! G#5:0.5", "F#5:4"])
# B: 高い音から下りてくる
MB = chk("B", ["C#6:1! B5:1 G#5:1 E5:1", "D#5:2 B4:2", "C#5:1! A4:1 F#4:2", "G#4:4", "R:0.5 G5:1.5 E5:1 B4:1", "E5:2 F#5:2"])
# 夜明け: 3小節の句 → 3小節の句 → 2小節。最後の G#4 で終わる
MD = chk("夜明け", ["R:1 D#5:1 E4:1 F#4:1", "G#4:4", "B4:2 G#4:2", "R:1 B5:1 C#5:1 D#5:1", "E5:4", "E5:2 D5:2", "R:1 D#5:1 E4:1 F#4:1", "G#4:4"])
# 光のフック（v2 で足した）: 灯台の光そのもの。高い音をのばして膨らませ、4度下りてから戻る。ベースの線と問いと答えに
MHK = chk("光のフック", ["R:0.5 G#5:2.5 E5:1", "F#5:3 R:1", "R:0.5 D#5:0.5 F#5:0.5 B5:2.5", "G#5:4",
                         "R:0.5 G#5:2.5 E5:1", "F#5:2 A5:2", "R:0.5 G5:2.5 E5:1", "F#5:4", "R:1 E5:1 F#5:1 G#5:1", "F#5:4"])
# 光が回りはじめる（後半4小節）: 光のフックの頭を、のばす音だけで先に見せる（予告）
MPRE = chk("予告", ["R:2 G#5:2", "F#5:4", "R:2 B5:2", "G#5:2 F#5:2"])
# フックのベース（旋律のある線）
# v4: はじめの線は A2〜B3 と1オクターブ高く、クリーンのアルペジオと同じ高さでぶつかっていた（フックだけ点数 6.8）。ふつうのベースの高さ（A1〜）に下ろし、
#     1拍めは根音、裏で5度、3拍めで7度へ上がり、4拍めで次の和音へ歩く
BHOOK = chk("フックのベース", ["A1:1.5 E2:0.5 G#2:1 B2:1", "B1:1.5 F#2:0.5 A2:1 F#2:1", "G#1:1.5 D#2:0.5 F#2:1 D#2:1", "C#2:1.5 G#2:0.5 B2:1 C#2:0.5 D#2:0.5",
                               "A1:1.5 E2:0.5 G#2:1 E2:1", "B1:1.5 F#2:0.5 A2:1 B1:1", "C2:1.5 G2:0.5 B2:1 G2:1", "B1:2 E2:1 F#2:1"])

# ================= 楽器（光の川と同じ作り・39番の音）=================
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
CSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.38, "humanPitch": 0, "sustain": 2.6, "release": 1.2, "fx": [HP(110), DL(0.75, 0.22, 0.42)]}  # v2: LP をはずした（光の川と同じく上をけずらない）
AGS = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.4, "bright": -0.4, "reverb": 0.2, "fx": [HP(90), LP(7000)]}
ODS = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k not in ("guitarTone", "fx")}, "amp": "overdrive", "chorus": 0, "sustain": 3.0, "release": 1.2, "reverb": 0.35,
                     "fx": [HP(180), DL(0.75, 0.25, 0.45)]}
GC = [S.track(f"Rギター（クリーン・膨らむアルペジオ）{i + 1}弦め", "guitar", **CSP(0.13, 0.25)) for i in range(6)]
GA = [S.track(f"Lギター（アコギ・サビで重ねるアルペジオ）{i + 1}弦め", "guitar", **AGS(0.1, -0.35)) for i in range(6)]
GOL = [S.track(f"Lギター（うすい歪み・膨らむ高い弦）{i + 1}弦め", "distGuitar", **ODS(0.05, -0.7)) for i in range(6)]
GOR = [S.track(f"Rギター（うすい歪み・膨らむ高い弦）{i + 1}弦め", "distGuitar", **ODS(0.048, 0.7)) for i in range(6)]
SC, SA, SOL, SOR = (G2.Strummer(g, S, 1215 + k) for k, g in enumerate((GC, GA, GOL, GOR)))
ALLST = (SC, SA, SOL, SOR)
LEAD = S.track("リードギター（クリーン・旋律）", "guitar", mono=False, **{**CSP(0.13, -0.05), "fx": [HP(150), DL(0.75, 0.18, 0.35), LP(9000)]})
BASS = S.track("指弾きのベース（5弦）", "bass", volume=0.22, pan=0, fx=[{"type": "eq", "low": 1.5, "mid": 1.0, "midHz": 800, "high": -1.5}, LP(3000),
                                                                         {"type": "compressor", "threshold": -18, "ratio": 2.5, "attack": 0.012, "release": 0.18}])

SLOW = "0--3--4-5--4--3-"; SLOW2 = "0--4--5-3--5--4-"; EIGHT = ("0-3-4-3-5-3-4-3-", "1-3-4-3-5-3-4-3-"); DARK = "0-------3-------"
HI_L = "0-------2-------"; HI_R = "----1-------2---"
op = lambda b: G2.open_shape(c0(b))
hs = lambda b: G2.triad(c0(b), None, 62, 69)
def arp(st, b, pat, shape): st.arp(b, pat, shape)
def lead(b, s):
    """旋律: 指で弾く強さは控えめ（強いと頭が「パチッ」と鳴った・GB01）。強くする音（!）だけ少し強く"""
    LEAD.bar(b, " ".join(t if t.startswith("R") else (t.rstrip("!") + "%78" if t.endswith("!") else t + "%68") for t in s.split()))
def bassline(b, kind):
    r = low_root(c0(b), 33)
    BASS.bar(b, {"root": f"{N(r)}:4", "half": f"{N(r)}:2 {N(r + 7)}:2", "lift2": f"{N(r)}:3 {N(r + 7)}:1", "walk": f"{N(r)}:1.5 {N(r + 7)}:0.5 {N(r + 12)}:1 {N(r + 7)}:1",
                 "push": f"{N(r)}:1 {N(r)}:0.5 {N(r + 7)}:0.5 {N(r + 12)}:1 {N(r + 7)}:0.5 {N(r)}:0.5"}[kind])

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "暗い海":                                         # いちばん静か: クリーンが1小節に2つだけ膨らむ。ベースはのばす
        arp(SC, b, DARK, op(b)); BASS.bar(b, f"{N(low_root(c0(b), 33))}:4")
    elif n == "光が回りはじめる":                              # 光が回りはじめる: クリーンが 3・3・2 で膨らむ。後半で左右の歪みが高い弦をゆっくり（左 → 右）
        arp(SC, b, SLOW, op(b)); bassline(b, "root" if i < 4 else "half")
        if i >= 4: arp(SOL, b, HI_L, hs(b)); arp(SOR, b, HI_R, hs(b)); lead(b, MPRE[i - 4])
        else: lead(b, ["R:2 E5:2", "D#5:4", "R:2 C#5:2", "D#5:4"][i])  # v9: 前半から、低めの音をのばして遠くの光をちらっと  # v5: 後半でリードが光のフックの前半を、のばす音だけで先に見せる
    elif kd == "drop":                                        # 光のフック（旋律なし）: クリーンは別の 3・3・2、左右の歪みが光のように回る、ベースが旋律のある線
        arp(SC, b, SLOW2 if i % 2 else SLOW, op(b))
        if n == "光のフック2" or i >= 4: arp(SA, b, SLOW2 if i % 2 else SLOW, op(b))   # v6: アコギも同じ型で重ねる（1回めは後半から・2回めは光が強くなるので頭から）
        arp(SOL, b, HI_L, hs(b)); arp(SOR, b, HI_R, hs(b)); lead(b, "B4:1 E5:1 G5:2" if c0(b) == C7 and i == 7 else MHK[i])  # v5: 光のフック2の8小節めは Cmaj7 なので、F#5 のばしをやめて和音の音に
        BASS.bar(b, BHOOK[i % 8] if c0(b) != C7 or i % 8 == 6 else "C2:1.5 G2:0.5 B2:1 E2:1")
    elif n == "A":                                            # A（倍の速さ）: クリーンは8分（親指は交互）、リードが1小節の短い句、ベースは歩く
        lead(b, MA[i]); arp(SC, b, EIGHT[i % 2], op(b)); bassline(b, "lift2" if i % 2 else "half")  # v8: 歩く線だと、たたみかける旋律と8分のアルペジオに細かさが重なった → ベースはのばして支える
        if i >= 4: arp(SA, b, EIGHT[i % 2], op(b))           # v6: A の後半からアコギが同じ型で重なり、サビへ近づく
    elif kd == "chorus":                                      # サビ: クリーンの膨らむ8分にアコギを同じ型で重ねる。左右の歪みもゆっくり膨らむ
        mel = {"サビ": MCH, "別の和音のサビ": MS2, "別の和音のサビ2": MS3}[n][i]; lead(b, mel)
        pat = EIGHT[i % 2] if n != "サビ" or i >= 4 else SLOW
        arp(SC, b, pat, op(b)); arp(SA, b, pat, op(b))
        if not (n == "サビ" and 6 <= i <= 9):                 # v11: サビの7〜10小節め（Emaj7 をのばす所から上る所）は、光が通りすぎて歪みが一度引く（同じ E の和音が4本重なって濁っていた）
            arp(SOL, b, HI_L, hs(b)); arp(SOR, b, HI_R, hs(b))
        bassline(b, ("half" if i % 4 != 3 else "lift2") if n != "サビ" else ("walk" if i % 2 == 0 else "half"))  # v7: 別の和音のサビは押す線（push）だと、ギターの8分と細かさがぶつかった → 2分でのばす
    elif n == "B":                                            # B: 音の種類を減らす（クリーンの 3・3・2 とリードとベースだけ）
        if not last: lead(b, MB[i]); arp(SC, b, SLOW, op(b)); bassline(b, "half")
        else:                                                 # v4: 最後の小節は2拍めで全部が止まる「間」→ 2拍の無音のあと、最後のサビ
            lead(b, "E5:1 F#5:1 R:2"); arp(SC, b, "0---------------", op(b)); BASS.bar(b, f"{N(low_root(c0(b), 33))}:2 R:2")
            for s_ in list(SC.ring): SC._stop(s_, S.bar_beat(b) + 2)
    elif n == "夜明け":                                       # 夜明け: クリーンのゆっくりとリード。最後の小節は旋律の G#4 で終わる（後奏なし）
        lead(b, MD[i]); bassline(b, "root")
        if not last: arp(SC, b, SLOW if i < 6 else DARK, op(b))
        else: arp(SC, b, "0---------------", op(b))
for st in ALLST:                                                                                 # 最後に弾いた小節の終わりで止める
    for s_ in list(st.ring): st._stop(s_, S.bar_beat(min(S.nb, (st.last or 0) + 1)) - 0.01)
S.fade_out = 0
S.desc = ("仮: インスト。膨らむギターのアルペジオ（光の川と同じ39番の音: クリーン・アコギ・左右のうすい歪み）とリードギター、指弾きのベースだけ（76・ホ長調）。"
          "夜の海で灯台の光がゆっくり回り、光が近づくと膨らみ、遠ざかると引いていく。真っ暗な海から始まり、夜が明けて光が消える（旋律の最後の音で終わる）。形はくじ（種 1215）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, scene_gain
js = load(_sys.argv[1])
for st in ALLST: st.velocity(js)                                                                 # 弦ごとの音の強さ
# v3: `<` だけだと、のばした音の長さいっぱい（4拍なら 3.6 拍）をかけて立ち上がり、1音1音がほとんど聞こえないまま次へ移っていた（点数も -0.4）。
#     作曲ソフトに `<@拍`（立ち上がる長さ）を足し、クリーンは 0.5 拍で1音ずつ「ふわっ」と膨らむように。歪みは長さいっぱい（ゆっくりの光）のまま
SWELL = {"クリーン・膨らむ": (0.55, 0.5, 0.5), "うすい歪み・膨らむ": (0.75, 0.5, None), "リードギター": (0.4, 1.5, 1.0)}  # 役 → (attack, `<` を付ける最小の長さ（拍）, 立ち上がる長さ)
for p_ in js["parts"]:
    for key, (atk, mn, rt) in SWELL.items():
        if key in p_["role"]:
            p_["attack"] = atk
            def _sw(t, mn=mn, rt=rt):
                m = _re.match(r"^([A-G]#?\d):([0-9.]+)([^%]*)(%\d+)?$", t)
                if not m or float(m[2]) < mn or "<" in m[3]: return t
                return f"{m[1]}:{m[2]}{m[3]}<{'@' + format(rt, 'g') if rt else ''}{m[4] or ''}"
            p_["notes"] = " ".join(_sw(t) for t in p_["notes"].split())
save(_sys.argv[1], js)
post(_sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="laidback", human=0.3)
scene_gain(_sys.argv[1], S, {"サビ": 1.25, "別の和音のサビ": 1.3, "別の和音のサビ2": 1.32, "暗い海": 1.5})
js = load(_sys.argv[1])
MIXDB = {}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "popLeadClear"]
save(_sys.argv[1], js)
