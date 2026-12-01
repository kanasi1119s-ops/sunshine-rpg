# CC 02「スヌーズ10回目」（仮）Snooze No. 10 — インスト。電子の音のキュートコア（ブレイクコア寄り）。4分の4・196・変ニ長調。205小節・約4分。
# 2026-12-01 人間「別のコアキュートも作って」（1曲めは CC01「たった2文字」＝ピアノだけ）
# ジャンルの見本（調べた）: キュートコア／ロリコア系は、ブレイクコア・スピードコアの速く細かく刻んだブレイクビーツに、かわいい音や声を合わせる。
#   テンポは 170〜220 くらい。ブレイクコアでは、メロディもドラムと同じように細かく刻んで、打楽器のように扱う。
#   → 既存の録音（有名なブレイクの録音）は使わない。生ドラム（Naked Drums）で、オリジナルのブレイクの刻みを打ち込む。
# 形: くじ（form_dice.py --skeleton 4401 255 196 --min-chorus 2 --not-start 静 --not-start 歌）。
#   始まり＝上がっていく音から、いきなり落とす。終わり＝テンポを落として終わる（じゃがいもフェスティバルと同じだが、物語の「眠る」に合うので使う。
#   テンポと一緒に音が1つずつ消えていく形にして変える）。リズムの取り方: 主＝2ビート（ブレイクの「ドッ・タン」）、静かな場面＝あと乗りのハーフ。
# 物語: 目覚ましを10回止めて、大あわてで駅まで走ったら、日曜日だった。おふとんに戻って、おやすみ。
# この曲だけのもの: 目覚ましのオルゴールの旋律が、場面ごとに細かく切れて（こわれて）戻ってくる。最後はテンポごとゆっくりになって眠る。
# 音色: CC01（ピアノ）・CM01・JF01 と重ならないものを選んだ（オルゴール・夢のリード・ポッと鳴るプラック・キラキラのパッド・スーパーソウ・グロウルベース）。
# v3（2026-12-01 人間「ドラムいらないかも。」）: ドラム（ブレイク・硬いキック・タム）を全部外した。
#   リズムは、ベース・スーパーソウの刻み・ポッの早口・オルゴールで作る。ドラムがなくなって刻みが消える場面には、スーパーソウの16分の刻みを足した。
# v5（2026-12-01 人間「流れるような曲にして欲しいかも？」）: 刻む・止まる・つっかえるを減らし、音がつながって流れるようにした。
#   ドラムの代わりの短い刻み → 16分で上がり下がりし続ける分散和音（止まらない流れ）／スーパーソウの刻み → のばす和音／ベースはのばす
#   旋律は、次の音までの短い休みをつないで（レガート）歌うように／オルゴールのつっかえ・グリッチのソロ → なめらかな速い旋律／「ハッ」も音を止めずに和音を残す
FLOW = True
# v7（2026-12-01 人間「流れすぎてるかも」）: v4（刻む）と v6（流れる）のあいだ。分散和音に息つぎの休みを入れ、フック・ドロップのスーパーソウは刻みに戻し、
#   旋律は 0.5 拍以下の休みだけつなぐ。オルゴールのつっかえ（頭の2音）はフックの所だけ戻す
FMASK = ["xxxxxxxxxxxx....", "x.xxx.xxx.xxx.x.", "xxxx..xxxxxx..xx", "x.x.xxx.x.x.xxx."]
CHOP_SCENES = {"夢の中のパレード", "走れ走れ", "フック", "ん？", "パジャマのまま"}
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("99", "snooze", "スヌーズ10回目（仮）", "Snooze No. 10", 196, 4, "Db", "major", "電子の音のキュートコア（ブレイクコア寄り・インスト）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); S.scene(name, n, kind, chs)
P1 = ["Dbmaj9", "Fm7", "Gbmaj7", "Ab7sus4"]; P2 = ["Bbm9", "Gbmaj7", "Ebm9", "Ab7sus4"]
SABI = ["Gbmaj9", "Ab6", "Fm7", "Bbm9", "Gbmaj9", "Ab6", "Amaj7", "Ab7sus4"]
SABI2 = ["Ebm9", "Fm7", "Gbmaj7", "Amaj7", "Bbm9", "Bmaj7", "Gbmaj9", "Ab7sus4"]
HOOK = ["Dbmaj9", "Bbm9", "Gbmaj9", "Ab6"]; QUIET = ["Gbmaj9", "Fm7", "Ebm9", "Dbmaj9"]
scene("アラームが鳴る", 12, "intro", ["Ab7sus4", "Ab7sus4"] + P1 * 2 + ["Dbmaj9", "Ab7sus4"])
scene("あと5分", 6, "verse", ["Bbm9", "Gbmaj7", "Ebm9", "Ab7sus4", "Bbm9", "Ab7sus4"])
scene("夢の中のパレード", 6, "interlude", HOOK + ["Gbmaj9", "Ab7sus4"])
scene("ふわふわの夢", 10, "chorus", SABI + ["Gbmaj9", "Ab7sus4"])
scene("二度寝", 6, "verse", QUIET + ["Ebm9", "Ab7sus4"])
scene("ハッ", 2, "bridge", ["Amaj7", "Ab7sus4"])
scene("時計を見る", 16, "verse", P1 * 4)
scene("パジャマのまま", 12, "pre", P2 * 3)
scene("トーストくわえて", 12, "verse", P1 * 2 + ["Bbm9", "Gbmaj7", "Amaj7", "Ab7sus4"])
scene("階段を3段とばし", 10, "verse", ["Gbmaj7", "Ab6", "Fm7", "Bbm9", "Ebm9", "Fm7", "Gbmaj7", "Amaj7", "Bmaj7", "Ab7sus4"])
scene("靴が片方ない", 6, "solo", ["Bbm9", "Amaj7", "Gbmaj7", "Fm7", "Ebm9", "Ab7sus4"])
scene("走れ走れ", 12, "drop", HOOK * 3)
scene("駅まで全力", 12, "chorus", SABI2 + ["Gbmaj9", "Ab6", "Bmaj7", "Ab7sus4"])
scene("改札の前で", 12, "verse", ["Gbmaj9", "Gbmaj9", "Fm7", "Fm7", "Ebm9", "Ebm9", "Amaj7", "Amaj7", "Gbmaj9", "Fm7", "Ebm9", "Ab7sus4"])
scene("ん？", 4, "interlude", ["Amaj7", "Bmaj7", "Amaj7", "Ab7sus4"])
scene("カレンダー", 8, "break", QUIET * 2)
scene("にちようび", 8, "pre", ["Gbmaj9", "Ab6", "Fm7", "Bbm9", "Ebm9", "Fm7", "Gbmaj7", "Ab7sus4"])
scene("なんだ、休みじゃん", 16, "verse", P2 * 2 + P1 * 2)
scene("フック", 4, "interlude", HOOK)
scene("帰り道", 6, "break", ["Gbmaj9", "Fm7", "Ebm9", "Dbmaj9", "Gbmaj9", "Ab7sus4"])
scene("おふとんへダイブ", 10, "chorus", SABI + ["Gbmaj9", "Ab7sus4"])
scene("おやすみ", 15, "outro", ["Gbmaj9", "Gbmaj9", "Ab6", "Ab6", "Fm7", "Fm7", "Bbm9", "Bbm9", "Gbmaj9", "Ab7sus4", "Gbmaj9", "Ab7sus4", "Dbmaj9", "Dbmaj9", "Dbmaj9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}
_E = S.nb - 15                                                                  # 「おやすみ」の始まり
S.tempo = [{"bar": _E + 6 + k, "bpm": v} for k, v in enumerate((188, 178, 166, 152, 138, 124, 112, 102, 94))]   # 眠っていく: テンポが落ちる
SCL = {1, 3, 5, 6, 8, 10, 0}
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "delay", "beats": beats, "mix": mix, "feedback": fb}
BOX = S.track("目覚ましのオルゴール", "keys", patch="kfbMusicBox", volume=0.07, mono=True, pan=0.22, reverb=0.3, fx=[LP(7000), DL(0.75, 0.2, 0.3)])
LEAD = S.track("夢のリード（旋律）", "lead", patch="kfbDreamLead", volume=0.062, mono=True, pan=0.04, reverb=0.24, fx=[LP(6200), DL(0.5, 0.12, 0.22)])
BOOP = S.track("ポッと鳴る丸いプラック（早口）", "lead", patch="kfbBoops", volume=0.06, mono=True, pan=-0.16, reverb=0.2, fx=[LP(6500), DL(0.75, 0.15, 0.25)])
TICK = S.track("刻みのプラック（ドラムの代わり）", "lead", patch="kfbSquarePluck", volume=0.04, mono=True, pan=-0.24, reverb=0.16, fx=[LP(5600), DL(0.75, 0.15, 0.25)])
GLT = S.track("こわれた目覚まし（細かく切れる・ソロ）", "lead", patch="kfbWobbleLead", volume=0.05, mono=True, pan=0.12, reverb=0.18, fx=[{"type": "bitcrusher", "bits": 8, "mix": 0.35}, LP(6000)])
SAW = [S.track(f"スーパーソウ{i + 1}", "pad", patch="kfbSupersaw", volume=0.024, pan=(-0.45, 0.45, 0)[i], reverb=0.26, duck=0.45, fx=[LP(5400)]) for i in range(3)]
PAD = [S.track(f"キラキラのパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.022, pan=(-0.3, 0.3)[i], reverb=0.35, duck=0.3, fx=[LP(6500)]) for i in range(2)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.07, pan=0, duck=0.35)
GRW = S.track("グロウルベース（走る所だけ・2本め）", "bass", patch="kfbGrowlBass", volume=0.04, pan=0, duck=0.3, fx=[LP(3200)])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
class _NoKick(FxBus):
    def add(self, b, at, name, L):
        if name == "hardkick": return                                           # v3: 硬いキックも外す
        super().add(b, at, name, L)
FXB = _NoKick([FXT("効果音1（上がる・当たる・下がる）", 0.045, 0.1, 0.35), FXT("効果音2（硬いキック・きらめき・グリッチ）", 0.04, -0.1, 0.3)])


def chk(L):
    for s in L: assert abs(sum(float(x.split(":")[1].rstrip("!")) for x in s.split()) - 4) < 1e-6, s
def lr(b, lo=31): return low_root(S.chords[b], lo)
def tones(b, lo, hi): pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def pad(b, pat="x---------------", c=66): chord_tracks(S, PAD, b, pat, c)
def _legato_pat(pat): return "x---------------" if pat.count("x") <= 1 else "x-------x-------"
def saw(b, pat, c=68): chord_tracks(S, SAW, b, _legato_pat(pat) if FLOW and S.scene_of(b)[0] not in CHOP_SCENES else pat, c)
BFLOW = [("x-----x---x-----", "0 4 5"), ("x---------x---x-", "0 2 4"), ("x-------x-----x-", "0 4 b"), ("x-----x-------x-", "0 a 1"), ("x---------x-x---", "0 4 2")]
def sub(b, pat="x-------..x-----"):
    if FLOW:                                                                      # v5: 流れるベース（のばしながら、5度・経過音で次の和音へ）
        if pat.count("x") <= 1: SUB.bar(b, grid("x---------------", lambda i: lr(b))); return
        p_, st = BFLOW[(b * 3 + b // 4) % len(BFLOW)]; walk(S, SUB, b, p_, st, 31, SCL); return
    SUB.bar(b, grid(pat, lambda i: lr(b)))
def growl(b, pat="x.x.x.xxx.x.x.x."):
    if FLOW:                                                                    # v5: のばしてつなぐ。形は小節ごとに回す（同じ形の連打は、ほかの曲のベースと同じになった）
        GP = [("x-----x-----x---", "0 4 7"), ("x---------x---x-", "0 2 4"), ("x-------x-x-----", "0 7 5"), ("x-----------x-x-", "0 5 4")]
        p_, st = GP[(b + b // 3) % 4]; walk(S, GRW, b, p_, st, 31, SCL); return
    GRW.bar(b, grid(pat, lambda i: lr(b, 31) + (12 if i % 8 == 6 else 0)))

# ---- 目覚ましのオルゴール（この曲の芯）と、それがこわれた形 ----
ALARM = ["Ab5:0.5 F5:0.5 Db6:0.5 Ab5:0.5 Eb6:0.5 Db6:0.5 Ab5:0.5 F5:0.5", "Gb5:0.5 Ab5:0.5 Bb5:0.5 Ab5:0.5 F5:1 R:1"]
def alarm(b, k, broken=0, tr=BOX):
    """broken=0 そのまま／1 頭の2音を16分で3回つっかえる／2 半分で切れる／3 16分で同じ音がこわれたように連打"""
    s = ALARM[k % 2]
    if FLOW and broken == 3: broken = 0
    if FLOW and broken == 1 and S.scene_of(b)[0] not in CHOP_SCENES: broken = 0
    if broken == 1: s = "Ab5:0.25 F5:0.25 Ab5:0.25 F5:0.25 Ab5:0.25 F5:0.25 Db6:0.5 Ab5:0.5 Eb6:0.5 R:1"
    elif broken == 2: s = " ".join(s.split()[:4]) + " R:2"
    elif broken == 3: s = "Db6:0.25 Db6:0.25 Db6:0.25 Db6:0.25 R:0.5 Db6:0.25 Db6:0.25 Ab5:0.25 Ab5:0.25 Ab5:0.25 R:0.75 F5:0.5 R:0.5"
    tr.bar(b, s)

# ---- ブレイク（オリジナルの刻み。2ビートの「ドッ・タン」が芯）----
BRK = [dict(k="x.........x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."),
       dict(k="x.........xx....", s="....X..o.o..X..o", h="x.x.x.xxx.x.x.x."),
       dict(k="x.x.......x.....", s="....X.o...o.X.oo", h="x...x.x.x...x.x."),
       dict(k="x.....x...x.....", s="....X..oX..o..X.", h="x.xxx.x.x.xxx.x."),
       dict(k="x..x......x..x..", s="....X.o.X.o.X.X.", h="x.x...x.x.x...x.")]
LAID = [dict(k="x.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="x.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.xOx.")]
NODRUMS = True
def brk(b, k, fill=None, cr=False, open_hat=False):
    if NODRUMS:                                                                 # ドラムの代わり: ブレイクのキック・スネアの位置で、和音の音をプラックで短く鳴らす（音程のある刻み）
        if FLOW: flow16(b, k); return
        g = BRK[k % len(BRK)]; ts = tones(b, 60, 79)
        pat = "".join("x" if (g["k"][i] != "." or g["s"][i] in "Xx") else "." for i in range(16))
        TICK.bar(b, grid(pat, lambda i: ts[(0, 2, 1, 3)[(i // 2) % 4] % len(ts)] if g["s"][i] in "Xx" else ts[0]))
        return
    g = dict(BRK[k % len(BRK)]); h = g["h"]
    if open_hat: h = "".join("O" if (i % 4 == 2 and c != ".") else c for i, c in enumerate(h))
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": h, "t": NO, "c": ("c" if cr else ".") + "." * 15})
    if fill == "roll": D.S[b] = D.S[b][:8] + "oxoxXxXX"; D.H[b] = D.H[b][:8] + "........"
    elif fill == "chop": D.S[b] = D.S[b][:8] + "X.XXX.XX"; D.K[b] = D.K[b][:8] + "x...x..."; D.H[b] = D.H[b][:8] + "........"
    elif fill == "toms": D.S[b] = D.S[b][:8] + "........"; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:2 C4:0.25 C4:0.25 A3:0.5 F3:0.25 F3:0.25 D3:0.5")
def flow8(b, lo=58, hi=79):
    """静かな場面の流れ: 8分でゆっくり上がって下りる分散和音"""
    ts = tones(b, lo, hi); path = ts + ts[-2:0:-1]
    TICK.bar(b, " ".join(f"{N(path[j % len(path)])}:0.5" for j in range(8)))
def flow16(b, k, lo=60, hi=84):
    """流れる分散和音: 和音の音を16分で上がって下りる（小節ごとに向きと始まりの高さを変え、つなぎ目で飛ばない）"""
    ts = tones(b, lo, hi); path = ts + ts[-2:0:-1]; st = (k * 3) % len(path)
    mk = FMASK[(b + b // 4) % 4]
    TICK.bar(b, grid(mk.replace("x", "x"), lambda j: path[(st + j) % len(path)]))
def laid(b, k, cr=False):
    if NODRUMS and FLOW: flow8(b); return
    if NODRUMS: return
    g = LAID[k % 2]; put_bar(D, b, {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": ("c" if cr else ".") + "." * 15})

# ================= 旋律 =================
M = {
 "アラームが鳴る": [None, None, "F5:0.5 Ab5:0.5 R:0.5 Bb5:0.5 Ab5:1 F5:1", "Eb5:0.5 F5:0.5 Ab5:1.5 R:1.5", "Db6:1 C6:0.5 Ab5:0.5 Bb5:2",
              "F5:0.5 Ab5:0.5 R:0.5 Bb5:0.5 Db6:1 C6:1", "Bb5:0.5 Ab5:0.5 F5:1.5 R:1.5", "Eb5:1 F5:0.5 Gb5:0.5 Ab5:2",
              "F5:0.5 Ab5:0.5 R:0.5 Bb5:0.5 Ab5:1 Eb6:1", "Db6:0.5 C6:0.5 Ab5:1.5 R:1.5", "Gb5:1 Ab5:0.5 Bb5:0.5 C6:2", "R:4"],
 "あと5分": ["Ab5:0.25 Ab5:0.25 Ab5:0.25 Bb5:0.25 Ab5:0.25 F5:0.25 R:0.5 Eb5:0.25 Eb5:0.25 F5:0.25 Ab5:0.25 R:1", "Db6:0.5 R:0.5 Bb5:0.25 Ab5:0.25 F5:0.5 R:2",
              "Bb5:0.25 Bb5:0.25 Bb5:0.25 C6:0.25 Bb5:0.25 Gb5:0.25 R:0.5 F5:0.25 F5:0.25 Gb5:0.25 Bb5:0.25 R:1", "C6:0.5 R:0.5 Ab5:0.25 Gb5:0.25 Eb5:0.5 R:2",
              "Db5:0.25 Db5:0.25 F5:0.25 Ab5:0.25 R:0.5 Db6:0.25 Db6:0.25 R:2", "C6:0.5 Bb5:0.25 Ab5:0.25 Eb5:1 R:2"],
 "ふわふわの夢": ["Db6:1.5 C6:0.5 Bb5:1 Ab5:1", "F5:1 Gb5:1 Ab5:2", "R:1 Eb5:0.5 F5:0.5 Ab5:1 C6:1",
              "Db6:1.5 Eb6:0.5 Db6:1 Bb5:1", "Gb5:1 Ab5:1 Bb5:2", "R:1 F5:0.5 Gb5:0.5 Ab5:1 Eb6:1",
              "E6:1.5 C#6:0.5 B5:1 G#5:1", "Ab5:1 Bb5:1 C6:2", "R:1 Bb5:0.5 Ab5:0.5 Gb5:1 Db6:1", "Eb6:3 R:1"],
 "二度寝": ["R:3 Ab4:1", "C5:1.5 Db5:0.5 Eb5:2", "R:3 Gb4:1", "Bb4:1.5 Ab4:0.5 F4:2", "R:3 Bb4:1", "Db5:2 Eb5:2"],
 "時計を見る": ["Ab5:1 R:0.5 Ab5:0.5 Bb5:1 C6:1", "Db6:2 C6:1 Ab5:1", "F5:1.5 Eb5:0.5 F5:1 Ab5:1", "Gb5:2 F5:1 Eb5:1", "Db5:3 R:1",
              "Ab5:1 R:0.5 Ab5:0.5 Bb5:1 Db6:1", "Eb6:2 Db6:1 C6:1", "Ab5:1.5 F5:0.5 Ab5:1 Bb5:1", "Gb5:2 Ab5:1 Bb5:1", "C6:3 R:1",
              "Db6:1 R:0.5 Db6:0.5 Eb6:1 F6:1", "Eb6:2 Db6:1 C6:1", "Ab5:1.5 Gb5:0.5 F5:1 Eb5:1", "F5:2 Gb5:1 Ab5:1", "Ab5:3 R:1", "R:4"],
 "パジャマのまま": ["F5:0.5 F5:0.5 Gb5:0.5 Ab5:0.5 Bb5:1 Db6:1", "C6:2 R:2", "Gb5:0.5 Gb5:0.5 Ab5:0.5 Bb5:0.5 Db6:1 Eb6:1", "Db6:2 R:2",
              "Eb5:0.5 Eb5:0.5 F5:0.5 Gb5:0.5 Bb5:1 Db6:1", "C6:2 R:2", "F5:0.5 F5:0.5 Gb5:0.5 Ab5:0.5 Bb5:1 Db6:1", "Eb6:1 Db6:1 Bb5:2",
              "Db6:0.5 Db6:0.5 C6:0.5 Bb5:0.5 Ab5:1 F5:1", "Gb5:2 R:2", "Bb4:0.5 Db5:0.5 Eb5:0.5 Gb5:0.5 Ab5:1 Bb5:1", "C6:2 Eb6:2"],
 "トーストくわえて": ["R:3 F5:1", "Ab5:1.5 Bb5:0.5 Ab5:1 R:0.5 C6:0.5", "Db6:1 C6:0.5 Bb5:0.5 Ab5:1 F5:1", "Eb5:2 R:1 Ab5:1",
              "Db6:1.5 Eb6:0.5 Db6:1 R:0.5 F5:0.5", "Ab5:1 Bb5:0.5 Ab5:0.5 F5:1 Db5:1", "Eb5:2 R:1 F5:1", "Gb5:1.5 Ab5:0.5 Bb5:1 R:0.5 Db6:0.5",
              "F6:1 Eb6:0.5 Db6:0.5 C6:1 Bb5:1", "Gb5:2 R:1 Ab5:1", "C#6:1.5 B5:0.5 A5:1 E5:1", "Eb5:2 R:2"],
 "階段を3段とばし": ["Db4:0.5 Bb4:1 Ab4:0.5 R:0.5 Gb4:0.5 Db5:1", "Eb4:0.5 C5:1 Ab4:0.5 R:0.5 Eb4:0.5 F5:1", "F4:0.5 Db5:1 C5:0.5 R:0.5 Ab4:0.5 Eb5:1",
              "Bb4:0.5 Ab5:1 F5:0.5 R:0.5 Db5:0.5 Bb5:1", "Gb4:0.5 Eb5:1 Db5:0.5 R:0.5 Bb4:0.5 Gb5:1", "Ab4:0.5 F5:1 Eb5:0.5 R:0.5 C5:0.5 Ab5:1",
              "Bb4:0.5 Gb5:1 F5:0.5 R:0.5 Db5:0.5 Bb5:1", "C#5:0.5 A5:1 G#5:0.5 R:0.5 E5:0.5 C#6:1", "D#5:0.5 B5:1 A#5:0.5 R:0.5 F#5:0.5 D#6:1", "Eb6:3 R:1"],
 "駅まで全力": ["F6:1 Eb6:0.5 Db6:0.5 Bb5:1 Gb5:1", "Eb6:1 C6:0.5 Ab5:0.5 F5:1 Eb5:1", "Db6:1 Bb5:0.5 Gb5:0.5 F5:1 Db5:1", "E6:1 C#6:0.5 A5:0.5 G#5:1 E5:1",
              "F6:1 Db6:0.5 Bb5:0.5 Ab5:1 F5:1", "F#6:1 D#6:0.5 B5:0.5 A#5:1 F#5:1", "Eb6:1 Db6:0.5 Bb5:0.5 Gb5:1 Eb5:1", "Db6:1 C6:0.5 Ab5:0.5 Gb5:1 Eb5:1",
              "Bb5:1 Ab5:0.5 Gb5:0.5 F5:1 Db5:1", "C6:1 Bb5:0.5 Ab5:0.5 F5:1 Eb5:1", "D#6:1 B5:0.5 A#5:0.5 F#5:1 D#5:1", "Eb5:2 F5:1 Ab5:1"],
 "改札の前で": ["Bb5:4", "Ab5:2 Gb5:2", "Ab5:4", "F5:2 Eb5:2", "Gb5:4", "F5:2 Eb5:2", "E5:4", "C#5:2 R:2", "Db6:4", "C6:4", "Bb5:4", "Ab5:2 R:2"],
 "カレンダー": ["Db5:0.5 Db5:0.5 Db5:0.5 Bb5:2.5", "Ab5:2 F5:2", "Eb5:0.5 Eb5:0.5 Eb5:0.5 C6:2.5", "Ab5:4", "Db5:0.5 Db5:0.5 Db5:0.5 Bb5:2.5", "C6:2 Ab5:2",
              "Eb5:0.5 Eb5:0.5 Eb5:0.5 Db6:2.5", "Db6:4"],
 "にちようび": ["R:2 Ab5:0.5 Bb5:0.5 Db6:1", "C6:2 Ab5:2", "R:2 F5:0.5 Gb5:0.5 Ab5:1", "Bb5:2 F5:2", "R:2 Gb5:0.5 Ab5:0.5 Bb5:1", "C6:2 Ab5:2",
              "R:2 Bb5:0.5 C6:0.5 Db6:1", "Eb6:2 R:2"],
 "なんだ、休みじゃん": ["F5:0.25 F5:0.25 F5:0.25 F5:0.25 Db6:1 R:2", "C6:0.25 Bb5:0.25 Ab5:0.25 Gb5:0.25 F5:1 R:2", "Gb5:0.25 Gb5:0.25 Gb5:0.25 Gb5:0.25 Eb6:1 R:2",
              "Db6:0.25 C6:0.25 Bb5:0.25 Ab5:0.25 Gb5:1 R:2", "F5:0.25 F5:0.25 F5:0.25 F5:0.25 Db6:0.5 Db6:0.5 R:0.5 Eb6:0.5 R:1", "C6:0.5 Bb5:0.5 Ab5:1 R:2",
              "Eb5:0.25 Eb5:0.25 Eb5:0.25 Eb5:0.25 C6:1 R:2", "Ab5:1 R:3", "Ab5:0.25 Ab5:0.25 Ab5:0.25 Ab5:0.25 F6:1 R:2", "Eb6:0.25 Db6:0.25 C6:0.25 Ab5:0.25 F5:1 R:2",
              "Gb5:0.25 Gb5:0.25 Gb5:0.25 Gb5:0.25 Db6:1 R:2", "C6:0.25 Bb5:0.25 Ab5:0.25 Gb5:0.25 Eb5:1 R:2", "Ab5:0.25 Ab5:0.25 Ab5:0.25 Ab5:0.25 F6:0.5 F6:0.5 R:0.5 Eb6:0.5 R:1",
              "Db6:0.5 C6:0.5 Ab5:1 R:2", "Gb5:0.25 Gb5:0.25 Gb5:0.25 Gb5:0.25 Eb6:1 R:2", "Eb6:1 F6:1 R:2"],
 "帰り道": ["R:1 Bb5:0.5 Ab5:0.5 Gb5:2", "R:1 Ab5:0.5 Gb5:0.5 F5:2", "R:1 Gb5:0.5 F5:0.5 Eb5:2", "R:1 F5:0.5 Eb5:0.5 Db5:2", "R:1 Db5:0.5 Eb5:0.5 Bb5:2", "Ab5:4"],
 "おふとんへダイブ": ["R:2 Db6:0.5 C6:0.5 Bb5:1", "Ab5:2 F5:1 Ab5:1", "R:2 Eb5:0.5 F5:0.5 Ab5:1", "C6:2 Db6:1 Bb5:1", "R:2 Gb5:0.5 Ab5:0.5 Bb5:1",
              "Db6:2 Eb6:1 C6:1", "R:2 E5:0.5 G#5:0.5 B5:1", "C6:2 Bb5:1 Ab5:1", "R:2 Ab5:0.5 Bb5:0.5 Db6:1", "Eb6:3 R:1"],
 "おやすみ": ["Db6:4", "C6:2 Bb5:2", "Ab5:4", "F5:2 Ab5:2", "Ab5:4", "Gb5:2 F5:2", "Bb5:4", "Ab5:2 F5:2", "Gb5:4", "Ab5:4", "R:4", "R:4", "R:4", "R:4", "R:4"],
}
for k_, L_ in M.items(): chk([x for x in L_ if x])
def legato(s):
    """次の音までの 1 拍以下の休みをつなぐ（句の終わりの長い休みは残す）"""
    toks = [[a, float(c)] for a, c in (t.split(":") for t in s.split())]; out = []
    for a, c in toks:
        if a == "R" and out and out[-1][0] != "R" and c <= 0.5: out[-1][1] += c
        else: out.append([a, c])
    return " ".join(f"{a}:{c:g}" for a, c in out)
def vary(b, s, k):
    """リズムの形を変える（日の出まであと2分と小節の形が 65% 重なったため）: 頭の長い音を短く切る／長い音の途中に上の音を16分でひっかける"""
    toks = [[a, float(c)] for a, c in (t.split(":") for t in s.split())]; nt = [j for j, (a, c) in enumerate(toks) if a != "R"]
    if not nt: return s
    if k % 3 == 0:
        j = nt[0]
        if toks[j][1] >= 1: L0 = toks[j][1]; toks[j][1] = L0 - 0.25; toks.insert(j + 1, ["R", 0.25])
    elif k % 3 == 1:
        j = next((j for j in nt if toks[j][1] >= 1.5), None)
        if j is not None:
            m = midi(toks[j][0]); up = next(x for x in range(m + 1, m + 4) if x % 12 in SCL)
            L0 = toks[j][1]; toks[j][1] = 0.5; toks[j + 1:j + 1] = [[N(up), 0.25], [N(m), L0 - 0.75]]
    out = " ".join(f"{a}:{c:g}" for a, c in toks); chk([out]); return out

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1; m = M.get(n)
    if m and m[i]: (BOOP.bar(b, m[i]) if n in ("あと5分", "なんだ、休みじゃん") else LEAD.bar(b, legato(vary(b, m[i], b * 5 // 2)) if FLOW else vary(b, m[i], b * 5 // 2)))
    if n == "アラームが鳴る":                              # 始まり: 目覚ましが上がっていく（2小節）→ いきなり落ちて全員
        if i < 2: alarm(b, i, 0); FXB.add(b, 0, "riser", 4); pad(b, "x---------------", 64)
        else:
            brk(b, (i - 2) % 3, cr=i == 2, fill="roll" if last else None); sub(b); pad(b, "x-------x-------")
            if i == 2: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "hardkick", 1)
            if i % 2 == 0: alarm(b, i, 2)
    elif n == "あと5分":                                  # 「ポッ」の早口。ブレイクは少なめ
        laid(b, i, cr=i == 0); sub(b, "x-------x-------"); pad(b, "x---------------", 64)
        if last: alarm(b, 0, 1)
    elif n == "夢の中のパレード":                          # 旋律なしのフック: こわれたオルゴール＋スーパーソウの刻み
        brk(b, 3 + i % 2, cr=i == 0, open_hat=True); sub(b); saw(b, "x..x..x.x..x.x..", 70); alarm(b, i, (1, 3)[i % 2])
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "ふわふわの夢":                              # サビ1: 3小節の句。パッドとスーパーソウ
        brk(b, i % 4, cr=i in (0, 6), fill="chop" if last else None); sub(b, "x-----x---x-----"); saw(b, "x-------x-------", 68); pad(b, "x---------------", 66)
        if i in (2, 5, 8): FXB.add(b, 0, "kira", 1)
    elif n == "二度寝":                                    # 1拍早く食って入る。ハーフ、うすく
        laid(b, i); sub(b, "x---------------"); pad(b, "x---------------", 62)
    elif n == "ハッ":                                      # 止まる。目が覚める
        if FLOW: pad(b, "x---------------", 64); sub(b, "x---------------"); flow8(b); BOX.bar(b, "E6:2 C#6:2" if i == 0 else "Ab5:1 Bb5:1 C6:1 Eb6:1"); FXB.add(b, 0, "down" if i == 0 else "kira", 4 if i == 0 else 1)
        elif i == 0: FXB.add(b, 0, "down", 4); pad(b, "x---------------", 64)
        else: FXB.add(b, 2, "glitch", 1); BOX.bar(b, "R:3 Db6:0.25 Db6:0.25 Db6:0.25 Db6:0.25")
    elif n == "時計を見る":                                # 5小節の句。ブレイクが戻る
        brk(b, i % 3, cr=i in (0, 10), fill="roll" if i in (9, 15) else None); sub(b); pad(b, "x-------..x-----", 64)
        if i % 5 == 4: alarm(b, i, 2)
    elif n == "パジャマのまま":                            # 2小節の句。ハイハットを開き、スーパーソウが入る
        brk(b, i % 4, cr=i == 0, open_hat=True, fill="chop" if last else None); sub(b, "x-----x---x-----"); saw(b, "....x-......x-..", 68)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "トーストくわえて":
        brk(b, (i + 1) % 4, cr=i == 0, fill="toms" if last else None); sub(b); saw(b, "x--x--x-..x-.x--", 70)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "階段を3段とばし":                          # 低い所から跳ぶ旋律。ベース2本、硬いキック
        brk(b, i % 5, cr=i in (0, 8)); sub(b); growl(b, "x.x.x.x.x.x.x.x."); saw(b, "x.......x.......", 70)
        if i % 2 == 0: FXB.add(b, 0, "hardkick", 1)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "靴が片方ない":                              # ソロ: こわれた目覚ましの細かい切れ（グリッチ）。ドラムも刻み直す
        brk(b, 4, fill="chop"); sub(b, "x.x.....x.x....."); growl(b, "xxxx....x.x.x...")
        if FLOW: LEAD.bar(b, ("Db6:0.25 C6:0.25 Bb5:0.25 Ab5:0.25 F5:0.5 Ab5:0.5 Bb5:0.5 Db6:0.5 Eb6:1", "E6:0.25 C#6:0.25 B5:0.25 A5:0.25 E5:0.5 A5:0.5 B5:1 C#6:1",
                              "Gb5:0.25 Ab5:0.25 Bb5:0.25 Db6:0.25 F6:1.5 Eb6:0.5 Db6:1")[i % 3]); continue
        GLT.bar(b, ("Db6:0.25 Db6:0.25 Db6:0.25 R:0.25 Ab5:0.25 Ab5:0.25 R:0.5 F6:0.25 Eb6:0.25 Db6:0.25 C6:0.25 Ab5:0.5 R:0.5",
                    "Bb5:0.125 Bb5:0.125 Bb5:0.125 Bb5:0.125 R:0.5 Gb5:0.25 Ab5:0.25 Bb5:0.25 Db6:0.25 R:0.5 Eb6:0.25 Eb6:0.25 Eb6:0.25 Eb6:0.25 R:0.5",
                    "Ab5:0.25 R:0.25 Ab5:0.25 R:0.25 Ab5:0.25 Ab5:0.25 Ab5:0.25 Ab5:0.25 Db6:1 C6:0.5 R:0.5")[i % 3])
        if i % 2 == 1: FXB.add(b, 3, "glitch", 1)
    elif n == "走れ走れ":                                  # フック: 走る。ベース2本、硬いキック、スーパーソウの刻み、オルゴールの断片
        brk(b, i % 5, cr=i in (0, 4, 8), open_hat=i >= 4, fill="roll" if last else None); sub(b, "x.....x...x....."); growl(b)
        saw(b, ("x.xx.x.x.xx.x.x.", "x..x..x.x..x..x.")[i % 2], 72); FXB.add(b, 0, "hardkick", 1)
        if i % 4 == 3: alarm(b, i, 3)
    elif n == "駅まで全力":                                # サビ（別の和音）: 高い所から下りる。いちばん強い
        brk(b, i % 4, cr=i in (0, 4, 8), open_hat=True, fill="toms" if last else None); sub(b, "x-----x---x-----"); growl(b, "x...x...x.x.x...")
        saw(b, "x-------x-------", 70); pad(b, "x---------------", 66)
        if i % 4 == 0: FXB.add(b, 0, "hardkick", 1); FXB.add(b, 0, "kira", 1)
    elif n == "改札の前で":                                # 4小節のばす長い句。ブレイクは軽く、ハーフ
        laid(b, i % 2, cr=i % 4 == 0); sub(b, "x-------x-------"); pad(b, "x---------------", 64)
        if i % 4 == 2: alarm(b, i, 2)
    elif n == "ん？":                                      # 短いフック: 何かおかしい
        brk(b, 3, fill="chop" if last else None); saw(b, "x...x...x.......", 70); alarm(b, i, 1 if i % 2 == 0 else 3)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "カレンダー":                                # 静か: 同じ音の連打から跳ぶ。ドラムなし、オルゴールとパッド
        pad(b, "x---------------", 64); sub(b, "x---------------")
        if i in (3, 7): alarm(b, i, 0)
        if i == 0: FXB.add(b, 0, "down", 4)
    elif n == "にちようび":                                # 小節のまん中から入る。ハーフが戻る
        laid(b, i % 2); sub(b, "x-------x-------"); pad(b, "x---------------", 64)
        if i == 4: FXB.add(b, 0, "kira", 1)
    elif n == "なんだ、休みじゃん":                        # 笑ってしまう早口（ポッの音）。ブレイクで軽く
        brk(b, (0, 2, 1, 2)[i % 4], cr=i in (0, 8)); sub(b); saw(b, "....x-......x-..", 68)
        if i % 4 == 3: alarm(b, i, 1)
    elif n == "フック":
        brk(b, 3 + i % 2, cr=i == 0, open_hat=True); sub(b); saw(b, "x..x..x.x..x.x..", 70); alarm(b, i, 3 if i % 2 else 0)
        if last: FXB.add(b, 0, "down", 4)
    elif n == "帰り道":                                    # 休みから入ってのばす。ドラムなし
        pad(b, "x---------------", 62); sub(b, "x---------------")
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "おふとんへダイブ":                          # サビ: 小節のまん中から入る。ダイブ
        brk(b, i % 4, cr=i in (0, 6), open_hat=True); sub(b, "x-----x---x-----"); saw(b, "x-------x-------", 68); pad(b, "x---------------", 66)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "hardkick", 1)
    elif n == "おやすみ":                                  # サビを半分の速さで。テンポが落ち、音が1つずつ消えていく
        if i < 6: laid(b, i % 2, cr=i == 0); saw(b, "x---------------", 66)
        elif i < 8: laid(b, 0)
        if i < 12: pad(b, "x---------------", 64)
        if i < 10: sub(b, "x---------------")
        if i in (8, 10, 12): alarm(b, 0, 0)
        if i in (9, 11): alarm(b, 1, 0)
        if i == 13: BOX.bar(b, "Ab5:1 F5:1 Db6:2")
        if i == 14: BOX.bar(b, "Db5:4")
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。電子の音のキュートコア（ブレイクコア寄り・196・変ニ長調・約4分）。目覚ましを10回止めて駅まで走ったら日曜日だった物語。"
          "生ドラムのオリジナルのブレイク、オルゴールの目覚ましの旋律がこわれて戻ってくる。最後はテンポが落ちて眠る。形はくじ（種 4401）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"アラームが鳴る": 1.0, "ふわふわの夢": 1.0, "ハッ": 0.0, "時計を見る": 0.5, "パジャマのまま": 1.5, "トーストくわえて": 1.0, "階段を3段とばし": 1.5, "靴が片方ない": 1.5, "走れ走れ": 2.0, "駅まで全力": 2.5, "カレンダー": 0.0, "にちようび": 0.5, "帰り道": -0.5, "おふとんへダイブ": 3.0}, swing=0.0, feel="pushed", human=0.34)
