# PO 14c「零下のきらめき」（仮）キュートコア版 — インスト。キュートコア × Kawaii future bass。152・変イ長調。19小節＝30秒（インスタ用）。
# 2026-12-06 人間「コアキュートみたいKawaii_future_bassにしてみて」→ docs/sound/cutecore-rules.md の芯（1〜6）で作りかえた。旋律と和音・形は po_14_reika.py と同じ。
# 芯:
#   1 かわいい × 過激: 甘い冬の音（トイピアノ・ベル・オルゴール・ピロピロピーン）と、凍った空気が「ピシッ」とひび割れる1小節
#     （つぶれたドラムのブレイクコアの連打）／ドロップの途中で主役が一瞬グリッチして細かく連打する
#   2 KFB のドロップ: 半分の速さ・7th/9th のスーパーソウ・浅いポンプ・ドロップの1拍前は全員休み
#   3 動く和音: フックは下からしゃくって入る和音（scoop）、ドロップは刻みが 8分 → 付点 → 16分 と速くなる
#   4 声のチョップが旋律の相手: 主役の句のあとに、声のチョップが答える
#   5 甘い旋律: 旋律はオクターブの跳躍（人間の注文）を芯にしたまま
#   6 この曲だけ: 凍る → ひび割れる → 雪けむりのドロップ
from cc3_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("99", "reika", "零下のきらめき（仮）キュートコア版", "Sparkle Below Zero (cutecore)", 152, 4, "Ab", "major", "キュートコア × Kawaii future bass（インスト・30秒）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.08"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
SC = []
def scene(name, n, kind, chs): assert len(chs) == n; SC.append(name); S.scene(name, n, kind, chs)
scene("沈む", 1, "intro", ["Fm9"])
scene("きらめく街", 8, "chorus", ["Dbmaj9", "Cm7|Fm7", "Bbm9", "Ebsus4|Eb", "Dbmaj7#11", "Cm7|Fm9", "Gbmaj7", "Ebsus4"])
scene("凍る", 1, "break", ["Fm9"])
scene("ひび割れる", 1, "break", ["Dbmaj7#11"])
scene("雪けむり", 6, "drop", ["Dbmaj9", "Cm7|Fm7", "Bbm9", "Gbmaj7|Ebsus4", "Dbmaj9", "Ebsus4|Eb"])
scene("着地", 2, "outro", ["Abmaj9", "Abmaj9"])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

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

LEAD = S.track("主役（かわいい矩形波のリード）", "lead", patch="kfbSquareLead", volume=0.05, mono=True, pan=0.0, reverb=0.2, fx=[LP(5200), DL(0.75, 0.12, 0.22)])
TOY = S.track("トイピアノ（主役の1オクターブ上）", "keys", patch="kfbToyPiano", volume=0.03, pan=0.2, reverb=0.3, fx=[LP(5500)])
BOX = S.track("オルゴール（凍る・着地）", "bell", patch="kfbMusicBox", volume=0.04, pan=-0.2, reverb=0.45, fx=[LP(6000)])
POW = [S.track(f"しゃくって開く和音{i + 1}", "pad", patch="kfbPowanChord", volume=0.026, pan=(-0.45, 0.45, 0.0, -0.2)[i], reverb=0.28, duck=DUCK, fx=[HP(180), LP(5200)]) for i in range(4)]
SAW = [S.track(f"刻みが速くなるスーパーソウ{i + 1}", "lead", patch="kfbSawStab", volume=0.021, pan=(-0.5, 0.5, 0.0, -0.25, 0.25)[i], reverb=0.14, duck=DUCK, fx=rack_supersaw(180, 4400)) for i in range(5)]
PIRO = S.track("ピロピロピロピーン（矩形波のかけ上がり）", "lead", patch="kfbSquarePluck", volume=0.03, pan=-0.25, reverb=0.2, fx=[LP(5200), DL(0.75, 0.3, 0.38)])
CHOP = S.track("声のチョップ（主役への答え）", "lead", patch="kfbChopAh", volume=0.035, pan=0.18, reverb=0.25, fx=[LP(5400), DL(0.5, 0.14, 0.2)])
CHO = [S.track(f"母音の合唱（凍る）{i + 1}", "pad", patch="kfbVowelChoir", volume=0.025, pan=(-0.3, 0.3, 0.0)[i], reverb=0.5, fx=[HP(250), LP(5000)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.06, pan=0, duck=0.3)
FMB = S.track("FMのベース（中域）", "bass", patch="kfbFmBass", volume=0.03, pan=0, duck=0.3, fx=rack_bass() + [LP(2400)])
B808 = S.track("808（沈む）", "bass", patch="kfb808Slide", volume=0.05, pan=0, fx=[LP(2400)])
IMP = S.track("インパクト", "impactHit", volume=0.05, pan=0.0, reverb=0.4)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.03, pan=0, reverb=0.3, modulate=False)
KFX = S.track("きらきらの効果音", "lead", patch="kawaiiFx", volume=0.022, pan=0.15, reverb=0.3, modulate=False)
CK, CS = crush_tracks(S, 0.09, 0.085)

def root_of(b, half=0, lo=32):
    cs = S.chords[b].split("|"); return low_root(cs[min(half, len(cs) - 1)], lo)
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b].split("|")[0], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def bass(b, kind):
    r = root_of(b); r2 = root_of(b, 1)
    if kind == "half": SUB.bar(b, f"{N(r)}:2! {N(r2)}:2"); FMB.bar(b, f"{N(r + 12)}:0.75! R:1.25 {N(r2 + 12)}:0.5 R:0.5 {N(r2 + 24)}:0.25' {N(r2 + 12)}:0.75")
    elif kind == "drop": SUB.bar(b, f"{N(r)}:1.5! R:0.5 {N(r2)}:2"); FMB.bar(b, f"{N(r + 12)}:0.5! {N(r + 24)}:0.25' {N(r + 12)}:0.75 R:0.5 {N(r2 + 12)}:0.5 R:0.25 {N(r2 + 12)}:0.25 {N(r2 + 24)}:0.5' {N(r2 + 12)}:0.5")
def piro(b, start=12, n=4, lo=80):
    ch = S.chords[b].split("|")[-1]; cp = {x % 12 for x in voice(ch, 60, 4)}; ts = [m for m in range(lo, lo + 24) if m % 12 in cp][:n]
    out = [f"R:{start / 4:g}"] + [f"{N(m)}:{0.25 if k < len(ts) - 1 else (16 - start) / 4 - 0.25 * (len(ts) - 1):g}" for k, m in enumerate(ts)]
    PIRO.bar(b, " ".join(out))
def answer(b):
    """声のチョップの答え: 主役の句の終わり（4拍め）に、和音の上の音で「ア・ア」と1オクターブ下がって返す"""
    v = sorted(voice(S.chords[b].split("|")[-1], 79, 3)); CHOP.bar(b, f"R:3 {N(v[-1])}:0.25 {N(v[-1])}:0.25 {N(v[-1] - 12)}:0.5'")
DR = {"half": ("X.........X.....", "........X.......", "x.x.x.x.x.x.x.x."),
      "halfb": ("X.....X...X.....", "........X.......", "x.xxx.x.x.xxx.x."),
      "drop": ("X.........X..X..", "........X.......", "x.x.x.x.x.x.x.xx")}
FILL4 = "........x.x.xxXX"; FILL8 = "........xxxxxxxx"
def dr(b, kind, crash=False, fill=None):
    k, s, h = DR[kind]
    if fill: s = s[:8] + fill[8:]; h = h[:8] + "........"
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); ch = S.chords[b]
    if n == "沈む":                                       # 808 が2オクターブ沈み、主役が2オクターブ駆け上がる。4拍めは主役の最後の音がグリッチして細かく連打（かわいい × 過激の予告）
        put(LEAD, b, "R:2 Eb4:0.5! Eb5:0.5' Eb6:0.5' Ab6:0.125 Ab6:0.125 Ab6:0.125 Ab6:0.125")
        B808.bar(b, f"{N(root_of(b) + 24)}:0.5! {N(root_of(b))}:3.5"); D.set(b, "X...............", NO, NO); IMP.bar(b, "C2:4")
        REV.bar(b, "R:2 C4:2"); CS.bar(b, "R:3.5 x:0.125 x:0.125 x:0.125 x:0.125")
    elif n == "きらめく街":                               # 甘い所: しゃくって開く和音・トイピアノの重ね・ハーフのドラム。主役の句のあとに声のチョップが答える
        put(LEAD, b, MEL[b])
        if i >= 4: put(TOY, b, up(MEL[b]))
        scoop_chords(S, POW, b, ("X-------x-----x-", "X-----x-X-------")[i % 2], 60)
        bass(b, "half"); dr(b, "half" if i < 4 else "halfb", crash=i in (0, 4), fill=FILL4 if i == 3 else (FILL8 if i == 7 else None))
        if i % 2 == 1 and i != 7: answer(b)
        if i in (3, 7): piro(b, 12, 4)
        if i in (0, 4): KFX.bar(b, "D4:1 R:3")
    elif n == "凍る":                                     # 凍る: ドラムが消え、合唱とオルゴールが1オクターブずつ下りる
        held(CHO, b, 67, "?:4"); BOX.bar(b, "Ab6:1 Ab5:1 Ab4:2"); SUB.bar(b, f"{N(root_of(b))}:4")
    elif n == "ひび割れる":                               # ひび割れる: つぶれたドラムのブレイクコアの連打（3拍）→ 4拍めは全員休み（ドロップの1拍前）
        CK.bar(b, lane16("x..x..x.x..x.xx.", 3) + " R:1"); CS.bar(b, lane16("..x.xx.xx.xxxxxx", 3) + " R:1")
        LEAD.bar(b, "F5:0.125 F6:0.125 " * 4 + "R:2 R:1")
        D.set(b, NO, NO, NO)
    elif n == "雪けむり":                                 # ドロップ: 半分の速さ・スーパーソウの刻みが 8分 → 付点 → 16分 と速くなる・浅いポンプ・声のチョップが答える
        line = MEL[b - 1] if False else MEL[b]
        if i == 3: line = "Bb4:0.5! Bb6:0.5' F6:0.5 Db6:0.5 Ab6:0.125 Ab6:0.125 Ab6:0.125 Ab6:0.125 Ab5:0.125 Ab5:0.125 Ab5:0.125 Ab5:0.125 Eb6:1"   # グリッチ（こわれる）
        put(LEAD, b, line)
        if i >= 2: put(TOY, b, up(line))
        pat = ("x-x-x-x-x-x-x-x-", "x-x-x-x-x-x-x-x-", "x--x--x-x--x--x-", "x--x--x-x--x--x-", "xxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxx")[i]
        scoop_chords(S, SAW, b, pat, 60, scoop=False); bass(b, "drop")
        dr(b, "drop", crash=i in (0, 4), fill=FILL8 if i == 5 else None)
        if i in (0, 4): IMP.bar(b, "C2:4"); CK.bar(b, "x:0.25 R:3.75")
        if i % 2 == 1: answer(b)
        if i == 1: piro(b, 12, 4)
    elif n == "着地":                                     # 着地: やっと主和音。全員でひと打ち → トイピアノとオルゴールの余韻
        if i == 0:
            put(LEAD, b, MEL[b]); put(TOY, b, up(MEL[b])); held(POW, b, 64, "?:0.5! R:3.5"); SUB.bar(b, f"{N(root_of(b))}:2! R:2")
            D.set(b, "X...............", "X...............", NO); D.cym(b, "C2:4"); IMP.bar(b, "C2:4"); KFX.bar(b, "D4:1 R:3")
        else:
            BOX.bar(b, "Eb6:1 C6:1 Ab5:2")

S.fade_out = 0
S.desc = ("仮: インスト。キュートコア × Kawaii future bass・152・変イ長調・30秒（インスタ用）。零下のきらめきを、キュートコアの決まりで作りかえた版。"
          "甘い冬の音（トイピアノ・ベル・オルゴール・ピロピロピーン）と、凍った空気がひび割れる1小節（つぶれたドラムのブレイクコアの連打）。"
          "ドロップは半分の速さで、スーパーソウの刻みが 8分 → 付点 → 16分 と速くなり、主役が一瞬グリッチする。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"沈む": 1.4, "きらめく街": 1.1, "凍る": 1.6, "ひび割れる": 1.2, "雪けむり": 1.2, "着地": 1.5}, swing=0.0, feel="tight", human=0.2, kick=0.95)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
# ミックスダウン（dB）: c1（7.91）をパートの組ごとに曲全体で書き出し、目印の音でそろえて場面ごとに測った（mixdown.py は、ベルの組で目印がずれて測り違いになるため、手で測った）。
#   ドラムを基準に: 街 ベース +9・主役 -11・和音 -6／ドロップ ベース +8.4・主役 -9.6・和音 -12。見本の比（主役 +2・ベース 0・和音 -4.5）に寄せる
#   → ベース -9、主役 +12、しゃくって開く和音 +1.5、刻みが速くなるスーパーソウ +7。測り直すと ドロップの和音がまだ -5.9 → +8.5（ほかは目安の中）
# c2（見本の比どおり）は 6.88 と大きく下がった → c3 は c1 と c2 の間（主役 +6・ベース -5・刻む和音 +4）
# c3（主役 +6）は 7.38。主役を上げるほど点が下がる → c4 は主役 +2 だけにし、ベースを下げて和音を上げる
# c4（主役 +2・ベース -6）は 7.49。ベースを下げても点が下がる → c5 はベース -3・主役 +3
MIXDB = {"サブベース": -3, "FMのベース": -3, "808": -3, "主役（": 3, "しゃくって開く和音": 1, "刻みが速くなるスーパーソウ": 4}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in _js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
