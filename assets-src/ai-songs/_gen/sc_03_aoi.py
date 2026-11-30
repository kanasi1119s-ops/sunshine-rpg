# SC 03「青い時間」（仮）Blue Hour — インスト。フューチャーハウス。4分の4・124・ホ長調。136小節・約4分23秒。
# 2026-11-30 人間「これらで曲を作って」（楽譜3つ。これは 1つめ: Transcription - ScreenRecording 2026-11-30 05:10・17小節・124 BPM・シャープ4つ。
#   Synth RH・Synth LH・Vocal Chop・Synth Bass・Drums）。3つの楽譜の時刻（5:10・5:14・5:16）から「夜明けの3曲」にした（これは 5:10）。
# 楽譜から読みとった素材（人間が作ったもの。この曲の芯）:
#   ・右手: F#4+B4 → B4+D#5 → F#5・F#4（16分ではずむ。B・D#・F# ＝ E の上の B の三和音＝Emaj9 の光）
#   ・ボーカルチョップ: ほとんど B3 の1音だけ（ときどき C#4・D#4）。8分・16分でつぶやく
#   ・シンセベース: E の16分の連打と、5度上の B。後半は G#・F#・D#・B へ動く
#   ・ドラム: 4つ打ちのキック・ウラのオープンハイハット・小節の終わりのスネア1打。前半は16分のハイハットだけ
# 形: くじ（form_dice.py --skeleton 510 270 124）。始まり＝和音を1回鳴らしてすぐ主題／終わり＝新しい旋律を最後に1回だけ歌って終わる。
#   リズム: 主は tresillo（3・3・2）、静かな場面は laid（あと乗りのハーフ）。山の場面は楽譜の4つ打ち。
# 物語: 5時10分。夜通し起きていた部屋の窓が、黒から青に変わっていく。まだだれも起きていない町で、声の切れはしが B の1音だけでつぶやく。
#   青に変わる → 窓をあける → まだ眠れない → もう一度青 → いちばん明るい所 → 冷たい床 → 鳥が鳴く → 朝日のまえ → 光 → 朝。
# この曲だけのもの: ボーカルチョップは、曲のあいだずっと B の1音しか出さない（B はこの曲のどの和音にも入る音）。
#   最後の「朝」で、日がのぼると同時に、チョップが初めて旋律を歌って終わる。
# 楽器: 矩形波のプラック（楽譜の右手）・声のようなリード（チョップ）・夢のようなリード（主旋律）・ノコギリ波の刻み・ガラスの電子ピアノ・
#   スーパーソウ（山だけ）・グロッケン（山だけ）・FM ベース＋サブベース・ドラム（electro）・効果音。オーケストラの楽器・ギター・歌は使わない。
from kp10_lib import *
from vp25_lib import midi
import os as _os
VOCAL = False

S = Song("65", "aoi", "青い時間（仮）", "Blue Hour", 124, 4, "E", "major", "フューチャーハウス（インスト）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.12"
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

E, GM, FM, BD, C7, D6, A11, CM = "Emaj9", "G#m7", "F#m9", "B/D#", "Cmaj7", "D6", "Amaj7#11", "C#m9"
HOOK = [A11, BD, CM, GM, A11, BD, E, E]
scene("黒い窓", 8, "intro", [E, E, GM, GM, E, E, FM, BD])
scene("青に変わる", 8, "chorus", [C7, D6, E, E, C7, D6, "Bsus4", "B"])
scene("冷蔵庫の音", 8, "verse", [E, GM, FM, BD] * 2)
scene("窓をあける", 8, "drop", HOOK)
scene("にせの夜明け", 8, "pre", [FM, FM, GM, GM, A11, A11, "Bsus4", "B"])
scene("まだ眠れない", 10, "verse", [E, E, C7, C7, E, E, C7, C7, FM, BD])
scene("もう一度青", 10, "chorus", [C7, D6, E, CM] * 2 + [A11, "B"])
scene("窓をあける2", 8, "drop", HOOK)
scene("チョップのソロ", 8, "bridge", [E, E, GM, GM] * 2)
scene("冷たい床", 16, "verse", [E, GM, FM, BD] * 4)
scene("鳥", 12, "pre", [CM, GM, A11, E] * 2 + [FM, GM, A11, "B"])
scene("朝日のまえ", 8, "drop", HOOK)
scene("光", 16, "chorus", [E, GM, FM, BD] * 4)
scene("朝", 8, "outro", [E, E, C7, D6, E, E, E, E])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
MOTT = [S.track(f"矩形波のプラック（楽譜の右手）{i + 1}", "keys", patch="kfbSquarePluck", volume=0.05, pan=(0.18, -0.18)[i], reverb=0.22, fx=[LP(6200), DL(0.75, 0.2, 0.3)]) for i in range(2)]
CHOP = S.track("ボーカルチョップ（声のようなリード・B の1音）", "lead", patch="kfbFormantLead", volume=0.07, mono=True, pan=-0.08, reverb=0.28, fx=[LP(5200), DL(0.5, 0.16, 0.28)])
LEAD = S.track("夢のようなリード（主旋律）", "lead", patch="kfbDreamLead", volume=0.07, mono=True, pan=0.05, reverb=0.3, fx=[LP(5800), DL(0.75, 0.14, 0.25)])
STAB = [S.track(f"ノコギリ波の刻み{i + 1}", "keys", patch="kfbSawStab", volume=0.04, pan=(-0.3, 0.3, 0)[i], reverb=0.18, duck=0.3, fx=[LP(5400)]) for i in range(3)]
EP = [S.track(f"ガラスの電子ピアノ{i + 1}", "keys", patch="kfbGlassEp", volume=0.05, pan=(-0.22, 0.22, 0)[i], reverb=0.3, fx=[LP(5000)]) for i in range(3)]
SAW = [S.track(f"スーパーソウ（山だけ）{i + 1}", "pad", patch="kfbSupersawWide", volume=0.028, pan=(-0.45, 0.45, 0)[i], reverb=0.3, duck=0.4, fx=[LP(5600)]) for i in range(3)]
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.03, pan=(-0.35, 0.35)[i], reverb=0.4, fx=[LP(4800)]) for i in range(2)]
GLK = S.track("グロッケン（山だけ）", "lead", patch="kfbGlocken", volume=0.035, pan=0.28, reverb=0.3, fx=[LP(7000), DL(0.75, 0.2, 0.3)])
BASS = S.track("FM ベース", "bass", patch="kfbFmBass", volume=0.06, pan=0, duck=0.2, fx=[LP(2200)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.1, pan=0, duck=0.35)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.04, -0.15, 0.4)])

# ================= 楽譜の右手の主題（人間が書いた音。16分のマス → 音）=================
def M(d): return {k: [midi(x) for x in v.split("+")] for k, v in d.items()}
MOT = [M({6: "F#4+B4", 9: "B4+D#5", 13: "F#5", 14: "F#4"}),                                          # 楽譜 1 小節め
       M({5: "B4", 6: "B4", 8: "F#4+B4", 9: "F#4+B4", 12: "B4"}),                                     # 5 小節め
       M({1: "B4+D#5", 5: "F#5", 6: "F#4", 9: "D#5", 10: "B4", 13: "F#4", 14: "B4"}),                  # 6 小節め
       M({0: "D#5", 2: "F#4+D#5", 5: "F#4", 6: "F#5", 7: "B4", 8: "B4", 10: "F#5", 13: "B4", 15: "B4"})]  # 7 小節め
OKMOT = {E, GM, BD, CM, "B", "Bsus4"}                                       # 主題（B・D#・F#）がぶつからない和音


def motif(b, k, keep=None, shift=0):
    if S.chords[b] not in OKMOT: return
    m = MOT[k % 4]; ons = sorted(o for o in m if keep is None or o in keep)
    if not ons: return
    for j, t in enumerate(MOTT):
        out, pos, any_ = [], 0, False
        for q, o in enumerate(ons):
            nx = ons[q + 1] if q + 1 < len(ons) else 16
            if o > pos: out.append(f"R:{(o - pos) / 4:g}")
            ch = m[o]
            if j < len(ch): out.append(f"{N(ch[j] + shift)}:{min(nx - o, 3) / 4:g}"); any_ = True
            else: out.append(f"R:{min(nx - o, 3) / 4:g}")
            if nx - o > 3: out.append(f"R:{(nx - o - 3) / 4:g}")
            pos = nx
        if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
        if any_: t.bar(b, " ".join(out))


# ================= ボーカルチョップ（B の1音だけ。楽譜の B3 を1オクターブ上で）=================
CHP = ["......x-.x....x.", "..x..xx.....x-xx", "..x.....x-..x.x.", "...x..x-.x...x-x", "x-....x.....x...", "..xx.x....x-..x."]
def chop(b, k, hi=False): CHOP.bar(b, grid(CHP[k % len(CHP)], lambda i: 83 if hi else 71))


# ================= ベース（楽譜の E の連打と 5度上。x＝根音・5＝5度・O＝オクターブ）=================
SB = ["......x5---.xx--", "....xxx-.xx-.5x-", ".x-x---xx---.x--", "x-.xx-.xx-.x5-x."]
HB = ["..x-..x-..x-..x-", "..x-..O-..x-..O-", "..x-..x-..x-.xO-", "x.x-..O-..x-..5-"]
def bl(b, pat, lo=33):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else ch; r = low_root(bn, lo)
    BASS.bar(b, grid(pat, lambda i: r + {"O": 12, "5": 7}.get(pat[i], 0) if pat[i] in "O5" else r))
def bass(b, pat, lo=33):
    p2 = pat.replace("O", "x").replace("5", "x"); ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else ch; r = low_root(bn, lo)
    BASS.bar(b, grid(p2, lambda i: r + {"O": 12, "5": 7}.get(pat[i], 0)))
def sub(b, pat="x---------------"): ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else ch; r = low_root(bn, 28); SUB.bar(b, grid(pat, lambda i: r))
def stab(b, pat, center=70): chord_tracks(S, STAB, b, pat, center)
def ep(b, pat, center=66): chord_tracks(S, EP, b, pat, center)
def saw(b, center=66): chord_tracks(S, SAW, b, "x---------------", center)
def pad(b, center=62): chord_tracks(S, PAD, b, "x---------------", center)


# ================= ドラム =================
DR = {
    "score": [dict(k="X...X...X...X...", s=NO, h="..O...O...O...O."), dict(k="X...X...X...X...", s="...............x", h="..O...O...O...O.")],
    "four": [dict(k="X...X...X...X...", s="....X.......X...", h="x.O.x.O.x.O.x.O."), dict(k="X...X...X...X...", s="....X.......X..o", h="x.O.x.O.x.O.xxO.")],
    "tres": [dict(k="X..X..X...X..x..", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X..X..X...X.....", s="....X.....o.X...", h="x.x.x.x.x.x.x.xO")],
    "laid": [dict(k="X.........X.....", s="........X.......", h="x...x...x...x...", c="r...r...r...r.r."), dict(k="X......x..X.....", s="........X.....o.", h="x...x...x...x.x.", c="r...r...r...r...")],
    "dbl": [dict(k="X...X...X...X...", s="....X.......X...", h="XxxxXxxxXxxxXxxx"), dict(k="X...X...X..xX...", s="....X.......X..o", h="XxxxXxxxXxxxXxxO")],
    "ride": [dict(k="X...X...X...X...", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X...X...X..xX...", s="....X.......X.o.", h=NO, c="r.r.r.r.r.r.r.ru")],
    "rim": [dict(k="X.........x.....", s="....o.......o...", h="..x...x...x...x."), dict(k="X.......x.......", s="....o.......o..o", h="..x...x...x..xx.")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    bar = {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c}
    put_bar(D, b, bar)
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X..x.x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.5!")


# ================= 主旋律（夢のようなリード）=================
AO = ["R:1 B3:0.5 E4:0.5 B4:2", "A4:1.5 F#4:0.5 D5:2", "C#5:1 B4:1 G#4:2", "B4:3 R:1", "R:1 B3:0.5 E4:0.5 G4:2", "F#4:1.5 A4:0.5 B4:2", "E5:2 D#5:1 C#5:1", "D#5:3 R:1"]
RZ = ["G#4:0.5 B4:0.5 R:0.25 C#5:0.25 B4:0.5 G#4:0.5 F#4:0.5 E4:1", "R:0.5 D#4:0.5 F#4:0.5 G#4:1.5 R:1", "A4:0.5 C#5:0.5 R:0.25 E5:0.25 C#5:0.5 B4:0.5 A4:0.5 G#4:1", "R:0.5 F#4:0.5 A4:0.5 B4:1.5 R:1",
      "G#4:0.5 B4:0.5 R:0.25 E5:0.25 D#5:0.5 B4:0.5 G#4:0.5 F#4:1", "R:0.5 B4:0.5 D#5:0.5 F#5:1.5 R:1", "E5:0.5 C#5:0.5 R:0.25 A4:0.25 B4:0.5 C#5:0.5 E5:0.5 F#5:1", "D#5:1.5 C#5:0.5 B4:2"]
MD = ["C#4:0.5 A4:1 G#4:0.5 F#4:0.5 E4:0.5 D#4:1", "R:0.5 D#4:0.5 B4:1.5 A4:0.5 F#4:1", "E4:0.5 C#5:1 B4:0.5 G#4:0.5 E4:0.5 D#4:1", "B4:3 R:1",
      "C#4:0.5 A4:1 B4:0.5 C#5:0.5 E5:0.5 D#5:1", "R:0.5 F#4:0.5 D#5:1.5 C#5:0.5 B4:1", "G#4:0.5 E5:1 D#5:0.5 B4:0.5 C#5:0.5 F#5:1", "E5:3 R:1"]
MD3 = ["C#4:0.5 A4:1 G#4:0.5 F#4:0.5 E4:0.5 D#4:1", "R:0.5 D#4:0.5 B4:1.5 A4:0.5 F#4:1", "E4:0.5 C#5:1 B4:0.5 G#4:0.5 B4:0.5 C#5:1",                 # 3小節の句: 3小節め で切らずに4小節めの頭へ
       "D#5:0.5 E5:1 D#5:0.5 B4:2", "R:1 C#4:0.5 A4:1 B4:0.5 C#5:1", "E5:0.5 D#5:0.5 B4:1 F#5:2", "G#5:1 F#5:0.5 E5:0.5 D#5:1 C#5:1", "E5:3 R:1"]
NE = ["R:0.5 B4:0.25 C#5:0.25 B4:0.5 G#4:0.5 R:2", "R:0.5 B4:0.25 C#5:0.25 E5:0.5 D#5:0.5 R:2", "R:0.5 B4:0.25 C5:0.25 B4:0.5 G4:0.5 R:2", "R:0.5 G4:0.25 A4:0.25 B4:0.5 E5:0.5 R:2",
      "R:0.5 B4:0.25 C#5:0.25 B4:0.5 G#4:0.5 R:0.5 F#4:0.5 E4:1", "R:0.5 E5:0.25 D#5:0.25 B4:0.5 G#4:0.5 R:2", "R:0.5 E5:0.25 D5:0.25 C5:0.5 B4:0.5 R:2", "R:0.5 G4:0.25 B4:0.25 C5:0.5 E5:0.5 R:0.5 D5:0.5 B4:1",
      "R:0.5 A4:0.25 B4:0.25 C#5:0.5 E5:0.5 R:2", "D#5:1 C#5:1 B4:1 R:1"]
AO2 = ["R:0.5 E4:0.5 G4:0.5 B4:1 C5:0.5 B4:1", "A4:2 F#4:1 R:1", "R:0.5 E4:0.5 G#4:0.5 B4:1 C#5:0.5 D#5:1", "E5:2 D#5:1 R:1", "R:0.5 G4:0.5 B4:0.5 E5:1 D5:0.5 C5:1", "B4:2 A4:1 R:1",
       "R:0.5 B4:0.5 C#5:0.5 E5:1 F#5:0.5 G#5:1", "F#5:2 E5:1 R:1", "R:0.5 C#5:0.5 D#5:0.5 E5:1 F#5:0.5 E5:1", "D#5:2 B4:1 R:1"]
YU = ["R:2 B4:0.5 G#4:0.5 F#4:0.5 E4:0.5", "D#4:2 R:2", "R:2 C#5:0.5 A4:0.5 G#4:0.5 F#4:0.5", "F#4:2 R:2", "R:2 E5:0.5 D#5:0.5 B4:0.5 G#4:0.5", "B4:1.5 F#4:0.5 G#4:1 R:1",
      "R:2 A4:0.5 C#5:0.5 E5:0.5 C#5:0.5", "B4:3 R:1", "R:2 G#4:0.5 B4:0.5 C#5:0.5 B4:0.5", "D#5:2 R:2", "R:2 E5:0.5 C#5:0.5 B4:0.5 A4:0.5", "B4:1 A4:1 F#4:2",
      "R:2 B4:0.5 C#5:0.5 E5:0.5 F#5:0.5", "G#5:1.5 F#5:0.5 D#5:2", "R:2 C#5:0.5 E5:0.5 F#5:0.5 A5:0.5", "F#5:3 R:1"]
TORI = ["G#5:1 F#5:0.5 E5:0.5 D#5:1 C#5:1", "B4:2 R:1 F#5:1", "E5:1 D#5:0.5 C#5:0.5 B4:1 A4:1", "G#4:3 R:1", "B5:1 G#5:0.5 F#5:0.5 E5:1 D#5:1", "D#5:2 R:1 G#5:1",
        "F#5:1 E5:0.5 D#5:0.5 C#5:1 B4:1", "B4:3 R:1", "A5:1 G#5:0.5 F#5:0.5 E5:1 C#5:1", "D#5:1 B4:1 F#5:2", "E5:1 D#5:1 C#5:1 B4:1", "D#5:2 F#5:2"]
ASA = ["R:1 B4:0.5 C#5:0.5 E5:1 F#5:1", "G#5:2 F#5:0.5 E5:0.5 C#5:1", "E5:1.5 D5:0.5 C5:1 B4:1", "A4:2 F#4:1 A4:1", "B4:4", "R:1 G#4:0.5 B4:0.5 E5:2", "D#5:4", "E5:2 R:2"]
for L_ in (AO, RZ, MD, MD3, NE, AO2, YU, TORI, ASA): assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in L_), L_
def lead(b, s): LEAD.bar(b, s)
def up12(s): return " ".join(x if x.startswith("R") else f"{N(midi(x.split(':')[0]) + 12)}:{x.split(':')[1]}" for x in s.split())

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "黒い窓":                                                     # 和音を1回 → すぐ楽譜の主題。ベース（楽譜の2小節め〜）→ 16分のハイハット（5小節め〜）→ チョップ
        if i == 0: stab(b, "x---------------", 68); FXB.add(b, 0, "impact", 2)
        motif(b, i if i < 4 else i - 3, keep=None if i >= 2 else {6, 9, 13, 14})
        if i >= 1: bl(b, SB[(i - 1) % 3])
        if i >= 4: dr(b, "rim", i); chop(b, i)
        if i >= 6: pad(b, 62)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("青に変わる", "もう一度青"):                                # 空が青に変わる: 4小節のばす長い句。チョップは B のまま
        two = n == "もう一度青"
        lead(b, (AO2 if two else AO)[i]); pad(b, 62); ep(b, "x-----x---x-----" if i % 2 == 0 else "x---x-----x-----", 66); sub(b, "x-------x-------")
        bass(b, HB[i % 4] if two else "x-------x-----x-")
        dr(b, "tres" if two else "four", i, crash_=i in (0, 4) if two else i == 0, fill="short" if i % 4 == 3 else None)
        if i % 2 == 1: chop(b, i)
        if i == 0: FXB.add(b, 0, "kira", 1)
        if last: FXB.add(b, 0, "riser", 4) if two else FXB.add(b, 2, "rev", 2)
    elif n in ("冷蔵庫の音", "光"):                                        # 倍の速さ（ハイハットが16分）。2小節の句
        lead(b, RZ[i % 8]); bl(b, SB[i % 4]); sub(b, "x-------x-------"); motif(b, i, keep={1, 5, 9, 13} if n == "光" else {0, 6, 9})
        dr(b, "dbl", i, crash_=i % 8 == 0, fill="short" if i % 4 == 3 else None)
        if n == "光": stab(b, ("..x...x...x..x..", "..x...x...x-..x.")[i % 2], 70); pad(b, 62)
        if n == "光" and i >= 8 and i % 2 == 0: GLK.bar(b, up12(RZ[i % 8]))
        if i % 2 == 0: chop(b, i)
        if last: FXB.add(b, 0, "riser", 4) if n == "冷蔵庫の音" else None
    elif n in ("窓をあける", "窓をあける2", "朝日のまえ"):                   # 山: 楽譜の4つ打ち、ノコギリ波の刻み、ウラのベース。低い音から6度跳ぶ旋律
        peak = n == "朝日のまえ"
        lead(b, (MD3 if n == "窓をあける2" else MD)[i]); bass(b, HB[i % 4]); sub(b, "X-..X-..X-..X-..")
        stab(b, ("..x...x...x..x..", "..x..xx...x...x.", "..x...x...x..x..", "x.x...x..xx...x.")[i % 4], 70)
        motif(b, i, keep={0, 1, 2, 5, 6, 9, 10, 13, 14})
        dr(b, "four" if not peak else ("four", "four", "four", "ride")[i % 4], i, crash_=i in (0, 4), fill="toms" if last else None)
        chop(b, i, hi=peak and i % 2 == 1)
        if n != "窓をあける": saw(b, 66)
        if peak and i % 2 == 0: GLK.bar(b, up12(MD[i]))
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if i == 4: FXB.add(b, 0, "kira", 1)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "にせの夜明け":                                              # 上がっていく……と見せて、最後に静かな場面へ落とす
        stab(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[min(i // 2, 3)], 66 + i)
        sub(b, "x---------------"); bass(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "x-x-x-x-x-x-x-x-")[min(i // 2, 3)])
        if i < 7: D.set(b, "X...X...X...X...", NO if i < 2 else ("....X.......X..." if i < 4 else "x.x.x.x.x.x.x.x." if i < 6 else "xxxxxxxxXXXXXXXX"), "..O...O...O...O." if i < 6 else NO)
        chop(b, i + 2)
        if i == 2: FXB.add(b, 0, "riser", 4)
        if i == 6: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 0, "down", 2)                               # 落とす（山に行かない）
    elif n == "まだ眠れない":                                              # 静か: ガラスの電子ピアノと、1小節の短い句をたたみかける
        lead(b, NE[i]); ep(b, "x-------..x-----", 65); pad(b, 61); sub(b)
        if i >= 4: dr(b, "rim", i, fill="short" if last else None)
        if i % 2 == 0: chop(b, i + 1)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "チョップのソロ":                                            # チョップが主役（B だけで、リズムで歌う）。楽譜の主題がこたえる
        chop(b, i); CHOP.bar(b, grid(("x-.xx-.x..x-.xx.", "..x-.xx-..x.x-x.", "x.x..x-.xx..x-..", ".x-x..xx.x-..x-x")[i % 4], lambda k: 71))
        motif(b, i + 1, keep={6, 9, 13, 14} if i % 2 == 0 else None); bl(b, SB[i % 4]); sub(b, "x-------x-------")
        dr(b, "score", i, crash_=i == 0, fill="toms" if last else "short" if i == 3 else None)
        if i >= 4: stab(b, "..x...x...x...x.", 68)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "冷たい床":                                                 # あと乗りのハーフ・ライド。小節のまん中から入る句
        lead(b, YU[i]); ep(b, "x-----x---x-----" if i % 2 == 0 else "x---------x-----", 66); bl(b, ("x-------x-------", "x-------..x-x---")[i % 2]); sub(b, "x-------x-------")
        dr(b, "laid", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
        if i >= 8: pad(b, 62)
        if i % 4 == 1: chop(b, i)
        if i % 4 == 2: motif(b, 0, keep={6, 9, 13})
    elif n == "鳥":                                                      # 鳥が鳴く: 高い所から下りてくる。だんだん厚く
        lead(b, TORI[i]); ep(b, "x-----x---x-----", 67); pad(b, 63); bass(b, HB[i % 4] if i >= 4 else "x-------x-------"); sub(b, "x-------x-------")
        dr(b, "tres" if i < 8 else "four", i, crash_=i in (0, 8), fill="cresc" if last else "short" if i % 4 == 3 else None)
        if i >= 8: stab(b, ("..x...x...x..x..", "..x..xx...x...x.")[i % 2], 69)
        if i % 2 == 1: chop(b, i)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "朝":                                                      # 朝: ドラムが抜け、チョップが初めて旋律を歌って終わる
        CHOP.bar(b, ASA[i]); pad(b, 62); ep(b, "x---------------", 66)
        if i < 4: sub(b); motif(b, i, keep={6, 9, 13, 14})
        if i == 0: FXB.add(b, 0, "kira", 1)
        if last: stab(b, "x---------------", 68)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。フューチャーハウス（124・ホ長調・約4分23秒）。人間が作った楽譜（5:10。右手の B・D#・F# の刻み・B だけのボーカルチョップ・E の16分のベース・4つ打ち）を素材にした曲。"
          "夜通し起きていた部屋の窓が、黒から青に変わっていく。チョップはずっと B の1音だけで、最後の朝に初めて旋律を歌って終わる。形はくじ（種 510）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"黒い窓": 1.5, "まだ眠れない": 1.5, "冷たい床": 1.5, "朝": 2.5}, swing=0.0, feel="tight", human=0.32)
