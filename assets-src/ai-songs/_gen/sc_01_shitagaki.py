# SC 01「下書きのまま」（仮）Saved as Draft — インスト。シティポップ × ファンク寄りのエレクトロ。4分の4・105・ロ長調（E と G#m の行き来）。116小節・約4分25秒（最後はだんだん遅く）。
# 2026-11-30 人間「この楽譜から曲作って。これは私が作ったものです。」（楽譜: Transcription - ScreenRecording 2026-11-29・15小節・105 BPM・シャープ5つ。
#   High Synth・Keys（E.Pno 右手・左手）・Synth Bass・Drums）→ 質問の答え: インスト／素材として変化させる／コンセプトとジャンルはおまかせ
# 楽譜から読みとった素材（人間が作ったもの。この曲の芯）:
#   ・右手の主題: F#4+B4 の重ね音 → C#5 → F#5 と A#4 の行き来 → D#4 と A#4+A#5 → F#5 B4 A#4 F#5（16分ではずむ。A# がいつも光る）
#   ・左手: E3・B3（E の小節）と G#2・B3（G#m の小節）。和音は E（A# が入るので E のリディア＝Emaj7#11）と G#m11 を2小節ずつ
#   ・高いシンセ: A#5 の短い刻み（16分の連打・ときどき B5）
#   ・シンセベース: E1 のばす → B0／G#1 のばす → D#2 の16分 → E1 の食い
#   ・ドラム: 16分のハイハット、スネアは 2・5・10・12・15 マス目（くずれた位置）、キックは1拍目と3拍目
# 形: くじ（form_dice.py --skeleton 1053 275 105）。始まり＝シンセのソロから／終わり＝テンポを落として終わる。リズム funk16（はね 0.12・laidback）・静かな場面は bounce。
# 物語: 夜、送れないメッセージを書いては消す。「元気？」と打ちはじめ、思い出があふれ、消して打ち直し、送信ボタンに指をのせて——やめる。
#   それでも好きだった。最後は下書きに保存して、画面を閉じる（テンポが落ちる）。
# この曲だけのもの: 楽譜の A#5 の刻みを「カーソルの点滅」にする。打っている場面では鳴りつづけ、迷う場面（早口2）で止まり、保存した所で1回だけ光って消える。
# 楽器: FM の電子ピアノ（右手・左手）・まるい音のシンセ（主旋律）・点滅の矩形波・パッド（少し）・シンセベース＋サブベース・ドラム（Naked）・効果音。
#   オーケストラの楽器・アコーディオン・バンジョー・ギター・歌は使わない。
from kp10_lib import *
from vp25_lib import midi
import os as _os
VOCAL = False

S = Song("62", "shitagaki", "下書きのまま（仮）", "Saved as Draft", 105, 4, "B", "major", "シティポップ × ファンク・エレクトロ（インスト）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
KB = Key("B", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

E, G = "Emaj7#11", "G#m11"
scene("点滅", 10, "intro", [E, E, G, G] * 2 + [E, "F#7sus4"])
scene("書き出し", 12, "verse", [E, "D#m7", "C#m9", "F#7sus4"] * 3)
scene("フック", 4, "drop", [E, E, G, G])
scene("書きたいこと", 16, "verse", [E, "F#/E", "D#m7", G, "C#m9", "D#m7", E, "F#7sus4"] * 2)
scene("ドロップ1", 8, "drop", [E, E, G, G, "C#m9", "D#m7", E, "F#7sus4"])
scene("消す1", 8, "verse", [G, "F#", E, "D#m7"] * 2)
scene("ほんとうの一行", 8, "chorus", ["C#m9", "Amaj7#11", "F#7sus4", "F#7", "C#m9", "Amaj7#11", G, "D#7"])
scene("迷い", 12, "bridge", [G, G, E, E, "C#m9", "C#m9", "F#7sus4", "F#7sus4", G, G, "Amaj7#11", "F#7sus4"])
scene("送信ボタン", 8, "pre", ["C#m9", "C#m9", "D#m7", "D#m7", E, E, "F#7sus4", "F#7"])
scene("ドロップ2", 8, "drop", [E, E, G, G, "C#m9", "D#m7", E, "D#7"])
scene("やめる", 8, "verse", [G, "F#", E, "D#m7", "C#m9", "D#m7", E, "F#7sus4"])
scene("それでも", 8, "chorus", [E, E, G, G] * 2)
scene("保存", 6, "outro", [E, G, E, G, E, E])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.26
_E = S.sc("保存")[0]
S.tempo = [{"bar": _E + 1 + k, "bpm": v} for k, v in enumerate((101, 96, 90, 82, 72, 62))]
SCL = {11, 1, 3, 4, 6, 8, 10}

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
EPR = [S.track(f"電子ピアノ（右手・主題）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.06, pan=(0.12, 0.22, 0.3)[i], reverb=0.22, fx=[LP(6500)]) for i in range(3)]
EPR2 = [S.track(f"電子ピアノ（右手・こだま）{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.045, pan=(-0.3, -0.22, -0.14)[i], reverb=0.25, fx=[LP(6000), {"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.25}]) for i in range(3)]
EPL = [S.track(f"電子ピアノ（左手）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.065, pan=(-0.12, -0.05)[i], reverb=0.18, fx=[LP(3200)]) for i in range(2)]
LEAD = S.track("まるい音のシンセ（主旋律）", "lead", patch="picoLeadRound", volume=0.075, mono=True, pan=0.0, reverb=0.25, fx=[LP(5600), DL(0.75, 0.14, 0.25)])
BLINK = S.track("カーソルの点滅（矩形波・楽譜の高いシンセ）", "lead", patch="kfbSquarePluck", volume=0.048, pan=0.3, reverb=0.2, fx=[LP(6000), DL(0.75, 0.22, 0.3)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.032, pan=(-0.35, 0.35, 0)[i], reverb=0.4, fx=[LP(5000)]) for i in range(3)]
CUT = [S.track(f"16分で切る和音{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.045, pan=(-0.2, 0.2, 0)[i], reverb=0.15, duck=0.25, fx=[LP(5800)]) for i in range(3)]
BASS = S.track("シンセベース", "bass", patch="surgeBassWarmSquare", volume=0.06, pan=0, fx=[LP(1800)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.11, pan=0)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.04, -0.15, 0.4)])

# ================= 楽譜の主題（人間が書いた音のまま。16分のマス → 和音）=================
def M(d): return {k: [midi(x) for x in v.split("+")] for k, v in d.items()}
MOT = [M({0: "F#4+B4", 1: "C#5", 4: "F#5", 7: "A#4", 8: "F#5", 10: "D#4", 11: "A#4+A#5", 12: "F#5", 13: "B4", 14: "A#4", 15: "F#5"}),            # 楽譜 3・7 小節め（E）
       M({0: "F#4+B4", 1: "F#4+B4+C#5", 3: "B4", 4: "F#5", 5: "B4", 6: "A#4", 7: "F#5", 8: "B4", 10: "D#4", 11: "A#5", 12: "F#5", 13: "B4", 15: "F#5"}),   # 4・8 小節め（E）
       M({0: "F#4+B4", 1: "C#5", 3: "B4", 4: "F#5", 5: "B4", 6: "A#4", 7: "F#5", 8: "B4", 12: "F#5", 14: "A#4", 15: "F#5"}),                       # 5・9 小節め（G#m）
       M({0: "B4", 1: "C#5", 2: "F#4+B4", 4: "C#5", 6: "A#4", 7: "A#5", 8: "B4", 10: "B4", 12: "B4", 13: "B4"})]                                     # 6・10 小節め（G#m）
LHS = {E: ("E3:1 B3:1 B3:2", "E3:1.75 E3:0.75 B3:0.25 D#3:1.25"), G: ("G#2:2.5 B3:0.5 B3:1", "G#3:0.5 G#2:0.75 G#2:0.25 G#2:0.25 G#2:0.25 G#2:0.25 D#3:0.25 D#3:1.5")}


def motif(b, k, tr=EPR, shift=0, keep=None, drop=()):
    """主題の1小節を tr（3本）に書く。shift＝半音で上下、keep＝鳴らすマス（ほかは休み＝間引き）、drop＝鳴らさないマス"""
    m = MOT[k % 4]; ons = sorted(o for o in m if (keep is None or o in keep) and o not in drop)
    for j, t in enumerate(tr):
        out, pos, any_ = [], 0, False
        for q, o in enumerate(ons):
            nx = ons[q + 1] if q + 1 < len(ons) else 16
            if o > pos: out.append(f"R:{(o - pos) / 4:g}")
            ch = m[o]
            if j < len(ch): out.append(f"{N(ch[j] + shift)}:{(nx - o) / 4:g}"); any_ = True
            else: out.append(f"R:{(nx - o) / 4:g}")
            pos = nx
        if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
        if any_: t.bar(b, " ".join(out))


def lh(b, k=0):
    ch = S.chords[b]
    if ch in LHS: EPL[0].bar(b, LHS[ch][k % 2])
    else: r = low_root(ch, 40); v = sorted(voice(ch, 55, 2)); EPL[0].bar(b, f"{N(r)}:1 {N(v[0])}:1 {N(v[1])}:2"); EPL[1].bar(b, f"R:1 {N(v[1])}:1 R:2")


def blink(b, k):
    """カーソルの点滅（楽譜の高いシンセ: A#5 の16分の連打・ときどき B5）"""
    BLINK.bar(b, ("R:3 A#5:0.25 A#5:0.25 A#5:0.25 A#5:0.25", "R:0.5 A#5:0.25 B5:0.75 R:2 R:0.5", "R:0.5 A#5:0.5 R:0.75 A#5:0.25 A#5:0.5 A#5:0.25 A#5:0.25 A#5:0.25 A#5:0.25 R:0.5",
                  "A#5:0.25 R:0.5 A#5:0.25 R:0.75 A#5:0.25 R:2")[k % 4])


def lead(b, s): LEAD.bar(b, KB.mel(s, oct=4))
def epr(b, pat, center=71): chord_tracks(S, EPR2, b, pat, center)
def cut(b, pat, center=70): chord_tracks(S, CUT, b, pat, center)
def pad(b, center=64): chord_tracks(S, PAD, b, "x---------------", center)
def sub(b, pat="x---------------"): r = low_root(S.chords[b], 28); SUB.bar(b, grid(pat, lambda i: r))
def bass(b, pat, steps): walk(S, BASS, b, pat, steps, 28, SCL)
SCORE_B = {E: ("E1:4", "E1:2.5 E1:0.5 B0:1"), G: ("G#1:4", "G#1:2 D#2:0.25 D#2:0.25 D#2:0.5 R:0.75 E1:0.25")}
def sbass(b, k):
    ch = S.chords[b]
    if ch in SCORE_B: BASS.bar(b, SCORE_B[ch][k % 2])
    else: bass(b, "x-----------x---", "0 4")


# ================= ドラム（楽譜の型を土台に）=================
DR = {
    "score": [dict(k="X.......X.....x.", s="..o..x....o.X..x", h="xXxxxXxxxXxxxXxx"), dict(k="X.x.....X.......", s="..o..x....o.X.xx", h="xXxxxXxxxXxxxXxO")],
    "funk": [dict(k="X..x....X.x...x.", s="....X..o.o..X..o", h="x.xxx.xxx.xxx.xO"), dict(k="X......xX.x.....", s="....X..o....X.o.", h="x.xxx.xxx.xxx.xx")],
    "bounce": [dict(k="X.....x...X.....", s="....X..o....X.o.", h="x.X.x.X.x.X.x.X."), dict(k="X.....x...X...x.", s="....X.......X..o", h="x.X.x.X.x.X.x.XO")],
    "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.xO")],
    "four": [dict(k="X...X...X...X...", s="....X.......X...", h="..x...x...x...x."), dict(k="X...X...X...X...", s="....X..o....X...", h="..x...x...x...xO")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": "C" + NO[1:] if crash_ else NO}
    if crash_: bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X.x..x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25 A3:0.25! F3:0.5!")


# ================= 主旋律（まるい音のシンセ。ロ長調: 1＝B4）=================
WR = ["3:0.5 2:0.5 3:0.5 5:1 3:0.5 2:1", "1:1.5 6,:0.5 1:2", "3:0.5 2:0.5 3:0.5 6:1 5:0.5 3:1", "2:1.5 1:0.5 2:2", "5:0.5 3:0.5 5:0.5 1':1 7:0.5 5:1", "6:1.5 5:0.5 3:2",
      "4:0.5 3:0.5 2:0.5 3:1 5:0.5 6:1", "5:3 R:1", "3:0.5 2:0.5 3:0.5 5:1 3:0.5 2:1", "1:1.5 6,:0.5 7,:2", "R:0.5 1:0.5 2:0.5 3:0.5 5:0.5 6:0.5 1':1", "7:2 R:2"]
WT = ["5:0.5 5:0.5 5:0.5 5:0.5 2':1 1':0.5 7:0.5", "6:1 5:0.5 3:0.5 5:2", "3:0.5 3:0.5 3:0.5 3:0.5 1':1 7:0.5 6:0.5", "5:1.5 3:0.5 2:2",
      "5:0.5 5:0.5 5:0.5 5:0.5 3':1 2':0.5 1':0.5", "7:1 6:0.5 5:0.5 6:2", "6:0.5 6:0.5 6:0.5 6:0.5 2':1 1':0.5 6:0.5", "5:3 R:1",
      "1':0.5 1':0.5 1':0.5 1':0.5 3':1 2':0.5 1':0.5", "7:1 5:0.5 3:0.5 5:2", "3:0.5 3:0.5 3:0.5 3:0.5 6:1 5:0.5 3:0.5", "2:1.5 1:0.5 2:2",
      "5:0.5 5:0.5 5:0.5 5:0.5 1':1 2':0.5 3':0.5", "2':1 1':0.5 7:0.5 1':2", "6:0.5 6:0.5 6:0.5 6:0.5 5:1 3:0.5 2:0.5", "5:3 R:1"]
KE1 = ["1':0.25 7:0.25 6:0.25 5:0.25 6:0.5 3:0.5 5:1 R:1", "R:3 3:0.25 5:0.25 6:0.25 1':0.25", "2':0.25 1':0.25 7:0.25 6:0.25 7:0.5 5:0.5 6:1 R:1", "R:3 5:0.25 6:0.25 1':0.25 2':0.25",
       "3':0.25 2':0.25 1':0.25 7:0.25 1':0.5 6:0.5 5:1 R:1", "R:3 2:0.25 3:0.25 5:0.25 6:0.25", "1':0.5 7:0.25 6:0.25 5:0.5 3:0.5 2:1 R:1", "R:4"]
HON = ["3':1.5 2':0.5 1':1 7:1", "6:1.5 5:0.5 3:2", "2':1.5 1':0.5 7:1 6:1", "5:2 4:1 3:1", "3':1.5 2':0.5 1':1 6:1", "7:1.5 6:0.5 5:2", "6:1 5:1 3:1 2:1", "#5:3 R:1"]
MAY = ["R:1 5:1 6:1 7:1", "1':4", "1':2 7:1 6:1", "5:4", "R:1 3:1 5:1 6:1", "5:4", "3:2 2:2", "3:4", "R:1 1':1 7:1 6:1", "5:4", "3:4", "2:2 R:2"]
YAM = ["R:1 3:0.5 5:0.5 6:0.5 5:0.5 3:1", "2:4", "R:1 5:0.5 6:0.5 1':0.5 7:0.5 6:1", "5:4", "R:1 1':0.5 7:0.5 6:0.5 5:0.5 3:1", "2:4", "R:1 3:0.5 5:0.5 6:0.5 7:0.5 1':1", "7:3 R:1"]
SOR = ["3':1 2':0.5 1':0.5 7:1 5:1", "6:1.5 5:0.5 3:2", "3':1 2':0.5 1':0.5 7:0.5 1':0.5 2':1", "1':3 R:1", "5:0.5 6:0.5 1':0.5 2':0.5 3':1 2':1", "1':1.5 7:0.5 6:2", "5:1 3:1 2:1 3:1", "1:3 R:1"]
assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in WR + WT + KE1 + HON + MAY + YAM + SOR)
BF = (("x--x--x-x-x--x-x", "0 0 4 7 6 4 2 0"), ("x-x--x-x--x-x-x-", "0 4 0 2 4 a 0 2"), ("x--x--x-x-----x-", "0 0 4 7 6"), ("x-x---x-x--x--x-", "0 7 6 4 2 4 a"))

# ================= 伴奏 =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "点滅":                                                       # シンセのソロから: カーソルの点滅だけ → 主題（右手）→ 左手・ベース → ドラム
        blink(b, i)
        if i >= 2: motif(b, i - 2); lh(b, i)
        if i >= 4: sbass(b, i)
        if i >= 6: dr(b, "score", i, crash_=i == 6, fill="short" if last else None); pad(b, 63)
        if i == 5: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "書き出し":                                                  # 「元気？」と打ちはじめる。主題は間引いて、主旋律の合間に
        lead(b, WR[i]); motif(b, i, keep={0, 1, 4, 8, 12}); lh(b, i); sub(b, "x-------x-------" if i % 2 else "x---------------")
        if i >= 4: bass(b, *BF[i % 4])
        else: sbass(b, i)
        dr(b, "bounce", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
        if i % 2 == 1: blink(b, i + 1)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "フック":                                                    # 主題を右と左の電子ピアノで交互に（こだま）
        motif(b, i); motif(b, i + 1, tr=EPR2, shift=12, keep={1, 4, 8, 11, 15}); lh(b, i); sbass(b, i); sub(b); pad(b, 64); blink(b, i)
        dr(b, "score", i, crash_=i == 0, fill="toms" if last else None)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "書きたいこと":                                              # 思い出があふれる: 同じ音の連打から跳ぶ旋律。後半は主題がもどる
        lead(b, WT[i]); lh(b, i); sub(b, "x-------x-------"); bass(b, *BF[(i + 1) % 4])
        if i >= 8: motif(b, i, keep={0, 1, 4, 7, 8, 11, 12})
        else: epr(b, "x-----x---x-----" if i % 2 == 0 else "x---x-----x-----", 71)
        dr(b, "funk", i, crash_=i in (0, 8), fill="cresc" if last else "short" if i % 4 == 3 else None)
        if i % 2 == 0: blink(b, i // 2)
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("ドロップ1", "ドロップ2"):                                   # 打つ手が止まらない: 主題を和音で16分に切る、ベースが跳ねる
        two = n == "ドロップ2"
        motif(b, i, shift=12 if two and i >= 4 else 0); cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 70); lh(b, i)
        bass(b, *BF[i % 4]); sub(b, "X-..X-..X-..X-..")
        dr(b, "four" if two and i < 4 else "funk", i, crash_=i in (0, 4), fill="toms" if last else None); blink(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if two and i in (2, 6): FXB.add(b, 0, "kira", 1)
        if last: FXB.add(b, 2, "rev", 2)
    elif n in ("消す1", "やめる"):                                          # 消して打ち直す（16分の速い句・1拍早く食う）／やめる（休みから入ってのばす）
        lead(b, (KE1 if n == "消す1" else YAM)[i]); lh(b, i); epr(b, "x-------..x-----", 70); sub(b, "x---------------"); bass(b, *BF[(i + 2) % 4])
        dr(b, "bounce" if n == "やめる" else "funk", i, crash_=i == 0, fill="short" if last else None)
        if n == "消す1" and i % 2 == 1: FXB.add(b, 2, "glitch", 1)                  # 消す音
        if n == "やめる" and i < 6: blink(b, i)
    elif n == "ほんとうの一行":                                             # 別の和音のサビ: 高い音から下りてくる
        lead(b, HON[i]); epr(b, "x-----x---x-----", 72); lh(b, i); pad(b, 64); sub(b, "x-------x-------"); bass(b, *BF[i % 4])
        dr(b, "funk", i, crash_=i in (0, 4), fill="cresc" if last else None); blink(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "迷い":                                                     # 迷い: 半分のドラム、4小節のばす句。点滅は止まる
        lead(b, MAY[i]); pad(b, 63); lh(b, i); sub(b, "x---------------")
        if i % 4 == 0: motif(b, i, keep={0, 4, 8})
        if i >= 4: dr(b, "half", i, crash_=i == 4, fill="short" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "送信ボタン":                                                # 送信ボタンに指をのせる: 主題の和音がだんだん細かくなる
        cut(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[i // 2], 68 + i); sub(b, "x---------------" if i < 4 else "x---x---x---x---"); bass(b, "x-------x-------" if i < 4 else "x-x-x-x-x-x-x-x-", "0 4 7 4 0 4 7 6")
        D.set(b, "X.......X......." if i < 4 else "X...X...X...X...", NO if i < 2 else ("....X.......X..." if i < 4 else "x.x.x.x.x.x.x.x." if i < 6 else "xxxxxxxxXXXXXXXX"), "x.x.x.x.x.x.x.x." if i < 6 else NO)
        if i == 4: FXB.add(b, 0, "riser", 4)
        if i >= 4: blink(b, 2)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "それでも":                                                  # それでも好きだった: 楽譜の E⇄G#m にもどる。主題と主旋律がいっしょに
        lead(b, SOR[i]); motif(b, i, keep={0, 1, 4, 7, 8, 11, 12, 15}); lh(b, i); sbass(b, i); sub(b, "x-------x-------"); pad(b, 64)
        dr(b, "score", i, crash_=i in (0, 4), fill="short" if last else None); blink(b, i)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1)
    elif n == "保存":                                                     # 下書きに保存して、画面を閉じる: テンポが落ちる。電子ピアノの主題だけ。最後に点滅が1回
        motif(b, i if i < 4 else 0); lh(b, i)
        if i < 3: sub(b, "x---------------"); sbass(b, i)
        if i < 2: D.set(b, "X.........x.....", "........o.......", "x...x...x...x...")
        if i == 4: pad(b, 63)
        if last: BLINK.bar(b, "R:2 A#5:0.5 R:1.5")
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。シティポップ × ファンク・エレクトロ（105・ロ長調・約4分25秒）。人間が作った楽譜（電子ピアノの主題・E と G#m の行き来・A#5 の刻み・くずれたスネアの型）を素材にした曲。"
          "送れないメッセージを書いては消す夜の話。A#5 の刻みがカーソルの点滅になり、最後は保存して、テンポが落ちて終わる。形はくじ（種 1053）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)        # 歌はない（音符を置かないので書き出されない）
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"点滅": 1.0, "迷い": 2.0, "保存": 2.0}, swing=0.12, feel="laidback", human=0.38)
