# UG 11「消灯ランデブー」（仮）Lights-Out Rendezvous — インスト。アンダーグラウンドのヒップホップ × Kawaii future bass。4分の4・120・嬰ヘ短調。143小節・約4分46秒。
#
# 2026-11-29 人間「kawaiifutureベースでヒップホップ、テンポ120。アンダーグラウンド的な曲。シンセ、キーボード、FX。グルーヴを感じる曲。コンセプトは闇の中の恋。」
#   歌の指定がないのでインスト（照れたら負けと同じ）。
# 調べたこと（アンダーグラウンドのヒップホップ）: 固いキックと乾いたスネア、はねは控えめ、間をあける（少ない音が持ち味）、テープのヒス・レコードのノイズ・
#   軽いざらつき、きっちりそろえすぎない。暗い曲は ドラムを少なく・スネアを重く・短い暗い句と大きな間。→ 下のドラム・ノイズ・間の作り方に入れた。
# 形: くじ（tools/vt3/form_dice.py --skeleton 2913 270 120 --min-chorus 2 --not-start ベースだけ --not-start いきなり歌 --grooves funk16,bounce,laid）。
#   始まり＝ドラムだけ（→ 物語の足音に作りかえた前奏）／終わり＝だんだん楽器が抜けて1つだけ残る（残るのはライターのベル）。
#   リズム＝ファンクの16分（主）・はねる16分（静かな場面）。ハイハットは間引いて、アンダーグラウンドらしく少なく。
# 物語: 停電した夜の地下の街。灯りが全部消えた中で、足音と息づかいだけでおたがいを探す。見えないから言えることがある。最後にひとつだけライターの火が灯る。
# 前奏の中身（物語から作る）: 電気の「じー」→「パチン」と消える → 遠くの足音（こもった音から近づく）→ 反対側からもう1人の足音（3つと2つのずれた歩幅）
#   → 2人の歩幅がそろった1歩で止まる → ライターの火（ベル）。
# この曲だけのもの: 「ふたりの足音」＝ 付点4分（3つ）と4分（2つ）のずれた歩幅。前奏の足音で始まり、フックでは FMエレピ と ベル の かけ合い（3対2）になる。
#   にせの立ち上げは「灯りが点きそうで点かない」＝グリッチ（またたき）で静かな場面へ落とす。
# 音: キーボード＝ほこりっぽいエレピ（surgeKeysLightEp・左手と右手）・FMエレピ（surgeKeysFmEPiano135・細かい刻み）／シンセ＝声のようなリード（surgeFormantPulse）・
#   暗いパッド（kfbSparklePad を低く切る）・ベース2つ（kfbSub＋surgeBassWarmSquare。すべる音は使わない）・ライターのベル（surgeBell1）／
#   FX＝kawaiiFx（レコードのパチパチ・指パッチン・リム・上がる音・下がる音・逆回し・当たる音・低く落ちる音・グリッチ）。スクラッチと音の高さが動く音は使わない。
#   リード・エレピ・ベルは、鳴りはじめの音の高さを測った（動かない）。surgePadVerbPad は音程がはっきりしないので使わない。
from vocalo_lib import *
from groove_lib import Groove
import re as _re, os as _os
VOCAL = _os.environ.get("VB_VOCAL") == "1"                                             # 2026-11-29 人間「あ、ボカロ曲にして」→ VB_VOCAL=1 で歌入り（声はクリア1種類）

S = Song("47", "kurayami", "消灯ランデブー（仮）", "Lights-Out Rendezvous", 120, 4, "F#", "minor", "インスト（アンダーグラウンドのヒップホップ × Kawaii future bass）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
KA = Key("F#", "minor")
CH = ["F#m9", "Dmaj7", "Bm9", "C#7sus4", "F#m9", "A/E", "Dmaj7", "Dm6"]               # サビ: i → VI → iv → V(sus) ／ i → III/5 → VI → iv6（短調の中の、長調から借りた暗い和音で止まる）
CH2 = ["Bm9", "C#7sus4", "Amaj7", "F#m9", "Dmaj7", "Em9", "Gmaj7", "C#7sus4"]         # 別の和音のサビ: iv → V → III → i ／ VI → vii(m9) → bII（半音上の暗い和音）→ V
AA = ["F#m9", "Gmaj7"] * 4                                                             # A: i と bII を行き来する（地下の暗さ）
NEW = ["Amaj7", "E/G#", "F#m9", "Dmaj7", "Bm9", "C#7sus4"] * 2
SC = []


def scene(name, n, kind, chs):
    assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)


scene("前奏", 8, "intro", ["F#m9"] * 8)
scene("A1", 8, "verse", AA)
scene("サビ1", 8, "chorus", CH)
scene("点かない", 4, "pre", ["Bm9", "C#7sus4", "Dmaj7", "C#7sus4"])
scene("A2", 8, "verse", AA)
scene("ひそひそ", 12, "verse", ["F#m9", "F#m9", "Gmaj7", "Gmaj7"] * 3)
scene("サビ2", 12, "chorus", CH + CH[:4])
scene("フック", 8, "break", CH)
scene("サビ3", 8, "chorus", CH2)
scene("サビ半", 8, "chorus", CH)
scene("手", 12, "verse", NEW)
scene("A倍", 8, "verse", AA)
scene("ソロ", 4, "solo", ["Dmaj7", "C#7sus4", "F#m9", "F#m9"])
scene("静か", 12, "bridge", ["Dmaj7", "Dm6", "F#m9", "F#m9"] * 3)
scene("サビ4", 16, "chorus", CH2 * 2)
scene("火", 7, "outro", ["Dmaj7", "Dm6", "F#m9", "F#m9", "Dmaj7", "Dm6", "F#m9"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.25

D = S.drumkit(); N = lambda m: nm(m); FXH = {}
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
KB = [S.track(f"エレピ（左手の和音）{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.12, pan=(-0.2, 0.0, 0.16, -0.06)[i], reverb=0.16, fx=[LP(4200)]) for i in range(4)]
KM = S.track("エレピ（右手の句）", "keys", patch="surgeKeysLightEp", volume=0.17, pan=-0.12, reverb=0.18, fx=[LP(4800), {"type": "delay", "beats": 0.75, "mix": 0.1, "feedback": 0.25}])
FM = S.track("FMエレピ（細かい刻み）", "keys", patch="surgeKeysFmEPiano135", volume=0.07, pan=0.3, reverb=0.22, fx=[LP(5000), {"type": "pingpong", "beats": 0.75, "mix": 0.18, "feedback": 0.3}])
LEAD = S.track("声のようなリード（フォルマント）", "lead", patch="surgeFormantPulse", volume=0.1, mono=True, pan=0.05, reverb=0.28, fx=[LP(3800), {"type": "delay", "beats": 0.75, "mix": 0.14, "feedback": 0.28}])
BELL = S.track("ライターのベル", "lead", patch="surgeBell1", volume=0.09, pan=0.22, reverb=0.4, fx=[LP(6500)])
PAD = [S.track(f"暗いパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.055, pan=(-0.3, 0.3, 0)[i], reverb=0.4, fx=[LP(2600)]) for i in range(3)]
SUB = S.track("ベース（低い正弦波）", "bass", patch="kfbSub", volume=0.22, pan=0, gainDb=-5)
BSQ = S.track("ベース（あたたかい矩形波）", "bass", patch="surgeBassWarmSquare", volume=0.07, pan=0, fx=[LP(900)])
HUM = S.track("電気のじー（前奏だけ）", "bass", patch="surgeBassWarmSquare", volume=0.03, pan=0, fx=[LP(400)])
FX = lambda name, v, pn=0.0, fx=None: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=0.12, modulate=False, **({"fx": fx} if fx else {}))
STEP_FAR, STEP_A, STEP_B = FX("足音（遠く・こもった音）", 0.22, -0.35, [LP(700)]), FX("足音（わたし）", 0.15, -0.4), FX("足音（きみ）", 0.15, 0.4)
CRK = FX("レコードのパチパチ", 0.035, 0.0)
SNAP = FX("指パッチン（スイッチ・ライター）", 0.06, 0.1)
FXT = S.track("効果音（上がる音・下がる音・逆回し・当たる音・低く落ちる音・グリッチ）", "guitar", patch="kawaiiFx", volume=0.06, pan=0.1, reverb=0.3, modulate=False)
FXK = {"riser": "F#4", "down": "G4", "rev": "G#4", "impact": "G5", "subdrop": "G#5", "glitch": "D#6"}
def fxh(b, at, name, L): FXH.setdefault(b, []).append((at, name, min(L, 4 - at)))


def grid(tr, b, pat, key):
    out = []; i = 0; pat = pat.replace(" ", ""); assert len(pat) == 16, pat
    while i < 16:
        if pat[i] in "Xx": out.append(f"{key}:0.25"); i += 1
        else:
            L = 1
            while i + L < 16 and pat[i + L] not in "Xx": L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    tr.bar(b, " ".join(out))


def cutp(pat, stop):
    k = int(stop * 4); return pat[:k] + "." * (16 - k)


NO = "." * 16
GM = Groove("funk16"); GQ = Groove("bounce")
def thin(h):
    """アンダーグラウンドらしく、ハイハットを間引く（ゴーストの o を消し、裏の16分を半分に）"""
    return "".join("." if c == "o" else ("." if (c == "x" and i % 4 == 3) else c) for i, c in enumerate(h))


def drums(b, i, g=None, hat="thin", stop=None, ride=False):
    g = g or GM; k, s, h = g.K[i % 4], g.S[i % 4], g.H[i % 4]
    if hat == "thin": h = thin(h)
    elif hat == "8": h = "X.x.X.x.X.x.X.x."
    elif hat == "none": h = NO
    if stop is not None: k, s, h = cutp(k, stop), cutp(s, stop), cutp(h, stop)
    D.set(b, k, s, h)


def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); root, rest = m[1], m[2]
    return root, ("m" in rest and not rest.startswith("maj"))


def bass(b, pat, sq=True):
    """ベース。r＝根音 R＝1オクターブ上 5＝5度 7＝7度（短7度）3＝3度 -＝のばす .＝休み。正弦波と矩形波（1オクターブ上）を重ねる"""
    ch = S.chords[b]; r = low(ch, "E1"); _, minor = simple(ch)
    off = {"r": 0, "R": 12, "5": 7, "7": 10, "3": 3 if minor else 4}; o1, o2 = [], []; i = 0
    while i < 16:
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        if pat[i] == ".": o1.append(f"R:{L * 0.25:g}"); o2.append(f"R:{L * 0.25:g}")
        else: n_ = r + off[pat[i]]; o1.append(f"{N(n_)}:{L * 0.25:g}"); o2.append(f"{N(n_ + 12)}:{L * 0.25:g}")
        i += L
    SUB.bar(b, " ".join(o1))
    if sq: BSQ.bar(b, " ".join(o2))


def _ch(tracks, b, pat, center, n, short=None):
    v = sorted(voice(S.chords[b], center, n))
    for j in range(n):
        out = []; i = 0
        while i < 16:
            L = 1
            while i + L < 16 and pat[i + L] == "-": L += 1
            if pat[i] == ".": out.append(f"R:{L * 0.25:g}")
            else:
                d = L * 0.25 if short is None else min(L * 0.25, short)
                out.append(f"{N(v[j])}:{d:g}")
                if L * 0.25 - d > 1e-6: out.append(f"R:{L * 0.25 - d:g}")
            i += L
        tracks[j].bar(b, " ".join(out))


def keys(b, pat, center=60, short=None): _ch(KB, b, pat, center, 4, short)       # 左手の和音（低め）
def pad(b, center=60, pat="x---------------"): _ch(PAD, b, pat, center, 3)


def one(tr, b, pat, center=79, k=0, oct=0):
    """和音の音を1つずつ、型の x の所に置く"""
    t = sorted(voice(S.chords[b], center, 4)); out = []; i = 0; c = k
    while i < 16:
        if pat[i] == "x":
            L = 1
            while i + L < 16 and pat[i + L] == "-": L += 1
            out.append(f"{N(t[c % 4] + 12 * oct)}:{L * 0.25:g}"); c += 1; i += L
        else:
            L = 1
            while i + L < 16 and pat[i + L] not in "x": L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    tr.bar(b, " ".join(out))


def fast(b, k=0, half=False):
    """32分で FMエレピ → ベル → 右手のエレピ を1音ずつ回す（ひそひそ話の速い刻み）。half なら前半2拍だけ"""
    t = sorted(voice(S.chords[b], 72, 4)); seq = t + [x + 12 for x in t]; seq = seq + seq[::-1]
    lanes = [FM, BELL, KM]; outs = [[] for _ in lanes]; n = 16 if half else 32
    for j in range(32):
        for li in range(3):
            if j < n and j % 3 == li: outs[li].append(f"{N(seq[(j + k) % len(seq)])}:0.125")
            else: outs[li].append("R:0.125")
    for tr, o in zip(lanes, outs):
        merged = []; acc = 0.0
        for x in o:
            if x.startswith("R:"): acc += 0.125
            else:
                if acc: merged.append(f"R:{acc:g}"); acc = 0.0
                merged.append(x)
        if acc: merged.append(f"R:{acc:g}")
        tr.bar(b, " ".join(merged))


def theme(name, lines, tr=None, up=0, start=0):
    bars = S.sc(name)[start:]; ls = [x.strip() for x in " | ".join(lines).split("|")]; assert len(ls) <= len(bars), (name, len(ls), len(bars))
    for b, l in zip(bars, ls):
        assert abs(sum(float(y.split(":")[1]) for y in l.split()) - 4) < 1e-6, (name, l)
        if l != "R:4": (tr or LEAD).bar(b, KA.mel(l, oct=4 + up))


# ---- 旋律（声のようなリード。1＝F#4）。くじの「旋律の句」に合わせて場面ごとに形を変える ----
A_L = ["R:1 1:0.5 3:0.5 5:1 R:1", "4:0.75 3:0.25 1:1 R:2", "R:1 1:0.5 3:0.5 6:1 R:1", "5:1.5 R:2.5",                         # 2小節の句（低い 1 から 6度上へ跳ぶ）
       "R:1 3:0.5 5:0.5 1':1 R:1", "7:0.75 6:0.25 5:1 R:2", "R:1 5:0.5 4:0.5 3:1 R:1", "1:2 R:2"]
C1 = ["R:2 5:0.5 1':0.75 3':0.75", "2':1 1':1 R:2", "R:2 4:0.5 6:0.75 1':0.75", "5:2 R:2",                                    # 小節のまん中から入る
      "R:2 5:0.5 1':0.75 4':0.75", "3':1 2':1 R:2", "R:2 4:0.5 6:0.75 2':0.75", "6:2 R:2"]
C2 = ["R:3 1':1", "3':1.5 2':0.5 1':1 R:1", "R:3 6:1", "1':1.5 7:0.5 5:1 R:1",                                                   # 1拍早く食って入る
      "R:3 1':1", "4':1.5 3':0.5 1':1 R:1", "R:3 2':1", "6:2 R:2"]
W_L = ["R:2.5 1:0.5 3:1", "5:4", "R:2.5 3:0.5 4:1", "6:4"]                                                                        # 休みから入って最後をのばす（ひそひそ）
CB1 = ["4':0.5 4':0.5 3':0.5 1':0.5 R:2", "5:0.5 5:0.5 1':0.5 4':0.5 R:2", "3':0.5 3':0.5 2':0.5 7:0.5 R:2", "1':0.5 1':0.5 7:0.5 5:0.5 R:2",   # 1小節の短い句をたたみかける
       "6:0.5 6:0.5 1':0.5 3':0.5 R:2", "4:0.5 6:0.5 1':0.5 4':0.5 R:2", "1':0.5 1':0.5 6:0.5 4:0.5 R:2", "4:1 5:3"]
SH = ["R:3 5:1", "1':4", "R:3 4:1", "5:4", "R:3 5:1", "3':4", "R:3 1':1", "6:4"]                                                 # 半分の速さ（1拍早く食う・長い音）
T_L = ["R:0.5 3:0.5 5:0.5 7:0.5 1':2", "7:1 5:1 R:2", "R:0.5 1:0.5 3:0.5 5:0.5 1':2", "6:1 3:1 R:2", "R:0.5 4:0.5 6:0.5 1':0.5 3':2", "1':1 5:1 R:2"]   # 2小節の句（手をつなぐ）
T_L2 = T_L[:5] + ["5:2 R:2"]
AD = ["1:0.25 1:0.25 3:0.25 R:0.25 5:0.5 R:0.5 1':0.5 R:1.5", "7:0.25 7:0.25 6:0.25 R:0.25 4:0.5 R:0.5 3:0.5 R:1.5"]            # A（倍の速さ）: 1小節の句をたたみかける
CB2 = ["R:3 1':1", "4':1.5 2':0.5 1':1 R:1", "R:3 3':1", "5':1.5 3':0.5 1':1 R:1", "R:3 6:1", "1':1.5 7:0.5 4:1 R:1", "R:3 4:1", "5:3 R:1",
       "R:3 3':1", "4':1.5 2':0.5 1':1 R:1", "R:3 5':1", "3':1.5 2':0.5 1':1 R:1", "R:3 3':1", "4':1.5 1':0.5 7:1 R:1", "R:3 4':1", "5:4"]
Q_L = ["R:1 6:1 1':2", "6:4", "5:4", "R:4", "R:1 1':1 3':2", "4':4", "3':4", "R:4", "R:1 3:1 6:2", "4:4", "1:4", "R:4"]           # 4小節のばす長い句（右手のエレピ）
LIGHT = "R:3 1'':0.25 5':0.75"                                                                                                  # ライターの火（ベル: 高い 1 → 5 と、灯る）

if not VOCAL:                                                                                    # 歌の版では、歌の旋律をなぞるリードは鳴らさない（歌がその役）
    theme("A1", A_L[:6], start=2); theme("A2", A_L); theme("サビ1", C1); theme("サビ2", C2 + C2[:4]); theme("ひそひそ", W_L * 3)
    theme("サビ3", CB1); theme("サビ半", SH); theme("手", T_L + T_L2); theme("A倍", AD * 4); theme("静か", Q_L, tr=KM, up=0); theme("サビ4", CB2)

# ================= 歌（1＝F#3。テトの歌いやすい G#3〜D5）=================
# 歌詞: 停電の夜、暗がりで手をのばす。見えないから言える。曲名の言葉（消灯・ランデブー）はそのまま使わない。言葉は少し比喩で（地下の星・手の中の炎）
V = Voice(S, vol=0.17, delay=0.2, bright=0.0, patch="kfbSineLead", low=False); LY = Lyrics(S)
BAD = []
def put(name, bars_s, segs, start=0):
    bars = S.sc(name)[start:]; lines = [x.strip() for x in bars_s.split("|")]; bars = bars[:len(lines)]
    assert len(lines) == len(bars), (name, len(lines), len(bars))
    for x in lines: assert abs(sum(float(y.split(":")[1]) for y in x.split()) - 4) < 1e-6, (name, x)
    nn = sum(1 for x in " ".join(lines).split() if not x.startswith("R")); mm = sum(mora(t) for t in segs)
    if nn != mm: BAD.append((name, nn, mm, [mora(t) for t in segs]))
    ml = [x if x == "R:4" else KA.mel(x, oct=3) for x in lines]
    for b, m in zip(bars, ml):
        if m != "R:4": V.bar(b, m)
    LY.flow(bars, ml, "/".join(segs), name)


put("A1", "R:1 1:0.5 1:0.5 3:0.5 5:0.5 4:0.5 3:0.5 | 4:0.5 3:0.5 1:1 R:2 | R:1 1:0.5 3:0.5 5:1 4:1 | 3:0.5 4:0.5 3:1 R:2 | "
          "R:1 5:0.5 5:0.5 1':0.5 7:0.5 5:0.5 3:0.5 | 4:0.5 6:0.5 4:0.5 3:1.5 R:1", ["ぶれーかーが", "おちた", "まっくらな", "まちで", "きみをさがす", "てさぐり"], start=2)   # 2小節の句
put("サビ1", "R:2 5:0.5 1':0.5 3':0.5 1':0.5 | 3':0.5 3':0.5 2':0.5 1':0.5 3':0.5 1':1 R:0.5 | R:2 4:0.5 6:0.5 1':0.5 6:0.5 | 5:0.5 4:0.5 5:0.5 1':1 5:1.5 | "
            "R:2 5:0.5 1':0.5 4':0.5 3':0.5 | 3':0.5 2':0.5 1':0.5 3':1.5 R:1 | R:2 6:0.5 1':0.5 3':0.5 2':0.5 | 3':1 4':1 6:2",
    ["くらやみで", "てをのばす", "ゆびさきが", "ふれたら", "もうひかりなんて", "いらないよねえ"])                                     # 小節のまん中から入る
put("A2", "R:1 1:0.5 1:0.5 3:0.5 5:0.5 4:0.5 3:0.5 | 4:0.5 3:0.5 1:0.5 1:1 R:1.5 | R:1 1:0.5 3:0.5 5:1 4:1 | 3:0.5 4:0.5 3:0.5 1:1 R:1.5 | "
          "R:1 5:0.5 5:0.5 1':0.5 7:0.5 5:0.5 3:0.5 | 4:0.5 6:0.5 4:0.5 3:1.5 R:1 | R:1 5:0.5 1':0.5 2':0.5 1':0.5 7:1 | 6:1.5 4:0.5 3:2",
    ["めがなれない", "そのまま", "いきだけ", "きこえる", "みえないから", "いえるの", "ほんとうの", "ことば"])
WP = "R:0.5 1:0.5 1:0.5 3:0.5 1:0.5 3:0.5 5:0.5 4:0.5 | 3:0.5 3:0.5 1:3"                                                  # 休みから入って最後をのばす（ひそひそ）
WQ = "R:0.5 4:0.5 4:0.5 3:0.5 4:0.5 6:0.5 4:0.5 3:0.5 | 3:0.5 3:0.5 4:3"
put("ひそひそ", " | ".join([WP, WQ] * 3), ["ひるまはずっとうそつき", "まっすぐいえないことば", "くらいからいえるんだ", "すこしこわいでもいい", "きみのこえもふるえた", "おなじだねぼくたちは"])
put("サビ2", "R:3 1':0.5 1':0.5 | 3':1.5 2':0.5 1':2 | R:3 4:0.5 6:0.5 | 1':1 5:1 4:0.5 5:1.5 | R:3 5:0.5 1':0.5 | 3':1 2':0.5 1':0.5 3':2 | "
            "R:3 6:0.5 1':0.5 | 3':1 4':1 6:2 | R:3 1':0.5 3':0.5 | 5':1 3':1 2':2 | R:3 6:0.5 1':0.5 | 2':1 1':1 5:0.5 5:1.5",
    ["ないしょだよ", "ふたりだけの", "ちかのほしを", "かぞえよう", "あいたいって", "いえないまま"])                                     # 1拍早く食って入る
put("サビ3", "4':0.5 3':0.5 1':0.5 6:0.5 R:2 | 5:0.5 1':0.5 2':0.5 1':0.5 R:2 | 3':0.5 3':0.5 2':0.5 1':0.5 3':0.5 R:1.5 | 1':0.5 1':0.5 7:0.5 5:0.5 3:0.5 R:1.5 | "
            "6:0.5 6:0.5 1':0.5 3':0.5 R:2 | 4:0.5 6:0.5 1':0.5 4':0.5 R:2 | 1':0.5 1':0.5 6:0.5 4:0.5 3:1 R:1 | 4:1 5:3",
    ["みえない", "きこえる", "ひかりより", "ねつがある", "くちびる", "そのさき", "いわないで", "ねえ"])                                 # 1小節の短い句をたたみかける
put("サビ半", "R:3 5:0.5 5:0.5 | 1':3 R:1 | R:3 4:0.5 6:0.5 | 5:3 R:1 | R:3 5:0.5 1':0.5 | 3':3 R:1 | R:3 1':0.5 3':0.5 | 4':4", ["とおく", "ちかく", "とけて", "ゆくよ"])   # 半分の速さ
TT = ("R:0.5 3:0.5 5:0.5 7:0.5 1':1 3':1 | 2':1 1':0.5 7:0.5 R:2 | R:0.5 1:0.5 3:0.5 5:0.5 1':1 3':1 | 6:1 3':1 1':2 | R:0.5 4:0.5 6:0.5 1':0.5 3':1 1':1 | 1':1 5:0.5 5:0.5 R:2 | "
      "R:0.5 3:0.5 5:0.5 7:0.5 1':1 3':1 | 2':1 1':0.5 7:0.5 R:2 | R:0.5 1:0.5 3:0.5 5:0.5 1':1 3':1 | 6:1 3':1 1':2 | R:0.5 4:0.5 6:0.5 1':0.5 3':1 1':1 | 5:1 5:1 R:2")
put("手", TT, ["つないだて", "のひら", "やみにひを", "ともす", "みちしるべ", "なんて", "いらないね", "ふたり", "このやみが", "すきだ", "きみがいる", "から"])   # 2小節の句
put("A倍", "1:0.5 1:0.5 3:0.5 5:0.5 R:2 | 4:0.5 4:0.5 3:0.5 1:0.5 R:2 | 5:0.5 5:0.5 1':0.5 7:0.5 5:0.5 R:1.5 | 6:0.5 6:0.5 4:0.5 3:0.5 R:2 | "
           "1:0.5 3:0.5 5:0.5 1':0.5 R:2 | 7:0.5 6:0.5 4:0.5 3:0.5 R:2 | 5:0.5 1':0.5 3':0.5 2':0.5 1':0.5 R:1.5 | 6:1 4:1 3:2",
    ["まだだよ", "あかりは", "つけないで", "このまま", "みえなく", "ていいよ", "てのなかの", "ほのお"])                                 # 1小節の短い句をたたみかける
put("静か", "R:1 6:1 1':2 | 6:2 4:2 | 5:4 | R:4 | R:1 1':1 3':2 | 4':2 3':2 | 1':4 | R:4 | R:1 3:1 6:2 | 4:4 | 3:2 1:2 | R:4", ["ほしもない", "そらのした", "ふたりきり"])   # 4小節のばす長い句
put("サビ4", "R:3 1':0.5 1':0.5 | 4':1.5 2':0.5 1':2 | R:3 3':0.5 3':0.5 | 5':1.5 3':0.5 1':2 | R:3 6:0.5 1':0.5 | 4':1.5 1':0.5 7:2 | R:3 4:0.5 6:0.5 | 5:4 | "
            "R:3 3':0.5 3':0.5 | 4':1.5 2':0.5 1':2 | R:3 5':0.5 5':0.5 | 4':1 3':1 1':2 | R:3 1':0.5 3':0.5 | 4':1.5 1':0.5 7:2 | R:3 4:0.5 6:0.5 | 5:4",
    ["このこえが", "とどくなら", "あさなんて", "こない", "やみのなか", "きみだけが", "みえるから", "そばに"])                             # 1拍早く食って入る
put("火", "R:2 5:0.5 1':0.5 3':0.5 1':0.5 | 6:2 R:2", ["ひがともる"])
assert not BAD, BAD


def step(tr, b, pat, soft=False):
    """足音: キックの短い音（ドッ）とリム（コツ）を同時に。soft なら少し軽い音（指パッチンなし）"""
    grid(tr, b, pat, "A4")


def footsteps_b(b, k):
    """きみの足音: 付点4分（6マスおき）。k は前奏で何小節めか（つながるように）"""
    s = ["."] * 16
    for j in range(16):
        if (k * 16 + j) % 6 == 0: s[j] = "x"
    return "".join(s)


DOWN = "x...x...x...x..."
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n not in ("前奏",) and not (n == "火" and i >= 5): CRK.bar(b, "A#5:4")                 # レコードのパチパチ（深み。ずっと小さく）
    if n == "前奏":
        if i == 0:
            HUM.bar(b, f"{N(30)}:1 R:3"); SNAP.bar(b, "R:1 C5:0.25 R:2.75")                    # 電気の「じー」→「パチン」と消える
        if i in (1, 2): step(STEP_FAR, b, DOWN); pad(b, 57)                                     # 遠くの足音（こもった音）。暗い空気（パッド）はうすく
        if 3 <= i <= 5:
            step(STEP_A, b, DOWN); step(STEP_B, b, footsteps_b(b, i - 3))                       # わたし（4分）と、きみ（付点4分）がずれて近づく
            pad(b, 57, "x---------------")
        if i == 6: step(STEP_A, b, DOWN); step(STEP_B, b, DOWN); pad(b, 57)                     # 歩幅がそろう
        if i == 7:
            step(STEP_A, b, "x..............."); step(STEP_B, b, "x...............")           # 2人そろった1歩で止まる
            SNAP.bar(b, "R:2.5 C5:0.25 R:1.25"); BELL.bar(b, KA.mel(LIGHT, oct=4)); pad(b, 57, "x-------........")
            fxh(b, 2, "rev", 2)
    elif n in ("A1", "A2"):
        if n == "A1" and i < 2: drums(b, i, GQ); bass(b, GQ.B[i % 4], sq=False)                 # くじの始まり「ドラムだけ」: 足音がそのままビートになる
        else:
            drums(b, i, GQ); bass(b, GQ.B[i % 4]); keys(b, ("x-------..x-----", "..x-----x-------")[i % 2], 58, 1.5)
            if i % 4 == 3: one(FM, b, "..........x.x.x.", 76, i)
        if i == 0 and n == "A1": fxh(b, 0, "impact", 2)
        if last: fxh(b, 0, "riser", 4)
    elif n in ("サビ1", "サビ2", "サビ3", "サビ4"):                                           # 全員。4小節めごとに 3拍で止めて「暗闇の間」
        stop = 3 if i % 4 == 3 else None
        big = n == "サビ4"
        drums(b, i, GM, hat="thin" if not big else "full", stop=stop); bass(b, cutp(GM.B[i % 4], stop) if stop else GM.B[i % 4])
        keys(b, cutp(GM.C[i % 4], stop) if stop else GM.C[i % 4], 60, 0.75); pad(b, 64 if big else 60)
        if i % 2 == 1: one(FM, b, ("....x.x.....x...", "..x.....x.x....."  )[i % 4 // 2], 79, i)
        if big and i % 4 == 1: one(BELL, b, "x.......x.......", 84, i)
        if i == 0: fxh(b, 0, "impact" if n != "サビ4" else "subdrop", 4 if n == "サビ4" else 2); D.cym(b, "C2:4") if big or n == "サビ1" else None
        if stop: fxh(b, 3, "rev", 1)
        if last and n in ("サビ2", "サビ3"): fxh(b, 0, "down", 4)
    elif n == "点かない":                                                                       # にせの立ち上げ: 灯りが点きそうで点かない（またたき）
        if i < 3:
            drums(b, i, GM, hat="8"); D.S[b] = ("....X.......X...", "....X...X...X.X.", "X.X.X.X.XXXXXXXX")[i]; bass(b, GM.B[i % 4])
            keys(b, "x---x---x---x---", 62, 0.5); pad(b, 62)
            if i == 0: fxh(b, 0, "riser", 8)
            if i == 2: fxh(b, 2, "glitch", 0.5); fxh(b, 3, "glitch", 0.5)
        else:                                                                                   # 落ちる: エレピとパッドだけ
            keys(b, "x---------------", 58); pad(b, 57); fxh(b, 0, "glitch", 0.5)
    elif n == "ひそひそ":                                                                       # 暗がりのひそひそ話: FMエレピとエレピの細かい交互の刻み、ドラムは少なく
        D.set(b, "X.........X.....", "....x.......x...", thin(GQ.H[i % 4])); bass(b, "r-------........" if i % 2 == 0 else "........5-------", sq=False)
        if i % 4 in (1, 3): fast(b, i, half=i % 4 == 1)
        else: keys(b, "x-------........", 57)
        if last: fxh(b, 0, "riser", 4)
    elif n == "フック":                                                                         # ふたりの足音のかけ合い: FMエレピ（付点4分）とベル（4分）
        drums(b, i, GM); bass(b, GM.B[i % 4]); keys(b, "x-------x-------", 58, 1.0); pad(b, 60)
        one(FM, b, footsteps_b(b, i), 76, i); one(BELL, b, DOWN, 84, i + 2)
        if last: fxh(b, 2, "rev", 2)
    elif n == "サビ半":                                                                         # 半分の速さ
        D.set(b, "X.........X.....", "........X.......", "X...x...X...x..."); bass(b, "r-------..r-----"); pad(b, 64); keys(b, "x---------------", 60)
        if i == 0: fxh(b, 0, "impact", 2)
        if last: fxh(b, 0, "riser", 4)
    elif n == "手":                                                                             # 手をつなぐ: はねる16分、あたたかいベースを少し前に
        drums(b, i, GQ); bass(b, GQ.B[i % 4]); keys(b, GQ.C[i % 4], 60, 0.75); pad(b, 62)
        if i % 6 == 5: one(BELL, b, "x...x...x.......", 84, i)
        if last: fxh(b, 0, "riser", 4)
    elif n == "A倍":                                                                            # 倍の速さ: ハイハットを全部、FMエレピの刻み
        drums(b, i, GM, hat="full"); bass(b, GM.B[i % 4]); keys(b, GM.C[i % 4], 58, 0.5)
        one(FM, b, "x.x.x.x.........", 76, i)
        if last: fxh(b, 0, "rev", 4)
    elif n == "ソロ":                                                                           # FMエレピ・ベル・右手の 32分の交互の刻み
        drums(b, i, GM); bass(b, GM.B[i % 4]); fast(b, i, half=i % 2 == 0); pad(b, 60)
        if last: fxh(b, 0, "down", 4)
    elif n == "静か":                                                                           # ドラムなし。パッドと左手、右手の長い句
        pad(b, 60); keys(b, "x---------------", 57)
        if i % 4 == 0: SUB.bar(b, f"{N(low(S.chords[b], 'E1'))}:4")
        if i >= 8 and i % 2 == 1: one(BELL, b, "........x.......", 84, i)
        if last: fxh(b, 0, "riser", 4)
    elif n == "火":                                                                             # だんだん抜けて、ライターのベルだけが残る
        if i <= 1: drums(b, i, GQ, hat="thin"); bass(b, GQ.B[i % 4]); keys(b, "x-------x-------", 58); pad(b, 60); theme("火", ["R:2 5:0.5 1':0.75 3':0.75", "6:2 R:2"]) if (i == 0 and not VOCAL) else None
        elif i <= 3: keys(b, "x---------------", 58); pad(b, 60); D.set(b, "X.........X.....", NO, NO)
        elif i <= 4: pad(b, 60); one(BELL, b, "x.......x.......", 84, i)
        elif i == 5: BELL.bar(b, KA.mel(LIGHT, oct=4))
        else: BELL.bar(b, KA.mel("1':0.25 5:0.25 3:0.25 1:3.25", oct=4))                    # 最後の1小節: ベルだけ

for b, hits in FXH.items():
    out, t = [], 0.0
    for at, name, L_ in sorted(hits):
        if at - t > 1e-6: out.append(f"R:{at - t:g}")
        out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
    if 4 - t > 1e-6: out.append(f"R:{4 - t:g}")
    if hits: FXT.bar(b, " ".join(out))
S.fade_out = 0
S.desc = ("仮: アンダーグラウンドのヒップホップ × Kawaii future bass のインスト（120・嬰ヘ短調）。停電した夜の地下の街で、足音と息づかいだけでおたがいを探す。"
          "最後にひとつだけライターの火が灯る。前奏は物語の足音（4分と付点4分のずれた歩幅）から。形は、くじ（form_dice.py・種 2913）で決めた。自作")
finish(S, LY, V, 0, flat=True)

from vt3x_lib import *
path = sys.argv[1]
js = load(path); GM.apply(js); js["swing16"] = 0.22                                            # はねは控えめ（アンダーグラウンドの、少しうしろに乗る感じ）
js["parts"] = [p_ for p_ in js["parts"] if p_.get("patch") != "kfbSineLead" and p_.get("notes", "").replace("R:", "").strip()]
INTRO = {"足音（遠く・こもった音）": (0, 0.55, 0.8, 0, 0, 0, 0, 0), "足音（わたし）": (0, 0, 0, 0.7, 0.85, 1.0, 1.0, 1.0), "足音（きみ）": (0, 0, 0, 0.55, 0.75, 0.95, 1.0, 1.0),
         "暗いパッド": (1, 0.55, 0.7, 0.8, 0.9, 1.0, 1.0, 1.0)}
for p_ in js["parts"]:
    for k_, gs in INTRO.items():
        if p_["role"].startswith(k_):
            g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
            for j_, b in enumerate(S.sc("前奏")): g[b] = round(g[b] * (gs[j_] or 1), 4)
            p_["barGain"] = g[:S.nb]
save(path, js)
if VOCAL:
    backing(path, 0.9)
    remark(path, S, std_mark(("chorus",)))
    remark(path, S, lambda x: x["mark"].replace("!", "").replace("?", ""))
    vocal_polish(path, S, {"intro": 8, "verse": 8, "pre": 12, "chorus": 16, "bridge": 6, "outro": 6, "break": 8, "drop": 8, "solo": 8}, scoop=0.06, slash=0.25, vib_min_beats=1.5, vib_start=0.45, auto=0.6, breaths=0.0)
    voice_by_scene(path, S, {}, default="clear")
    sing_ends(path, S, human=0.3)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    js["parts"] = [p_ for p_ in js["parts"] if p_.get("patch") != "kfbSineLead"]
    save(path, js)
final_gain(path, {"前奏": 4.0, "A2": -0.5, "ソロ": -1.0, "サビ4": 1.0})
