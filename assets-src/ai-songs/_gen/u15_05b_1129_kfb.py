# U15-05b「1129（仮）」Kawaii future bass 版 — 2026-12-06 人間「1129はKawaii_future_bassに変えましょう」
# もとの版（u15_05_1129.py・シティポップ寄り）
# U15-05「1129（仮）」— 2026-12-06 人間「全部曲にしてみて」「聴けるように旋律を整えてアレンジも入れて」
# 元: 打ち込み（耳コピ）11/29 22:29。105 BPM・ホ長調・16小節のスケッチ。鍵盤（6声の和音）・高いシンセ（glassPluck）・ベース（reeseBass）・キックとスネア。
#   和音は E と G#m を行き来し、上に A#（#11）が浮く。高いシンセは B5 を、はねるリズムで鳴らす。
# 0417 から学んだこと: ジャンルと楽器は元のまま（鍵盤・glassPluck・reeseBass・電子ドラム）。旋律のシンセを足す。
# 旋律: 元に主旋律がないので、元の「B5 をはねるリズムで鳴らす」をサビの頭に、「A#（#11）の浮いた響き」を A の山に使って作った。
# 物語: 夜の10時半。最終に近いバスの窓に、街の灯りが流れていく。
# 形: 前奏（鍵盤と高いシンセの「B5」だけ）→ A1（途中からベース）→ B1 → サビ1 → 間奏（高いシンセ）→ A2 → B2 → サビ2 → 落ち（鍵盤と B5 だけ）→ サビ3 → 終わり
from kp10_lib import *
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = False

S = Song("99", "u15-1129", "1129（仮）", "1129", 105, 4, "E", "major", "Kawaii future bass（インスト・人間の打ち込みの形から）")
S.kit = "crocell-punch"; S.flags = S.flags + " --space room --space-wet 0.08"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.4

VA = ["Emaj9", "G#m7", "C#m7", "Emaj9", "Emaj9", "G#m7", "Amaj7", "B"]
PRE = ["Amaj7", "G#m7", "F#m9", "B7sus4", "Amaj7", "G#m7", "C#m7", "B"]
CHO = ["Emaj9", "G#m7", "C#m7", "Amaj7|Bsus4", "Emaj9", "G#m7", "F#m9", "B7sus4", "Emaj9", "G#m7", "C#m7", "Amaj7|Bsus4", "Emaj9", "G#m7", "Amaj7", "Bsus4|B"]
CH = {"前奏": ["Emaj9", "G#m7"] * 4, "A1": VA * 2, "B1": PRE, "サビ1": CHO, "間奏": ["Emaj9", "G#m7"] * 4, "A2": VA, "B2": PRE, "サビ2": CHO,
      "落ち": ["Emaj9", "G#m7", "C#m7", "Emaj9", "Amaj7", "G#m7", "F#m9", "B7sus4"], "サビ3": CHO[:15] + ["E"], "終わり": ["Emaj9", "G#m7", "Emaj9", "Emaj9"]}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "drop", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "落ち": "bridge", "サビ3": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)

# ================= 旋律 =================
M_A = ["R:1 B4:0.5 C#5:0.5 E5:1 D#5:0.5 B4:0.5",
       "D#5:1.5 C#5:0.5 B4:1 R:1",
       "R:0.5 E5:0.5 G#5:0.5 F#5:0.5 E5:1 C#5:1",
       "D#5:2 B4:1 R:1",
       "R:1 B4:0.5 C#5:0.5 E5:0.5 A#5:0.5 G#5:1",                     # 元の #11（A#）の浮いた響きを山に
       "F#5:1 D#5:0.5 E5:0.5 D#5:1 B4:1",
       "C#5:0.5 E5:0.5 G#5:1 A5:0.5 G#5:0.5 E5:1",
       "F#5:3 R:1"]
M_A2 = M_A[:3] + ["D#5:0.5 E5:0.5 F#5:0.5 G#5:0.5 B5:2"] + M_A[4:7] + ["D#5:1 F#5:1 B5:2"]
M_B = ["C#6:1 B5:0.5 G#5:0.5 E5:1 C#5:1",
       "D#5:1 B4:0.5 D#5:0.5 F#5:2",
       "G#5:1 F#5:0.5 E5:0.5 C#5:1 A4:1",
       "B4:0.5 C#5:0.5 E5:0.5 F#5:0.5 A5:2",
       "C#6:1 B5:0.5 G#5:0.5 E5:1 G#5:1",
       "B5:1 A#5:0.5 G#5:0.5 F#5:1 D#5:1",
       "E5:0.5 G#5:0.5 B5:0.5 G#5:0.5 C#6:2",
       "F#5:1 G#5:0.5 A#5:0.5 B5:2"]
M_C = ["B5:0.5 B5:0.75 G#5:0.25 B5:0.5 C#6:0.5 B5:1 G#5:0.5",          # 元の「B5 をはねるリズム」
       "F#5:0.75 D#5:0.25 F#5:0.5 G#5:0.5 B5:2",
       "B5:0.5 B5:0.75 G#5:0.25 B5:0.5 E6:0.5 D#6:0.5 C#6:1",
       "B5:1 A5:0.5 G#5:0.5 E5:2",
       "B5:0.5 B5:0.75 G#5:0.25 B5:0.5 C#6:0.5 B5:1 G#5:0.5",
       "F#5:0.75 D#5:0.25 F#5:0.5 A#5:0.5 B5:2",
       "C#6:0.5 B5:0.5 A5:0.5 G#5:0.5 F#5:1 E5:1",
       "E5:1 F#5:1 A5:1 B5:1"]
M_C2 = M_C[:6] + ["C#6:0.5 B5:0.5 A5:0.5 G#5:0.5 E5:2", "F#5:1 G#5:0.5 A#5:0.5 B5:2"]
PING = ("B5:0.5, B5:0.75 R:0.25 B5:0.5, B5:0.5, R:0.25 B5:0.5 R:0.25 B5:0.25 A5:0.25,", "G#5:0.5, B5:0.5 B5:0.5, B5:0.25 R:0.25 B5:0.5 R:0.25 B5:0.25 R:0.25 B5:0.5 B5:0.25")   # 元10〜11
MEL = {"前奏": ["R:4"] * 8, "A1": M_A + M_A2, "B1": M_B, "サビ1": M_C + M_C2, "間奏": ["R:4"] * 8, "A2": M_A2, "B2": M_B, "サビ2": M_C + M_C2,
       "落ち": ["R:4"] * 8, "サビ3": M_C + M_C2[:7] + ["B5:2! G#5:1 E5:1"], "終わり": ["R:4"] * 4}

def phrase(s, mode, i=0):
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "verse" and not on and L in (0.5, 0.75): out += [f"{n}:{L - 0.25:g},", "R:0.25"]; pos += L; first = False; continue
        if mode == "pre": mk = mk or ("!" if (on and i >= 4) else ("," if (not on and i < 4) else ""))
        elif mode == "chorus" and (first or L >= 1.5): mk = "!"
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "verse", "solo": "chorus", "drop": "chorus", "bridge": "verse", "outro": "verse"}

# ================= 楽器（Kawaii future bass）=================
# 元から残すもの: 高いシンセ（glassPluck）の「B5」＝この曲の顔（バスの降車ボタンのように鳴る）、旋律
# KFB に変えるもの: 鍵盤 → ガラスのピアノ（kfbGlassEp）、reese → やわらかいサブベース（kfbSub）、電子ドラム → crocell-punch、
#   和音のスーパーソウ（Aメロはこもらせ、サビとドロップで開く）・ピロピロピーン（kfbSquarePluck）・声のチョップ（kfbChopAh）・きらめくパッド
from vocalo_lib import rack_supersaw
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
LEAD = S.track("主役（夢のようなKFBのリード）", "lead", patch="kfbDreamLead", volume=0.075, pan=0.0, reverb=0.24, fx=[LP(5000), {"type": "pingpong", "beats": 0.75, "mix": 0.14, "feedback": 0.24}])
EP = [S.track(f"ガラスのピアノ（和音）{i + 1}", "keys", patch="kfbGlassEp", volume=0.06, pan=(-0.3, -0.1, 0.1, 0.3)[i], reverb=0.24, duck=0.12, fx=[HP(260), LP(6000)]) for i in range(4)]
SAWC = [S.track(f"こもった和音（スーパーソウ）{i + 1}", "lead", patch="kfbSupersawWide", volume=0.05, pan=(-0.4, 0, 0.4)[i], reverb=0.25, duck=0.15, fx=rack_supersaw(260, 1500, wide=0.4)) for i in range(3)]
SAWO = [S.track(f"開いた和音（スーパーソウ）{i + 1}", "lead", patch="kfbSupersawWide", volume=0.05, pan=(-0.5, 0, 0.5, -0.25, 0.25)[i], reverb=0.2, duck=0.15, fx=rack_supersaw(260, 3600, wide=0.5)) for i in range(5)]
GLS = S.track("高いシンセ（ガラスのはじく音・B5）", "lead", patch="glassPluck", volume=0.05, pan=0.2, reverb=0.35, fx=[LP(6500), {"type": "pingpong", "beats": 0.75, "mix": 0.25, "feedback": 0.32}])
PLK = S.track("矩形波のプラック（ピロピロピーン）", "lead", patch="kfbSquarePluck", volume=0.03, pan=-0.25, reverb=0.2, fx=[LP(4000), {"type": "pingpong", "beats": 0.75, "mix": 0.3, "feedback": 0.38}])
CHOP = S.track("声のようなチョップ", "lead", patch="kfbChopAh", volume=0.028, pan=0.15, reverb=0.3, fx=[LP(3800), {"type": "pingpong", "beats": 0.5, "mix": 0.2, "feedback": 0.25}])
BOX = S.track("オルゴール", "bell", patch="kfbMusicBox", volume=0.05, pan=-0.15, reverb=0.4, fx=[LP(6500)])
SUB = S.track("やわらかいサブベース", "bass", patch="kfbSub", volume=0.12, pan=0.0)
PAD = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.012, pan=(-0.3, 0, 0.3)[i], reverb=0.45, fx=[LP(4500)]) for i in range(3)]
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.024, pan=0, reverb=0.3)
TFX = S.track("つなぎの効果音（KFB）", "pad", patch="kfbTransitionFx", volume=0.03, pan=0.0, reverb=0.3)

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b].split("|")[0], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def halves(b):
    """小節のまん中で和音が変わるときは前半・後半に分ける"""
    cs = S.chords[b].split("|"); return [(cs[0], 0, 16)] if len(cs) == 1 else [(cs[0], 0, 8), (cs[1], 8, 16)]
def chord_pat(trs, b, pat, c, acc="X"):
    """trs の和音を pat の x の所で鳴らし、次の x（か和音の変わり目）までのばす。'-' はのばす、'.' は休む"""
    outs = [[] for _ in trs]; pos = 0
    for ch, a, z in halves(b):
        v = sorted(voice(ch, c, len(trs))); hits = [q for q in range(a, z) if pat[q] in "xX"]
        for k, o in enumerate(hits):
            nx = hits[k + 1] if k + 1 < len(hits) else z; e = o + 1
            while e < nx and pat[e] == "-": e += 1
            for j in range(len(trs)):
                if o > pos: outs[j].append(f"R:{(o - pos) / 4:g}")
                outs[j].append(f"{N(v[j])}:{(e - o) / 4:g}{'!' if pat[o] == acc else ''}")
            pos = e
    for j, t in enumerate(trs):
        if pos < 16: outs[j].append(f"R:{(16 - pos) / 4:g}")
        t.bar(b, " ".join(outs[j]))
def piro(b, start=8, n=8, lo=76):
    """ピロピロピーン: 和音の音を16分で駆け上がり、最後の音をのばす（やまびこで残る）"""
    ch = S.chords[b].split("|")[-1]; cp = {x % 12 for x in voice(ch, 60, 4)}; ts = [m for m in range(lo, lo + 24) if m % 12 in cp][:n]
    out = [f"R:{start / 4:g}"] if start else []
    for k, m in enumerate(ts): out.append(f"{N(m)}:{0.25 if k < len(ts) - 1 else (16 - start) / 4 - 0.25 * (len(ts) - 1):g}")
    PLK.bar(b, " ".join(out))
def sub(b, pat):
    """サブベース: ゆっくり立ち上がってのばす（見本: 立ち上がり 70〜120ミリ秒・のばす）。根音は和音の変わり目に合わせる"""
    out = []; pos = 0
    for ch, a, z in halves(b):
        r = low_root(ch, 28); hits = [q for q in range(a, z) if pat[q] == "x"] or [a]
        for k, o in enumerate(hits):
            nx = hits[k + 1] if k + 1 < len(hits) else z
            if o > pos: out.append(f"R:{(o - pos) / 4:g}")
            out.append(f"{N(r)}:{(nx - o) / 4:g}"); pos = nx
    SUB.bar(b, " ".join(out))
EPP = {"slow": "X-------x-------", "lilt": "X--x--x---x--x--", "push": "X-----x-X-----x-"}
CHP = ("X-xx-x-xX-x-xx-x", "X-xx-x-xX-x-x-xx", "X-x-xx-xX-xx-x-x", "X-xx-x-xX---X-X-")     # サビとドロップの16分の切り刻み（4種を回す）
# 決め: k2〜k7 は 7.2〜7.47 で変わらなかった（人間「何回もやっても変わらないなら完成でいい」）。いちばん高い k2 の形に戻して完成にする
# k7: k6 は 7.46（主役の音色では変わらない）→ 夢のリードに戻し、ドラムを元の版と同じ electro に（KFB の見本の曲でも使った）
# k6: k5 は 7.2 と下がったのでガラスのピアノに戻す。主役の音色を、元の版（8.07）の「はずむポップなシンセ」に戻して比べる
# k5: k4 は 7.45。和音の鍵盤を、元の版（8.07）と同じ録音の鍵盤に戻す（KFB でもピアノの和音はよく使う。シンセの重ねすぎで点が伸びない）
# k4: k3 は 7.41 と下がったので k2 に戻し、サビの開いた和音を +2dB（見本: 和音は主役の 6〜7dB 下で、厚みが KFB の顔）
# k3: k2 は 7.47（サビ 7.27・7.14）。主役 -2dB、ハイハットを -2dB と16分の連打をやめて、サビの耳あたりをやわらかく
# k2: サビは k1（7.38点。サビだけ測ると 7.13・6.85 といちばん低い）で刻みが細かすぎた。見本どおり「のばす和音が土台」にし、刻みは小節の後ろだけ
CHS = ("X-------x-----x-", "X-------x--x-x--", "X-------x-----x-", "X-----x-X---X-x-")
GR_ = {"soft": [dict(k="X.........X.....", s="........x.......", h="x...x...x...x..."), dict(k="X.....X...X.....", s="........x.......", h="x...x...x.x.x...")],
       "kfb": [dict(k="X.....X...X.....", s="....X.......X...", h="x.x.x.x.x.x.xxxx"), dict(k="X.....X.X.....x.", s="....X.......X...", h="x.x.x.x.x.xxx.x.")],
       "light": [dict(k="X.......X.......", s="....x.......x...", h="..x...x...x...x."), dict(k="X.......X.......", s="....x.......x..x", h="..x...x...x...xx")]}
def drum(b, kind, i=0, crash_=False, roll=False):
    g = GR_[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": NO}
    if roll: bar["s"] = bar["s"][:12] + "xxxX"; bar["h"] = bar["h"][:12] + "...."
    if crash_: bar["c"] = "C" + bar["c"][1:]
    put_bar(D, b, bar)

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if kd != "drop": LEAD.bar(b, phrase(MEL[n][i], MODE[kd], i))
    if n == "前奏":                                       # B5 の音だけで始まり、4小節めからこもった和音がそっと入る
        GLS.bar(b, PING[i % 2])
        if i >= 3: chord_pat(SAWC, b, "X---------------", 60)
        if i >= 5: chord_pat(EP, b, EPP["slow"], 64)
        if last: RIS.bar(b, "D4:4")
    elif kd == "verse":                                   # A: ガラスのピアノとこもった和音。A1 の9小節めからサブベースとドラム
        chord_pat(EP, b, EPP["slow"] if (n == "A1" and i < 8) else EPP["lilt"], 64); chord_pat(SAWC, b, "X-------x-------", 60)
        if i >= 8 or n == "A2": sub(b, "x---------x-----"); drum(b, "soft", i)
    elif kd == "pre":                                     # B: ベースを抜いて一度下げる（KFB の型）。最後の小節でピロピロピーン
        chord_pat(EP, b, EPP["push"], 64); held(PAD, b, 64, "?:4"); drum(b, "light", i, roll=last)
        if last: piro(b, 8, 8); TFX.bar(b, "R:2 C4:2")
        if i == L - 2: RIS.bar(b, "D4:8")
    elif kd == "chorus":                                  # サビ: 開いた和音を16分で切り刻む・サブベース・声のチョップが答える
        chord_pat(SAWO, b, CHS[i % 4], 62); held(PAD, b, 66, "?:4"); chord_pat(EP, b, "X-------x-------", 64)
        sub(b, "x-----x---x-----"); drum(b, "kfb", i, crash_=i % 8 == 0, roll=i % 8 == 7)
        if i % 4 == 1: CHOP.bar(b, "R:3 " + " ".join(f"{N(m)}:0.5" for m in sorted(voice(S.chords[b].split('|')[0], 76, 2), reverse=True)))
        if i % 4 == 3: GLS.bar(b, "R:2 B5:0.5, B5:0.75 R:0.75")                     # サビの切れ目で B5 が2回
        if i % 8 == 7: piro(b, 12, 4)
    elif kd == "drop":                                    # ドロップ（歌なし）: 主旋律が消え、開いた和音（+5dB）と声のチョップが主役
        chord_pat(SAWO, b, CHP[(i + 1) % 4], 62); sub(b, "x-----x---x---x-"); drum(b, "kfb", i, crash_=i == 0, roll=last)
        CHOP.bar(b, ["R:0.5 B5:0.25 G#5:0.25 R:1 E5:0.5 F#5:0.5 R:1", "R:0.5 D#6:0.25 B5:0.25 R:1 G#5:0.25 F#5:0.25 R:1.5",
                     "R:0.5 C#6:0.25 B5:0.25 R:1 G#5:0.5 E5:0.5 R:1", "R:2 B5:0.25 B5:0.25 C#6:0.5 D#6:1"][i % 4])
        if i == 0: TFX.bar(b, "C4:4")
        if i % 2 == 1: GLS.bar(b, "R:3 B5:0.5, B5:0.5,")
    elif kd == "bridge":                                  # 落ち: オルゴールと B5 だけ。後半でこもった和音が戻る
        GLS.bar(b, PING[i % 2]); BOX.bar(b, " ".join(f"{N(m)}:1" for m in sorted(voice(S.chords[b], 76, 4))))
        if i >= 4: chord_pat(SAWC, b, "X---------------", 60)
        if last: RIS.bar(b, "D4:4"); piro(b, 8, 8)
    elif kd == "outro":                                   # 終わり: B5 と和音の残り。最後は B5 が1つ残る（停留所で降りる）
        chord_pat(EP, b, EPP["slow"], 64)
        GLS.bar(b, PING[i % 2] if i < 2 else ("R:2 B5:2," if i == 2 else "B5:4,"))
        if i < 2: chord_pat(SAWC, b, "X---------------", 60)
S.fade_out = 6.0
S.desc = ("仮: 人間の打ち込み（11/29 22:29・16小節）の形を土台に、Kawaii future bass に作りかえた版（インスト）。105・ホ長調。元の高いシンセ（glassPluck の B5）と旋律を残し、"
          "ガラスのピアノ・スーパーソウの和音（Aはこもらせサビで開く）・サブベース・ピロピロピーン・声のチョップ・歌なしのドロップを入れた。")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
final_gain(path, {"前奏": 3.0, "A1": 1.8, "B1": 1.6, "サビ1": 1.8, "間奏": 1.8, "A2": 1.4, "B2": 1.6, "サビ2": 2.0, "落ち": 2.6, "サビ3": 2.3, "終わり": 2.4})
scene_gain(path, S, {"A1": 0.85, "B1": 1.0, "サビ1": 1.2, "A2": 0.9, "B2": 1.05, "サビ2": 1.25, "サビ3": 1.35}, only=lambda p: "主役" in p["role"])
js = load(path); js["human"] = 0.25; js["swing16"] = 0.06; js["grooveFeel"] = "laid"
# ミックスダウン（dB）: k1 のサビ1 を測った。主役が伴奏の中域より -3.7dB と負けている → +3（もとの -3 から）。スーパーソウの和音が高域で +9dB とがる → -4。ガラスのピアノ・パッド -2。サブベースはドラムより +0.9 → 少し下げる
# 2回め: 主役はまだ +0.2dB → +2.5。とがって大きい（-19.5dB）のは声のチョップとピロピロ（KFB の組）→ -4・-3。ガラスのピアノ -1 さらに
# 5回め: 和音の低中域がベースより +12dB でこもる → ガラスのピアノとスーパーソウの低い所を 260Hz から切る
# 4回め: 主役 +8dB で強すぎ → 6.5。チョップとピロピロの高域のとがり（+11dB）は上を丸めて（4000・3800Hz）抑える
# 3回め: 組の分け方を読み直した（スーパーソウは pad_fx の組）。KFB の見本の比（ドラム基準: 主役 +2・ベース 0・和音 -4.5）に寄せる。
#   測った値（ドラム基準）: 主役 -7.2・ベース -0.1・和音 -13・チョップとピロピロ +2 → 主役 +6・和音 +6・ドラムとベース -2。チョップとピロピロは gainDb が効かないので volume で下げる
MIXDB = {"主役": 6.5, "サブベース": -1, "スーパーソウ": 2, "ガラスのピアノ": -3, "きらめくパッド": -2, "キック": -2, "スネア": -2, "ハイハット": -2, "シンバル": -2}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
