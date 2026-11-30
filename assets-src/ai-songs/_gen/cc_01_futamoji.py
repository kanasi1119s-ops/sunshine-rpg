# CC 01「たった2文字」（仮）Just Two Letters — インスト。ピアノだけのキュートコア。4分の4・180・ト長調（最後だけ変イ長調）。182小節・約4分。
# 2026-11-30 人間「ピアノのみで明るいキュートコアの曲を180テンポで作って。コンセプトは好きな気持ちを伝えたい。」
# ジャンルの見本: キュートコアは「かわいさ」を過剰なほどに押し出すネットの美学で、音ではハイパーポップやブレイクコアの速く目まぐるしい曲がよく合わせられる。
#   → ピアノだけで: 高い音のきらめき・16分の和音の跳ね・同じ音の細かい連打（目まぐるしさ）・急に止まる所・明るい長調。耳に刺さらないよう高音はやわらかく。
# 形: くじ（form_dice.py --skeleton 2211 250 180 --min-chorus 2 --not-start 静 --not-start 立ち上げ）。始まり＝ドラムだけ → ピアノだけなので「左手の低い心臓の音だけ」にした。
#   終わりは「楽器が抜けて1つだけ残る」が出たが、SC09（ベースだけ残る）と同じなので「最後の一言でスパッと終わる」に人が直した。
#   リズムの取り方: 主＝あと乗りのハーフ（ドロップ・サビ）、Aメロなど＝2ビート（左手のドッ・タン）。
# v2: v1 はドロップ（顔が熱い・もう一回）が −15 LUFS と前後より静かで、強さの山が逆になっていた → 場面の大きさを直した。始まりの心臓の音は大きく
# 物語: 「すき」の2文字を伝えたい一日。心臓がドキドキ → 窓ぎわのあの人 → 顔が熱い → 言うぞ…やっぱり言えない → もう一回！ → す、す、す…（言いよどみ）
#   → 帰り道 → 心の中では言える → 作戦会議 → 手紙を書く・書いては消す → 次の朝 → 今日こそ → 目が合う → 息をのむ → ゆっくり、はっきり
#   → 小さな声で → 大きな声で → 伝わった！（半音上がる）。最後は、言いよどみの連打が一息で言えてスパッと終わる。
# この曲だけのもの: 「す、す、す…」の同じ音の連打（サビ）が言いよどみ。最後の小節で同じ形が途切れずに言えて終わる。
from kp10_lib import *
from vp25_lib import midi
from lm25_lib import transpose
VOCAL = False

S = Song("98", "futamoji", "たった2文字（仮）", "Just Two Letters", 180, 4, "G", "major", "ピアノだけのキュートコア（インスト）")
S.flags = "--piano salamander " + S.flags + " --space room --space-wet 0.12"
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); S.scene(name, n, kind, chs)
CH_SABI = ["Cmaj9", "D7sus4", "Bm7", "Em9", "Am9", "Bbmaj7", "Cmaj9", "D7"]
scene("ドキドキ", 10, "intro", ["Gmaj9", "Gmaj9", "Gmaj9", "B7", "Em9", "Bbmaj7", "Cmaj9", "D7sus4", "Gmaj9", "D7sus4"])
scene("窓ぎわのあの人", 12, "pre", ["Cmaj9", "Bm7", "Am9", "D7sus4", "Cmaj9", "Bm7", "Em9", "A7", "Am9", "Ebmaj7", "D7sus4", "D7"])
scene("顔が熱い", 12, "drop", ["Gmaj9", "Em9", "Cmaj9", "D7sus4"] * 3)
scene("言うぞ", 4, "build", ["Am9", "Bm7", "Cmaj9", "D7sus4"])
scene("やっぱり言えない", 6, "break", ["Ebmaj7", "Ebmaj7", "Cm9", "Cm9", "Gmaj9", "D7sus4"])
scene("もう一回", 12, "drop", ["Em9", "Cmaj9", "Gmaj9", "D7sus4", "Em9", "Cmaj9", "Bbmaj7", "A7", "Em9", "Cmaj9", "Ebmaj7", "D7"])
scene("す、す、す", 8, "chorus", CH_SABI)
scene("帰り道", 12, "break", ["Gmaj9", "F#m7b5", "B7", "Em9", "Cmaj9", "Cm9", "Gmaj9", "Gmaj9", "Am9", "Bm7", "Cmaj9", "D7sus4"])
scene("心の中では言える", 12, "interlude", ["Gmaj9", "Bbmaj7", "Cmaj9", "D7sus4", "Gmaj9", "Bbmaj7", "Cmaj9", "D7sus4", "Gmaj9", "Bbmaj7", "Ebmaj7", "D7"])
scene("作戦会議", 4, "verse", ["Em9", "A7", "Am9", "D7"])
scene("止まる", 2, "bridge", ["Ebmaj7", "D7sus4"])
scene("手紙を書く", 12, "verse", ["Gmaj9", "Bm7", "Cmaj9", "Cm9", "Gmaj9", "E7", "Am9", "D7sus4", "Bm7", "Em9", "Am9", "D7"])
scene("書いては消す", 8, "chorus", CH_SABI)
scene("次の朝", 8, "verse", ["Gmaj9", "Cmaj9", "Gmaj9", "Cmaj9", "Em9", "Am9", "Bbmaj7", "D7sus4"])
scene("今日こそ", 8, "build", ["Am9", "Bm7", "Cmaj9", "D7sus4", "Ebmaj7", "F6", "Gmaj9", "D7sus4"])
scene("目が合う", 8, "verse", ["Gmaj9", "B7", "Em9", "Bbmaj7", "Cmaj9", "Cm9", "Gmaj9", "D7"])
scene("息をのむ", 2, "bridge", ["Bbmaj7", "D7sus4"])
scene("ゆっくり、はっきり", 12, "verse", ["Cmaj9", "Bm7", "Am9", "Gmaj9", "Cmaj9", "Bm7", "Em9", "A7", "Am9", "Bm7", "Cmaj9", "D7sus4"])
scene("小さな声で", 10, "break", ["Em9", "Em9", "Cmaj9", "Cmaj9", "Am9", "D7sus4", "Gmaj9", "B7", "Em9", "D7sus4"])
scene("大きな声で", 8, "verse", ["Cmaj9", "D7sus4", "Bm7", "Em9", "Am9", "Bbmaj7", "Cmaj9", "Eb7sus4"])
scene("伝わった", 12, "chorus", ["Dbmaj9", "Eb7sus4", "Cm7", "Fm9", "Bbm9", "Bmaj7", "Dbmaj9", "Eb7sus4", "Abmaj9", "Cm7", "Dbmaj9", "Abmaj9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}
SCL_G = {7, 9, 11, 0, 2, 4, 6}; SCL_AB = {8, 10, 0, 1, 3, 5, 7}
LY = Lyrics(S); D = S.drumkit(); NO16 = "." * 16

PIANO = lambda v, pn, rv=0.2, br=-0.15, **k: dict(volume=v, pan=pn, reverb=rv, sustain=1.0, bright=br, **k)
PRH = S.track("ピアノ右手（旋律）", "piano", mono=True, **PIANO(0.15, 0.06, 0.2, -0.25))
POCT = S.track("ピアノ右手（旋律の1オクターブ下・重ね）", "piano", mono=True, **PIANO(0.07, 0.14, 0.18, -0.2))
PC = [S.track(f"ピアノ右手（和音の跳ね）{i + 1}", "piano", **PIANO(0.05, (0.2, 0.26, 0.32)[i])) for i in range(3)]
PSTAB = S.track("ピアノ右手（高いオクターブの連打）", "piano", mono=True, **PIANO(0.06, 0.3, 0.24, -0.3))
PSP = S.track("ピアノのきらめき（速い分散和音）", "piano", mono=True, **PIANO(0.05, 0.36, 0.3, -0.3))
PLB = S.track("ピアノ左手（低い音）", "piano", **PIANO(0.09, -0.16, 0.16, -0.1))
PLC = [S.track(f"ピアノ左手（和音のタン）{i + 1}", "piano", **PIANO(0.045, (-0.22, -0.28)[i], 0.16)) for i in range(2)]
PHB = S.track("ピアノ左手（心臓の音）", "piano", **PIANO(0.15, -0.05, 0.14, -0.2))


def chk(L):
    for s in L: assert abs(sum(float(x.split(":")[1].rstrip("!")) for x in s.split()) - 4) < 1e-6, s


def scl(b): return SCL_AB if S.scene_of(b)[0] == "伝わった" else SCL_G
def lo_root(b, lo=36): return low_root(S.chords[b], lo)
def fifth(b, lo=36): r = lo_root(b, lo); return r + 7 if r + 7 <= lo + 14 else r - 5

# ================= ピアノの部品 =================
def heart(b, pat="x.x.............", lo=33):                                  # 心臓の音: 低い根音と5度を短く2つ（ドッ・ドッ）
    PHB.bar(b, grid(pat, lambda i: lo_root(b, lo)))
def twobeat(b, alt=False, chord_pat="....x-......x-.."):                       # 2ビート: 左手 1・3拍に低い音、2・4拍に和音（短く）
    PLB.bar(b, grid("x-------x-------", lambda i: lo_root(b) if (i == 0) != alt else fifth(b)))
    chord_tracks(S, PLC, b, chord_pat, 55, 2)
def laid(b, pat="x-----x---------"):                                          # あと乗りのハーフ: 左手は1拍目と2拍目のウラ。2小節で1つの山
    PLB.bar(b, grid(pat, lambda i: lo_root(b) if i == 0 else lo_root(b) + 12))
def comp(b, pat, center=70): chord_tracks(S, PC, b, pat, center)
def sparkle(b, at=2.0, n=8, down=False):                                      # きらめき: 和音の音を16分で駆け上がる（最後の音は少しのばす）
    tones = sorted({x for o in range(72, 94) for x in [o] if x % 12 in {v % 12 for v in voice(S.chords[b], 60, 4)}})
    seq = tones[:n] if not down else tones[-n:][::-1]
    out = [f"R:{at:g}"] if at > 0 else []
    L_ = (4 - at) / n
    for j, m in enumerate(seq): out.append(f"{N(m)}:{L_ * (1 if j < n - 1 else 1):g}")
    PSP.bar(b, " ".join(out))
RIFF = ["D6 B5 G5 A5", "E6 B5 G5 B5", "E6 C6 G5 C6", "D6 C6 A5 G5"]
def stab(b, k, pat="x..x..x.x..x..x."):                                       # 高いオクターブの連打（ドロップの合いの手）
    ns = RIFF[k % 4].split(); hits = [i for i, c in enumerate(pat) if c == "x"]
    PSTAB.bar(b, grid(pat, lambda i: midi(ns[hits.index(i) % 4])))
def stutter(b, note, pat="xxxx.x..xxxx.x.."):                                 # 同じ音の細かい連打（目まぐるしさ・言いよどみ）
    PSTAB.bar(b, grid(pat, lambda i: midi(note)))


def mel(b, s, octave=False):
    if S.scene_of(b)[0] == "伝わった": s = transpose(s, 1)
    PRH.bar(b, s)
    if octave: POCT.bar(b, " ".join(t if t.startswith("R") else N(midi(t.split(":")[0]) - 12) + ":" + t.split(":")[1] for t in s.split()))


# ================= 旋律（ト長調で書く。「伝わった」は半音上げる）=================
M = {
 "ドキドキ": [None, None, "B5:0.5 R:0.25 A5:0.25 G5:0.5 D5:0.5 R:2", "D#5:0.5 R:0.25 F#5:0.25 A5:0.5 B5:0.5 R:2", "G5:0.5 R:0.25 F#5:0.25 E5:0.5 B4:0.5 R:2",
              "D5:0.5 R:0.25 F5:0.25 A5:0.5 Bb5:0.5 R:2", "E5:0.25 G5:0.25 B5:0.5 R:0.5 D6:0.5 B5:0.5 G5:0.5 R:1", "C6:0.25 A5:0.25 G5:0.5 R:0.5 A5:0.5 C6:0.5 D6:0.5 R:1",
              "B5:0.5 A5:0.5 B5:0.5 D6:0.5 R:0.5 B5:0.5 A5:1", "G5:0.5 R:0.5 A5:0.5 R:0.5 C6:0.5 R:0.5 D6:1"],
 "窓ぎわのあの人": ["E6:1 D6:0.5 B5:0.5 G5:1 E5:1", "F#5:0.5 A5:0.5 D6:1.5 B5:0.5 R:1", "C6:1 B5:0.5 A5:0.5 E5:1 C5:1", "D5:0.5 G5:0.5 A5:0.5 C6:0.5 D6:2",
              "D6:1 B5:0.5 G5:0.5 E5:0.5 D5:0.5 B4:1", "R:0.5 D5:0.5 F#5:0.5 A5:0.5 B5:2", "B5:0.75 A5:0.25 G5:0.5 F#5:0.5 E5:1 R:1", "C#6:1.5 A5:0.5 G5:1 E5:1",
              "C6:1 B5:0.5 A5:0.5 G5:1 E5:1", "G5:1.5 Bb5:0.5 D6:2", "C6:1 A5:1 G5:1 D5:1", "F#5:0.5 A5:0.5 C6:0.5 R:0.5 D6:0.5 R:1.5"],
 "言うぞ": ["D5:0.5 E5:0.5 F#5:0.5 G5:0.5 A5:0.5 B5:0.5 C6:0.5 D6:0.5", "C6:1 D6:1 E6:2", "E6:0.5 R:1.5 B5:0.5 R:1.5", "G5:0.5 R:3.5"],
 "やっぱり言えない": ["G5:1.5 F5:0.5 D5:2", "Bb4:1 C5:1 D5:2", "Eb5:1.5 D5:0.5 C5:2", "G4:2 R:2", "B4:1 D5:1 A5:2", "G5:2 R:2"],
 "す、す、す": ["E5:0.5 E5:0.5 E5:0.5 R:0.5 E5:0.25 E5:0.25 C6:1.5", "B5:0.5 A5:0.5 G5:1 A5:2", "D5:0.5 D5:0.5 D5:0.5 R:0.5 D5:0.25 D5:0.25 B5:1.5", "A5:0.5 G5:0.5 F#5:1 G5:2",
              "C5:0.5 C5:0.5 C5:0.5 R:0.5 C5:0.25 C5:0.25 A5:1.5", "A5:0.5 Bb5:0.5 D6:1 C6:1 Bb5:1", "G5:0.5 G5:0.5 G5:0.5 R:0.5 E6:2", "D6:0.5 C6:0.5 A5:0.5 F#5:0.5 D6:1 R:1"],
 "帰り道": ["D6:2 B5:1 A5:1", "C6:2 A5:1 E5:1", "F#5:1 A5:1 D#5:2", "G5:2 F#5:1 E5:1", "E5:3 R:1", "Eb5:3 R:1", "D5:2 B4:2", "R:4",
              "C6:1.5 B5:0.5 A5:2", "A5:1.5 F#5:0.5 D5:2", "G5:1.5 E5:0.5 B4:2", "C5:1 D5:1 G5:2"],
 "心の中では言える": ["D5:0.5 G5:0.5 B5:0.5 A5:0.5 R:0.5 G5:0.5 D5:1", "F5:0.5 Bb5:0.5 D6:0.5 C6:0.5 R:0.5 Bb5:0.5 F5:1",
              "E5:0.5 G5:0.5 B5:0.5 D6:0.5 R:0.5 B5:0.5 G5:0.5 E5:0.5", "C6:0.75 B5:0.25 A5:0.5 G5:0.5 A5:2"] * 2
              + ["D5:0.5 G5:0.5 B5:0.5 A5:0.5 R:0.5 G5:0.5 D5:1", "F5:0.5 Bb5:0.5 D6:0.5 C6:0.5 R:0.5 Bb5:0.5 F5:1",
                 "G5:0.5 Bb5:0.5 D6:0.5 R:0.5 Bb5:0.5 G5:0.5 Eb5:1", "F#5:0.5 A5:0.5 C6:0.5 D6:0.5 R:2"],
 "作戦会議": ["G5:0.5 R:0.5 B5:0.5 R:0.5 E5:0.25 F#5:0.25 G5:0.5 R:1", "A5:0.5 R:0.5 C#6:0.5 R:0.5 E5:0.25 G5:0.25 A5:0.5 R:1",
              "C6:0.5 R:0.5 E6:0.5 R:0.5 G5:0.25 B5:0.25 C6:0.5 R:1", "D6:0.5 C6:0.5 A5:0.5 F#5:0.5 D5:0.5 R:1.5"],
 "止まる": ["G5:4", "R:4"],
 "手紙を書く": ["B4:1 D5:1 G5:1.5 A5:0.5", "B5:2 R:2", "E5:1 G5:1 B5:1.5 C6:0.5", "Bb5:2 R:2", "D6:1 B5:1 A5:1 G5:1", "G#5:2 R:2",
              "A5:1 C6:1 E6:1.5 D6:0.5", "C6:2 R:2", "D5:1 F#5:1 A5:1.5 B5:0.5", "G5:2 F#5:1 E5:1", "C6:1 B5:1 A5:1 G5:1", "F#5:2 A5:1 R:1"],
 "書いては消す": ["E5:0.5 E5:0.5 G5:0.5 B5:0.5 E6:2", "D6:1 C6:1 A5:1 G5:1", "F#5:2 R:2", "B5:0.5 B5:0.5 D6:0.5 F#5:0.5 G5:2", "C6:1 B5:0.5 A5:0.5 G5:1 E5:1",
              "F5:1 A5:1 D6:2", "E6:0.5 D6:0.5 B5:0.5 G5:0.5 E5:0.5 G5:0.5 B5:1", "A5:2 R:2"],
 "次の朝": ["R:2 D5:0.5 G5:0.5 A5:0.5 B5:0.5", "C6:1 B5:0.5 G5:0.5 E5:2", "R:2 B4:0.5 D5:0.5 G5:0.5 B5:0.5", "D6:1 E6:1 B5:2",
              "R:2 G5:0.5 F#5:0.5 E5:0.5 B5:0.5", "A5:2 G5:1 E5:1", "R:2 D5:0.5 F5:0.5 A5:0.5 Bb5:0.5", "A5:3 R:1"],
 "今日こそ": ["E5:0.5 G5:0.5 A5:0.5 C6:0.5 R:2", "F#5:0.5 A5:0.5 B5:0.5 D6:0.5 R:2", "G5:0.5 B5:0.5 C6:0.5 E6:0.5 R:2",
              "A5:0.25 C6:0.25 D6:0.5 A5:0.25 C6:0.25 D6:0.5 A5:0.25 C6:0.25 D6:0.5 E6:1", "G5:0.5 Bb5:0.5 D6:0.5 R:2.5", "A5:0.5 C6:0.5 D6:0.5 R:2.5", "B5:4", "R:4"],
 "目が合う": ["R:3 D5:1", "F#5:1.5 A5:0.5 B5:1.5 R:0.5", "R:3 B4:1", "D5:1.5 F5:0.5 A5:1.5 G5:0.5", "E5:1 R:2 G5:1", "Bb5:1.5 G5:0.5 Eb5:1.5 D5:0.5", "B4:1 R:2 A5:1", "F#5:2 R:2"],
 "息をのむ": ["D6:4", "R:4"],
 "ゆっくり、はっきり": ["E5:1 G5:1 B5:1 D6:1", "D6:4", "C6:4", "B5:2 R:2", "E5:1 G5:1 C6:1 E6:1", "D6:4", "B5:4", "C#6:2 R:2",
              "A5:1 C6:1 E6:1 D6:1", "D6:4", "B5:4", "A5:2 R:2"],
 "小さな声で": ["R:1 E4:0.5 C5:1.5 B4:1", "R:1 G4:0.5 E5:1.5 D5:1", "R:1 E4:0.5 D5:1.5 B4:1", "G4:2 R:2", "R:1 A4:0.5 G5:1.5 E5:1", "C5:2 R:2",
              "R:1 B4:0.5 A5:1.5 F#5:1", "D#5:2 R:2", "R:1 E4:0.5 D5:0.5 E5:0.5 G5:0.5 B5:1", "A5:2 R:2"],
 "大きな声で": ["R:1 E5:0.5 G5:0.5 C6:2", "R:1 D5:0.5 G5:0.5 A5:2", "R:1 F#5:0.5 A5:0.5 D6:2", "R:1 G5:0.5 B5:0.5 E6:2", "R:1 C6:0.5 B5:0.5 A5:2",
              "R:1 D6:0.5 C6:0.5 A5:2", "R:1 G5:0.5 B5:0.5 D6:2", "R:0.5 Ab5:0.5 Bb5:0.5 Db6:0.5 Eb6:2"],
 "伝わった": ["E5:0.5 G5:0.5 C6:3", "D6:4", "F#5:0.5 A5:0.5 D6:3", "B5:4", "C6:0.5 E6:0.5 D6:3", "D6:4", "E6:2 D6:1 B5:1", "C6:2 D6:2",
              "G5:0.5 B5:0.5 D6:3", "D6:2 B5:2", "E5:0.5 E5:0.5 C6:0.5 R:0.5 E6:2", "G5:0.25 D6:0.25 G6:0.5 R:3"],
}
for k_, L_ in M.items(): chk([x for x in L_ if x])
# 「大きな声で」の最後の小節は、もう変イ長調の音で書いてある（Eb7sus4）。「伝わった」はト長調で書いて半音上げる

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1; m = M.get(n)
    if m and m[i]: mel(b, m[i], octave=n in ("す、す、す", "書いては消す", "伝わった", "大きな声で"))
    if n == "ドキドキ":                                    # 心臓の音だけで始まる → 短い句がたたみかける。左手は2ビートへ
        heart(b, "x.x.............")
        if i >= 2: twobeat(b, i % 2 == 1)
        if i >= 6: comp(b, "..x-..x-..x-..x-", 70)
        if last: sparkle(b, 2.0)
    elif n == "窓ぎわのあの人":                            # 高い所から下りる。右手の和音が跳ねる
        laid(b); comp(b, ("x-.x-.x-..x-.x-.", "..x-..x-x-..x-..")[i % 2], 68)
        if i in (3, 7): sparkle(b, 2.0)
        if last: stutter(b, "D6", "........xxxx.x.x")
    elif n == "顔が熱い":                                  # 旋律なし。16分の和音の跳ねとオクターブの連打
        laid(b, "x-----x-----x---"); comp(b, "x.xx.x.x.xx.x.x.", 74); stab(b, i)
        if i % 4 == 3: sparkle(b, 2.0, 8)
    elif n == "言うぞ":                                    # 上がっていくのに、最後は静かに落ちる
        if i < 2: comp(b, "x-x-x-x-x-x-x-x-", 66 + 2 * i); laid(b, "x-x-x-x-x-x-x-x-")
        else: comp(b, "x---------------", 64)
        if i == 3: heart(b, "x.x.............")
    elif n == "やっぱり言えない":                          # ぽつぽつ。左手は長い音だけ
        PLB.bar(b, grid("x---------------", lambda _: lo_root(b))); comp(b, "....x-----------", 64)
        if last: sparkle(b, 2.0, 8)
    elif n == "もう一回":                                  # 同じ音がつっかえるように連打（目まぐるしい）
        laid(b, "x-----x---x-----"); comp(b, ("x.xx.x.x.xx.x.x.", ".xx.x.xx.x.xx.x.")[i % 2], 74)
        stutter(b, ("D6", "E6", "D6", "C6")[i % 4], ("xxxx.x..xxxx.x..", "xx.xxx..x.xxxx..", "xxxx.x.x..xx.x..", "x.xxxx..xxxx..x.")[i % 4])
        if last: sparkle(b, 2.0, 8)
    elif n in ("す、す、す", "書いては消す"):              # サビ。旋律を1オクターブ下でも重ねる。右手はウラで跳ねる
        laid(b, "x-----x---x-----" if n == "す、す、す" else "x--x--x---x-----"); comp(b, ("..x-..x-..x-.xx-", "x-.x-.x-..x-..x-")[i % 2], 70)
        if i in (3, 7): sparkle(b, 2.0)
    elif n == "帰り道":                                    # 音を少なく。左手は長い音、右手はたまに
        PLB.bar(b, grid("x-------x-------" if i % 2 == 0 else "x---------------", lambda j: lo_root(b) if j == 0 else fifth(b)))
        if i % 2 == 0: comp(b, "x---------------", 64)
        if i == 7: sparkle(b, 0, 16)
    elif n == "心の中では言える":                          # オルゴールのような高い旋律＋1つ上のオクターブの連打（少し）
        twobeat(b, i % 2 == 1, "....x-.x....x-.x"); stab(b, i, "x.......x.......")
        if i % 4 == 3: sparkle(b, 2.0)
    elif n == "作戦会議":
        twobeat(b, i % 2 == 1); comp(b, "..x-..x-..x-..x-", 70)
    elif n in ("止まる", "息をのむ"):                      # 止まる。和音の響きと、遠い心臓の音だけ
        if i == 0: comp(b, "x---------------", 66); PLB.bar(b, f"{N(lo_root(b))}:4")
        heart(b, "x.x.............")
    elif n == "手紙を書く":
        twobeat(b, i % 2 == 1, "....x-......x-.x"); comp(b, ("x-------..x-....", "....x-......x-..")[i % 2], 68)
        if i in (7, 11): sparkle(b, 2.0)
    elif n == "次の朝":
        twobeat(b, i % 2 == 1); comp(b, "..x-..x-x-..x-..", 68)
        if i == 7: sparkle(b, 2.0)
    elif n == "今日こそ":                                  # もう一度上がって、また落ちる
        if i < 4: laid(b, "x-x-x-x-x-x-x-x-"); comp(b, "x.x.x.x.x.x.x.x.", 66 + i); stutter(b, "D6", "........xxxxxxxx" if i == 3 else NO16)
        elif i < 6: comp(b, "x-------x-------", 66); PLB.bar(b, grid("x-------x-------", lambda _: lo_root(b)))
        else: comp(b, "x---------------", 64); heart(b, "x.x.............")
    elif n == "目が合う":
        twobeat(b, i % 2 == 1); comp(b, ("....x-.x....x-..", "x-......x-.x....")[i % 2], 68)
    elif n == "ゆっくり、はっきり":                        # 4小節のばす長い句の下で、和音がゆっくり動く
        twobeat(b, i % 2 == 1, "....x-------x---"); comp(b, ("x-------x-------", "....x-------x---")[i % 2], 68)
        if i % 4 == 3: sparkle(b, 2.0)
    elif n == "小さな声で":
        PLB.bar(b, grid("x---------------", lambda _: lo_root(b))); comp(b, ("....x-----------", "........x-------")[i % 2], 64)
        heart(b, "x.x.............")
    elif n == "大きな声で":
        twobeat(b, i % 2 == 1, "....x-.x....x-.x"); comp(b, "..x-..x-..x-.xx-", 70)
        if last: sparkle(b, 0, 16)
    elif n == "伝わった":                                  # 半音上がって、いちばん明るく。きらめきと高い連打
        if not last:
            laid(b, "x-----x---x-----"); comp(b, ("x.xx.x.x.xx.x.x.", "..x-..x-x-.xx-..")[i % 2], 72)
            stab(b, i, "x..x..x.x..x..x.") if i >= 8 else None
            if i % 2 == 1: sparkle(b, 2.0)
        else:                                              # スパッと終わる: 全員で短く1つ
            comp(b, "xx..............", 74); PLB.bar(b, grid("xx..............", lambda _: lo_root(b))); chord_tracks(S, PLC, b, "xx..............", 55, 2)
S.fade_out = 0
S.desc = ("仮: インスト。ピアノだけのキュートコア（180・ト長調→最後に変イ長調・約4分）。「すき」の2文字を伝えたい一日の物語。"
          "左手の心臓の音で始まり、サビの同じ音の連打が言いよどみ、最後にそれが一息で言えてスパッと終わる。形はくじ（種 2211）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"ドキドキ": 0.5, "顔が熱い": 3.5, "もう一回": 3.5, "す、す、す": 0.5, "止まる": 1.5, "息をのむ": 1.0, "ゆっくり、はっきり": 2.0, "伝わった": 2.0}, swing=0.0, feel="laidback", human=0.38)
