# SC 05「日の出まであと2分」（仮）Two Minutes to Sunrise — インスト。2ステップ（UKガラージ）× ピアノ。4分の4・130・ト短調（日が出る所だけト長調）。144小節・約4分26秒。
# 2026-11-30 人間「これらで曲を作って」（楽譜3つ。これは 3つめ: Transcription - ScreenRecording 2026-11-30 05:16・26小節・120 BPM・フラット2つ。
#   Keys RH・Keys LH・Synth Bass・Drums）。3つの楽譜の時刻から「夜明けの3曲」にした（これは 5:16）。テンポは 2ステップに合わせて 120 → 130。
# 楽譜から読みとった素材（人間が作ったもの。この曲の芯）:
#   ・左手: E♭ の連打 → D、G2 の連打 → G3 の16分（E♭ → D → Gm を2小節で）
#   ・右手: F5・B♭4 → F4・A5・B♭5 → F5・G5 → D4・A4・B♭4 の16分の主題（跳ねる）。1小節めの B♭4 の16分の連打
#   ・シンセベース: 付点8分の刻み（3・3・2）。E♭ E♭ E♭ D D ／ G G G
#   ・ドラム: 4つ打ちのキック・ウラの開いたハイハット・ウラに入るゴーストのスネア
# 形: くじ（form_dice.py --skeleton 1605 270 130 → 種 1606）。始まり＝最後のサビの旋律を別の楽器で先に聞かせる／終わり＝フックをくり返しながら消えていく。
#   リズム: くじは tresillo と four だったが、ジャンルを 2ステップにしたので、主は twostep（はね）、静かな場面は break、山は楽譜の4つ打ち。
# 物語: 5時16分。日の出まであと少し。自転車で坂をのぼって、川の土手まで行く。間に合うか。楽譜の B♭ の16分の連打がペダルの音。
#   坂の下で最後のサビの旋律が「短調」で先に聞こえる（まだ暗い）→ こぐ → 坂 → 息切れ（にせの立ち上げ）→ ピアノのソロ → もう一度こぐ →
#   土手が見える → 日が出る（ト長調になり、先に聞いた旋律が明るい形で鳴る）→ 光の町 → フックが遠ざかって消える。
# この曲だけのもの: 最初に短調で聞かせた旋律が、日が出る所だけ長調（G）になって返ってくる。楽譜の主題も、その場面だけ B♭ → B、E♭ → E、F → F# になる。
# 楽器: FM のピアノ（楽譜の右手・左手）・電子ピアノの刻み・矩形波のリード（主旋律）・グロッケン（先に聞かせる旋律）・パッド・ベース＋サブ・ドラム（electro）・効果音。
#   オーケストラの楽器・ギター・歌は使わない。
from kp10_lib import *
from vp25_lib import midi
import os as _os
VOCAL = False

S = Song("68", "hinode", "日の出まであと2分（仮）", "Two Minutes to Sunrise", 130, 4, "G", "minor", "2ステップ（UKガラージ）× ピアノ（インスト）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.12"
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

EB, GM = "Ebmaj7", "Gm9"
scene("坂の下", 6, "intro", ["Cm9", "D7", GM, EB, "Cm9", "D7sus4"])
scene("ペダル", 4, "verse", [EB, GM] * 2)
scene("坂", 16, "verse", [EB, GM, EB, GM, "Cm9", "Bb/D", EB, "D7"] * 2)
scene("向かい風", 12, "pre", ["Cm9", "Bb/D", EB, "F", "Cm9", "Bb/D", "Abmaj7#11", "Abmaj7#11", "Cm9", "Dm7", EB, "D7sus4"])
scene("立ちこぎ", 6, "verse", [EB, GM] * 3)
scene("息切れ", 8, "pre", ["Cm9", "Cm9", "Dm7", "Dm7", EB, EB, "D7sus4", "D7"])
scene("ピアノのソロ", 10, "bridge", [EB, GM] * 4 + ["Cm9", "D7"])
scene("もう一度こぐ", 6, "verse", [EB, GM] * 3)
scene("川の音", 12, "bridge", ["Abmaj7#11", "Bb6", GM, "Cm9"] * 2 + ["Abmaj7#11", "Bb6", "Cm9", "D7sus4"])
scene("土手が見える", 8, "chorus", [EB, "F", "Dm7", GM, "Cm9", "Bb/D", EB, "D7"])
scene("空が白む", 8, "verse", [EB, GM, EB, GM, "Cm9", "Dm7", EB, "D7sus4"])
scene("ラストスパート", 10, "verse", [EB, GM] * 4 + ["Cm9", "D7"])
scene("日の出", 8, "drop", ["Cmaj9", "D6", "Gmaj7", "Em9", "Cmaj9", "D7sus4", "Gmaj7", "Gmaj7"])
scene("光の町", 8, "chorus", ["Cmaj9", "D6", "Bm7", "Em9", "Cmaj9", "D6", "Gmaj7", "Gmaj7"])
scene("フック", 6, "drop", ["Gmaj7", "Em9"] * 3)
scene("遠ざかる", 16, "outro", ["Cmaj9", "D6", "Gmaj7", "Em9"] * 4)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.28
MAJ = {"日の出", "光の町", "フック", "遠ざかる"}

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
PR = [S.track(f"ピアノ（楽譜の右手）{i + 1}", "keys", patch="surgeKeysFmPiano1", volume=0.06, pan=(0.15, 0.25)[i], reverb=0.2, fx=[LP(6500)]) for i in range(2)]
PL = S.track("ピアノ（楽譜の左手）", "keys", patch="surgeKeysFmPiano1", volume=0.065, pan=-0.12, reverb=0.18, fx=[LP(3500)])
CUT = [S.track(f"電子ピアノの刻み{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.04, pan=(-0.25, 0.25, 0)[i], reverb=0.16, duck=0.25, fx=[LP(5600)]) for i in range(3)]
LEAD = S.track("矩形波のリード（主旋律）", "lead", patch="kfbSquareLead", volume=0.06, mono=True, pan=0.04, reverb=0.25, fx=[LP(5200), DL(0.75, 0.14, 0.25)])
GLK = S.track("グロッケン（先に聞かせる旋律）", "lead", patch="kfbGlocken", volume=0.05, pan=-0.2, reverb=0.35, fx=[LP(7000), DL(0.75, 0.22, 0.3)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.028, pan=(-0.35, 0.35, 0)[i], reverb=0.4, fx=[LP(4800)]) for i in range(3)]
BASS = S.track("ベース（四角い波）", "bass", patch="surgeBassWarmSquare", volume=0.06, pan=0, duck=0.15, fx=[LP(1900)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.1, pan=0, duck=0.35)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.04, -0.15, 0.4)])

# ================= 楽譜の右手の主題 =================
def M(d): return {k: [midi(x) for x in v.split("+")] for k, v in d.items()}
MOT = [M({4: "F5", 5: "Bb4", 7: "F4", 8: "A5", 9: "Bb5", 11: "F5", 12: "G5", 14: "D4", 15: "A4"}),     # 楽譜 2 小節め（E♭ → D）
       M({1: "Bb4", 2: "F5", 4: "F4", 5: "F5", 8: "Bb4", 9: "C5", 10: "Bb4", 11: "A4"}),                 # 3 小節め（Gm）
       M({1: "D4", 2: "Bb4", 4: "F4", 8: "Bb4", 10: "F4", 11: "G4"}),                                    # 10 小節め
       M({1: "Bb4", 6: "F4", 9: "C4", 12: "Bb4", 13: "Bb4", 14: "Bb4", 15: "Bb4"})]                     # 11 小節め＋1小節めの B♭ の連打（ペダル）
TOMAJ = {10: 11, 3: 4, 5: 6}                                                     # 日の出: B♭→B・E♭→E・F→F#


def motif(b, k, keep=None, shift=0, maj=False):
    m = MOT[k % 4]; ons = sorted(o for o in m if keep is None or o in keep)
    if not ons: return
    for j, t in enumerate(PR):
        out, pos, any_ = [], 0, False
        for q, o in enumerate(ons):
            nx = ons[q + 1] if q + 1 < len(ons) else 16
            if o > pos: out.append(f"R:{(o - pos) / 4:g}")
            ch = m[o]
            if j < len(ch):
                x = ch[j] + shift
                if maj: x = x - x % 12 + TOMAJ.get(x % 12, x % 12)
                out.append(f"{N(x)}:{min(nx - o, 2) / 4:g}"); any_ = True
                if nx - o > 2: out.append(f"R:{(nx - o - 2) / 4:g}")
            else: out.append(f"R:{(nx - o) / 4:g}")
            pos = nx
        if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
        if any_: t.bar(b, " ".join(out))


def lh(b, k=0):
    """左手: 楽譜の E♭ の形（連打 → 下の音へ）と G の形（G2 の連打 → G3 の16分）"""
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else ch; r = low_root(bn, 38)
    if k % 2 == 0: PL.bar(b, f"{N(r)}:0.5 {N(r)}:0.25 {N(r)}:0.75 {N(r)}:1 {N(r - 1 if ch == EB else r + 7)}:1.5")
    else: PL.bar(b, f"{N(r - 12 if r >= 43 else r)}:0.75 {N(r - 12 if r >= 43 else r)}:0.25 {N(r)}:0.5 {N(r + 12)}:1 {N(r)}:0.25 {N(r)}:0.25 " + " ".join([f"{N(r + 12)}:0.25"] * 4))


# ================= ベース（楽譜の付点8分＝3・3・2）=================
def bl(b, pat):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else ch; r = low_root(bn, 31)
    BASS.bar(b, grid(pat.replace("d", "x"), lambda i: r - 1 if pat[i] == "d" and ch == EB else r))
BA = "x--x--xx--d--d--"; BB = "...x--x--xx--x--"; B2 = "x-----x---x--x--"; BQ = "x-------x-------"
def sub(b, pat="x---------------"): ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else ch; SUB.bar(b, grid(pat, lambda i: low_root(bn, 26)))
def cut(b, pat, center=67): chord_tracks(S, CUT, b, pat, center)
def pad(b, center=63): chord_tracks(S, PAD, b, "x---------------", center)

# ================= ドラム（2ステップ）=================
DR = {
    "two": [dict(k="X.........X..x..", s="....X.......X...", h="..x...x...x...x."), dict(k="X......x..X.....", s="....X..o....X...", h="..xx..x...xx..xO")],
    "break": [dict(k="X.....X...X.....", s="....X..o.o..X..o", h="x.x.x.x.x.x.x.x."), dict(k="X.x...X.....x...", s="....X..o....X.o.", h="x.x.x.xxx.x.x.xO")],
    "score": [dict(k="X...X...X...X...", s="......o.....o...", h="..O...O...O...O."), dict(k="X...X...X...X...", s="......o.....o..x", h="..O...O...O..xO.")],
    "dbl": [dict(k="X.........X..x..", s="....X.......X...", h="xxXxxxXxxxXxxxXx"), dict(k="X......x..X.....", s="....X..o....X.o.", h="xxXxxxXxxxXxxxXO")],
    "ride": [dict(k="X...X...X...X...", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X...X...X..xX...", s="....X.......X.o.", h=NO, c="r.r.r.r.r.r.r.ru")],
    "rim": [dict(k="X.........x.....", s="....o.......o...", h="..x...x...x...x."), dict(k="X.......x.......", s="....o.......o..o", h="..x...x...x..xx.")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c})
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X..x.x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.5!")


# ================= 旋律 =================
PRE = ["G4:0.5 Eb5:1 D5:0.5 Bb4:0.5 C5:0.5 D5:1", "R:0.5 A4:0.5 F#5:1.5 E5:0.5 D5:1", "Bb4:0.5 G5:1 F5:0.5 D5:0.5 Bb4:0.5 A4:1", "Bb4:3 R:1",
       "G4:0.5 Eb5:1 F5:0.5 G5:0.5 Bb5:0.5 G5:1", "R:0.5 D5:0.5 C5:1.5 A4:0.5 D5:1"]
SAKA = ["R:1 G4:1 Bb4:1 D5:1", "F5:3 D5:1", "Eb5:1.5 D5:0.5 Bb4:2", "G4:4", "R:1 C5:1 Eb5:1 G5:1", "F5:3 D5:1", "Eb5:1.5 F5:0.5 G5:2", "F#5:3 R:1",
        "R:1 Bb4:1 D5:1 F5:1", "G5:3 F5:1", "Eb5:1.5 D5:0.5 C5:1 Bb4:1", "D5:4", "R:1 Eb5:1 D5:1 C5:1", "D5:2 Bb4:2", "C5:1.5 D5:0.5 Eb5:1 G5:1", "F#5:2 A5:1 R:1"]
KAZE = ["G5:0.5 F5:0.5 Eb5:0.5 D5:0.5 C5:1 Bb4:1", "D5:2 R:1 F4:1", "G4:0.5 Bb4:0.5 Eb5:0.5 F5:0.5 G5:1 F5:1", "F5:2 R:1 C5:1", "Eb5:0.5 D5:0.5 C5:0.5 Bb4:0.5 G4:1 Bb4:1", "F5:2 R:1 D5:1",
        "C5:0.5 Eb5:0.5 G5:1 D5:2", "Eb5:3 R:1", "G5:0.5 F5:0.5 Eb5:0.5 D5:0.5 Eb5:1 G5:1", "F5:2 R:1 A4:1", "Bb4:0.5 D5:0.5 G5:0.5 F5:0.5 Eb5:1 D5:1", "C5:2 D5:2"]
X4 = ["Bb4:0.25 Bb4:0.25 Bb4:0.25 Bb4:0.25 G5:1 F5:0.5 D5:0.5 Eb5:1", "D5:1.5 Bb4:0.5 G4:2", "Bb4:0.25 Bb4:0.25 Bb4:0.25 Bb4:0.25 Bb5:1 G5:0.5 F5:0.5 G5:1", "F5:1.5 D5:0.5 Bb4:2"]
MID = ["R:2 Bb4:0.25 Bb4:0.25 Bb4:0.25 Bb4:0.25 D5:1", "G5:1.5 F5:0.5 D5:2", "R:2 Bb4:0.25 Bb4:0.25 Bb4:0.25 Bb4:0.25 F5:1", "Bb5:1.5 G5:0.5 F5:2", "R:2 D5:0.25 D5:0.25 D5:0.25 D5:0.25 G5:1", "F5:3 R:1"]
KAWA = ["Eb5:1.5 D5:0.5 C5:1 R:0.5 G4:0.5", "G5:2 F5:1 D5:0.5 Eb5:0.5", "F5:1.5 D5:0.5 Bb4:1 R:0.5 A4:0.5", "Bb4:2 G4:1 R:0.5 Bb4:0.5", "C5:1.5 Eb5:0.5 G5:1 R:0.5 D5:0.5", "F5:2 G5:1 F5:0.5 D5:0.5",
        "Bb4:1.5 A4:0.5 Bb4:1 R:0.5 D5:0.5", "Eb5:2 C5:1 R:0.5 Eb5:0.5", "G5:1.5 F5:0.5 Eb5:1 R:0.5 C5:0.5", "D5:2 F5:1 R:0.5 G5:0.5", "Bb5:1.5 G5:0.5 Eb5:1 D5:1", "C5:2 D5:2"]
DOTE = ["R:0.5 Bb4:0.5 Eb5:0.5 G5:1 F5:0.5 Eb5:1", "F5:2 C5:1 A4:1", "R:0.5 A4:0.5 D5:0.5 F5:1 C5:0.5 D5:1", "Bb4:2 R:1 D5:1", "R:0.5 G4:0.5 C5:0.5 Eb5:1 D5:0.5 C5:1", "D5:2 F5:1 Bb5:1",
        "G5:1 F5:0.5 Eb5:0.5 D5:1 Bb4:1", "A4:2 F#4:1 R:1"]
SHIRA = ["Bb5:1 G5:0.5 F5:0.5 Eb5:1 D5:1", "Bb4:3 R:1", "G5:1 F5:0.5 Eb5:0.5 D5:1 Bb4:1", "G4:3 R:1", "Eb5:1 D5:0.5 C5:0.5 Bb4:1 G4:1", "A4:2 F4:1 R:1", "G5:1 F5:0.5 Eb5:0.5 D5:1 C5:1", "D5:3 R:1"]
LAST = X4 * 2 + ["Eb5:0.5 D5:0.5 C5:1 G4:2", "F#4:1 A4:1 C5:1 D5:1"]
HINO = ["G4:0.5 E5:1 D5:0.5 B4:0.5 C5:0.5 D5:1", "R:0.5 A4:0.5 F#5:1.5 E5:0.5 D5:1", "B4:0.5 G5:1 F#5:0.5 D5:0.5 B4:0.5 A4:1", "B4:3 R:1",
        "G4:0.5 E5:1 F#5:0.5 G5:0.5 A5:0.5 G5:1", "R:0.5 D5:0.5 C5:1.5 D5:0.5 E5:1", "F#5:0.5 D5:1 B4:0.5 A4:0.5 B4:0.5 D5:1", "D5:3 R:1"]
HIKA = ["B4:0.25 B4:0.25 B4:0.25 B4:0.25 G5:1 F#5:0.5 E5:0.5 D5:1", "F#5:1.5 D5:0.5 A4:2", "D5:0.25 D5:0.25 D5:0.25 D5:0.25 B5:1 A5:0.5 F#5:0.5 D5:1", "G5:1.5 F#5:0.5 E5:2",
        "B4:0.25 B4:0.25 B4:0.25 B4:0.25 A5:1 G5:0.5 E5:0.5 D5:1", "F#5:1.5 E5:0.5 D5:2", "B4:1 D5:1 F#5:1 A5:1", "G5:3 R:1"]
TOO = ["R:2 G4:0.5 B4:0.5 E5:1", "F#5:1.5 E5:0.5 D5:2", "R:2 B4:0.5 D5:0.5 G5:1", "F#5:2 E5:1 R:1", "R:2 E5:0.5 G5:0.5 B5:1", "A5:1.5 F#5:0.5 D5:2", "R:2 D5:0.5 F#5:0.5 A5:1", "G5:3 R:1"]
for L_ in (PRE, SAKA, KAZE, X4, MID, KAWA, DOTE, SHIRA, LAST, HINO, HIKA, TOO): assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in L_), L_
def lead(b, s): LEAD.bar(b, s)

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1; maj = n in MAJ
    if n == "坂の下":                                                      # 日の出の旋律を、まだ暗い短調でグロッケンが先に聞かせる。ピアノの和音だけ
        GLK.bar(b, PRE[i]); cut(b, "x-------x-------" if i >= 2 else "x---------------", 63); pad(b, 62)          # v2: v1 は -21 LUFS で小さすぎた → 左手を最初から・和音を2回・ベルのような高い音を足す
        PL.bar(b, f"{N(low_root(S.chords[b], 38))}:2 {N(low_root(S.chords[b], 38) + 7)}:2"); sub(b)
        if i >= 2: motif(b, 3, keep={1, 6, 9})
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("ペダル", "立ちこぎ", "もう一度こぐ", "ラストスパート"):          # こぐ: 楽譜の主題（ペダルの B♭ の連打）と左手・付点8分のベース
        sprint = n == "ラストスパート"
        motif(b, i); lh(b, i); bl(b, BA if i % 2 == 0 else BB); sub(b, "x-------x-------")
        if n == "ペダル": dr(b, "two", i, crash_=i == 0)
        elif n == "立ちこぎ": lead(b, X4[i % 4]); dr(b, "dbl", i, crash_=i == 0, fill="short" if last else None)
        elif n == "もう一度こぐ": lead(b, MID[i]); dr(b, "two", i, crash_=i == 0, fill="short" if last else None)
        else: lead(b, LAST[i]); dr(b, "dbl", i, crash_=i in (0, 4, 8), fill="cresc" if last else "short" if i % 4 == 3 else None); cut(b, ("x..x..x.x..x..x.", "x..x..x...x..x..")[i % 2], 68)
        if i == 0 and n == "ペダル": FXB.add(b, 0, "impact", 2)
        if last and sprint: FXB.add(b, 0, "riser", 4)
    elif n == "坂":                                                        # 坂: 4小節のばす長い句。2ステップ
        lead(b, SAKA[i]); lh(b, i); bl(b, BA if i % 2 == 0 else BB); sub(b, "x-------x-------"); cut(b, "x-----x---x-----" if i % 2 == 0 else "..x---x-----x---", 67)
        dr(b, "two", i, crash_=i in (0, 8), fill="short" if i % 4 == 3 else None)
        if i % 4 == 2: motif(b, 3, keep={12, 13, 14, 15})
        if i >= 8: pad(b, 63)
    elif n == "向かい風":                                                  # 向かい風: ブレイクビート、2小節の句
        lead(b, KAZE[i]); cut(b, ("x..x..x.x..x..x.", "x..x..x...x..x..")[i % 2], 67); bl(b, B2); sub(b, "x-------x-------"); pad(b, 63)
        dr(b, "break", i, crash_=i == 0, fill="cresc" if last else "short" if i % 4 == 3 else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "息切れ":                                                    # にせの立ち上げ: 上がっていって、最後に息が切れて静かになる
        cut(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[min(i // 2, 3)], 64 + i); sub(b)
        bl(b, (BQ, BQ, B2, B2, BA, BA, "x-x-x-x-x-x-x-x-", "x-x-x-x-........")[i])
        if i < 7: D.set(b, "X...X...X...X...", NO if i < 2 else ("....X.......X..." if i < 4 else "x.x.x.x.x.x.x.x." if i < 6 else "xxxxxxxxXXXXXXXX"), "..O...O...O...O." if i < 6 else NO)
        if i == 2: FXB.add(b, 0, "riser", 4)
        if last: FXB.add(b, 0, "down", 2)
    elif n == "ピアノのソロ":                                              # ピアノのソロ: 楽譜の主題を全部・1オクターブ上も。ブレイクビート
        motif(b, i, shift=12 if i >= 4 and i % 2 == 0 else 0); lh(b, i); bl(b, BA if i % 2 == 0 else BB); sub(b, "x-------x-------")
        dr(b, "rim" if i < 2 else "break", i, crash_=i in (2, 8), fill="short" if i % 4 == 3 else "toms" if last else None)
        if i >= 6: pad(b, 63)
    elif n == "川の音":                                                    # 川の音（新しい旋律）: 1拍早く食って入る句。ハイハットは細かく
        lead(b, KAWA[i]); cut(b, "x-----x---x-----", 68); lh(b, i); bl(b, B2); sub(b, "x-------x-------"); pad(b, 63)
        dr(b, "two", i, crash_=i in (0, 8), fill="cresc" if last else "short" if i % 4 == 3 else None)
        if i % 4 == 1: motif(b, 2, keep={1, 2, 4})
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "土手が見える":                                              # 土手が見える（サビ）: 楽譜の4つ打ち、主題と旋律がいっしょに
        lead(b, DOTE[i]); motif(b, i, keep={4, 5, 8, 9, 12} if i % 2 == 0 else {1, 2, 5, 8}); cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 68); lh(b, i)
        bl(b, BA if i % 2 == 0 else BB); sub(b, "X-..X-..X-..X-.."); pad(b, 64)
        dr(b, "score", i, crash_=i in (0, 4), fill="toms" if last else None)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "空が白む":                                                  # 空が白む: 高い所から下りてくる。少し引く
        lead(b, SHIRA[i]); lh(b, i); bl(b, BQ if i < 4 else B2); sub(b, "x-------x-------"); pad(b, 63)
        dr(b, "break", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
        if i % 2 == 1: motif(b, 3, keep={12, 13, 14, 15})
    elif n == "日の出":                                                    # 日が出る: ト長調。最初に短調で聞いた旋律が明るい形で返ってくる
        lead(b, HINO[i]); GLK.bar(b, HINO[i]) if i % 2 == 0 else None; motif(b, i, keep={4, 5, 8, 9, 11, 12}, maj=True); lh(b, i)
        cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 69); bl(b, BA if i % 2 == 0 else BB); sub(b, "X-..X-..X-..X-.."); pad(b, 66)
        dr(b, "ride" if i >= 4 else "score", i, crash_=i in (0, 4), fill="toms" if last else None)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1); FXB.add(b, 0, "subdrop", 2)
        if i == 4: FXB.add(b, 0, "kira", 1)
    elif n == "光の町":                                                    # 光の町: 同じ音の連打から跳ぶ（ペダルの連打が、光の中で）
        lead(b, HIKA[i]); cut(b, "x-----x---x-----" if i % 2 == 0 else "..x---x-----x---", 68); lh(b, i); bl(b, B2); sub(b, "x-------x-------"); pad(b, 65)
        dr(b, "two", i, crash_=i in (0, 4), fill="short" if i % 4 == 3 else None)
        if i % 2 == 1: motif(b, 3, keep={12, 13, 14, 15}, maj=True)
    elif n == "フック":                                                    # 歌なしのフック: 楽譜の主題（長調）を全員で
        motif(b, i, maj=True); motif(b, i + 1, shift=12, keep={1, 4, 8, 11}, maj=True) if i % 2 else None; lh(b, i); cut(b, ("x.xx.x.xx.x.x.xx", "x.x..x.xx.x..x.x")[i % 2], 68)
        bl(b, BA if i % 2 == 0 else BB); sub(b, "X-..X-..X-..X-.."); dr(b, "score", i, crash_=i == 0, fill="short" if last else None)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "遠ざかる":                                                  # 遠ざかる: 小節のまん中から入る句 → 後半は主題のフックだけをくり返して消えていく
        if i < 8: lead(b, TOO[i]); dr(b, "two", i, fill="short" if i % 4 == 3 else None); bl(b, B2); sub(b, "x-------x-------")
        else:
            if i < 12: dr(b, "rim", i)
        motif(b, i, maj=True, keep=None if i < 12 else {4, 5, 8, 9, 12}); lh(b, i); pad(b, 64)
        if i == 15: GLK.bar(b, "R:2 G5:2")
FXB.write()
S.fade_out = 14
S.desc = ("仮: インスト。2ステップ（UKガラージ）× ピアノ（130・ト短調 → 日の出だけト長調・約4分26秒）。人間が作った楽譜（5:16。E♭→D→Gm の左手・付点8分のベース・16分の右手の主題）を素材にした曲。"
          "日の出に間に合うか、自転車で坂をのぼる。最初に短調で聞かせた旋律が、日が出る所で長調になって返ってくる。最後はフックをくり返しながら消えていく。形はくじ（種 1606）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"坂の下": 0.0, "息切れ": 0.5, "日の出": 1.5, "光の町": 1.0, "遠ざかる": 1.0}, swing=0.28, feel="laidback", human=0.35)
