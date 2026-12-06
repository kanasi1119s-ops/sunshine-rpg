# PO 13「ひとひら目の初雪」（仮）The First Flake — インスト。Kawaii future bass。144・ト長調。18小節・ちょうど30秒（インスタ用）。
# 2026-12-06 人間「30秒のインスタ用のKawaii_future_bassの曲を作って。頭から心掴むようなインパクトを入れて、オクターブがグッと上がり下がりする曲にして欲しいな。メロディは冬ぽさを感じたいな。」
# 物語: 窓の外に今年はじめての雪がひとひら（1拍めで全員＋旋律がいきなり1オクターブ跳ぶ）→ 雪が舞う（オクターブで上がり下がりするフック）
#   → つららが落ちる（全員止まって、グロッケンが2オクターブ一気に落ちる＝この曲だけの音）→ 吹雪（2オクターブの跳躍・16分の連打・刻む和音）
#   → 白い息をひとつ（のばす音だけ）→ 手のひらで溶ける（最後のひと打ちとオルゴール）。最後のオルゴールが頭の「D」へつながり、くり返し再生しても回る。
# PO10（一目ぼれ）とのちがい: PO10 は 160・嬰ヘ短調・頭は「高い音から落ちる」・テープが止まる音。こちらは 144・ト長調・頭は「下から跳ね上がる」・
#   冬らしさは 9th と #11 の澄んだ和音、ベルとオルゴールのオクターブ重ね、ペンタトニック寄りの旋律、つららの音。
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("99", "hatsuyuki", "ひとひら目の初雪（仮）", "The First Flake", 144, 4, "G", "major", "Kawaii future bass（インスト・30秒）")
S.kit = "jpop"; S.flags = S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
# v1 は和音の進み方が「スノードーム・ハイウェイ」（90%）などに近かった → V（D）をやめて、IIIm7・IIm9 と小節のまん中で変わる和音に
HK = ["Gmaj9", "Bm7", "Em9", "Am9|D"]
DROP = ["Cmaj7#11", "Bm7", "Am9", "D6|D7sus4"]
SC = []
def scene(name, n, kind, chs): assert len(chs) == n; SC.append(name); S.scene(name, n, kind, chs)
scene("初雪", 1, "intro", ["Gmaj9"])
scene("舞う", 4, "chorus", HK)
scene("つらら", 1, "break", ["Dsus4"])
scene("吹雪", 8, "chorus", DROP * 2)
scene("白い息", 2, "bridge", ["Cmaj7#11", "Dsus4"])
scene("溶ける", 2, "outro", ["Gmaj9", "Gmaj9"])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# 旋律: どの小節にも1オクターブ（吹雪では2オクターブ）の跳躍。高い所は F#6〜A6 まで（とがらないよう上は丸める）
HOOK = ["D5:0.5! D6:0.5' B5:0.25 A5:0.25 F#5:0.5 R:0.25 A5:0.25 A6:0.75/ F#6:0.25 E6:0.5",            # 下から1オクターブ跳ね上がる
        "D6:1_ R:0.25 C#6:0.25 A5:0.5 F#5:0.5 F#6:0.5' E6:0.25 D6:0.25 A5:0.5",
        "B5:0.5! B4:0.5' D5:0.25 F#5:0.25 B5:0.5 R:0.25 E6:0.25 G6:0.5 F#6:0.5 D6:0.5",              # 上から1オクターブ落ちて、また上がる
        "E6:1.5_ R:0.25 F#6:0.25 E6:0.25 D6:0.25 B5:0.5 A5:1"]                                       # #11（F#）で冬の空気
HOOK2 = ["D4:0.5! D6:0.5' B5:0.25 A5:0.25 F#5:0.5 R:0.25 A4:0.25 A6:0.75/ F#6:0.25 E6:0.5",          # 2オクターブ一気に
         "D6:0.5 D5:0.5' D6:0.5 R:0.25 C#6:0.25 A5:0.5 F#5:0.5 F#6:0.5' A5:0.5",                     # オクターブのジグザグ（舞い上がる雪）
         "B5:0.5! B4:0.5' B5:0.5' R:0.25 E6:0.25 G6:0.5 G5:0.5' F#6:0.5 D6:0.5",
         "E6:0.5 E5:0.5' G5:0.25 B5:0.25 E6:0.5 F#6:1_ R:0.5 D6:0.5"]
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s): assert abs(beats(s) - 4) < 1e-3, (b, s, beats(s)); tr.bar(b, s)
def up(s, k=12): return " ".join(x if x.startswith("R") else _re.sub(r"^([A-G][#b]?)(\d)", lambda m: m[1] + str(int(m[2]) + k // 12), x) for x in s.split())

LEAD = S.track("主役（声のようなリード）", "lead", patch="kfbFormantLead", volume=0.055, pan=0.0, reverb=0.22, fx=[LP(5200), DL(0.75, 0.14, 0.24)])
BOXL = S.track("主役の上のオルゴール（1オクターブ上）", "bell", patch="kfbMusicBox", volume=0.03, pan=0.15, reverb=0.4, fx=[LP(6500)])
STAB = [S.track(f"ノコギリ波のキメ{i + 1}", "pad", patch="kfbSawStab", volume=0.03, pan=(-0.4, 0.4, 0.0)[i], reverb=0.25, fx=[LP(5800)]) for i in range(3)]
POW = [S.track(f"ガラスの和音{i + 1}", "keys", patch="kfbGlassEp", volume=0.05, pan=(-0.4, 0.4, 0.0)[i], reverb=0.3, duck=0.4, fx=[LP(5500)]) for i in range(3)]
SAW = [S.track(f"広いスーパーソウ{i + 1}", "pad", patch="kfbSupersawWide", volume=0.02, pan=(-0.5, 0.5, 0.0)[i], reverb=0.32, duck=0.4, fx=[LP(5000)]) for i in range(3)]
PLK = S.track("矩形波のプラック（16分の連打）", "lead", patch="kfbSquarePluck", volume=0.032, pan=0.3, reverb=0.22, fx=[LP(5600), DL(0.75, 0.22, 0.3)])
CHOP = S.track("声のかけら（チョップ）", "lead", patch="kfbChopAh", volume=0.04, pan=-0.2, reverb=0.28, fx=[LP(5600), DL(0.5, 0.14, 0.22)])
GLK = S.track("グロッケン（雪・つらら）", "keys", patch="kfbGlocken", volume=0.036, pan=-0.3, reverb=0.45, fx=[LP(6500), DL(0.75, 0.3, 0.4)])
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
DR = {"hit": ("X...............", "X...............", NO),
      "sway": ("X.......X.X.....", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "storm": ("X.....X.X.....X.", "....X.......X..x", "xxxxxxxxxxxxxxxx"),
      "half": ("X...............", "........X.......", "x...x...x...x...")}
def dr(b, kind, crash=False, fill=None):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "初雪":                                       # 2026-12-06 人間「始まり方こないだ作った曲と全く同じだから変えて」→ 1拍めの全員の爆発をやめた
        # 新しい始まり方（この曲だけ）: 声のかけらだけが「ア・ア・ア・ア」と16分でどもり（スタッター）、拍ごとに1オクターブずつ跳ねる
        #   D5 ×4 → D6 ×4 → D5・D6 のジグザグ → 4拍めは半拍の無音（息をのむ）と逆回し → 2小節めの頭でフックと全員が入る
        CHOP.bar(b, " ".join(["D5:0.25"] * 4 + ["D6:0.25"] * 4 + ["D5:0.25", "D6:0.25", "D5:0.25", "D6:0.25'"] + ["R:0.5", "A5:0.25'", "R:0.25"]))
        REV.bar(b, "R:2 C4:2"); SUB.bar(b, f"R:3.5 {N(broot(ch))}:0.5")
    elif n == "舞う":                                     # 雪が舞う: フック。下はオクターブで上がり下がりするサブベース
        put(LEAD, b, HOOK[i]); chords(POW, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 67); bass(b, "glide")
        dr(b, "sway", crash=i == 0, fill="roll" if last else None)
        if i == 0: put(BOXL, b, up(HOOK[0])); held(STAB, b, 67, "?:1! R:3"); IMP.bar(b, "C2:4")          # 2小節めの頭で全員が入る
        if i % 2 == 1: chop(b)
        if i == 0: WCH.bar(b, "C#5:4")
        if last: arp(b, "xxxxxxxx........")
    elif n == "つらら":                                   # つららが落ちる: 全員止まり、グロッケンが2オクターブ一気に落ちる。逆回しで吹雪へ
        icicle(b, 93); CHOP.bar(b, "R:2.5 A5:0.25' A6:0.25' D6:0.5 R:0.5"); REV.bar(b, "R:2 C4:2")
    elif n == "吹雪":                                     # 吹雪: 2オクターブの跳躍・16分の連打・刻む和音。後半は旋律にオルゴールが重なる
        line = (HOOK2 if i < 4 else HOOK)[i % 4] if i < 7 else "D6:0.5! D5:0.5' D6:0.5' A5:0.5 B5:0.5 D6:0.5 E6:0.5 F#6:0.5"
        put(LEAD, b, line)
        if i >= 4: put(BOXL, b, up(line) if i != 4 else line)
        held(SAW, b, 67, "?:4" if i % 4 == 0 else "R:0.5 ?:3.5<"); chords(POW, b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2], 67)
        arp(b); bass(b, "pulse")
        if i % 2 == 1: chop(b)
        if i in (0, 4): IMP.bar(b, "C2:4")
        if i == 3: icicle(b, 91, 2.0)
        dr(b, "storm", crash=i in (0, 4), fill="roll" if i in (3, 7) else None)
    elif n == "白い息":                                   # 白い息をひとつ: ビートは半分、のばす音だけ。高い所から1オクターブ下へ
        put(LEAD, b, ("F#6:2< F#5:2", "A5:3 R:1")[i]); held(SAW, b, 64, "?:4"); SUB.bar(b, f"{N(broot(ch))}:4")
        dr(b, "half", fill="roll" if last else None)
        if i == 0: WCH.bar(b, "C#5:4")
        if last: REV.bar(b, "R:2 C4:2")
    elif n == "溶ける":                                   # 手のひらで溶ける: 最初のフックをもう一度 → 最後のひと打ちとオルゴールの D（頭へつながる）
        if not last:
            put(LEAD, b, HOOK[0]); put(BOXL, b, up(HOOK[0])); held(SAW, b, 67, "?:4"); chords(POW, b, "x..x..x.x..x.x..", 67)
            arp(b); bass(b, "glide"); dr(b, "storm", crash=True); IMP.bar(b, "C2:4")
        else:
            put(LEAD, b, "G5:0.5! R:3.5"); held(STAB, b, 67, "?:0.5! R:3.5"); held(POW, b, 67, "?:0.5! R:3.5")
            SUB.bar(b, f"{N(broot(ch))}:0.5! R:3.5"); dr(b, "hit"); D.cym(b, "C2:2")
            BOXL.bar(b, "R:1 B5:0.5 A5:0.5 F#5:0.5 D5:1.5"); GLK.bar(b, "R:1.5 D7:0.25 B6:0.25 G6:0.25 D6:1.75")

S.fade_out = 0
S.desc = ("仮: インスト。Kawaii future bass・144・ト長調・ちょうど30秒（インスタ用）。今年はじめての雪がひとひら → 1拍めで全員、旋律がいきなり1オクターブ跳ね上がる → "
          "オクターブで上がり下がりするフック → つららが落ちる（グロッケンが2オクターブ一気に落ちる）→ 吹雪（2オクターブの跳躍）→ 白い息 → 手のひらで溶ける。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"初雪": 1.6, "舞う": 0.7, "つらら": 1.2, "吹雪": 1.3, "白い息": 1.0, "溶ける": 1.4},
     swing=0.0, feel="tight", human=0.2, kick=0.95)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
# v7: 刻む和音を、一目ぼれ（PO10）と同じポワンから、ガラスのエレピ（冬の澄んだ音）に
# v6: 主役の上に重ねたオルゴールをさらに -3dB（高い所のとがり）
# v5: 主役の音色を矩形波（とがる）から、声のようなリード（kfbFormantLead）に
# v4: v2・v3（上げ下げを大きく）は 7.17・7.15 と下がった。v1（7.34）に戻し、ドラムを低い所が出すぎない jpop のキットに（crocell-punch のキックで低い所 +7.6dB）、
#   主役 +2 と、高い所のベル類 -3 だけにする
# （以下 v1〜v3 の記録）v1 の吹雪（8小節）を測った: ドラム -19.3・ベース -29.3・主役 -38.3・和音 -42。ドラムが強すぎて低い所が +7.6dB 出すぎ、
#   主役と和音が埋もれた。v2（主役 +12・和音 +8・ドラム -5）は 7.17 と下がった → v3 は中間: ドラム -3、主役 +5、和音 +4、サブベース +3、和音（ポワン・スーパーソウ・キメ）+5。高い所が出すぎ（-0.8dB）→ オルゴールの重ねとグロッケン・連打 -3
MIXDB = {"主役（": 2, "オルゴール": -6, "グロッケン": -3, "連打": -3, "ウインドチャイム": -3}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in _js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
