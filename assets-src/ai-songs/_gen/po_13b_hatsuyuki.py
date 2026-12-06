# PO 13「ひとひら目の初雪」（仮）The First Flake — 作り直し版（b）。インスト。Kawaii future bass。144・ト長調 → 変ロ長調。18小節・30秒（インスタ用）。
# 2026-12-06 人間「30秒のインスタ用のKawaii_future_bassの曲を作って。頭から心掴むようなインパクトを入れて、オクターブがグッと上がり下がりする曲にして欲しいな。メロディは冬ぽさを感じたいな。」
#   → 同じ日「始まり方こないだ作った曲と全く同じだから変えて」→「ひとひら最初から曲の構成変えてみて」
# 骨組みはくじ（tools/vt3/form_dice.py 61210 30 144 --skeleton --not-start 全員 --min-chorus 1）:
#   始まり方「いきなり歌（伴奏なしで1句）」→ インストなので主役の旋律だけで1句 ／ サビ 12小節（句: 同じ音を連打してから跳ぶ）
#   ／ 新しい場面 6小節（句: 低い音から6度以上跳ぶ）／ 終わり方「だんだん楽器が抜けて、1つだけ残る」／ リズム「あと乗りのハーフ」
#   旋律の芯（くじ）「付点で同じ音を3回打って、1オクターブ下へ落ちる」＝雪のひとひらが落ちる。崩し: 句を 5・3・4 小節に ／ 4度・#11 をのばしてから解く ／ いちばん高い A6 は1回だけ
# 物語: 雪のひとひらが音もなく落ちる（伴奏なし）→ 地面に着くと街じゅうが白くなる（全員）→ 夜になり空の色が変わる（変ロ長調へ）→ 音が1つずつ消え、オルゴールだけが残る
# 前の版（po_13_hatsuyuki.py）の「声のかけらのどもり → 全員」「つらら」「吹雪」の流れは使わない
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("99", "hatsuyuki", "ひとひら目の初雪（仮）", "The First Flake", 144, 4, "G", "major", "Kawaii future bass（インスト・30秒）")
S.kit = "jpop"; S.flags = S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
SC = []
def scene(name, n, kind, chs): assert len(chs) == n; SC.append(name); S.scene(name, n, kind, chs)
scene("ひとひら", 2, "intro", ["Gmaj9", "Gmaj9"])
scene("白くなる", 10, "chorus", ["Em9", "Cmaj7#11", "Am9", "D6", "Bm7", "Em9", "Cmaj7#11", "Am9|D7sus4", "Gmaj9", "Gmaj9"])
scene("夜の空", 6, "bridge", ["Ebmaj7", "Fsus4|F", "Gm9", "Ebmaj7#11", "Bbmaj9", "Bbmaj9"])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# 旋律（18小節）。芯 = 付点で同じ音を3回 → 1オクターブ下へ落ちる。句は 5・3・4（サビ）と 3・3（夜の空）
MEL = ["D6:0.75! D6:0.75 D6:0.5 D5:2_",                    # 1 伴奏なし: ひとひらが落ちる
       "R:0.5 C6:1.5 B5:0.5 A5:0.5 B5:1",                  # 2 裏から入って 4度（C）をのばしてから解く
       "E6:0.75! E6:0.75 E6:0.5 E5:2",                      # 3 全員が入る
       "R:0.5 F#5:1.5 G5:0.5 B5:0.5 E6:1",                 # 4 #11 をのばす
       "C6:0.75 B5:0.75 A5:0.5 E6:1.5 R:0.5",              # 5 （ここまで5小節の句）
       "F#6:0.75! F#6:0.75 F#6:0.5 F#5:2",                 # 6
       "R:0.5 E6:1.5 D6:0.5 B5:0.5 D6:1",
       "B5:0.5 G5:0.5 E5:0.5 F#5:0.5 G5:1 R:1",             # 8 （3小節の句）
       "G6:0.75! G6:0.75 G6:0.5 G5:2",                      # 9 山
       "R:0.5 A6:1.5' G6:0.5 D6:0.5 E6:1",                 # 10 いちばん高い A6（曲で1回だけ）
       "D6:0.75 D6:0.75 D6:0.5 D5:1.5 B4:0.5",              # 11 芯にもどる
       "D5:3 R:1",                                          # 12 （4小節の句）
       "Bb4:0.5! G5:1.5 F5:0.5 D5:0.5 Eb5:1",              # 13 夜の空: 低い音から6度跳ぶ
       "C5:0.5! C6:1.5 Bb5:0.5 A5:0.5 F5:1",               # 14 1オクターブ跳ぶ
       "D5:0.5! Bb5:1.5 A5:0.5 G5:0.5 D6:1",               # 15 6度
       "G4:0.5! G5:1.5 A5:0.5 Bb5:0.5 D6:1",               # 16 1オクターブ跳んで #11（A）
       "F5:0.75 F5:0.75 F5:0.5 F4:2",                       # 17 芯がもどって、最後に1オクターブ落ちる
       "R:4"]
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s): assert abs(beats(s) - 4) < 1e-3, (b, s, beats(s)); tr.bar(b, s)
def up(s, k=12): return " ".join(x if x.startswith("R") else _re.sub(r"^([A-G][#b]?)(\d)", lambda m: m[1] + str(int(m[2]) + k // 12), x) for x in s.split())

LEAD = S.track("主役（声のようなリード）", "lead", patch="kfbFormantLead", volume=0.055, pan=0.0, reverb=0.22, fx=[LP(5200), DL(0.75, 0.14, 0.24)])
BOXL = S.track("主役の上のオルゴール（1オクターブ上）", "bell", patch="kfbMusicBox", volume=0.03, pan=0.15, reverb=0.4, fx=[LP(6500)])
STAB = [S.track(f"ノコギリ波のキメ{i + 1}", "pad", patch="kfbSawStab", volume=0.03, pan=(-0.4, 0.4, 0.0)[i], reverb=0.25, fx=[LP(5800)]) for i in range(3)]
POW = [S.track(f"ガラスの和音{i + 1}", "keys", patch="kfbGlassEp", volume=0.05, pan=(-0.4, 0.4, 0.0)[i], reverb=0.3, duck=0.4, fx=[{"type": "filter", "kind": "highpass", "freq": 320, "q": 0.7}, LP(5500)]) for i in range(3)]
SAW = [S.track(f"広いスーパーソウ{i + 1}", "pad", patch="kfbSupersawWide", volume=0.02, pan=(-0.5, 0.5, 0.0)[i], reverb=0.32, duck=0.4, fx=[{"type": "filter", "kind": "highpass", "freq": 320, "q": 0.7}, LP(5000)]) for i in range(3)]
PLK = S.track("矩形波のプラック（16分の連打）", "lead", patch="kfbSquarePluck", volume=0.012, pan=0.3, reverb=0.22, fx=[LP(5600), DL(0.75, 0.22, 0.3)])
CHOP = S.track("声のかけら（チョップ）", "lead", patch="kfbChopAh", volume=0.015, pan=-0.2, reverb=0.28, fx=[LP(5600), DL(0.5, 0.14, 0.22)])
GLK = S.track("グロッケン（雪）", "keys", patch="kfbGlocken", volume=0.036, pan=-0.3, reverb=0.45, fx=[LP(6500), DL(0.75, 0.3, 0.4)])
WCH = S.track("効果音（ウインドチャイム）", "guitar", patch="toysFx", volume=0.04, pan=0.25, reverb=0.35, modulate=False)
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.055, pan=0, duck=0.3)
IMP = S.track("インパクト", "impactHit", volume=0.05, pan=0.0, reverb=0.4)
REV = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)

def chords(tr, b, pat, c): chord_tracks(S, tr, b, pat, c)
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b].split("|")[0], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def broot(ch, lo=31): return low_root(ch, lo)
def arp(b, pat="xxxxxxxxxxxxxxxx", c=79):
    v = sorted(voice(S.chords[b], c, 4)); seq = v + [v[-1] + 12] + v[::-1][:-1]          # 4音で上がって、オクターブ上で折り返す
    it = iter(seq * 8); PLK.bar(b, grid(pat, lambda i: next(it)))
def chop(b):
    v = sorted(voice(S.chords[b], 76, 4)); CHOP.bar(b, f"R:2.5 {N(v[-1])}:0.25' {N(v[-1] - 12)}:0.25' {N(v[-1])}:0.5 R:0.5")   # チョップもオクターブで
def bass(b, kind="glide"):
    r = broot(S.chords[b])
    if kind == "glide": SUB.bar(b, f"{N(r)}:1.5! R:0.5 {N(r + 12)}:0.5' {N(r)}:1.5")         # 1オクターブ上がって戻る（雪が舞って落ちる）
    else: SUB.bar(b, f"{N(r)}:0.75! R:0.25 {N(r)}:0.5 R:0.5 {N(r + 12)}:0.25' {N(r)}:0.75 R:0.25 {N(r)}:0.5 R:0.25")
def icicle(b, top=93, at=0.0):
    """つららが落ちる: 和音の音を、上から2オクターブ一気に32分で落ちる"""
    cp = {x % 12 for x in voice(S.chords[b], 60, 4)}; ns = [m for m in range(top, top - 25, -1) if m % 12 in cp][:9]
    s = (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:0.125" for m in ns[:-1]) + f" {N(ns[-1])}:{4 - at - 0.125 * (len(ns) - 1):g}"
    GLK.bar(b, s)
DR = {"half": ("X.........X.....", "........X.......", "x...x...x...x..."),           # あと乗りのハーフ（スネアは3拍め）
      "halfb": ("X.........X..X..", "........X.....x.", "x.x.x.x.x.x.x.x."),
      "four": ("X...X...X...X...", "....x.......x...", "..x...x...x...x.")}            # 夜の空の前半だけ4つ打ちで押す
def dr(b, kind, crash=False, fill=None):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); ch = S.chords[b]
    if MEL[b] != "R:4": put(LEAD, b, MEL[b])
    if n == "ひとひら":                                   # 伴奏なしで主役の1句だけ（頭のインパクト）。2小節めの終わりにだけ雪のきらめきと逆回し
        if i == 1: GLK.bar(b, "R:2.5 D6:0.25 G6:0.25 B6:0.25 D7:0.75"); REV.bar(b, "R:2 C4:2")
    elif n == "白くなる":                                 # サビ: 全員。あと乗りのハーフ。後半（9小節め〜）は主役に1オクターブ上のオルゴールが重なる
        chords(POW, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 67); held(SAW, b, 67, "?:4")
        bass(b, "glide" if i % 2 == 0 else "pulse")
        dr(b, "half" if i < 6 else "halfb", crash=i in (0, 6), fill="roll" if i in (5, 9) else None)
        if i == 0: held(STAB, b, 67, "?:1! R:3"); IMP.bar(b, "C2:4"); WCH.bar(b, "C#5:4")
        if i == 6: IMP.bar(b, "C2:4")
        if i >= 6: put(BOXL, b, up(MEL[b]))
        if i in (3, 4, 5, 8): arp(b, "xxxxxxxx........" if i == 5 else "x.xxx.xxx.xxx.xx")
        if i in (1, 7): chop(b)
    elif n == "夜の空":                                   # 転調。低い音から跳ぶ。終わりにむけて、ドラム → ベース → 和音の順に抜け、オルゴールだけが残る
        if i < 2: dr(b, "four", crash=i == 0)
        elif i < 3: dr(b, "half")
        if i < 4: bass(b, "glide")
        if i == 4: SUB.bar(b, f"{N(broot(ch))}:4")                       # b5: ベースはここで1つのばして消える（-4.7dB の急な下がりをなくす）
        if i == 4: held(SAW, b, 64, "?:4")
        if i < 5: chords(POW, b, "x.......x.......", 67)
        if i < 3: held(SAW, b, 67, "?:4")
        if i == 0: held(STAB, b, 67, "?:1! R:3"); IMP.bar(b, "C2:4")
        if i in (1, 3): arp(b, "x.x.x.x.x.x.x.x.")
        if i == 2: chop(b)
        if i == 4: put(BOXL, b, up(MEL[b]))
        if i == 5: BOXL.bar(b, "D6:1 C6:0.5 Bb5:0.5 F5:2"); GLK.bar(b, "R:2 D7:2")      # 最後に残るのはオルゴール（D6 は頭の D6 へつながる）

S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass・144・ト長調 → 変ロ長調・30秒（インスタ用）。作り直し版。雪のひとひらが音もなく落ちる（伴奏なしの1句）→ "
          "街じゅうが白くなる（全員・あと乗りのハーフ）→ 夜になり空の色が変わる（転調・低い音から6度と1オクターブ跳ぶ）→ 楽器が1つずつ消えてオルゴールだけが残る。"
          "芯は「付点で同じ音を3回打って、1オクターブ下へ落ちる」。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ひとひら": 2.2, "白くなる": 1.2, "夜の空": 1.4}, swing=0.0, feel="laidback", human=0.25, kick=0.95)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
# ミックスダウン（dB）: b1 を測った。サビ（3〜12小節）: 主役が伴奏の中域より -9.9dB で埋もれる・和音の低中域がベースより +17.8dB でこもる・ベースがドラムより -6.5dB。
#   夜の空（13〜16小節）: 主役 -2.4dB・ベース -3.6dB。→ 和音（ガラスの和音・スーパーソウ）の 320Hz より下を切る、ガラスの和音 -4・スーパーソウ -3、主役 +5、サブベース +3、チョップとプラック -2
# b4: kfb の組の -13.8dB は、音を下げても変わらない（目印の音を拾っている）ので測り違い。主役は鳴っている所でドラムより 14dB 小さい → 主役 +12、測り直して中域 -0.8dB なのでさらに +3 で +15（チョップは半分、プラックは4割のまま）
# b3: 組ごとに見ると、サビでいちばん大きいのはチョップとプラック（-13.8dB・主役は -35dB）。この2つは gainDb が効かないので volume を 4割に
MIXDB = {"主役（": 15, "サブベース": 3, "ガラスの和音": -4, "スーパーソウ": -3, "チョップ": -2, "プラック": -2}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in _js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
