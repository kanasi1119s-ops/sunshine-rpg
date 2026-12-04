# PO 02「地図の白いところへ」（仮）Into the Blank of the Map — インスト。壮大な行進のエレクトロポップ。118・変ホ長調（嵐はハ短調）。132小節・約4分30秒。
# 2026-12-04 人間「ドラクエみたいな感じの音の重ねと始まり方がいいかも」→ 音色は電子の音で再現（人間の答え。11/21 のオーケストラ楽器なしを守る）
#   「最初から別の曲として作ろうか」「始まりドラクエみたいな盛り上がり方ね。あとはいっきにバッと音の波が押し寄せる感じで」
#   ドラクエ風なのは「始まり方」と「音の重ね方」だけ。旋律・和音・展開は自作（既存曲の旋律やファンファーレは写さない。CLAUDE.md 1-1）。
#   始まり方: 1拍目から全員が同じ旋律を1オクターブずつ重ねるファンファーレ（2小節）→ 和音をのばしてドラムのロール（1小節）→ 大きな主題。
#   音の重ね方: 主旋律（リード＋シンセブラス）・対旋律（主旋律がのばす所で動く）・行進のベース（根音と5度）・和音の刻み・クワイア。
#   音の波: 大きな場面の頭は、前の小節の後半で全員が引いて（逆回しの音が吸いこむ）、1拍目で全員がいっせいに押し寄せる。
# 物語: 長い旅に出る朝。町じゅうが行進で見送り、まだ誰も描いていない地図の白いところへ歩き出す。夜明け、森、峠、野営、嵐を越え、
#   声に呼ばれて白いところへ。最後にファンファーレの頭へ戻って、地図に一本の線を引くように全員の一打で止まる。
# 形: くじ（form_dice.py --skeleton 5309 270 118 --min-chorus 2）。終わり方はくじ（テンポを落とす）が直前の曲（この先は光）と同じなので
#   「ファンファーレの頭に戻って全員の一打」に変えた。リズムは、主は行進（ドン・ドンのキック＋付点のはねのスネア）、静かな場面ははねる16分。
# 旋律の芯（くじ）: 同じ2音をゆらしてから、5度上へ跳ぶ。崩し: 休みの入った「しゃっくり」の2音・句の長さを 5・3 小節にする
#   ・いちばん高い音（ソ6）は曲の中で1回だけ（白いところへ の頂上）。
# 似た曲との区別: この先は光（124・ニ長調・小さな3音の合図・3・3・2 のベース・テンポを落として終わる）とは、始まり方・終わり方・調・
#   テンポ・芯・ベースの型（行進の根音と5度）・主役の音色を変える。
from kp10_lib import *
import os as _os, re as _re
VOCAL = False

S = Song("95", "chizu", "地図の白いところへ（仮）", "Into the Blank of the Map", 118, 4, "Eb", "major", "壮大な行進のエレクトロポップ（インスト）")
S.kit = "electro"; S.flags = S.flags + " --space hall --space-wet 0.14"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

TH = ["Eb", "Db/Eb", "Badd9", "Bb7sus4", "Ab", "Ebmaj7/G", "Fm9", "Bb7sus4"]          # 主題の和音（♭Ⅶ・♭Ⅵ を混ぜて勇ましく）
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("出発", 10, "intro", ["Eb", "B", "Bb7sus4"] + TH[:5] + ["Bb7sus4", "Bb7sus4"])
scene("地図をひらく", 12, "verse", ["Cm9", "Abmaj7", "Eb/G", "Fm9", "Cm9", "Abmaj7", "Db", "Bb7sus4", "Cm9", "Abmaj7", "B", "Bb7sus4"])
scene("フック", 4, "drop", ["Ebmaj7/G", "Fm9", "Bb7sus4", "Eb"])
scene("知らない道", 16, "verse", ["Eb", "Gm7", "Abmaj7", "Bb7sus4"] * 4)
scene("風が吹く", 8, "drop", TH)
scene("迷う", 8, "verse", ["Cm9", "Cm9", "Abmaj7", "Abmaj7", "Fm9", "Fm9", "G7", "G7"])
scene("峠の上", 8, "chorus", ["Ab", "Bb", "Gm7", "Cm9", "Ab", "Bb", "B", "Bb7sus4"])
scene("夜", 12, "bridge", ["Abmaj9", "Gm7", "Fm9", "Ebmaj7", "Abmaj9", "Bmaj7", "Bbm7", "Bb7sus4", "Cm9", "Abmaj7", "Fm9", "Bb7sus4"])
scene("夜明け", 8, "pre", ["Abmaj9", "Eb/G", "Fm9", "Abmaj9", "Eb/G", "Bmaj7", "Abmaj9", "Bb7sus4"])
scene("嵐をこえる", 8, "drop", ["Cm9", "B", "Db", "Bb7sus4"] * 2)
scene("走る", 12, "verse", ["Eb", "Bb/D", "Cm7", "Ab", "Eb/G", "Ab", "Bb7sus4", "Bb", "Eb", "Bb/D", "Cm7", "Bb"])
scene("白いところへ", 12, "chorus", TH + ["Abmaj7", "Bb", "Cm9", "Bb7sus4"])
scene("地図に描く", 6, "outro", ["Abmaj7", "Bb", "Gm7", "Bb7sus4", "Eb", "Eb"])
S.plain_scenes = tuple(SC)                                                                    # キックは書いたとおり
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 旋律（自作。記号: ! 強く ,弱く ' 短く切る _ つなぐ < 遅れてふくらむ）=================
# ファンファーレ: 同じ2音を3連でゆらして、5度上へ跳ぶ → ♭Ⅵ の和音の上で高く鳴らして3連で下りる
FANF = ["Bb4:0.1667! C5:0.1667' Bb4:0.1666' F5:0.5! Bb5:2! R:0.25 G5:0.25' Ab5:0.25' Bb5:0.25'",
        "Eb6:1.5! Db6:0.1667' B5:0.1667' Bb5:0.1666' Gb5:1! Db6:1!"]
# 主題（5小節＋3小節の句）
THEME = ["G5:0.5! Ab5:0.25' G5:0.25' D6:2! C6:0.5 Bb5:0.5",
         "Ab5:1.5 F5:0.5 R:0.5 Db6:0.25' Db6:0.25' Ab5:1",
         "Gb5:0.5! Ab5:0.25' Gb5:0.25' Db6:2!< B5:0.5 Bb5:0.5",
         "Ab5:1 Eb5:1 F5:2_",
         "R:0.5 C6:0.5' Eb6:3!<",
         "Bb5:0.5! C6:0.25' Bb5:0.25' F6:2! Eb6:0.5 D6:0.5",
         "C6:1 Ab5:0.5 R:0.5 G5:0.25' G5:0.25' Ab5:0.5 C6:1",
         "Bb5:1.5! Ab5:0.5 F5:1 R:1"]
# 対旋律（主旋律がのばす所・休む所で動く）
COUNTER = ["R:1 Bb4:0.5 C5:0.5 D5:0.5 Eb5:0.5 R:1", "R:1.5 Db5:0.5 C5:0.5 Bb4:0.5 Ab4:1", "R:1 Eb5:0.5 Db5:0.5 B4:0.5 Bb4:0.5 R:1",
           "R:2 Bb4:0.5 C5:0.5 Eb5:1", "Ab4:0.5 C5:0.5 Eb5:0.5 Ab5:0.5 G5:0.5 F5:0.5 Eb5:1", "R:1 G4:0.5 Bb4:0.5 D5:0.5 Eb5:0.5 R:1",
           "Ab4:1 R:1 F4:0.5 Ab4:0.5 C5:1", "R:2.5 D5:0.5 Eb5:0.5 F5:0.5"]
GATE = ["R:2 Eb5:0.5 G5:0.5 Bb5:1_", "Ab5:1.5 G5:0.5 Eb5:1 R:1", "R:2 Bb4:0.5 Eb5:0.5 G5:0.75 F5:0.25", "Ab5:2 R:2",
        "R:2 G5:0.5 Bb5:0.5 Eb6:1!", "D6:0.5 C6:0.5 Ab5:1 R:2", "R:2 F5:0.5' F5:0.5' Ab5:1", "Eb5:2< R:2",
        "R:2 Eb5:0.5 G5:0.5 C6:1_", "Bb5:1.5 Ab5:0.5 G5:1 R:1", "R:2 Gb5:0.5 Bb5:0.5 Eb6:1!", "Eb6:1 C6:1 Bb5:2_"]
DAWN = ["C6:2 Bb5:1 G5:1", "Bb5:3 R:1", "Ab5:0.5 G5:0.5 F5:1 Eb5:2", "R:1 C6:1 Eb6:2", "D6:2 Bb5:2", "Bb5:1 Gb5:1 Eb5:2",
        "R:1 Eb5:1 Ab5:2", "Db6:2 Bb5:1 F5:1", "G5:3 R:1", "R:1 C6:1 Eb6:2", "Eb6:2 Bb5:2", "Ab5:2 F5:2_"]
WALK = ["R:3 Bb4:0.5 Eb5:0.5", "G5:0.75 F5:0.25 Eb5:0.5 Bb4:0.5 R:1 F5:0.5 G5:0.5", "Ab5:1 G5:0.5 Eb5:0.5 C5:1 R:0.5 Eb5:0.25 F5:0.25",
        "F5:2 R:1 Bb4:0.5 Eb5:0.5", "Bb5:0.75 Ab5:0.25 G5:0.5 Eb5:0.5 R:1 G5:0.5 Bb5:0.5", "D6:1 Bb5:0.5 G5:0.5 F5:1 R:0.5 G5:0.25 Ab5:0.25",
        "C6:1.5 Bb5:0.5 Ab5:1 R:0.5 Bb5:0.5", "Eb6:2! R:1 Bb4:0.5 Eb5:0.5",
        "G5:0.75 F5:0.25 Eb5:0.5 Bb4:0.5 R:1 F5:0.5 G5:0.5", "Ab5:1 G5:0.5 Eb5:0.5 C5:1 R:0.5 Eb5:0.25 F5:0.25",
        "C6:1.5 Bb5:0.5 Ab5:1 R:0.5 Bb5:0.5", "F5:2 Eb5:1 R:1"]
FOREST = ["R:1 G5:1 Bb5:0.5 C6:1.5_", "R:1 Eb6:0.5 C6:0.5 Ab5:2_", "R:1.5 F5:0.5 Ab5:0.5 C6:1.5_", "Bb5:4<",
          "R:1 G5:1 Bb5:0.5 Eb6:1.5_", "R:1 Eb6:0.5 C6:0.5 G5:2_", "R:1.5 F5:0.5 Ab5:0.5 Db6:1.5_", "C6:2 Bb5:2_",
          "R:1 Eb6:1 D6:0.5 C6:1.5_", "R:1 C6:0.5 Bb5:0.5 Ab5:2", "R:1.5 Gb5:0.5 Bb5:0.5 Eb6:1.5_", "F6:4!<"]
PASS = ["Eb6:2! D6:1 C6:1", "D6:2 Bb5:2", "Bb5:1.5 G5:0.5 F5:1 D5:1", "Eb5:4<", "C6:2! Bb5:1 Ab5:1", "F6:2 D6:1 Bb5:1", "Bb5:1.5 Gb5:0.5 Eb5:2", "F5:3 R:1"]
CAMP = ["R:1 Eb6:1 C6:1 Ab5:1", "Bb5:2 G5:2", "Ab5:1 F5:1 C5:2", "R:1 Eb6:1 C6:1 Ab5:1", "Bb5:2 Gb5:2", "Db6:1 Bb5:1 F5:2", "R:2 Eb5:0.5 F5:0.5 G5:1", "F5:2 R:2"]
STORM = ["G5:0.5! Ab5:0.25' G5:0.25' D6:1.5! C6:0.5 G5:1", "Gb5:0.5! Ab5:0.25' Gb5:0.25' Db6:1.5! B5:0.5 Gb5:1",
         "Ab5:0.5! Bb5:0.25' Ab5:0.25' Eb6:1.5! Db6:0.5 F5:1", "R:2 Eb5:0.5 F5:0.5 Ab5:0.5 Bb5:0.5"]
RUSH = ["Bb4:0.25' Bb4:0.25' Bb4:0.25' Eb5:0.25 G5:0.5 R:0.5 Bb4:0.25' Bb4:0.25' Bb4:0.25' F5:0.25 G5:1",
        "D5:0.25' D5:0.25' D5:0.25' F5:0.25 Bb5:0.5 R:0.5 D5:0.25' D5:0.25' D5:0.25' G5:0.25 F5:1",
        "C5:0.25' C5:0.25' C5:0.25' Eb5:0.25 G5:0.5 R:0.5 C5:0.25' C5:0.25' C5:0.25' Ab5:0.25 G5:1",
        "Eb5:0.25' Eb5:0.25' Eb5:0.25' C6:0.75! R:0.5 Ab5:0.5 Bb5:0.5 C6:1",
        "G5:0.25' G5:0.25' G5:0.25' Bb5:0.25 Eb6:0.5 R:0.5 G5:0.25' G5:0.25' G5:0.25' C6:0.25 Bb5:1",
        "Ab5:0.25' Ab5:0.25' Ab5:0.25' C6:0.25 Eb6:0.5 R:0.5 Ab5:0.25' Ab5:0.25' Ab5:0.25' F6:0.25 Eb6:1",
        "F5:0.25' F5:0.25' F5:0.25' Bb5:0.75! R:0.5 Eb6:1 C6:1", "Bb5:2! R:2"]
VOICE_ = ["R:3 Eb5:0.5 Ab5:0.5", "Bb5:1.5 G5:0.5 R:1 D5:0.5 F5:0.5", "Ab5:1.5 F5:0.5 R:1 Eb5:0.5 G5:0.5", "Bb5:2 R:1 C6:0.5 Eb6:0.5",
          "Eb6:3< C6:1", "Bb5:2 R:2"]
MAYOI = ["R:1 G5:0.5 Ab5:0.5 G5:0.5 R:1.5", "R:2 Eb5:0.5 D5:0.5 R:1", "R:1 C6:0.5 Bb5:0.5 Ab5:0.5 R:1.5", "R:2 F5:0.5 Eb5:0.5 R:1",
         "R:1 Ab5:0.5 G5:0.5 F5:0.5 R:1.5", "R:2 C5:0.5 D5:0.5 R:1", "R:1 B4:0.5 D5:0.5 F5:0.5 G5:1.5_", "R:4"]          # 迷う: 旋律が途中で途切れる
TOP = ["R:0.5 C6:0.5' Eb6:3!<", "D6:2 F6:2!", "G6:4!<", "F6:2 Eb6:2_"]                       # 白いところへ の頂上（ソ6 は曲の中でここだけ）
ENDP = ["Eb6:2! D6:1 C6:1", "D6:2 Bb5:2", "G5:1 Bb5:1 D6:2_", "C6:2! Bb5:1 Ab5:1", "D6:2 F6:2", "Eb6:3 R:1"]


def tok(x, t=0):
    if x.startswith("R"): return x
    n_, d = x.split(":", 1); return f"{N(midi(n_) + t)}:{d}"
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def put(tr, b, s, t=0, oct_=0):
    assert abs(beats(s) - 4) < 1e-3, (tr.role, b, s, beats(s))
    tr.bar(b, " ".join(tok(x, t + 12 * oct_) for x in s.split()))
def soft(s): return " ".join(x if x.startswith("R") or "," in x else x.replace("!", "") + "," for x in s.split())


# ================= 音色（電子の音だけ。オーケストラの楽器は使わない）=================
LEAD = S.track("主題の主役（EDM のシンセ）", "lead", patch="kfbOdinEdmLead", volume=0.07, pan=0.0, reverb=0.25, fx=[LP(6000), DL(0.75, 0.12, 0.22)])
FANB = S.track("シンセブラス（主旋律を重ねる）", "keys", patch="kfbSynthBrass", volume=0.05, pan=0.0, reverb=0.3, fx=[LP(5200)])
BRS = [S.track(f"シンセブラスの和音{i + 1}", "keys", patch="kfbSynthBrass", volume=0.022, pan=(-0.25, 0.25, 0.0)[i], reverb=0.3, fx=[LP(5000)]) for i in range(3)]
SAW = [S.track(f"ふくらむスーパーソウ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.024, pan=(-0.4, 0.4, 0.0)[i], reverb=0.35, duck=0.35, fx=[LP(5500)]) for i in range(3)]
AAH = [S.track(f"女声のアー{i + 1}", "pad", patch="kfbOdinFemaleAah", volume=0.024, pan=(-0.3, 0.3)[i], reverb=0.45, fx=[LP(5500)]) for i in range(2)]
CNT = S.track("対旋律（DX のプラック）", "keys", patch="kfbDxPluck", volume=0.05, pan=-0.12, reverb=0.25, fx=[LP(6000), DL(0.5, 0.1, 0.2)])
FORM = S.track("門の前の旋律（声のようなシンセ）", "keys", patch="kfbFormantLead", volume=0.06, pan=0.05, reverb=0.25, fx=[LP(6000), DL(0.75, 0.12, 0.2)])
GEP = S.track("夜明けの右手（ガラスの電子ピアノ）", "keys", patch="kfbDxGlassEp", volume=0.06, pan=0.1, reverb=0.3, fx=[LP(6000)])
AKY = [S.track(f"左手の和音（アナログキーズ）{i + 1}", "keys", patch="kfbAnalogKeys", volume=0.028, pan=(-0.2, -0.1, 0.0)[i], reverb=0.25, fx=[LP(4500)]) for i in range(3)]
BELLP = S.track("歩く旋律（FM のベルのプラック）", "keys", patch="kfbFmBellPluck", volume=0.055, pan=0.0, reverb=0.25, fx=[LP(6200), DL(0.75, 0.12, 0.2)])
TALKP = S.track("森の旋律・連打（しゃべるプラック）", "keys", patch="kfbTalkPluck", volume=0.047, pan=0.05, reverb=0.25, fx=[LP(6200), DL(0.75, 0.12, 0.2)])
GLK = S.track("グロッケン（野営・きらめき）", "keys", patch="kfbGlocken", volume=0.032, pan=0.25, reverb=0.4, fx=[LP(6500), DL(0.75, 0.15, 0.25)])
SHIM = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.02, pan=(-0.3, 0.3, 0.0)[i], reverb=0.45, fx=[LP(6000)]) for i in range(3)]
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.048, pan=0, duck=0.3)
RUB = S.track("ゴムのベース（行進のオクターブ）", "bass", patch="kfbRubberBass", volume=0.045, pan=0, duck=0.2, fx=[LP(2400)])
IMP = S.track("インパクト（ドン）", "impactHit", volume=0.044, pan=0.0, reverb=0.4)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.032, pan=0, reverb=0.3)
REV = S.track("効果音（逆回しのふくらみ・吸いこむ）", "guitar", patch="kfbReverseSwell", volume=0.04, pan=0, reverb=0.3, modulate=False)
CYM = S.track("シンバルの効果音（逆回し）", "guitar", patch="cymbalFx", volume=0.045, pan=0, modulate=False)
NEED = S.track("コンパスの針（この曲だけの音）", "keys", patch="kfbDxCrystal", volume=0.05, pan=0.2, reverb=0.35, fx=[LP(6500), DL(0.75, 0.2, 0.28)])
WSH = S.track("効果音（場面の変わり目のシュッ）", "guitar", patch="kfbTransitionFx2", volume=0.03, pan=0, reverb=0.3, modulate=False)


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def broot(ch, lo=27):
    if "/" in ch: pc = PCX[ch.split("/")[1]]; return lo + ((pc - lo) % 12)
    return low_root(ch, lo)
CHOP = ("X.xx.x.xX.xx.x.x", "X.x.xx.xX.x.xx.x")
def chop(trs, b, k=0, c=66): chords(trs, b, CHOP[k % 2], c)
def tap(tr, b, pat="x.xxx.xxx.xxx.xx", c=79):
    top = sorted(voice(S.chords[b], c, 4))[-1]; tr.bar(b, grid(pat, lambda i: top))
def dadada(trs, b, c=64): held(trs, b, c, "R:2 ?:0.25! ?:0.25' ?:0.25' ?:0.25' ?:1!")
def arp(tr, b, pat="x.x.x.x.x.x.x.x.", c=84, up=True):
    v = sorted(voice(S.chords[b], c, 4)); seq = v + v[::-1][1:-1] if up else v[::-1] + v[1:-1]
    it = iter(seq * 8); tr.bar(b, grid(pat, lambda i: next(it)))


def bass(b, kind):
    ch = S.chords[b]; r = broot(ch); fifth = r + 7
    if kind == "hold": SUB.bar(b, f"{N(r)}:4"); return
    if kind == "march":                                         # 行進: 根音と5度を4分で、ゴムのベースは8分のオクターブ
        SUB.bar(b, f"{N(r)}:1! {N(fifth)}:1 {N(r)}:1! {N(fifth)}:1")
        RUB.bar(b, f"{N(r + 12)}:0.5' {N(r + 24)}:0.5' {N(fifth + 12)}:0.5' {N(r + 24)}:0.5' {N(r + 12)}:0.5' {N(r + 24)}:0.5' {N(fifth + 12)}:0.5' {N(r + 22 if '7' in ch else r + 23)}:0.5'"); return
    if kind == "drive":
        SUB.bar(b, f"{N(r)}:1! {N(r)}:1 {N(r)}:1! {N(r)}:1")
        RUB.bar(b, f"R:0.5 {N(r + 12)}:0.5' R:0.5 {N(r + 12)}:0.5' R:0.5 {N(r + 12)}:0.5' R:0.5 {N(r + 19)}:0.25' {N(r + 24)}:0.25'"); return
    if kind == "bounce":
        SUB.bar(b, f"{N(r)}:1.5 {N(r)}:0.5 R:0.5 {N(r)}:1 R:0.5")
        RUB.bar(b, f"{N(r + 12)}:0.25' R:1.25 {N(r + 12)}:0.25' R:0.25 {N(r + 19)}:0.25' R:0.75 {N(r + 12)}:0.25' R:0.25 {N(r + 24)}:0.25' R:0.25"); return
    if kind == "half": SUB.bar(b, f"{N(r)}:2.5 R:0.5 {N(fifth)}:1"); RUB.bar(b, f"{N(r + 12)}:0.5' R:2.5 {N(r + 12)}:0.5' {N(fifth + 12)}:0.5'"); return


# ================= ドラム =================
FOUR = "X...X...X...X..."
DR = {"march": (FOUR, "....X..x....X.xx", "x.O.x.O.x.O.x.O."),
      "march2": ("X.......X.......", "....X..x....X...", "x.x.x.x.x.x.x.x."),
      "big16": (FOUR, "....X.......X..x", "xxOxxxOxxxOxxxOx"),
      "bounce": ("X.....X...X.....", "....X.......X...", "x.xxx.xxx.xxx.xx"),
      "run": (FOUR, "..X...X...X...X.", "xxxxxxxxxxxxxxxx"),
      "half": ("X.........X.....", "........X.......", "x...x...x...x..."),
      "camp": (NO, NO, "..x...x...x...x.")}
def dr(b, kind, fill=None, crash=False):
    k, s, h = DR[kind]
    if fill == "roll": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    elif fill == "toms": s = s[:8] + "........"; h = h[:8] + "........"; D.tom(b, "C4:0.25! A3:0.25 A3:0.25 F3:0.25 F3:0.25! D3:0.25 D3:0.5", 2.0)
    elif fill == "pull": k, s, h = k[:8] + "........", s[:8] + "........", h[:8] + "........"          # 後半で全員が引く（波の前）
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")
def pull(b):
    """波の前: 小節の後半で引いて、逆回しの音が吸いこむ"""
    REV.bar(b, "R:1 C4:3"); CYM.bar(b, "R:2 C4:2")
def wave(b, deep=True):
    """音の波: 1拍目で全員がいっせいに押し寄せる"""
    IMP.bar(b, ("C2" if deep else "E2") + ":4"); WSH.bar(b, "C4:1.5 R:2.5"); D.cym(b, "C2:4")
    held(SHIM, b, 70, "?:4!"); held(AAH, b, 64, "?:4")


# ================= 場面ごと =================
WAVE_IN = {"フック", "風が吹く", "嵐をこえる", "白いところへ"}
def needle(b, mode, soft_=True):
    """コンパスの針（この曲だけの音）: 2つの音でゆれて、5度上へ跳んで向きを指す（旋律の芯と同じ形）"""
    v = sorted(voice(S.chords[b], 82, 4)); x, y = v[-2], v[-1]; m = "," if soft_ else ""
    P = {"sway": f"{N(x)}:0.25{m} R:0.25 {N(y)}:0.25' R:0.75 {N(x)}:0.25{m} R:0.25 {N(y)}:0.25' R:1.75",
         "point": f"{N(x)}:0.25{m} {N(y)}:0.25' {N(x)}:0.25{m} {N(y)}:0.25' {N(x + 7)}:1.5! R:1.5",
         "spin": " ".join(f"{N(x if k % 2 == 0 else y)}:0.25{',' if k % 4 else ''}" for k in range(16)),
         "slow": f"{N(x)}:0.5{m} R:1.5 {N(y)}:0.5{m} R:1.5",
         "last": f"{N(x)}:0.25 {N(y)}:0.25' {N(x)}:0.25 {N(y)}:0.25' {N(x + 7)}:3!"}
    NEED.bar(b, P[mode])


for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    nxt = S.scene_of(b + 1)[0] if b + 1 < S.nb else ""
    pre_wave = last and nxt in WAVE_IN
    if n == "出発":
        if i < 2:                                     # ファンファーレ: 1拍目から全員が同じ旋律を1オクターブずつ重ねる
            f = FANF[i]
            put(LEAD, b, f); put(FANB, b, f, oct_=-1); put(TALKP, b, f); put(CNT, b, f, oct_=-1); put(BELLP, b, f, oct_=1) if i == 0 else None
            held(SAW, b, 64, "?:0.5! R:0.5 ?:3!" if i == 0 else "?:1.5! R:0.5 ?:2!"); held(AAH, b, 62, "?:4"); held(SHIM, b, 70, "?:4")
            chords(AKY, b, "X.......x...x...", 58); SUB.bar(b, f"{N(broot(ch))}:4!"); RUB.bar(b, f"{N(broot(ch) + 12)}:0.5! R:3.5")
            D.set(b, "X.......X.......", "X...........x.xx" if i == 0 else "X.......X..x.x.x", NO); D.cym(b, "C2:4")
            if i == 0: IMP.bar(b, "C2:4"); WSH.bar(b, "C4:1 R:3")
        elif i == 2:                                  # 和音をのばして、ドラムのロールで高まる
            put(LEAD, b, "F5:4!<"); put(FANB, b, "Bb4:4!<")
            held(SAW, b, 66, "?:4<"); held(BRS, b, 64, "?:4<"); held(AAH, b, 64, "?:4"); SUB.bar(b, f"{N(broot(ch))}:4"); tap(TALKP, b, "xxxxxxxxxxxxXXXX")
            D.set(b, "X...............", "x.x.x.x.xxxxXXXX", NO); D.tom(b, "D3:0.25 D3:0.25 F3:0.25 F3:0.25 A3:0.25! A3:0.25 C4:0.25! C4:0.25", 2.0)
            CYM.bar(b, "R:2 C4:2"); RIS.bar(b, "C4:4")
        elif i < 8:                                   # 主題の前半（5小節の句）: 主旋律・対旋律・行進のベース
            j = i - 3
            put(LEAD, b, THEME[j]); put(FANB, b, THEME[j], oct_=-1); put(CNT, b, COUNTER[j])
            (held(SAW, b, 66, "?:4") if j % 4 < 2 else chop(SAW, b, j))
            (dadada(BRS, b) if j == 3 else held(BRS, b, 64, ("?:0.75! R:0.75 ?:0.5' R:2", "R:1.5 ?:0.5' R:0.5 ?:1.5!")[j % 2]))
            held(AAH, b, 62, "?:4"); arp(GLK, b, up=j % 2 == 0); bass(b, "march"); dr(b, "march", crash=j == 0)
            if j == 0: wave(b)
        else:                                         # 全員が引いて、コンパスの針だけがゆれる → 向きを指す
            needle(b, "sway" if i == 8 else "point", soft_=False); held(SHIM, b, 64, "?:4" if i == 8 else "?:3 R:1")
            if i == 8:                                # 急に消さない: 和音とクワイアは鳴りを残して小さくなり、キックだけが少し歩く
                held(SAW, b, 66, "?:4>"); held(AAH, b, 62, "?:4>"); SUB.bar(b, f"{N(broot(ch))}:4"); dr(b, "half")
    elif n == "地図をひらく":                           # 地図をひらく: 小節のまん中から入る旋律。針が小さくゆれて、ときどき向きを指す
        put(FORM, b, GATE[i]); chords(AKY, b, ("x.....x.........", "x.......x.......")[i % 2], 60)
        needle(b, "point" if i % 4 == 3 else "sway")
        bass(b, "march" if i >= 4 else "hold"); dr(b, "march2" if i >= 4 else "half", crash=i == 4, fill="pull" if pre_wave else None)
        if i % 4 == 0: held(SHIM, b, 66, "R:0.5 ?:3.5<")
        if i >= 8: put(CNT, b, ("R:2.5 G4:0.5 Bb4:0.5 C5:0.5", "R:4", "R:2.5 Bb4:0.5 Db5:0.5 Eb5:0.5", "R:4")[i - 8])
        if i == 10: RIS.bar(b, "C4:8")
        if pre_wave: pull(b)
    elif n == "フック":                                 # 早めに短く1回だけ: 主題の後半
        s = (THEME[5], THEME[6], THEME[7], THEME[0])[i]
        put(LEAD, b, s); put(FANB, b, s, oct_=-1); put(CNT, b, COUNTER[(5, 6, 7, 0)[i]]); chop(SAW, b, i); held(AAH, b, 62, "?:4")
        (dadada(BRS, b) if i == 2 else held(BRS, b, 64, "?:0.75! R:0.75 ?:0.5' R:2")); tap(TALKP, b)
        bass(b, "march"); dr(b, "big16", fill="pull" if last else None)
        if i == 0: wave(b); needle(b, "point", soft_=False)
        if last: pull(b)
    elif n == "知らない道":                             # 知らない道: 1拍早く食って入る、はねる16分
        put(BELLP, b, (WALK + WALK[4:8])[i]); chords(AKY, b, ("x..x..x.........", "x.....x..x......")[i % 2], 60); bass(b, "bounce")
        dr(b, "bounce", crash=i in (0, 8), fill="roll" if i in (7, 15) else None)
        if i % 2 == 0: needle(b, "sway")
        if i >= 8: put(CNT, b, ("R:2 Bb4:0.5 C5:0.5 Eb5:1", "R:2.5 Eb5:0.5 D5:0.5 C5:0.5", "R:2 C5:0.5 Eb5:0.5 F5:1", "R:4")[i % 4])
        if i == 14: RIS.bar(b, "C4:8")
        if pre_wave: pull(b); dr(b, "bounce", fill="pull")
    elif n == "風が吹く":                               # ドロップ1: 主題を全部。刻み・連打・ダダダダン
        s = THEME[i]
        put(LEAD, b, s); put(FANB, b, s, oct_=-1); put(CNT, b, COUNTER[i]); chop(SAW, b, i); tap(TALKP, b, ("x.xxx.xxx.xxx.xx", "xxx.xxx.xxx.x.x.")[i % 2])
        (dadada(BRS, b) if i % 4 == 3 else held(BRS, b, 64, "?:0.75! R:0.75 ?:0.5' R:2")); held(AAH, b, 62, "?:4")
        bass(b, "drive"); dr(b, "big16", crash=i == 4, fill="toms" if last else None)
        if i == 0: wave(b)
    elif n == "迷う":                                   # 迷う（ハ短調）: 旋律が途中で途切れ、針がくるくる回る
        put(FORM, b, MAYOI[i]); needle(b, "spin" if i % 2 == 0 else "sway")
        held(SHIM, b, 62, "?:4" if not last else "?:2 R:2"); chords(AKY, b, "x.......x.......", 56) if not last else None
        if not last: bass(b, "half"); dr(b, "half")
        else: SUB.bar(b, f"{N(broot(ch))}:2 R:2"); dr(b, "half", fill="pull"); REV.bar(b, "R:3 C4:1")   # 間: 後半は全員が止まる
    elif n == "峠の上":                                 # 峠の上: 別の和音のサビ。高い所から下りる。主旋律をブラスで重ねる
        put(LEAD, b, PASS[i]); put(FANB, b, PASS[i], oct_=-1); held(SAW, b, 66, "?:4"); held(AAH, b, 62, "?:4")
        if i % 4 == 3: dadada(BRS, b)
        arp(GLK, b, "x.x.x.x.xxxxxxxx" if i % 2 else "x...x...x.x.x.x.", up=i % 2 == 0)
        bass(b, "half"); dr(b, "half", crash=i in (0, 4), fill="pull" if last else None)
        if i == 0: needle(b, "point", soft_=False); IMP.bar(b, "E2:4")
        if last: REV.bar(b, "R:2 C4:2")
    elif n == "夜":                                     # 夜: 引き返しかける。針は止まり、グロッケンとパッドだけ
        put(GLK, b, (CAMP + ["R:4", "R:2 C5:0.5 Eb5:0.5 G5:1", "Ab5:2 R:2", "R:4"])[i])
        chords(AKY, b, "x.......x.......", 56)
        held(SHIM, b, 64, "?:4"); SUB.bar(b, f"{N(broot(ch))}:4")
    elif n == "夜明け":                                 # 夜明け: 針がゆっくり戻ってくる。最後に向きを指す
        put(GEP, b, DAWN[i] if i < 7 else "Ab5:2 F5:2_"); chords(AKY, b, ("x.....x...x.....", "x.......x...x...")[i % 2], 56)
        held(SHIM, b, 66, ("R:1 ?:3<", "?:4", "?:3 R:1")[i % 3]); SUB.bar(b, f"{N(broot(ch))}:3 R:1")
        if i >= 2: needle(b, "point" if last else "slow" if i < 5 else "sway")
        if i >= 4: dr(b, "camp" if i < 6 else "half", fill="pull" if last else None)
        if i == 5: RIS.bar(b, "C4:12")
        if last: pull(b)
    elif n == "嵐をこえる":                             # ドロップ2（ハ短調）
        s = STORM[i % 4]
        put(LEAD, b, s); put(FANB, b, s, oct_=-1); chop(SAW, b, i); tap(TALKP, b, ("x.xxx.xxx.xxx.xx", "xxx.xxx.xxx.x.x.")[i % 2])
        (dadada(BRS, b) if i % 4 == 3 else held(BRS, b, 64, ("?:0.75! R:0.75 ?:0.5' R:2", "R:1.5 ?:0.5' R:0.5 ?:1.5!")[i % 2]))
        bass(b, "drive"); dr(b, "big16", crash=i in (0, 4), fill="toms" if last else None)
        if i == 0: wave(b)
    elif n == "走る":                                   # 走る: 倍の速さに感じるドラム。同じ音を連打してから跳ぶ
        s = (RUSH + RUSH[:3] + ["D6:2! R:2"])[i]
        put(BELLP, b, s); chords(AKY, b, "x..x..x...x..x..", 62)
        if i >= 8: put(CNT, b, COUNTER[i - 8])
        bass(b, "drive"); dr(b, "run", crash=i in (0, 8), fill="pull" if pre_wave else "roll" if i == 7 else None)
        if i >= 8 and i % 2 == 1: held(SAW, b, 66, "?:4")
        if i == 9: RIS.bar(b, "C4:8")
        if pre_wave: pull(b)
    elif n == "白いところへ":                           # いちばん大きいサビ: 主題＋頂上。全部の音を重ねる
        s = THEME[i] if i < 8 else TOP[i - 8]
        put(LEAD, b, s); put(FANB, b, s, oct_=-1); put(FORM, b, soft(s), oct_=-1)
        if i < 8: put(CNT, b, COUNTER[i])
        (chop(SAW, b, i) if i % 4 == 1 or i >= 8 else held(SAW, b, 66, "?:4"))
        (dadada(BRS, b) if i % 4 == 3 else held(BRS, b, 64, ("?:0.75! R:0.75 ?:0.5' R:2", "R:1.5 ?:0.5' R:0.5 ?:1.5!")[i % 2]))
        tap(TALKP, b, ("x.xxx.xxx.xxx.xx", "xxx.xxx.xxx.x.x.")[i % 2]); held(AAH, b, 62, "?:4"); arp(GLK, b, up=i % 2 == 0)
        bass(b, "march" if i < 8 else "drive"); dr(b, "march" if i < 8 else "big16", crash=i in (0, 4, 8, 10), fill="roll" if last else None)
        if i == 0: wave(b)
        if i == 10: IMP.bar(b, "E2:4"); needle(b, "point", soft_=False)
    elif n == "地図に描く":                             # ファンファーレの頭に戻って全員の一打。針が最後に向きを指して鳴り残る
        if i < 4:
            s = (ENDP[0], ENDP[1], ENDP[2], "Eb6:3 R:1")[i]
            put(LEAD, b, s); put(FANB, b, s, oct_=-1); held(SAW, b, 66, "?:4"); held(AAH, b, 62, "?:4")
            arp(GLK, b, "x...x...x.x.x.x." if i % 2 else "x.x.x.x.x.x.x.x.", up=i % 2 == 0); bass(b, "half")
            dr(b, "half", crash=i == 0, fill="roll" if i == 3 else None)
            if i == 2: RIS.bar(b, "C4:8")
        elif i == 4:
            f = FANF[0]; put(LEAD, b, f); put(FANB, b, f, oct_=-1); put(TALKP, b, f); put(CNT, b, f, oct_=-1)
            held(SAW, b, 64, "?:0.5! R:0.5 ?:3!"); held(AAH, b, 62, "?:4"); held(SHIM, b, 70, "?:4"); SUB.bar(b, f"{N(broot(ch))}:4!")
            D.set(b, "X.......X.......", "X.......X..xXXXX", NO); D.cym(b, "C2:4"); IMP.bar(b, "C2:4")
        else:
            v = sorted(voice(ch, 72, 4))
            for tr_ in (LEAD, TALKP, CNT, BELLP, GLK): tr_.bar(b, f"{N(v[-1] + 12 if tr_ in (LEAD, GLK) else v[-1])}:1!")
            put(FANB, b, "Eb5:1! R:3"); held(SAW, b, 64, "?:1.5! R:2.5"); held(BRS, b, 64, "?:1! R:3"); held(AAH, b, 62, "?:2 R:2")
            SUB.bar(b, f"{N(broot(ch))}:1.5! R:2.5"); RUB.bar(b, f"{N(broot(ch) + 12)}:0.5! R:3.5")
            D.set(b, "X...............", "X...............", NO); D.cym(b, "C2:4"); IMP.bar(b, "C2:4")
            needle(b, "last", soft_=False)

S.fade_out = 0
S.desc = ("仮: インスト。壮大な行進のエレクトロポップ・118・変ホ長調（嵐はハ短調）・電子の音だけ。長い旅に出る朝、地図の白いところへ。"
          "始まり方と音の重ね方をドラクエのように（旋律は自作）: 全員が重ねるファンファーレ → ドラムのロール → 主旋律・対旋律・行進のベースの主題。"
          "大きな場面の頭は、引いて吸いこんでから全員がいっせいに押し寄せる。最後はファンファーレの頭に戻って全員の一打。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"知らない道": -0.8, "迷う": -0.5, "走る": -1.0, "峠の上": 0.9, "白いところへ": 0.6}, swing=0.08, feel="tight", human=0.25, kick=0.95)
import json as _jj; _js = _jj.load(open(sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
for p_ in _js["parts"]:
    if p_.get("instrument") == "kick": p_["trigger"] = "knock"; p_["triggerVolume"] = 0.5
for k_, v_ in (("crash", 0.8), ("hihat", 0.85)): _js.setdefault("drumMix", {}).setdefault(k_, {})["level"] = v_
_jj.dump(_js, open(sys.argv[1], "w"), ensure_ascii=False)
open(sys.argv[1] + ".flags", "w").write("--drums crocell-punch --master -13.5 --widen 1.0 --space hall --space-wet 0.14")
