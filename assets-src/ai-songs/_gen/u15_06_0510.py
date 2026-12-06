# U15-06「1130_0510（仮）」— 2026-12-06 人間「次の曲作りましょう」（15曲の6曲め）
# 元: 打ち込みの書き起こし（ScreenRecording 2026-11-30 05:10・17小節）。124 BPM・ロ長調。
#   シンセの右手（和音の上の音を F#→B→D#→F# と細かく駆け上がって刻む）・シンセの左手（低い和音の刻み）・声のチョップ（低い B のリズム）・
#   シンセのベース（E → F# → G# → B と動く）・ドラム（4つ打ちのキックと裏のハイハット）。
# 決まり（15曲で学んだこと）: ジャンル（フューチャーハウス寄りの future bass）と楽器は元のまま。旋律は元の形（上がり下がり・細かい駆け上がり）から作り直す。少し足すのはよい。
# 骨組みはくじ（tools/vt3/form_dice.py 51001 270 124 --skeleton --min-chorus 2 --not-start 静）: 14場面・136小節。
#   始まり＝手びょうしと声の切れはしだけ／終わり＝だんだん楽器が抜けて、1つだけ残る（声のチョップ）。
#   リズム: くじは「主＝2ステップ」だが、元の4つ打ちを主にして、A の場面だけ2ステップにした（元のジャンルを守る）。
#   旋律の芯（くじ）: 跳び下りてから、階段で戻る（7度下・2度上・2度上）。崩し: 1拍ずらして入る／休みの入った「しゃっくり」の2音／3回目だけ答えを変える。
# 物語: 朝5時10分。夜通し踊ったあと、クラブを出て高架下を歩く。耳の中ではまだビートが鳴っている。
# この曲だけの音: 静かな場面で、壁ごしにこもって聞こえるクラブの4つ打ち（ローパスで丸めたキックとスネア）。
from cc3_lib import *
import os as _os, sys as _sys, re as _re
VOCAL = False

S = Song("99", "u15-0510", "1130_0510（仮）", "05:10", 124, 4, "B", "major", "フューチャーハウス寄りの future bass（インスト・人間の打ち込みの形から）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.35

AV = ["G#m9", "Emaj7", "Bmaj9", "F#sus4|F#"]
SB = ["Emaj9", "F#6", "D#m7", "G#m9"]
HK = ["Emaj9", "F#6", "G#m9", "Bmaj9"]
UPC = ["C#m9", "D#m7", "Emaj9", "F#sus4"]
SC = []
def scene(name, n, kind, chs):
    chs = (chs * (n // len(chs) + 1))[:n]; SC.append(name); S.scene(name, n, kind, chs)
scene("高架下", 10, "verse", AV)              # 語り・早口（声のチョップがラップのように刻む）。頭2小節は手びょうしと声だけ
scene("サビ1", 12, "chorus", SB)
scene("立ち上げ", 8, "build", UPC)
scene("始発", 4, "pre", ["Amaj7", "G#m7", "Amaj7", "F#sus4|F#"])   # 新しい場面（♭VII の Amaj7 で空気が変わる）
scene("フック1", 10, "drop", HK)
scene("早足", 6, "verse", AV)                 # A（倍の速さ）
scene("A1", 16, "verse", AV)
scene("ドロップ", 12, "drop", HK)
scene("A2", 10, "verse", AV)
scene("にせの立ち上げ", 4, "build", UPC)
scene("A3", 12, "verse", AV)
scene("壁ごし", 12, "bridge", ["Emaj7#11", "D#m7", "C#m9", "F#7sus4"])
scene("サビ2", 12, "chorus", SB)
scene("フック2", 8, "drop", HK)
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s): assert abs(beats(s) - 4) < 1e-3, (b, s, beats(s)); tr.bar(b, s)

# ---- 旋律 ----
# サビ（4小節×3）: 元の「F#→B→D#→F# の駆け上がり」＋芯「跳び下りて階段で戻る」。2回目は低い B3 から6度跳ぶ、3回目だけ答えを変える
SABI = ["R:0.5 F#4:0.25 B4:0.25 D#5:0.5 F#5:0.5! R:0.5 D#5:0.25 B4:0.25 G#4:1",
        "R:0.5 F#4:0.25 A#4:0.25 C#5:0.5 F#5:0.5! R:0.5 D#5:0.25 C#5:0.25 A#4:1",
        "R:0.5 F#4:0.25 A#4:0.25 D#5:0.5 F#5:0.5! R:0.25 A#5:0.75 G#5:0.5 F#5:0.5",
        "F#5:0.75! G#4:0.25' A#4:0.5 B4:1.5 R:1",
        "B3:0.5! G#4:0.5' F#4:0.25 B4:0.25 D#5:0.5 F#5:1 R:0.5 D#5:0.5",
        "R:0.5 F#4:0.25 A#4:0.25 C#5:0.5 F#5:0.5! R:0.5 D#5:0.25 C#5:0.25 A#4:1",
        "R:0.5 F#4:0.25 A#4:0.25 D#5:0.5 F#5:0.5! R:0.25 A#5:0.75 G#5:0.5 F#5:0.5",
        "F#5:0.75! G#4:0.25' A#4:0.5 B4:1.5 R:1",
        "R:0.5 F#4:0.25 B4:0.25 D#5:0.5 F#5:0.5! R:0.5 G#5:0.25 F#5:0.25 D#5:1",
        "R:0.5 F#4:0.25 A#4:0.25 C#5:0.5 F#5:0.5! R:0.5 A#5:0.25 G#5:0.25 F#5:1",
        "R:0.5 D#5:0.25 F#5:0.25 A#5:0.5 C#6:1! R:0.5 A#5:0.5 F#5:0.5",
        "F#5:0.75! G#4:0.25' A#4:0.5 B4:0.5 C#5:0.5 D#5:1.5'"]                        # 3回目だけ: B で止まらず D# までのぼる
# A（3小節の句）: 同じ音を連打してから跳ぶ／小節のまん中から入る
VA = ["D#5:0.25 D#5:0.25 D#5:0.5 R:0.25 G#5:0.75' F#5:0.5 D#5:0.5 B4:1",
      "R:0.5 C#5:0.5 D#5:0.5 E5:0.5 D#5:1 B4:1",
      "F#5:0.75! G#4:0.25' A#4:0.5 B4:2.5"]
VA3 = ["D#5:0.25 D#5:0.25 D#5:0.5 R:0.25 G#5:0.75' F#5:0.5 D#5:0.5 B4:1",
       "R:2 B4:0.5 C#5:0.5 F#5:1",
       "F#5:0.75! G#4:0.25' A#4:0.5 B4:0.5 R:0.25 D#5:0.25' D#5:1.5"]                  # 3回目だけ答えを変える（しゃっくりの2音で終わる）
DT = ["D#5:0.25 F#5:0.25 G#5:0.25 F#5:0.25 D#5:0.25 B4:0.25 R:0.5 D#5:0.25 D#5:0.25 D#5:0.25 G#5:0.25' F#5:1",
      "E5:0.25 D#5:0.25 C#5:0.25 B4:0.25 C#5:0.25 D#5:0.25 R:0.5 G#5:0.25 F#5:0.25 E5:0.25 D#5:0.25 B4:1"]
NEW = ["R:1 E5:1.5 C#5:0.5 A4:1", "R:0.5 G#4:0.5 B4:0.5 D#5:0.5 F#5:2", "R:1 E5:1.5 G#5:0.5 A5:1", "G#5:0.75! B4:0.25' C#5:0.5 F#5:2.5"]
QUIET = ["R:2 A#4:2", "R:1 C#5:3", "B4:2 G#4:2", "R:2 F#4:1 B4:1"]

LEAD = S.track("主役（ノコギリ波のプラック）", "lead", patch="kfbOdinSawPluck", volume=0.055, pan=0.0, reverb=0.18, fx=[LP(5200), DL(0.75, 0.16, 0.26)])
ALD = S.track("Aメロの主役（四角いリード）", "lead", patch="kfbOdinSquareLead", volume=0.045, pan=0.05, reverb=0.2, fx=[LP(4800), DL(0.5, 0.12, 0.2)])
RH = [S.track(f"シンセの右手（刻む和音）{i + 1}", "lead", patch="kfbSupersawWide", volume=0.022, pan=(-0.45, 0.45, 0.0, -0.2)[i], reverb=0.16, duck=DUCK, fx=rack_supersaw(200, 4600)) for i in range(4)]
LH = [S.track(f"シンセの左手（低い和音）{i + 1}", "keys", patch="kfbAnalogKeys", volume=0.04, pan=(-0.2, 0.2)[i], reverb=0.15, duck=0.25, fx=[HP(110), LP(3200)]) for i in range(2)]
CHOP = S.track("声のチョップ", "lead", patch="kfbChopAh", volume=0.04, pan=0.12, reverb=0.22, fx=[LP(5400), DL(0.5, 0.12, 0.2)])
HICH = S.track("高い声のチョップ（フック）", "lead", patch="kfbMunchkinVox", volume=0.035, pan=-0.15, reverb=0.25, fx=[LP(5600), DL(0.75, 0.16, 0.24)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.06, pan=0, duck=0.3)
WOB = S.track("うねるベース（ワブル）", "bass", patch="kfbOdinWobbleBass", volume=0.03, pan=0, duck=0.3, fx=rack_bass() + [LP(2600)])
PAD = [S.track(f"うすいパッド{i + 1}", "pad", patch="surgePadVerbPad", volume=0.012, pan=(-0.3, 0.3)[i], reverb=0.45, fx=[HP(250), LP(5000)]) for i in range(2)]
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.024, pan=0, reverb=0.3)
TFX = S.track("つなぎの効果音", "pad", patch="kfbTransitionFx", volume=0.03, pan=0.0, reverb=0.3)
IMP = S.track("インパクト", "impactHit", volume=0.05, pan=0.0, reverb=0.4)
WK = S.track("壁ごしのキック（こもった4つ打ち）", "kick", volume=0.11, pan=0, fx=[LP(260)])
WS = S.track("壁ごしのスネア（こもった）", "snare", volume=0.06, pan=0, fx=[LP(700), {"type": "room", "mix": 0.35}])

def root_of(b, half=0, lo=28):
    cs = S.chords[b].split("|"); return low_root(cs[min(half, len(cs) - 1)], lo)
def ch_tones(b, lo, hi, half=0):
    cs = S.chords[b].split("|"); pc = {x % 12 for x in voice(cs[min(half, len(cs) - 1)], 60, 4)}
    return [m for m in range(lo, hi + 1) if m % 12 in pc]
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b].split("|")[0], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def rh(b, pat): scoop_chords(S, RH, b, pat, 62, scoop=False)
def lh(b, pat="....x--.x-......"):
    v = sorted(voice(S.chords[b].split("|")[0], 48, 2))
    for j, t in enumerate(LH): t.bar(b, grid(pat, lambda i, j=j: v[j]))
BASS_A = "R:1 r:0.25 r:0.25 r:0.75 r:0.25 r:0.5 R:0.25 o:0.5 r:0.25"      # 元のベースの3小節めのリズム（o は1オクターブ上）
def bass(b, kind):
    r = root_of(b); r2 = root_of(b, 1)
    if kind == "a":
        SUB.bar(b, " ".join(x if x.startswith("R") else (N(r + 12) if x[0] == "o" else N(r)) + x[1:] for x in BASS_A.split()))
    elif kind == "four": SUB.bar(b, f"{N(r)}:0.75! R:0.25 {N(r)}:0.5 R:0.5 {N(r2)}:0.75 R:0.25 {N(r2)}:0.5 {N(r2 + 12)}:0.25' R:0.25")
    elif kind == "wob":
        SUB.bar(b, f"{N(r)}:2! {N(r2)}:2"); WOB.bar(b, f"{N(r + 12)}:0.75! R:0.25 {N(r + 12)}:0.5 {N(r + 24)}:0.25' {N(r + 12)}:0.25 R:0.5 {N(r2 + 12)}:1 {N(r2 + 12)}:0.5")
    elif kind == "hold": SUB.bar(b, f"{N(r)}:4")
CHP = ("..x.x..xx.x..x..", "x..x.x...x.xx...", ".x..x.x..x..x.xx", "x.x...x.x..xx..x", "..x..x.x.x..x...")
def chop(b, k, lo=59, hi=66):
    ts = ch_tones(b, lo, hi); it = iter(ts * 16); CHOP.bar(b, grid(CHP[k % len(CHP)], lambda i: next(it) if i % 3 == 0 else ts[0]))
def hook_chop(b, i):
    """フック: 高い声のチョップが、サビの駆け上がりの形を1オクターブ上で歌う（主旋律の相手）"""
    s = SABI[i % 4]; HICH.bar(b, " ".join(x if x.startswith("R") else _re.sub(r"^([A-G][#b]?)(\d)", lambda m: m[1] + str(int(m[2]) + 1), x) for x in s.split()))
DR = {"four": ("X...X...X...X...", "....X.......X...", "..x...x...x...x."),
      "fourb": ("X...X...X...X...", "....X.......X..x", "x.x.x.x.x.x.x.xx"),
      "two": ("X......X..X.....", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "twob": ("X......X..X..X..", "....X.......X..x", "x.xxx.x.x.xxx.x."),
      "clap": ("................", "....X.......X...", "................")}
def dr(b, kind, crash=False, fill=None):
    k, s, h = DR[kind]
    if fill == "4": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    if fill == "8": s = s[:8] + "xxxxxxxx"; h = h[:8] + "........"
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")
ROLL = ("x.......x.......", "x...x...x...x...", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx")

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "高架下":                                     # 頭2小節は手びょうしと声のチョップだけ。3小節めから左手とベース、5小節めからドラム。主役はなし（声が刻む）
        chop(b, i)
        if i < 2:
            dr(b, "clap"); ts = ch_tones(b, 71, 78); HICH.bar(b, grid(CHP[i], lambda q: ts[q % len(ts)]))      # v3: 頭の2小節が本体より -6.6dB → 高い声のチョップを重ねる
        else:
            lh(b); bass(b, "a")
            dr(b, "four" if i >= 4 else "clap", fill="4" if last else None)
            if i >= 6: rh(b, "x..x..x...x.....")
        if last: RIS.bar(b, "R:2 D4:2")
    elif n in ("サビ1", "サビ2"):                         # サビ: 主役のプラック・刻む和音・4つ打ち。後半の4小節は高い声のチョップが重なる
        put(LEAD, b, SABI[i]); rh(b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2]); lh(b, "x.......x.......")
        bass(b, "four"); dr(b, "four" if i < 8 else "fourb", crash=i % 4 == 0, fill="8" if last else ("4" if i % 4 == 3 else None))
        held(PAD, b, 66, "?:4")
        if i >= 8: hook_chop(b, i)
        if n == "サビ2" and i == 0: IMP.bar(b, "C2:4")
    elif n in ("立ち上げ", "にせの立ち上げ"):             # 立ち上げ: 芯の旋律を2小節ごとに上へ。スネアの連打が細かくなる。にせの立ち上げは最後に落ちて静かな場面へ
        core = ch_tones(b, 66, 80); put(LEAD, b, f"{N(core[-1])}:0.75! {N(core[0])}:0.25' {N(core[1])}:0.5 {N(core[2])}:2.5")
        rh(b, "x-------x-------"); bass(b, "hold"); held(PAD, b, 66, "?:4")
        k = min(3, i * 4 // L); D.set(b, "X...X...X...X..." if n == "立ち上げ" and i < L - 2 else "X.......X.......", ROLL[k], NO)
        if i == L - 2: RIS.bar(b, "D4:8")
        if last and n == "立ち上げ": TFX.bar(b, "R:2 C4:2")
    elif n == "始発":                                     # 始発: ♭VII の Amaj7 で空気が変わる。4つ打ちは止めて、キックは1拍めだけ
        put(ALD, b, NEW[i]); held(PAD, b, 64, "?:4"); lh(b, "x.......x.......")
        SUB.bar(b, f"{N(root_of(b))}:4"); D.set(b, "X...............", "............x...", "x...x...x...x...")
        if last: RIS.bar(b, "R:2 D4:2"); D.set(b, "X...............", "........x.x.xxxX", NO)
    elif n in ("フック1", "ドロップ", "フック2"):         # 歌なしのフック／ドロップ: 主役は休み。高い声のチョップがサビの形を歌い、刻む和音とうねるベース
        thin = n == "フック2"
        if not (thin and i >= 6): hook_chop(b, i)
        if thin and i == 6: rh(b, "x---------------")                                    # v2: 和音は最後に1回のばして消える（急に止めない）
        if not (thin and i >= 6): rh(b, ("x.xx.x.xx.x.xx.x", "x.xx.x.xx.xx.x.x")[i % 2] if n == "ドロップ" else ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2])
        if not (thin and i >= 4): bass(b, "wob")
        elif thin and i in (4, 5): bass(b, "hold")                                         # v3: ベースは2小節のばしてから消える（-11.9dB の段をなくす）
        if not (thin and i >= 2): dr(b, "fourb" if n == "ドロップ" else "four", crash=i % 4 == 0, fill="8" if (last and not thin) else None)
        if n == "ドロップ" and i >= 6: put(LEAD, b, f"{N(ch_tones(b, 70, 83)[-1])}:2 {N(ch_tones(b, 70, 83)[-2])}:2")     # 2回目の後半は主役がのばす対旋律
        if thin and i >= 6: chop(b, i)                                                      # 最後に残るのは、低い声のチョップだけ（始まりと同じ声）
        if i == 0 and not thin: IMP.bar(b, "C2:4"); TFX.bar(b, "C4:4")
    elif n in ("早足", "A1", "A2", "A3"):                 # A: 2ステップのリズム。3小節の句（3回目だけ答えを変える）。早足は倍の速さの細かい旋律
        if n == "早足": put(ALD, b, DT[i % 2])
        else:
            q, r = divmod(i, 3); line = (VA3 if q % 3 == 2 else VA)[r] if i < L - (L % 3) else "R:4"
            put(ALD, b, line)
        lh(b); bass(b, "a"); dr(b, "two" if i % 4 < 3 else "twob", fill="4" if last else None)
        if n in ("A2", "A3") and i % 2 == 1: chop(b, i)
        if n == "A3" and i >= 6: rh(b, "x..x..x.........")
    elif n == "壁ごし":                                   # 壁ごし: 壁の向こうでこもって聞こえるクラブの4つ打ち。こちら側は左手の和音とパッドと、主役のゆっくりの旋律だけ
        put(ALD, b, QUIET[i % 4]); held(PAD, b, 64, "?:4"); lh(b, "x.......x.......")
        WK.bar(b, lane16("x...x...x...x...")); WS.bar(b, lane16("....x.......x..."))
        if i >= 8: bass(b, "hold")
        if last: RIS.bar(b, "R:2 D4:2"); D.set(b, NO, "........x.x.xxxX", NO)

S.fade_out = 5.0      # v2: 最後の「1つずつ抜ける」所で -13.6dB の段ができた → 最後の5秒をゆっくり下げる
S.desc = ("仮: 人間の打ち込みの書き起こし（11/30 05:10・17小節）の形を土台にした曲（インスト）。124・ロ長調。フューチャーハウス寄りの future bass。"
          "元のシンセの右手（細かい駆け上がりの刻み）・左手・声のチョップ・ベース・4つ打ちを残した。朝5時10分、クラブを出て高架下を歩く。"
          "手びょうしと声のチョップだけで始まり、壁ごしにこもって聞こえる4つ打ちの場面をはさんで、最後は声のチョップだけが残る。")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(_sys.argv[1], S, False, "clear", gains={"高架下": 2.6, "サビ1": 1.3, "立ち上げ": 1.4, "始発": 1.6, "フック1": 1.3, "早足": 1.5, "A1": 1.5, "ドロップ": 1.25,
                                             "A2": 1.5, "にせの立ち上げ": 1.5, "A3": 1.5, "壁ごし": 2.0, "サビ2": 1.35, "フック2": 1.4},
     swing=0.06, feel="tight", human=0.25, kick=0.95)
import json as _jj; _js = _jj.load(open(_sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
# ミックスダウン（dB）: v1（7.88）のサビ1を測った: ベースがドラムより +3.5dB（目安 -3〜0）・和音の低中域がベースより +6dB・低い音が +6.3dB 出すぎ → ベース -3、和音とパッド -1.5
MIXDB = {"サブベース": -3, "うねるベース": -3, "刻む和音": -1.5, "パッド": -1.5}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
# v4: 終わりの「1つずつ抜ける」所を、急に消さずに2小節かけて下げる（v3 でも -7.9dB・-6.8dB の段が残った）。抜ける2小節前から barGain を 0.8 → 0.55
_e = S.nb - 8                                    # フック2の頭
for p_ in _js["parts"]:
    out_at = None
    if p_.get("instrument") in ("kick", "snare", "hihat", "crash", "ride", "openhat", "clap", "tom") or p_.get("notes", "").startswith("g:"): out_at = _e + 2
    elif "うねるベース" in p_["role"]: out_at = _e + 4                     # v5: うねるベースは5小節めで抜けるので、その前の2小節で下げる
    elif "サブベース" in p_["role"]: out_at = _e + 6
    elif any(w in p_["role"] for w in ("刻む和音", "高い声のチョップ")): out_at = _e + 7
    if out_at:
        g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb; g = g[:S.nb]
        for k_, f_ in ((out_at - 3, 0.85), (out_at - 2, 0.65), (out_at - 1, 0.45)):
            if 0 <= k_ < S.nb: g[k_] = round(g[k_] * f_, 4)
        p_["barGain"] = g
for p_ in _js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
_jj.dump(_js, open(_sys.argv[1], "w"), ensure_ascii=False)
