# SM 01「夏休みの窓」（仮）Summer Window — インスト。キーボードが主役のデジタルポップ。116・イ長調（花火のサビは変ロ長調）。134小節・約4分37秒。
# 2026-12-06 人間「キーボードメインのだんだん音が増えて行くデジタルポップを作成して。夏を感じたいの」
# 物語: 夏休みの朝。キーボード1台だけの部屋の窓を開けると、外の音が1つずつ流れこんでくる（ベース → ドラム → プラック → スーパーソウとベル → 2台目の鍵盤）。
#   昼には全部の音がそろって外へ飛び出す → 夕方の通り雨で、鍵盤とベースだけに戻る → 夜の花火で、調を半音上げて全員がいちばん大きく鳴る → また鍵盤1台に戻る。
# この曲だけの音: ラムネのビー玉が「カラン」と鳴る音（高い FM のベルを2回、短く）を句の切れ目に。
# 主役の鍵盤: 右手（旋律）と左手（8分と16分の分散和音）を別のトラックで弾く（人間の決まり: ピアノ系は左手と右手で弾くイメージ）。
from cc3_lib import *
from lm25_lib import tr_chord
import os as _os, sys as _sys, re as _re
VOCAL = False

S = Song("99", "natsu-mado", "夏休みの窓（仮）", "Summer Window", 116, 4, "A", "major", "デジタルポップ（キーボードが主役・インスト）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.35
VC = ["Amaj9", "C#m7", "Dmaj9", "E6"]
BC = ["F#m9", "Dmaj7", "Bm9", "Esus4|E"]
CC = ["Dmaj9", "E6", "C#m7", "F#m9", "Bm9", "E6", "Amaj9", "A7sus4|A7"]
UP = {}
SC = []
def scene(name, n, kind, chs, up=0):
    chs = (chs * (n // len(chs) + 1))[:n]; chs = [tr_chord(c, up) if "|" not in c else "|".join(tr_chord(x, up) for x in c.split("|")) for c in chs] if up else chs
    r = S.scene(name, n, kind, chs); SC.append(name)
    for b in r: UP[b] = up
scene("朝の部屋", 8, "intro", VC)         # 鍵盤1台だけ
scene("窓を開ける", 8, "verse", VC)       # ＋ベース
scene("自転車", 8, "verse", VC)           # ＋ドラム
scene("坂道", 8, "pre", BC)               # ＋プラック
scene("海が見える", 16, "chorus", CC)     # ＋スーパーソウとベル（全部そろう）
scene("昼の街", 8, "solo", VC)            # ＋2台目の鍵盤（ソロ）
scene("A2", 16, "verse", VC)
scene("B2", 8, "pre", BC)
scene("サビ2", 16, "chorus", CC)
scene("通り雨", 12, "bridge", ["F#m9", "Dmaj7", "Amaj7", "E6"])
scene("夕焼け", 6, "build", ["Dmaj9", "E6", "F#m9", "E6", "Dmaj9", "E7sus4"])
scene("花火", 16, "chorus", CC, up=1)
scene("また窓辺", 4, "outro", ["Amaj9", "Dmaj9", "Amaj9", "Amaj9"])
S.plain_scenes = tuple(SC)
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
def beats(s): return sum(float(_re.match(r"[0-9.]+", x.split(":")[1])[0]) for x in s.split())
def tr(s, k):
    """旋律を k 半音動かす"""
    if not k: return s
    out = []
    for x in s.split():
        if x.startswith("R"): out.append(x); continue
        m = _re.match(r"^([A-G][#b]?\d)(:.*)$", x); out.append(N(midi(m[1]) + k) + m[2])
    return " ".join(out)
def put(tr_, b, s): s = tr(s, UP.get(b, 0)); assert abs(beats(s) - 4) < 1e-3, (b, s, beats(s)); tr_.bar(b, s)

# ---- 旋律（右手）。夏らしく、明るく高く跳ねる。6th・9th の音を句の山に ----
VM = ["R:0.5 E5:0.5 C#5:0.5 E5:0.5 F#5:1 E5:1",
      "R:0.5 E5:0.5 G#5:0.5 E5:0.5 C#5:1.5 R:0.5",
      "R:0.5 F#5:0.5 A5:0.5 F#5:0.5 E5:0.5 C#5:0.5 E5:1",
      "C#5:1 B4:0.5 A4:0.5 B4:2",
      "R:0.5 E5:0.5 C#5:0.5 E5:0.5 F#5:1 E5:1",
      "R:0.5 E5:0.5 G#5:0.5 B5:0.5' C#6:1.5 R:0.5",
      "R:0.5 F#5:0.5 A5:0.5 F#5:0.5 E5:0.5 C#5:0.5 E5:1",
      "E5:1 F#5:0.5 G#5:0.5 A5:2"]
BM = ["C#5:0.75 A4:0.25 C#5:0.5 E5:0.5 G#5:1 F#5:1",
      "R:0.5 F#5:0.5 E5:0.5 C#5:0.5 A4:2",
      "B4:0.75 D5:0.25 F#5:0.5 A5:0.5 C#6:1 B5:1",
      "A5:1.5 R:0.5 G#5:0.5 B5:0.5 E6:1"]
CM = ["A5:0.5! F#5:0.25 A5:0.25 C#6:1 B5:0.5 A5:0.5 E5:1",
      "R:0.5 E5:0.5 G#5:0.5 B5:0.5 C#6:1.5 B5:0.5",
      "C#6:0.5! B5:0.25 G#5:0.25 E5:1 R:0.5 G#5:0.5 B5:1",
      "A5:0.75 G#5:0.25 F#5:1 C#5:1 E5:1",
      "D6:0.5! C#6:0.25 B5:0.25 F#5:1 A5:0.5 B5:0.5 C#6:1",
      "B5:1 G#5:0.5 E5:0.5 F#5:0.5 G#5:0.5 B5:1",
      "C#6:1.5 B5:0.5 A5:0.5 E5:0.5 C#5:1",
      "D5:1 E5:0.5 G5:0.5 A5:2"]
CM2 = CM[:6] + ["C#6:0.5! E6:0.5' C#6:0.5 B5:0.5 A5:1 E5:1", "D5:1 E5:0.5 G5:0.5 A5:2"]   # 2回目の後半は1回だけ高い E6
RAIN = ["R:1 C#5:2 A4:1", "R:0.5 F#4:0.5 A4:0.5 C#5:0.5 E5:2", "R:1 E5:1.5 C#5:0.5 B4:1", "G#4:2 B4:2"]
SOLO = ["E6:0.25 C#6:0.25 A5:0.25 E5:0.25 C#6:0.25 A5:0.25 E5:0.25 C#5:0.25 R:0.5 B5:0.5 A5:0.5 E5:0.5",
        "G#5:0.25 E5:0.25 C#5:0.25 G#4:0.25 B4:0.25 C#5:0.25 E5:0.25 G#5:0.25 C#6:1.5 R:0.5",
        "A5:0.25 F#5:0.25 D5:0.25 A4:0.25 C#5:0.25 E5:0.25 F#5:0.25 A5:0.25 R:0.5 C#6:0.5 E6:0.5 C#6:0.5",
        "B5:0.25 G#5:0.25 E5:0.25 C#5:0.25 B4:0.25 C#5:0.25 E5:0.25 G#5:0.25 B5:2"]

RHK = S.track("主役の鍵盤・右手（旋律）", "keys", patch="kfbDxTineEp", volume=0.05, pan=0.05, reverb=0.2, fx=[LP(5600), DL(0.75, 0.1, 0.2)])
LHK = [S.track(f"主役の鍵盤・左手（分散和音）{i + 1}", "keys", patch="kfbDxTineEp", volume=0.035, pan=(-0.25, 0.1)[i], reverb=0.2, fx=[HP(90), LP(4200)]) for i in range(2)]
K2 = S.track("2台目の鍵盤（きらめくシンセキー）", "keys", patch="surgeKeysBellPiano", volume=0.035, pan=0.3, reverb=0.25, fx=[LP(5800), DL(0.5, 0.14, 0.22)])
BASS = S.track("はずむベース", "bass", patch="kfbRubberBass", volume=0.06, pan=0, duck=0.2, fx=[LP(1900)])
SUBB = S.track("サブベース", "bass", patch="kfbSub", volume=0.04, pan=0, duck=0.25)
PLK = S.track("プラック（16分のアルペジオ）", "lead", patch="kfbSnapPluck", volume=0.03, pan=-0.3, reverb=0.2, fx=[LP(5200), DL(0.75, 0.2, 0.3)])
SAW = [S.track(f"明るいスーパーソウ{i + 1}", "pad", patch="kfbSupersaw", volume=0.018, pan=(-0.5, 0.5, 0.0)[i], reverb=0.25, duck=DUCK, fx=rack_supersaw(200, 4600)) for i in range(3)]
BEL = S.track("きらめくベル（旋律の1オクターブ上）", "bell", patch="kfbBrightBells", volume=0.025, pan=0.2, reverb=0.3, fx=[LP(4800)])
MRB = S.track("ラムネのビー玉（カラン）", "lead", patch="kfbFmBellPluck", volume=0.03, pan=0.35, reverb=0.35, fx=[LP(7000), DL(0.375, 0.25, 0.3)])
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.024, pan=0, reverb=0.3)
BIG = [S.track(f"サビの頭の太い和音（盛大な一打）{i + 1}", "pad", patch="kfbSawStab", volume=0.03, pan=(-0.5, 0.5, 0.0, -0.25, 0.25)[i], reverb=0.35, fx=[HP(180), LP(5200)]) for i in range(5)]
IMP = S.track("インパクト", "impactHit", volume=0.045, pan=0.0, reverb=0.4)

def held(trs, b, c, s_):
    v = sorted(voice(S.chords[b].split("|")[0], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s_.replace("?", N(v[j])))
def root_of(b, half=0, lo=33):
    cs = S.chords[b].split("|"); return low_root(cs[min(half, len(cs) - 1)], lo)
def lhand(b, kind):
    """左手: 低い根音（下の声）と、まん中の分散和音（上の声）。kind で8分・16分・のばすを変える"""
    cs = S.chords[b].split("|"); outs = ["", ""]
    for h, ch in enumerate(cs):
        L = 4 / len(cs); r = low_root(ch, 40); v = sorted(voice(ch, 57, 3))
        if kind == "hold": outs[0] += f" {N(r)}:{L:g}"; outs[1] += f" {N(v[0])}:{L / 2:g} {N(v[1])}:{L / 2:g}"
        elif kind == "hold2": outs[0] += f" {N(r)}:{L / 2:g} R:{L / 2:g}"; outs[1] += f" {N(v[0])}:{L / 2:g} R:{L / 2:g}"
        elif kind == "eighth":
            outs[0] += f" {N(r)}:{L / 2:g} {N(r + 7)}:{L / 2:g}"
            seq = [v[0], v[1], v[2], v[1]] * 4; outs[1] += " " + " ".join(f"{N(seq[k])}:0.5" for k in range(int(L * 2)))
        elif kind == "sixteen":
            outs[0] += f" {N(r)}:{L / 4:g}! R:{L / 4:g} {N(r)}:{L / 4:g} {N(r + 12)}:{L / 4:g}'"
            seq = [v[0], v[2], v[1], v[2]] * 8; outs[1] += " " + " ".join(f"{N(seq[k])}:0.25" for k in range(int(L * 4)))
    LHK[0].bar(b, outs[0].strip()); LHK[1].bar(b, outs[1].strip())
def bass(b, kind):
    r = root_of(b); r2 = root_of(b, 1)
    if kind == "walk": BASS.bar(b, f"{N(r)}:0.75! {N(r)}:0.25 R:0.5 {N(r + 12)}:0.5' {N(r2)}:0.75 {N(r2 + 7)}:0.25 R:0.5 {N(r2)}:0.5")
    elif kind == "bounce": BASS.bar(b, f"{N(r)}:0.5! R:0.25 {N(r)}:0.25 {N(r + 12)}:0.5' {N(r)}:0.5 R:0.25 {N(r2)}:0.25 {N(r2 + 12)}:0.5' {N(r2 + 7)}:0.5 {N(r2)}:0.5"); SUBB.bar(b, f"{N(r)}:2 {N(r2)}:2")
    elif kind == "hold": BASS.bar(b, f"{N(r)}:4")
NOPLK = True   # v6（人間「プラックやめようか」）: プラックの16分のアルペジオは全部外す
def arp(b, c=76):
    if NOPLK: return
    v = sorted(voice(S.chords[b].split("|")[0], c, 4)); seq = (v + [v[-1] + 12] + v[::-1][:-1]) * 4; PLK.bar(b, " ".join(f"{N(seq[k])}:0.25" for k in range(16)))
def chords(b, pat): scoop_chords(S, SAW, b, pat, 64, scoop=False)
def marble(b, at=3.0):
    """ラムネのビー玉: 高い2音の「カラン」"""
    MRB.bar(b, f"R:{at:g} {N(97 + UP.get(b, 0))}:0.125 {N(92 + UP.get(b, 0))}:{1 - at % 1 - 0.125 if at % 1 else 0.875:g}" + (f" R:{4 - at - 1:g}" if 4 - at - 1 > 1e-6 else ""))
DR = {"light": ("X.......X.......", "....x.......x...", "x.x.x.x.x.x.x.x."),           # 自転車: キックとリム（軽く）
      "pop": ("X.....X.X.......", "....X.......X...", "xxxxxxxxxxxxxxxx"),
      "popb": ("X.....X.X..X....", "....X.......X..x", "x.xxx.xxx.xxx.xx"),
      "ride": ("X.......X.X.....", "....X.......X...", "x.x.x.x.x.x.x.x."),
      "half": ("X...............", "........X.......", "x...x...x...x...")}
def dr(b, kind, crash=False, fill=None):
    k, s, h = DR[kind]
    if fill == "4": s = s[:8] + "x.x.xxXX"; h = h[:8] + "........"
    if fill == "8": s = s[:12] + "xxXX"; h = h[:12] + "...."
    D.set(b, k, s, h)
    if crash: D.cym(b, "C2:4")

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "朝の部屋":                                   # 鍵盤1台だけ（右手の旋律と、左手の8分の分散和音）
        put(RHK, b, VM[i]); lhand(b, "hold" if i < 4 else "eighth")
        if i in (3, 7): marble(b)
    elif n == "窓を開ける":                               # ＋はずむベース
        put(RHK, b, VM[i]); lhand(b, "eighth"); bass(b, "walk")
        if i == 7: marble(b)
    elif n == "自転車":                                   # ＋ドラム（軽く）
        put(RHK, b, VM[i]); lhand(b, "eighth"); bass(b, "walk"); dr(b, "light", fill="4" if last else None)
        if i == 3: marble(b)
    elif n in ("坂道", "B2"):                             # v5（人間「減らして完全に音がきえて、盛大にサビが始まる」）: 音の種類を1小節ごとに減らし、最後の1小節はまるごと無音
        #   5小節め: 全員 → 6小節め: プラックとハイハットが抜ける → 7小節め: ドラムとベースが抜け、鍵盤だけ → 8小節め: 完全に無音 → サビの1拍めで盛大に
        if i < 7: put(RHK, b, BM[i % 4] if i < 6 else "A5:2 G#5:1 R:1"); lhand(b, "sixteen" if i < 5 else ("eighth" if i == 5 else "hold"))
        if i < 6: bass(b, "bounce")
        if i < 5: arp(b); dr(b, "pop")
        elif i == 5: D.set(b, "X.....X.X.......", "....X.......X...", NO)
        elif i == 7: D.set(b, NO, NO, NO)
    elif n in ("海が見える", "サビ2", "花火"):            # サビ: 全部そろう。ベルが旋律の1オクターブ上を重ねる。花火は調を半音上げる
        line = (CM2 if n != "海が見える" else CM)[i % 8]
        put(RHK, b, line); put(BEL, b, " ".join(x if x.startswith("R") else _re.sub(r"(\d)(:)", lambda m: str(int(m[1]) + 1) + m[2], x, count=1) for x in line.split()))
        lhand(b, "sixteen"); bass(b, "bounce"); chords(b, ("x..x..x.x..x.x..", "x.x..x..x.x..x..")[i % 2]); arp(b, 79)
        dr(b, "pop" if i % 8 < 4 else "popb", crash=i % 8 == 0, fill="8" if i % 8 == 7 else None)
        if i % 8 == 7: marble(b, 3.5)
        if i == 0:                                                                      # 無音のあと、1拍めで盛大に: インパクト・クラッシュ・太い和音の一打・ベルのかけ上がり
            IMP.bar(b, "C2:4"); D.cym(b, "C2:4"); held(BIG, b, 62, "?:2! R:2")
            v_ = sorted(voice(S.chords[b].split("|")[0], 84, 4)); MRB.bar(b, " ".join(f"{N(x)}:0.125" for x in v_) + f" {N(v_[-1] + 12)}:3.5")
        if n == "花火" and i >= 8: K2.bar(b, " ".join(f"{N(x)}:0.5" for x in (sorted(voice(S.chords[b].split('|')[0], 84, 4)) * 2)))
    elif n == "昼の街":                                   # ＋2台目の鍵盤のソロ（主役の右手は休み・左手は続ける）
        put(K2, b, SOLO[i % 4]); lhand(b, "sixteen"); bass(b, "bounce"); chords(b, "x.......x......."); dr(b, "ride", fill="4" if last else None)
        if i in (1, 5): marble(b)
    elif n == "A2":                                       # A2: 全部の音がいるが軽めに（ライドで刻む）。後半は2台目の鍵盤が合いの手
        put(RHK, b, VM[i % 8]); lhand(b, "eighth"); bass(b, "walk"); dr(b, "ride" if i < 8 else "pop", fill="4" if i % 8 == 7 else None)
        if i >= 8 and i % 2 == 1: K2.bar(b, "R:3 " + " ".join(f"{N(x)}:0.25" for x in sorted(voice(S.chords[b].split('|')[0], 84, 4))))
        if i >= 4: arp(b)
    elif n == "通り雨":                                   # 通り雨: 鍵盤とベースだけに戻る（ゆっくりの旋律）。最後の2小節でドラムが戻る
        put(RHK, b, RAIN[i % 4]); lhand(b, "hold" if i < 8 else "eighth"); bass(b, "hold")
        if i >= 10: dr(b, "half", fill="4" if last else None)
        if i in (3, 11): marble(b)
    elif n == "夕焼け":                                   # 夕焼け → 花火の前: 音の種類を減らして、最後の1小節は完全に無音 → 花火のサビが盛大に始まる
        if i < 5: put(RHK, b, ["E5:2 F#5:2", "G#5:2 B5:2", "A5:2 C#6:2", "B5:2 E6:2", "F#6:2 E6:1 R:1"][i]); lhand(b, ("sixteen", "sixteen", "eighth", "eighth", "hold")[i])
        if i < 3: bass(b, "bounce" if i < 2 else "walk")
        if i < 2: arp(b); dr(b, "pop")
        elif i == 2: D.set(b, "X.....X.X.......", "....X.......X...", NO)
    elif n == "また窓辺":                                 # また鍵盤1台だけ。最後はビー玉が1回だけ鳴る
        put(RHK, b, ["R:0.5 E5:0.5 C#5:0.5 E5:0.5 F#5:1 E5:1", "R:0.5 F#5:0.5 A5:0.5 F#5:0.5 E5:2", "C#5:1 B4:0.5 A4:0.5 E5:2", "A4:4"][i]); lhand(b, "hold")
        if i == 3: marble(b, 1.0)

S.fade_out = 0
S.desc = ("仮: インスト。キーボードが主役のデジタルポップ。116・イ長調（花火のサビは変ロ長調）。夏休みの朝、鍵盤1台だけの部屋の窓を開けると、"
          "外の音が1つずつ流れこんでくる（ベース → ドラム → プラック → スーパーソウとベル → 2台目の鍵盤）。通り雨で鍵盤とベースだけに戻り、"
          "夜の花火で調を上げて全員で鳴る。最後はまた鍵盤1台に戻る。ラムネのビー玉の「カラン」が句の切れ目に鳴る。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(_sys.argv[1], S, False, "clear", gains={"朝の部屋": 2.6, "窓を開ける": 2.0, "自転車": 1.7, "坂道": 1.5, "海が見える": 1.3, "昼の街": 1.5, "A2": 1.5, "B2": 1.5,
                                             "サビ2": 1.35, "通り雨": 2.0, "夕焼け": 1.6, "花火": 1.3, "また窓辺": 2.4},
     swing=0.05, feel="tight", human=0.3, kick=0.9)
import json as _jj; _js = _jj.load(open(_sys.argv[1]))
_js["parts"] = [p_ for p_ in _js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
# ミックスダウン（dB）: v1（8.28）のサビ1（33〜40小節）を測った: 主役の鍵盤 -23.6・ベース -25.9・ドラム -28.5・プラック -40.7・ベル -42.7・スーパーソウ -46.5。
#   「だんだん音が増える」曲なのに、増えた音（プラック・ベル・スーパーソウ）が鍵盤より 17〜23dB 小さくて聞こえない → プラック +8・ベル +8・スーパーソウ +10、ベース -2.5。測り直すとベルの高い所が +11dB とがる → ベル +6 にして 4800Hz より上を丸める
MIXDB = {"プラック": 8, "きらめくベル": 6, "明るいスーパーソウ": 10, "はずむベース": -2.5, "サブベース": -2.5}
# v4（人間「静けさは音を小さくするんじゃなくて、音の種類を減らして無くしてく感じ」）: v3 の「全部のパートを少しずつ小さくする」はやめた。音の種類を1小節ごとに減らしていく
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in _js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
_jj.dump(_js, open(_sys.argv[1], "w"), ensure_ascii=False)
