# PO 14「零下のきらめき」（仮）Sparkle Below Zero — インスト。Kawaii future bass。152・変イ長調。19小節＝ちょうど30秒（インスタ用）。
# 2026-12-06 人間「30秒のインスタ用のKawaii_future_bassの曲を作って。頭から心掴むようなインパクトを入れて、オクターブがグッと上がり下がりする曲にして欲しいな。メロディは冬ぽさを感じたいな。」
#   → ひとひら目の初雪（po_13 / po_13b）は「始まり方が前の曲と同じ」「これじゃダメ」（始まり方・メロディ・音色・全部）→ まったく別の曲として作る
# 物語: 氷点下の夜。重い雪のかたまりが落ちる（808 が2オクターブ沈み、その上で主役が2オクターブ駆け上がる）→ 白い街にきらめきが舞う（フック）
#   → 一瞬、空気が凍って止まる（ドラムが消え、女声の「アー」とベルが1オクターブずつ下りる）→ 雪けむりが舞い上がる（ドロップ・2オクターブの跳躍）
#   → ずっと出てこなかった主和音（変イ長調の I）に、最後にやっと着地する
# 始まり方（これまでにない形）: 「全員で1拍め」でも「旋律だけ」でも「静かに始まる」でもなく、低い音と高い音が反対へ同時に動く（808 は沈み、主役は駆け上がる）。
# 音色はひとひら目の初雪と1つも重ねない: 主役 kfbOdinEdmLead ＋1オクターブ上 kfbOdinEtherealBells／和音 kfbDxCrystal の刻み＋kfbSupersawSwell／
#   低音 kfb808Slide／パッド surgePadCrystals／声 kfbOdinFemaleAah／ドラム electro
from kp10_lib import *
import os as _os, re as _re
VOCAL = False
SND2 = _os.environ.get("SND") == "2"     # 2026-12-06 人間「れいかのきらめきもっと音変えてみようか」→ 場面ごとに音色を大きく変えた版（v3）

S = Song("99", "reika", "零下のきらめき（仮）", "Sparkle Below Zero", 152, 4, "Ab", "major", "Kawaii future bass（インスト・30秒）")
S.kit = "crocell-punch" if SND2 else "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
SC = []
def scene(name, n, kind, chs): assert len(chs) == n; SC.append(name); S.scene(name, n, kind, chs)
# 和音: 主和音（Ab）は最後の着地まで出さない。#11（リディアン）と 9th で冬の澄んだ空気、♭VII（Gb）で夜の不思議さ
scene("沈む", 1, "intro", ["Fm9"])
scene("きらめく街", 8, "chorus", ["Dbmaj9", "Cm7|Fm7", "Bbm9", "Ebsus4|Eb", "Dbmaj7#11", "Cm7|Fm9", "Gbmaj7", "Ebsus4"])
scene("凍る", 2, "break", ["Fm9", "Dbmaj7#11"])
scene("雪けむり", 6, "drop", ["Dbmaj9", "Cm7|Fm7", "Bbm9", "Gbmaj7|Ebsus4", "Dbmaj9", "Ebsus4|Eb"])
scene("着地", 2, "outro", ["Abmaj9", "Abmaj9"])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# 旋律（19小節）。どの小節にも1〜2オクターブの跳躍がある
MEL = ["R:2 Eb4:0.5! Eb5:0.5' Eb6:0.5' Ab6:0.5",                                # 1 沈む: 2オクターブ駆け上がる（下では 808 が沈む）
       "F6:0.75! F5:0.75' Ab5:0.5 C6:1 Eb6:0.5 Db6:0.5",                          # 2 いきなり1オクターブ落ちる
       "C6:0.5 Bb5:0.5 G5:1 R:0.5 Ab5:0.5' Ab6:1",                                # 3 1オクターブ跳ね上がる
       "Db6:0.75! Db5:0.75' F5:0.5 Ab5:0.5 C6:0.5 Bb5:1",
       "Ab5:1.5 R:0.5 G5:0.5 Bb5:0.5 Eb6:1",
       "G6:0.75! G5:0.75' Ab5:0.5 C6:1 F6:0.5 Eb6:0.5",                           # 6 #11（G）から落ちる
       "Eb6:0.5 C6:0.5 Bb5:1 R:0.5 G5:0.5' G6:1",
       "F6:1.5 Db6:0.5 Bb5:0.5 Gb5:0.5 F5:1",                                     # 8 ♭VII
       "Ab5:0.5 Ab4:0.5' Eb5:0.5 Ab5:0.5 Bb5:2",
       "C6:2 C5:2",                                                               # 10 凍る: のばして1オクターブ下へ
       "R:4",
       "F4:0.5! F6:0.5' Eb6:0.25 C6:0.25 Ab5:0.5 F5:0.5 F6:0.5' C6:0.5 Ab5:0.5",  # 12 雪けむり: 2オクターブ一気に
       "G4:0.5! G6:0.5' Eb6:0.25 C6:0.25 G5:0.5 R:0.5 Ab5:0.5 C6:0.5 Ab6:0.5'",
       "Db5:0.5! Db6:0.5' F6:0.5 Db6:0.25 Bb5:0.25 C6:1 R:0.5 F5:0.5",
       "Bb4:0.5! Bb6:0.5' F6:0.5 Db6:0.5 Ab5:0.5 Ab6:0.5' Eb6:1",
       "Ab6:0.5! Ab5:0.5' Ab4:0.5' C6:0.5 Eb6:1 F6:1",                            # 16 3つのオクターブを階段で落ちる
       "Eb6:0.5 Eb5:0.5' Bb5:0.5 Ab5:0.5 G5:1 Bb5:1",
       "C6:0.75! C5:0.75' Eb5:0.5 Ab5:2",                                         # 18 着地（I）
       "R:4"]
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s): assert abs(beats(s) - 4) < 1e-3, (b, s, beats(s)); tr.bar(b, s)
def up(s, k=12): return " ".join(x if x.startswith("R") else _re.sub(r"^([A-G][#b]?)(\d)", lambda m: m[1] + str(int(m[2]) + k // 12), x) for x in s.split())

LEAD = S.track("主役（明るく伸びるトランスリード）" if SND2 else "主役（エッジのあるリード）", "lead", patch="kfbTranceLead" if SND2 else "kfbOdinEdmLead", volume=0.05, pan=0.0, reverb=0.2, fx=[LP(5000), DL(0.75, 0.12, 0.22)])
BELL = S.track("主役の上のベル（1オクターブ上）" if SND2 else "主役の上の幻想的なベル（1オクターブ上）", "bell", patch="kfbDxBell" if SND2 else "kfbOdinEtherealBells", volume=0.025, pan=0.2, reverb=0.4, fx=[LP(6000)])
CRY = [S.track(f"クリスタルの刻み{i + 1}", "keys", patch="kfbDxCrystal", volume=0.04, pan=(-0.45, 0.45, 0.0)[i], reverb=0.28, duck=0.35, fx=[HP(420), LP(6000)]) for i in range(3)]
SWL = [S.track(f"ふくらむスーパーソウ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.02, pan=(-0.55, 0.55, 0.0)[i], reverb=0.3, duck=0.45, fx=[HP(420), LP(5000)]) for i in range(3)]
PAD = [S.track(f"結晶のパッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.014, pan=(-0.3, 0.3)[i], reverb=0.5, fx=[HP(250), LP(6000)]) for i in range(2)]
AAH = [S.track(f"母音の合唱{i + 1}" if SND2 else f"女声のアー{i + 1}", "pad", patch="kfbVowelChoir" if SND2 else "kfbOdinFemaleAah", volume=0.03, pan=(-0.25, 0.25, 0.0)[i], reverb=0.5, fx=[HP(350), LP(5500)]) for i in range(3)]
B808 = S.track("808（オクターブで沈むベース）", "bass", patch="kfb808Slide", volume=0.05, pan=0, duck=0.15, fx=[LP(2400)])
SCP = [S.track(f"しゃくり上がる和音{i + 1}", "pad", patch="kfbScoopChord", volume=0.03, pan=(-0.45, 0.45, 0.0)[i], reverb=0.28, duck=0.4, fx=[HP(420), LP(5600)]) for i in range(3)] if SND2 else []
MLW = [S.track(f"やわらかい和音のパッド{i + 1}", "pad", patch="kfbMellowChord", volume=0.02, pan=(-0.3, 0.3, 0.0)[i], reverb=0.35, duck=0.4, fx=[HP(420), LP(5000)]) for i in range(3)] if SND2 else []
BND = [S.track(f"ピッチが曲がるノコギリ波{i + 1}", "pad", patch="kfbBendSaw", volume=0.03, pan=(-0.5, 0.5, 0.0)[i], reverb=0.25, duck=0.45, fx=[HP(420), LP(5600)]) for i in range(3)] if SND2 else []
GRB = S.track("うなるグロウルベース（ドロップだけ）", "bass", patch="kfbGrowlBass", volume=0.026, pan=0, duck=0.35, fx=[HP(90), LP(1800)]) if SND2 else None
MCH = S.track("小さな声のチョップ", "lead", patch="kfbMunchkinVox", volume=0.03, pan=-0.2, reverb=0.28, fx=[LP(5600), DL(0.5, 0.15, 0.22)]) if SND2 else None
GBL = S.track("ガラスのベル（凍る）", "bell", patch="kfbOdinGlassybell", volume=0.03, pan=0.15, reverb=0.5, fx=[LP(6500)]) if SND2 else None
KFX = S.track("きらめく効果音", "guitar", patch="kawaiiFx", volume=0.025, pan=0.15, reverb=0.3, modulate=False) if SND2 else None
IMP = S.track("インパクト", "impactHit", volume=0.05, pan=0.0, reverb=0.4)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.03, pan=0, reverb=0.3, modulate=False)

def chords(tr, b, pat, c): chord_tracks(S, tr, b, pat, c)
def held(trs, b, c, s, k=0):
    v = sorted(voice(S.chords[b].split("|")[k], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def root_of(b, half=0, lo=32): return low_root(S.chords[b].split("|")[min(half, len(S.chords[b].split("|")) - 1)], lo)
def b808(b, kind):
    r = root_of(b); r2 = root_of(b, 1)
    if kind == "dive": B808.bar(b, f"{N(r + 24)}:0.5! {N(r)}:3.5")                             # 2オクターブ上から沈み込む（すべる）
    elif kind == "bounce": B808.bar(b, f"{N(r)}:1.5! R:0.5 {N(r2 + 12)}:0.5' {N(r2)}:1.5")    # 1オクターブ跳ねて戻る
    elif kind == "drop": B808.bar(b, f"{N(r)}:0.75! {N(r + 12)}:0.25' {N(r)}:1 R:0.5 {N(r2)}:0.5 {N(r2 + 12)}:0.5' {N(r2)}:0.5")
    elif kind == "hold": B808.bar(b, f"{N(r)}:4")
CRYP = ("x..x..x.x..x.x..", "x.x..x..x.x..x..", "x..x..x.x..x..x.", "x..x.x..x..x.x.x")
DR = {"half": ("X.........X.....", "........X.......", "x.x.x.x.x.x.x.xx"),               # ハーフ（スネア3拍め）・ハイハットは最後にトラップ風の連打
      "halfb": ("X.....X...X.....", "........X.......", "x.x.x.x.xxx.x.x."),
      "drop": ("X.....X.X.....X.", "........X.......", "xxx.x.xxx.x.xxxx")}
def dr(b, kind, crash=False, fill=None):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); ch = S.chords[b]
    if MEL[b] != "R:4": put(LEAD, b, MEL[b])
    if n == "沈む":                                       # 808 が2オクターブ沈み、上では主役が2オクターブ駆け上がる。キックは1拍めに1つだけ。最後は逆回しで吸いこむ
        b808(b, "dive"); D.set(b, "X...............", NO, NO); IMP.bar(b, "C2:4"); held(PAD, b, 72, "?:4"); REV.bar(b, "R:2 C4:2")
        put(BELL, b, "R:3 Eb6:0.5 Ab6:0.5")
    elif n == "きらめく街":                               # フック: クリスタルの刻み・808 のオクターブ跳ね・ハーフのドラム。後半は主役に幻想的なベルが重なる
        if SND2: chords(SCP, b, ("x.....x...x.....", "x.....x.x...x...")[i % 2], 72); held(MLW, b, 67, "?:4"); held(PAD, b, 72, "?:4")
        else: chords(CRY, b, CRYP[i % 4], 72); held(SWL, b, 67, "?:4"); held(PAD, b, 72, "?:4")
        if SND2 and i in (0, 4): KFX.bar(b, "D4:1 R:3")
        b808(b, "bounce"); dr(b, "half" if i < 4 else "halfb", crash=i in (0, 4), fill="roll" if i == 7 else None)
        if i >= 4: put(BELL, b, up(MEL[b]))
        if i == 0: IMP.bar(b, "C2:4")
        if i == 7: REV.bar(b, "R:2 C4:2")
    elif n == "凍る":                                     # 凍る: ドラムと刻みが消え、女声の「アー」と、ベルが1オクターブずつ下りる。808 はのばすだけ
        if SND2 and i == 1: held(MLW, b, 67, "?:4")          # v6: 母音の合唱は2小節めの頭で一度ふくらんですぐ -1.6dB しぼむ → 2小節めはやわらかい和音のパッドに渡す
        else: held(AAH, b, 67, "?:4")
        b808(b, "hold" if i == 0 else "dive")
        (GBL if SND2 else BELL).bar(b, ("Ab6:1 Ab5:1 Ab4:2", "R:1 F6:1 F5:1 F4:1")[i])
        if i == 1: REV.bar(b, "R:2 C4:2"); D.set(b, NO, "............x.xX", NO)
    elif n == "雪けむり":                                 # ドロップ: 2オクターブの跳躍。刻みは細かく、808 は跳ねる。後半はベルも重なる
        if SND2:
            chords(BND, b, ("x.xx.x.xx.x.xx.x", "x.xx.x.xx.xx.x.x")[i % 2], 72); held(MLW, b, 67, "?:4"); b808(b, "drop")
            r = root_of(b) + 12; r2 = root_of(b, 1) + 12
            GRB.bar(b, f"{N(r)}:0.75! R:0.25 {N(r)}:0.5 R:1 {N(r2)}:0.5 R:0.5 {N(r2)}:0.5")          # うなる中域（808 の1オクターブ上）
            if i % 2 == 1:
                v = sorted(voice(S.chords[b].split("|")[-1], 79, 3)); MCH.bar(b, f"R:3 {N(v[-1])}:0.25 {N(v[-1] - 12)}:0.25' {N(v[1])}:0.5")
            if i == 0: KFX.bar(b, "D4:1 R:3")
        else: chords(CRY, b, ("x.xx.x.xx.x.xx.x", "x.xx.x.xx.xx.x.x")[i % 2], 72); held(SWL, b, 67, "?:4"); b808(b, "drop")
        dr(b, "drop", crash=i in (0, 4), fill="roll" if i == 5 else None)
        if i >= 3: put(BELL, b, up(MEL[b]) if i != 4 else MEL[b])
        if i in (0, 4): IMP.bar(b, "C2:4")
        if i == 2: held(AAH, b, 67, "?:4")
    elif n == "着地":                                     # 着地: やっと主和音（Ab）。全員でひと打ち → ベルと結晶のパッドの余韻だけが残る
        if i == 0:
            held(SCP if SND2 else CRY, b, 72, "?:0.5! R:3.5"); held(MLW if SND2 else SWL, b, 67, "?:4"); held(PAD, b, 72, "?:4"); B808.bar(b, f"{N(root_of(b))}:2! R:2")
            D.set(b, "X...............", "X...............", NO); D.cym(b, "C2:4"); IMP.bar(b, "C2:4"); put(BELL, b, up(MEL[b]))
        else:
            held(PAD, b, 72, "?:4"); BELL.bar(b, "Eb6:1 C6:1 Ab5:2")

S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass・152・変イ長調・19小節＝30秒（インスタ用）。氷点下の夜。808 が2オクターブ沈み、その上で主役が2オクターブ駆け上がって始まる → "
          "白い街にきらめきが舞うフック → 空気が凍って止まる（女声のアーとベルが1オクターブずつ下りる）→ 雪けむりのドロップ（2オクターブの跳躍）→ "
          "最後にやっと主和音に着地。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"沈む": 1.4, "きらめく街": 1.1, "凍る": 1.6, "雪けむり": 1.15 if SND2 else 1.3, "着地": 1.5},   # v5: 音を変えた版はドロップの入りで仕上げの音が -1.5dB 押しつぶされる → 1.15 に
     swing=0.0, feel="tight", human=0.2, kick=0.95)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
# ミックスダウン（dB）: v1（7.8）を測った。フック（2〜9小節）: 主役が伴奏の中域より -0.7dB・和音の低中域がベースより +7.2dB でこもる。
#   2回め: ドロップの和音の低中域がまだ +7.8dB → 和音 -0.5 さらに、女声の 350Hz より下を切る、主役 +0.5
#   ドロップ（12〜17小節）: 主役 -1.4dB・ベースがドラムより -3.3dB・和音の低中域 +10.6dB。→ 主役 +3、和音（刻み・スーパーソウ・パッド）-2 と 420Hz より下を切る、808 +1
MIXDB = {"主役（": 3.5, "クリスタル": -2.5, "スーパーソウ": -2.5, "結晶のパッド": -2.5, "808": 1}
if SND2:   # v3 の音色: 部分の書き出しで測ると、どの組にも「目印」の 440Hz が入りこんで測り違いになる（v2 では起きない）。新しい音色は全体の書き出しで確かめる
    MIXDB.update({"主役（": 2})
    # v3 は 7.71。高音が出すぎ（中音との差 -2.6dB・目安 -6 以下）・音割れ 9 点 → FM のベルとしゃくる和音の上を丸め（4500Hz）、ベルの強さ 0.6 倍、ハイハットとシンバル -4
    MIXDB.update({"ハイハット": -4, "シンバル": -4})
    for p_ in _js["parts"]:
        if "主役の上のベル" in p_["role"]: p_["volume"] = round(p_.get("volume", 0.05) * 0.6, 4)
        if any(k in p_["role"] for k in ("主役の上のベル", "しゃくり上がる", "ピッチが曲がる")):
            for fx in p_.get("fx", []):
                if fx.get("kind") == "lowpass": fx["freq"] = min(fx["freq"], 4500)
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in _js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
