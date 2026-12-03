# EP 01「渡り鳥の夜明け」（仮）Dawn of the Migrating Bird — インスト。壮大な曲・20種類の音源・バイオリンがリード。120・ニ短調 → 夜明けでニ長調。約4分24秒。
# 2026-12-03 人間「20種類の音源を使って壮大なインスト曲を作って。今回はバイオリンをリードに加えて」
#   （2026-11-21 の「オーケストラの楽器はやめる」より、今回の人間の指示を優先。バイオリンだけで、ほかのオーケストラの楽器は使わない）
# 物語: 夜の海を一羽の渡り鳥（バイオリン）が飛ぶ → 群れと出会う → 嵐の前 → 嵐 → 雲の上でひとり → 夜明け前 → 夜明けの大陸（ニ長調）→ 着く。
# この曲だけの音: バイオリンの主題＝渡り鳥。場面ごとに、ひとり → 群れの中 → 嵐の中（速い駆け上がり）→ 雲の上でひとり → 夜明けに全員と、まわりの音が変わる。
# バイオリンは banned-sounds.md 21（2026-10-17）の音作り: 2本重ね（doubleDetune 5セント）・2.8kHz を -2.5dB・ホールの響き・attack 0.35。
# 20の音源: バイオリン・ピアノ・グラスベル・霧のベル・女声の「あー」・母音の合唱・ふくらむスーパーソウ（v2: ワイドなスーパーソウが嵐の場面の点数を下げていたので替えた）・シンセウェーブのパッド・きらめくパッド・シンセブラス
#   ・のこぎりのプラック・グロッケン・サブベース・歪んだ低いベース・逆回転のふくらみ・遷移の効果音・生ドラム（Naked Drums）・大きな打楽器の衝撃（kawaiiFx）・DX ベル・ドリームリード。
# MIDI のチャンネルは15までなので、パートを A（GROUP_A）と B に分けて2回書き出して重ねる（tools/vt3/v3_render_split.sh）。
from kp10_lib import *
import os as _os, random, json as _jj
VOCAL = False
rnd = random.Random(1203)

S = Song("88", "wataridori", "渡り鳥の夜明け（仮）", "Dawn of the Migrating Bird", 120, 4, "D", "minor", "壮大なインスト（バイオリンが主役・20の音源）")
S.kit = "naked"; S.flags = S.flags + " --space hall --space-wet 0.18"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
TM = ["Dm9", "Fmaj7", "C", "Am7", "Bbmaj7", "A7", "Bbmaj9", "A7sus4"]
TJ = ["Dmaj9", "Bm9", "Gmaj9", "A6", "Gmaj7", "F#m7", "Em9", "A7sus4"]
STORM = ["Dm", "Bb", "C", "A7", "Dm", "Gm", "Bb", "A7"]
S.scene("夜の海", 8, "intro", ["Dm9", "Dm9", "Bbmaj7", "Bbmaj7", "Gm9", "Gm9", "A7sus4", "A7sus4"])
S.scene("ひとり", 16, "verse", TM * 2)
S.scene("群れ", 24, "chorus", TM * 3)
S.scene("嵐の前", 8, "pre", ["Gm9", "Gm9", "Bbmaj7", "Bbmaj7", "C", "C", "A7sus4", "A7"])
S.scene("嵐", 24, "drop", STORM * 3)
S.scene("雲の上", 12, "bridge", ["Bbmaj9", "Fmaj7", "Gm9", "Dm9"] * 3)
S.scene("夜明け前", 8, "pre", ["Gmaj7", "A6", "Bm9", "A6", "Gmaj7", "A6", "Bm9", "A7sus4"])
S.scene("夜明け", 24, "chorus", TJ * 3)
S.scene("着く", 8, "outro", ["Dmaj9", "Gmaj9", "Dmaj9", "Gmaj9", "Em9", "A7sus4", "Dmaj9", "Dmaj9"])
D = S.drumkit(); LY = Lyrics(S)
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 主題（この曲のために書いた。8小節）=================
THM = ["D5:1.5 E5:0.5 F5:0.75 G5:0.25 F5:1", "A5:2.5 G5:0.5 F5:0.5 E5:0.5", "E5:0.75 D5:0.25 C5:1 D5:2", "A4:3 R:1",
       "Bb4:0.5 C5:0.5 D5:1.5 F5:0.5 E5:1", "E5:1.5 D5:0.5 C#5:2", "D5:0.75 E5:0.25 F5:0.5 G5:0.5 A5:1 Bb5:1", "A5:4"]
THJ = ["D5:1.5 E5:0.5 F#5:0.75 G5:0.25 F#5:1", "A5:2.5 G5:0.5 F#5:0.5 E5:0.5", "E5:0.75 D5:0.25 C#5:1 D5:2", "A4:3 R:1",
       "B4:0.5 C#5:0.5 D5:1.5 F#5:0.5 E5:1", "E5:1.5 D5:0.5 C#5:2", "D5:0.75 E5:0.25 F#5:0.5 G5:0.5 A5:1 B5:1", "A5:4"]
THJ2 = THJ[:6] + ["D5:0.5 F#5:0.5 A5:1.5 B5:0.5 C#6:1", "D6:4"]                                          # 夜明けの2回め・3回め: 最後に上のレへ
CLOUD = ["R:1 A5:2 G5:1", "F5:3 R:1", "R:2 E5:1 F5:1", "D5:4", "R:1 Bb5:2 A5:1", "G5:3 R:1", "R:1 F5:1 E5:1 C5:1", "D5:4", "R:4", "R:1 D6:3", "C6:2 A5:2", "A5:4"]
ANS = ["R:2 F#6:1 E6:1", "D6:4", "R:2 E6:1 D6:1", "C#6:4", "R:2 D6:1 C#6:1", "B5:4", "R:2 C#6:1 B5:1", "A5:4"]   # ドリームリードの答え
def up8(s, t): return " ".join(x if x.startswith("R") else f"{N(midi(x.split(':')[0]) + t)}:{x.split(':')[1]}" for x in s.split())

# ================= 音源（20）=================
VN = S.track("バイオリン（主旋律・渡り鳥・2本重ね）", "fiddle", patch="violin", volume=0.19, pan=-0.05, reverb=0.5, gainDb=3, bright=-0.15, attack=0.35, release=0.7,
             doubleDetune={"cents": 5, "spread": 0.3}, fx=[{"type": "eq", "low": 2, "mid": -2.5, "midHz": 2800, "high": 0}, {"type": "delay", "beats": 1, "mix": 0.08, "feedback": 0.2}, {"type": "reverb", "mix": 0.22}, {"type": "plate", "mix": 0.12}])
PIA = [S.track(f"ピアノ{i + 1}", "piano", volume=0.06, pan=-0.1, reverb=0.35) for i in range(4)]
GBELL = S.track("グラスベル（遠くの灯）", "lead", patch="kfbOdinGlassybell", volume=0.035, pan=0.3, reverb=0.5, fx=[LP(7000), DL(0.75, 0.2, 0.3)])
EBELL = S.track("霧のベル（分散和音）", "lead", patch="kfbOdinEtherealBells", volume=0.03, pan=-0.3, reverb=0.45, fx=[LP(6500)])
AAH = [S.track(f"女声の「あー」{i + 1}", "pad", patch="kfbOdinFemaleAah", volume=0.03, pan=0, reverb=0.5) for i in range(3)]
CHO = [S.track(f"母音の合唱{i + 1}", "pad", patch="kfbVowelChoir", volume=0.026, pan=0, reverb=0.5) for i in range(3)]
SAW = [S.track(f"ふくらむスーパーソウ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.022, pan=0, reverb=0.25, duck=0.3, fx=[LP(5200)]) for i in range(4)]
SWP = [S.track(f"シンセウェーブのパッド{i + 1}", "pad", patch="kfbOdinSynthwavePad", volume=0.025, pan=0, reverb=0.4, fx=[LP(4000)]) for i in range(3)]
SHP = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.025, pan=0, reverb=0.5, fx=[LP(6000)]) for i in range(3)]
BRS = [S.track(f"シンセブラス{i + 1}", "keys", patch="kfbSynthBrass", volume=0.03, pan=0, reverb=0.3, fx=[LP(4500)]) for i in range(3)]
PLK = S.track("のこぎりのプラック（刻み）", "lead", patch="kfbOdinSawPluck", volume=0.03, pan=0.2, reverb=0.25, fx=[LP(5000), DL(0.75, 0.15, 0.25)])
GLO = S.track("グロッケン（夜明けの粒）", "lead", patch="kfbGlocken", volume=0.025, pan=0.35, reverb=0.45, fx=[LP(7000)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.25)
GRW = S.track("歪んだ低いベース（嵐）", "bass", patch="kfbGrowlBass", volume=0.03, pan=0, fx=[LP(1500)])
REV = S.track("逆回転のふくらみ", "pad", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3)
TRF = S.track("遷移の効果音", "guitar", patch="kfbTransitionFx", volume=0.035, pan=0, reverb=0.3, modulate=False)
IMP = S.track("大きな打楽器の衝撃", "guitar", patch="kawaiiFx", volume=0.045, pan=0, reverb=0.35, modulate=False)
DXB = S.track("DX ベル（雨つぶ）", "lead", patch="kfbDxBell", volume=0.02, pan=-0.35, reverb=0.4, fx=[LP(6500)])
DRM = S.track("ドリームリード（夜明けの答え）", "lead", patch="kfbDreamLead", volume=0.04, pan=0.25, reverb=0.4, fx=[LP(6000), DL(0.75, 0.15, 0.25)])
GROUP_A = ("バイオリン", "ピアノ", "グラスベル", "霧のベル", "のこぎり", "サブベース", "歪んだ", "逆回転", "遷移", "衝撃")   # 1回めに書き出す（＋ドラム）。ほかは2回め

def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def arp16(tr, b, lo, hi, step=1, n=16):                     # 和音の音を16分で上下
    ts = [m for m in range(lo, hi + 1) if m % 12 in {x % 12 for x in voice(S.chords[b], 64, 4)}]
    seq = ts + ts[-2:0:-1]; tr.bar(b, " ".join(f"{N(seq[(q * step) % len(seq)])}:0.25" for q in range(n)))
DMIN = [2, 4, 5, 7, 9, 10, 1]                               # ニ短調（和声的）の音
def run(b, up=True, lo=62, hi=86):                          # 嵐: バイオリンの速い駆け上がり（16分×8 ＋ のばす）
    sc = [m for m in range(lo, hi + 1) if m % 12 in DMIN]; k = rnd.randrange(0, 4); seg = sc[k:k + 9] if up else sc[::-1][k:k + 9]
    if up: VN.bar(b, " ".join(f"{N(m)}:0.25" for m in seg[:8]) + f" {N(seg[8])}:2")
    else: VN.bar(b, f"{N(seg[0])}:0.75 {N(seg[1])}:0.25 " + " ".join(f"{N(m)}:0.25" for m in seg[2:6]) + f" {N(seg[6])}:0.5 {N(seg[7])}:0.5 {N(seg[8])}:1")
def imp(b, at=0.0, key="impact"): IMP.bar(b, (f"R:{at:g} " if at else "") + f"{FXK[key]}:{4 - at:g}")

for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1; ch = S.chords[b]; r = low_root(ch, 26)
    if n == "夜の海":                                       # ピアノ1音と低いパッド、遠くのグラスベル
        PIA[0].bar(b, f"{N(r + 24)}:4") if i % 2 == 0 else None
        chords(SWP, b, "x---------------", 52); SUB.bar(b, f"{N(r)}:4") if i >= 2 else None
        if i in (1, 4, 6): GBELL.bar(b, "R:2 A5:0.5 D6:1.5")
        if i == 6: VN.bar(b, "R:2 A4:2")
        if i == 7: VN.bar(b, "D5:4"); REV.bar(b, "R:0 D4:4")
    elif n == "ひとり":                                     # バイオリンが主題を静かに。霧のベルの分散和音、ピアノの8分
        VN.bar(b, THM[i % 8]); chords(PIA, b, "x.x.x.x.x.x.x.x.", 60, 3) if i >= 4 else chords(PIA, b, "x-------x-------", 58, 3)
        if i % 2 == 1: arp16(EBELL, b, 74, 88, n=8) if False else EBELL.bar(b, "R:2 " + " ".join(f"{N(m)}:0.25" for m in sorted(voice(ch, 80, 4))[:4] * 2))
        SUB.bar(b, f"{N(r)}:4"); chords(SWP, b, "x---------------", 54) if i % 4 == 0 else None
        if i % 4 == 3: GBELL.bar(b, "R:3 A5:1")
    elif n == "群れ":                                       # 女声と合唱が加わる。プラックの刻み・タム
        VN.bar(b, up8(THM[i % 8], 12) if i >= 8 and i < 16 else THM[i % 8])
        chords(AAH, b, "x---------------", 60); chords(CHO, b, "x-------x-------", 55) if i >= 8 else None
        arp16(PLK, b, 62, 81, step=1 + (i % 2)); chords(PIA, b, "x..x..x.x..x..x.", 62, 3)
        SUB.bar(b, f"{N(r)}:4"); chords(SHP, b, "x---------------", 66) if i % 8 == 0 else None
        if i == 0: TRF.bar(b, "C5:2 R:2")
        if i % 8 == 7: REV.bar(b, "R:2 D4:2")
        if i >= 16: DRM.bar(b, ANS[i % 8].replace("F#6", "F6").replace("C#6", "C6").replace("B5", "Bb5"))
    elif n == "嵐の前":                                     # 低い脈と逆回転。バイオリンは同じ音をきざむ
        VN.bar(b, " ".join([f"{N(62 + (i // 2) * 2)}:0.75 {N(62 + (i // 2) * 2)}:0.25"] * 4)); SUB.bar(b, " ".join([f"{N(r)}:0.5"] * 8))
        chords(SWP, b, "x---------------", 54); arp16(PLK, b, 62, 81, n=16) if i >= 4 else None
        if i == 6: REV.bar(b, "D4:4")
        if last: VN.bar(b, " ".join([f"{N(69)}:0.25"] * 12) + " R:1"); TRF.bar(b, "R:2 C4:2")
    elif n == "嵐":                                         # 全部の力: スーパーソウ・ブラス・歪んだベース・衝撃。バイオリンは駆け上がり
        if i % 8 in (0, 1, 2, 3): VN.bar(b, THM[i % 8]) if i % 2 == 0 else run(b, up=(i % 4 == 1))
        else: run(b, up=(i % 2 == 0))
        pump_ = ("x-------x--x----", "x-----x---x-----")[i % 2]; chords(SAW, b, pump_, 62)
        chords(BRS, b, "x..x..x...x.....", 60); GRW.bar(b, f"{N(r + 12)}:0.75 R:0.25 {N(r + 12)}:0.5 R:0.5 {N(r + 12)}:0.75 R:0.25 {N(r + 15)}:0.5 {N(r + 12)}:0.5")
        SUB.bar(b, f"{N(r)}:4"); arp16(PLK, b, 62, 86, step=2)
        if i % 8 == 0: imp(b, 0, "impact"); chords(CHO, b, "x---------------", 57)
        if i % 3 == 1: DXB.bar(b, "R:1 " + " ".join(f"{N(m)}:0.5" for m in (86, 81, 89, 84)) + " R:1")
        if i % 8 == 7: REV.bar(b, "R:2 D4:2")
    elif n == "雲の上":                                     # 全部消えて、バイオリンのソロ・きらめくパッド・DX ベル
        VN.bar(b, CLOUD[i]); chords(SHP, b, "x---------------", 64)
        if i % 2 == 0: DXB.bar(b, f"R:{rnd.choice((1, 2))} {N(rnd.choice([81, 84, 86, 89]))}:1 R:{1 if True else 0}" if False else "R:2 A5:1 R:1")
        if i >= 8: SUB.bar(b, f"{N(r)}:4")
    elif n == "夜明け前":                                   # 立ち上げ（ニ長調へ）。最後の1拍は全員止まる
        VN.bar(b, f"{N(69 + i)}:2 {N(71 + i)}:2" if not last else "A5:1 B5:1 C#6:1 R:1")
        chords(AAH, b, "x---------------" if not last else "x-----------....", 62); arp16(PLK, b, 62, 86, n=16 if not last else 12) if i >= 2 else None
        SUB.bar(b, f"{N(r)}:4" if not last else f"{N(r)}:3 R:1"); chords(BRS, b, "x.......x.......", 60) if i >= 4 and not last else None
        if i == 6: REV.bar(b, "D4:4")
        if last: TRF.bar(b, "C4:3 R:1")
    elif n == "夜明け":                                     # ニ長調。20の音が全部そろう。ドリームリードが答える
        VN.bar(b, (THJ if i < 8 else THJ2)[i % 8]); DRM.bar(b, ANS[i % 8]) if i >= 8 else None
        chords(SAW, b, ("x-------x--x----", "x-----x---x-----")[i % 2], 64); chords(BRS, b, "x-------x.......", 62)
        chords(AAH, b, "x---------------", 64); chords(CHO, b, "x---------------", 57) if i % 2 == 0 else None
        chords(PIA, b, "x.x.x.x.x.x.x.x.", 64, 3); arp16(PLK, b, 62, 86, step=1 + i % 3); SUB.bar(b, f"{N(r)}:4")
        chords(SHP, b, "x---------------", 70) if i % 4 == 0 else None; chords(SWP, b, "x---------------", 52) if i % 4 == 2 else None
        if i % 2 == 1: GLO.bar(b, "R:2 " + " ".join(f"{N(m)}:0.25" for m in sorted(voice(ch, 88, 4))) + " R:1")
        if i % 4 == 3: arp16(EBELL, b, 74, 88, n=16)
        if i % 8 == 5: GBELL.bar(b, "R:2 A5:0.5 D6:1.5"); DXB.bar(b, "R:1 F#6:1 R:2")
        if i == 0: imp(b, 0, "impact"); TRF.bar(b, "C5:2 R:2")
        if i == 16: GRW.bar(b, f"{N(r + 12)}:2 R:2")
    elif n == "着く":                                       # バイオリンだけが残り、最後の音をのばす。グロッケンの粒
        VN.bar(b, ("D5:2 E5:1 F#5:1", "A5:4", "G5:2 F#5:1 E5:1", "D5:4", "E5:2 F#5:1 G5:1", "A5:2 C#5:2", "D5:4", "R:4")[i])
        chords(SHP, b, "x---------------", 66) if i < 7 else None; SUB.bar(b, f"{N(r)}:4") if i < 7 else None
        if i in (1, 3, 6): GLO.bar(b, "R:2 F#6:0.5 A6:1.5")
        if i == 6: GBELL.bar(b, "R:3 D6:1")

# ================= ドラム（Naked Drums）=================
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1
    if n == "ひとり" and i >= 8: D.set(b, "X.......X.......", "................", "x...x...x...x...")
    elif n == "群れ":
        D.set(b, "X..X....X.......", "....x.......X...", "x.x.x.x.x.x.x.x.")
        if i % 8 == 7: D.set(b, "X..X....X.......", "....x...x.x.XXXX", "x.x.x.x.........")
    elif n == "嵐の前":
        D.set(b, "X...X...X...X...", "x.x.x.x.x.x.x.x." if i >= 6 else "....X.......X...", "x.x.x.x.x.x.x.x.")
        if last: D.set(b, "X...X...X...X...", "xxxxxxxxXXXX....", "................")
    elif n == "嵐":
        D.set(b, "X.X...X.X..X....", "....X.......X..x", "x.x.x.x.x.x.x.x.")
        if i % 8 == 7: D.set(b, "X.X...X.X.......", "....X...xxxxXXXX", "x.x.x.x.........")
    elif n == "夜明け前" and i >= 4:
        D.set(b, "X...X...X...X...", "x.x.x.x.x.x.x.x." if i >= 6 else "....X.......X...", "x.x.x.x.x.x.x.x.") if not last else D.set(b, "X...X...X.......", "xxxxXXXX........", "................")
    elif n == "夜明け":
        D.set(b, "X...X...X...X...", "....X.......X...", "x.O.x.O.x.O.x.O." if i % 2 else "x.x.x.x.x.x.x.x.")
        if i % 8 == 7: D.set(b, "X...X...X.......", "....X...x.x.XXXX", "x.x.x.x.........")

S.fade_out = 0
S.desc = ("仮: インスト。壮大な曲・20の音源・バイオリンが主役。120・ニ短調 → 夜明けでニ長調。夜の海を一羽の渡り鳥（バイオリン）が飛び、群れと出会い、嵐を抜け、"
          "雲の上でひとりになり、夜明けの大陸に着く。主題は場面ごとにまわりの音が変わる。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="tight", human=0.3, kick=0.85)
_jj.dump(list(GROUP_A), open(sys.argv[1] + ".groupA", "w"), ensure_ascii=False)                   # 2回に分けて書き出すときの A の組
