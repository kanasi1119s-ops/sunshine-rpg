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

S = Song("99", "u15-1129", "1129（仮）", "1129", 105, 4, "E", "major", "シティポップ寄りのフューチャーベース（インスト・人間の打ち込みの形から）")
S.kit = "electro"; S.flags = S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.4

VA = ["Emaj9", "G#m7", "C#m7", "Emaj9", "Emaj9", "G#m7", "Amaj7", "B"]
PRE = ["Amaj7", "G#m7", "F#m9", "B7sus4", "Amaj7", "G#m7", "C#m7", "B"]
CHO = ["Emaj9", "G#m7", "C#m7", "Amaj7", "Emaj9", "G#m7", "F#m9", "B7sus4", "Emaj9", "G#m7", "C#m7", "Amaj7", "Emaj9", "G#m7", "Amaj7", "B"]
CH = {"前奏": ["Emaj9", "G#m7"] * 4, "A1": VA * 2, "B1": PRE, "サビ1": CHO, "間奏": ["Emaj9", "G#m7"] * 4, "A2": VA, "B2": PRE, "サビ2": CHO,
      "落ち": ["Emaj9", "G#m7", "C#m7", "Emaj9", "Amaj7", "G#m7", "F#m9", "B7sus4"], "サビ3": CHO[:15] + ["E"], "終わり": ["Emaj9", "G#m7", "Emaj9", "Emaj9"]}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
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
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "verse", "solo": "chorus", "bridge": "verse", "outro": "verse"}

# ================= 楽器（元と同じ: 鍵盤・glassPluck・reeseBass・電子ドラム ＋ 旋律のシンセ）=================
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
LEAD = S.track("主役（はずむポップなシンセ）", "lead", patch="surgeDnaSeq", volume=0.075, pan=0.0, reverb=0.24, fx=[LP(4800), {"type": "pingpong", "beats": 0.75, "mix": 0.16, "feedback": 0.26}])
KEYS = [S.track(f"鍵盤（和音）{i + 1}", "keys", volume=0.05, pan=-0.12, reverb=0.28, fx=[LP(5500)]) for i in range(4)]
KL = S.track("鍵盤（左手）", "keys", volume=0.05, pan=-0.12, reverb=0.28, fx=[LP(5500)])
GLS = S.track("高いシンセ（ガラスのはじく音・B5）", "lead", patch="glassPluck", volume=0.05, pan=0.2, reverb=0.35, fx=[LP(6500), {"type": "pingpong", "beats": 0.75, "mix": 0.25, "feedback": 0.32}])
BASS = S.track("うなるベース（reese）", "bass", patch="reeseBass", volume=0.07, pan=0.0, fx=[LP(1800)])
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="kfbSparklePad", volume=0.01, pan=0.0, reverb=0.45, fx=[LP(4500)]) for i in range(3)]
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.024, pan=0, reverb=0.3)

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def keys(b, pat, c=62):
    """鍵盤: pat の x で和音を鳴らす（次の x までのばす）。左手は根音"""
    v = sorted(voice(S.chords[b], c, 4)); hits = [q for q, ch in enumerate(pat) if ch in "xX"]; outs = [[] for _ in KEYS]; pos = 0
    for k, o in enumerate(hits):
        nx = hits[k + 1] if k + 1 < len(hits) else 16
        for j in range(4):
            if o > pos: outs[j].append(f"R:{(o - pos) / 4:g}")
            outs[j].append(f"{N(v[j])}:{(nx - o) / 4:g}{'' if pat[o] == 'X' else ','}")
        pos = nx
    for j in range(4): KEYS[j].bar(b, " ".join(outs[j]))
    KL.bar(b, f"{N(low_root(S.chords[b], 40))}:4,")
KP = {"slow": "X-------x-------", "city": "X--x--x---x--x--", "chop": "X-x-xx-xX-x-xx-x", "push": "X-----x-X-----x-"}
def bass(b, pat, steps):
    r = low_root(S.chords[b], 28); st = steps.split(); hits = [q for q, c in enumerate(pat) if c == "x"]; out = []; pos = 0
    for k, q in enumerate(hits):
        nx = hits[k + 1] if k + 1 < len(hits) else 16
        if q > pos: out.append(f"R:{(q - pos) / 4:g}")
        out.append(f"{N(r + int(st[k % len(st)]))}:{(nx - q) / 4:g}"); pos = nx
    BASS.bar(b, " ".join(out))
GR_ = {"soft": [dict(k="X.........X.....", s="........x.......", h="x...x...x...x..."), dict(k="X.....X...X.....", s="........x.......", h="x...x...x.x.x...")],
       "city": [dict(k="X.....X...X.....", s="....X.......X...", h="x.xxx.x.x.xxx.x."), dict(k="X.....X.X.....x.", s="....X..o....X.o.", h="x.x.x.xxx.x.x.xO")],
       "four": [dict(k="X...X...X...X...", s="....X.......X...", h="..x...x...x...x."), dict(k="X...X...X...X...", s="....X.......X..x", h="..x...x...x...xx")]}
def drum(b, kind, i=0, crash_=False, roll=False):
    g = GR_[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": NO}
    if roll: bar["s"] = bar["s"][:12] + "xxxX"; bar["h"] = bar["h"][:12] + "...."
    if crash_: bar["c"] = "C" + bar["c"][1:]
    put_bar(D, b, bar)

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    LEAD.bar(b, phrase(MEL[n][i], MODE[kd], i))
    if n == "前奏" or kd == "bridge":                    # 鍵盤と B5 だけ（元の始まり）
        keys(b, KP["slow"]); GLS.bar(b, PING[i % 2])
        if kd == "bridge" and last: RIS.bar(b, "D4:4")
    elif kd == "verse":                                  # A: 鍵盤。9小節めからベースとドラム（元: 8小節めからベース）
        keys(b, KP["slow"] if i < 8 and n == "A1" else KP["city"])
        if i >= 8 or n == "A2": bass(b, "x----x----x-x--x", "0 0 0 0 12"); drum(b, "soft", i)          # 元のベース（8小節め）の 1.25-1.25-0.5-0.75-0.25 拍の形
    elif kd == "pre":
        keys(b, KP["push"]); bass(b, "x---x---x-xx-x--", "0 0 0 12 0 7"); drum(b, "four", i, crash_=i == 0, roll=last); held(PAD, b, 64, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
    elif kd == "chorus":                                 # サビ: 鍵盤を16分で切る（フューチャーベースの刻み）・はねるベース・街のノリのドラム
        keys(b, KP["chop"]); held(PAD, b, 66, "?:4"); bass(b, "x----x--x-x---x-", "0 0 12 0 7"); drum(b, "city", i, crash_=i % 8 == 0, roll=i % 8 == 7)
        if i % 4 == 3: GLS.bar(b, "R:2 B5:0.5, B5:0.75 R:0.75")                     # サビの切れ目で B5 が2回
    elif kd == "solo":                                   # 間奏: 高いシンセの B5 が主役
        keys(b, KP["city"]); GLS.bar(b, PING[i % 2]); bass(b, "x----x----x-x--x", "0 0 0 0 12"); drum(b, "soft", i)
    elif kd == "outro":
        keys(b, KP["slow"]); GLS.bar(b, PING[i % 2] if i < 2 else "B5:4,")
S.fade_out = 6.0
S.desc = ("仮: 人間の打ち込み（11/29 22:29・16小節）の形を土台に作ったシティポップ寄りのフューチャーベース（インスト）。105・ホ長調。楽器は元と同じ（鍵盤・高いシンセ glassPluck・reeseBass・電子ドラム）＋旋律のシンセ。")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
final_gain(path, {"前奏": 3.0, "A1": 1.8, "B1": 1.4, "サビ1": 1.8, "間奏": 1.8, "A2": 1.4, "B2": 1.5, "サビ2": 2.0, "落ち": 2.6, "サビ3": 2.3, "終わり": 2.4})
scene_gain(path, S, {"A1": 0.85, "B1": 1.0, "サビ1": 1.2, "A2": 0.9, "B2": 1.05, "サビ2": 1.25, "サビ3": 1.35}, only=lambda p: "主役" in p["role"])
js = load(path); js["human"] = 0.3; js["swing16"] = 0.1; js["grooveFeel"] = "laid"
# ミックスダウン（dB）: v1 のサビ1 を測った。主役が伴奏より中域で +13dB と強すぎ → -4。ベースがドラムより -5dB → +4。鍵盤などの低中域がこもる → -2
MIXDB = {"主役": -4, "うなるベース": 4, "鍵盤": -2, "うしろの広がり": -2}
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
