# SC 02「借りたままの傘」（仮）The Umbrella I Never Returned — インスト。シティポップ × ファンク寄りのエレクトロ。4分の4・98・変イ長調（Db と Fm の行き来）。110小節・約4分29秒。
# 2026-11-30 人間「下書きのままみたいな曲を別に作って」
#   「みたいな」に合わせて残すもの: IV（リディア＝maj7#11）と vi の行き来・FM の電子ピアノの16分の主題・高い所で光る短い音・シンセベース＋サブ・Naked のドラム・インスト
#   SC01 と変えるもの: 調（ロ → 変イ）・テンポ（105 → 98）・主題（新しく作った 3・3・2 の主題。SC01 の主題は人間の楽譜なので使わない）・
#     リズム（funk16 はね 0.12 → bounce はね 0.3）・形（くじ 4418: サビの旋律をベルで先に聞かせて始まり、新しい旋律を最後に1回だけ鳴らして終わる）・
#     主旋律の音色（まるいシンセ → 声っぽいシンセ）・光る音（矩形波のカーソル → ガラスの粒の雨だれ）・物語
# 物語: ひと月前、急な雨の日に「きみ」が貸してくれた傘を、まだ返せていない。雨の夕方、傘を持って町を歩く。
#   言いたいことを頭の中で何度もくり返し（早口）、ドアの前で立ち止まり（ドロップのあと）、傘を返す。最後に一度だけ、新しい旋律＝「ありがとう」。
# この曲だけのもの: 雨だれ（ガラスの粒の音）が、傘を返した所（A）で止む。最後の1小節だけ、雨のあとの光のように高い所で1回鳴る。
# 楽器: FM の電子ピアノ（右手・左手）・声っぽいシンセ（主旋律）・ガラスのベル（先に聞かせる旋律）・雨だれ・パッド・16分で切る和音・シンセベース＋サブベース・ドラム（Naked）・効果音。
from kp10_lib import *
from vp25_lib import midi
import random as _rnd
VOCAL = False

S = Song("63", "kasa", "借りたままの傘（仮）", "The Umbrella I Never Returned", 98, 4, "Ab", "major", "シティポップ × ファンク・エレクトロ（インスト）")
S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.12"
KA = Key("Ab", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

DB, FM = "Dbmaj7#11", "Fm11"
scene("予告", 12, "intro", ["Bbm9", "Gbmaj7#11", "Eb7sus4"] * 4)
scene("フック", 8, "drop", [DB, DB, FM, FM] * 2)
scene("夕方", 8, "verse", [DB, "Cm7", "Bbm9", "Ab/C", DB, "Cm7", "Bbm9", "Eb7sus4"])
scene("くり返す1", 6, "verse", [FM, "Eb6", DB] * 2)
scene("雨の町", 12, "bridge", [DB, DB, "Cm7", FM, "Bbm9", "Bbm9", "Eb7sus4", "Eb7sus4", DB, "Cm7", "Bbm9", "C7"])
scene("かどを曲がる", 10, "verse", [FM, FM, DB, DB, "Bbm9", "Bbm9", "Gbmaj7#11", "Gbmaj7#11", "Eb7sus4", "Eb7"])
scene("ドロップ1", 8, "drop", [DB, DB, FM, FM, "Bbm9", "Cm7", DB, "Eb7sus4"])
scene("近づく", 8, "pre", ["Bbm9", "Cm7", DB, "Eb7sus4"] * 2)
scene("サビ", 12, "chorus", [DB, "Eb/Db", "Cm7", FM, "Bbm9", "Bbm9", "Gbmaj7#11", "Eb7sus4", DB, "Eb/Db", FM, "C7"])
scene("ドロップ2", 8, "drop", [DB, DB, FM, FM, "Bbm9", "Cm7", "Gbmaj7#11", "Eb7sus4"])
scene("ドアの前", 4, "drop", [DB, DB, FM, FM])
scene("くり返す2", 8, "verse", [FM, "Eb6", DB, "C7"] * 2)
scene("返す", 6, "outro", [DB, "Cm7", "Bbm9", "Eb7sus4", DB, DB])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.26
SCL = {8, 10, 0, 1, 3, 5, 7}

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
EPR = [S.track(f"電子ピアノ（右手・主題）{i + 1}", "keys", patch="surgeKeysDxTonez", volume=0.058, pan=(0.1, 0.2, 0.28)[i], reverb=0.24, fx=[LP(6200)]) for i in range(3)]
EPL = [S.track(f"電子ピアノ（左手）{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.065, pan=(-0.14, -0.06)[i], reverb=0.2, fx=[LP(3000)]) for i in range(2)]
EPC = [S.track(f"電子ピアノ（和音・こだま）{i + 1}", "keys", patch="surgeKeysFmPiano1", volume=0.042, pan=(-0.32, -0.24, -0.16)[i], reverb=0.28, fx=[LP(5600), {"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.22}]) for i in range(3)]
LEAD = S.track("声っぽいシンセ（主旋律）", "lead", patch="voiceLeadModern", volume=0.075, mono=True, pan=0.0, reverb=0.28, fx=[LP(5200), DL(0.75, 0.13, 0.24)])
BELL = S.track("ガラスのベル（先に聞かせる旋律）", "lead", patch="surgeFantasyBell", volume=0.05, pan=-0.12, reverb=0.4, fx=[LP(6500), DL(1.0, 0.18, 0.28)])
RAIN = S.track("雨だれ（ガラスの粒）", "lead", patch="glassPluck", volume=0.038, pan=0.32, reverb=0.35, fx=[LP(7000), DL(0.75, 0.25, 0.32)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadNeverending", volume=0.03, pan=(-0.35, 0.35, 0)[i], reverb=0.42, fx=[LP(4800)]) for i in range(3)]
CUT = [S.track(f"16分で切る和音{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.043, pan=(-0.2, 0.2, 0)[i], reverb=0.15, duck=0.25, fx=[LP(5600)]) for i in range(3)]
BASS = S.track("シンセベース", "bass", patch="surgeBassWarmSquare", volume=0.06, pan=0, fx=[LP(1700)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.11, pan=0)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（きらめき・逆回し）", 0.04, -0.15, 0.4)])

# ================= 主題（新しく作った 3・3・2 の主題。G＝Db の #11 が光る）=================
def M(d): return {k: [midi(x) for x in v.split("+")] for k, v in d.items()}
MOT = [M({0: "Ab4+C5", 3: "Eb5", 6: "G4+C5", 8: "F5", 10: "Eb5", 11: "C5", 14: "G5"}),
       M({0: "Ab4+C5", 2: "Db5", 3: "Eb5", 6: "G4+C5", 9: "Bb4", 10: "C5", 12: "Eb5", 14: "G5", 15: "F5"}),
       M({0: "Ab4+C5", 3: "Eb5", 6: "G4+Bb4", 8: "Eb5", 11: "C5", 12: "Bb4", 14: "Ab4"}),
       M({0: "G4+C5", 3: "Bb4", 4: "C5", 6: "Eb5", 9: "F5", 11: "G5", 12: "Eb5", 14: "C5"})]
LHS = {DB: ("Db3:1.5 Ab3:1 Db3:0.5 Ab3:1", "Db3:0.75 Db3:0.75 Ab3:1 F3:0.5 Ab3:1"), FM: ("F2:1.5 C3:1 Eb3:1.5", "F2:0.75 F2:0.75 C3:1 Ab3:0.5 G3:1")}


def motif(b, k, tr=EPR, shift=0, keep=None):
    """主題の1小節を tr（3本）に書く。shift＝半音で上下、keep＝鳴らすマス（ほかは休み＝間引き）"""
    m = MOT[k % 4]; ons = sorted(o for o in m if keep is None or o in keep)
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
    else: r = low_root(ch, 38); v = sorted(voice(ch, 55, 2)); EPL[0].bar(b, f"{N(r)}:1.5 {N(v[0])}:1 {N(r)}:0.5 {N(v[1])}:1"); EPL[1].bar(b, f"R:1.5 {N(v[1])}:2.5")


RR = _rnd.Random(4418)
def rain(b, dense=1.0):
    """雨だれ: 和音の上の高い音を、ばらばらの位置にぽつぽつ"""
    pcs = chord_pcs(S.chords[b]); cand = [m for m in range(79, 92) if m % 12 in pcs]; n = 1 + int(RR.random() * 3 * dense)
    pos = sorted(RR.sample(range(16), n)); out, p = [], 0
    for q in pos:
        if q > p: out.append(f"R:{(q - p) / 4:g}")
        out.append(f"{N(RR.choice(cand))}:0.25"); p = q + 1
    if p < 16: out.append(f"R:{(16 - p) / 4:g}")
    RAIN.bar(b, " ".join(out))


def lead(b, s): LEAD.bar(b, KA.mel(s, oct=4))
def bell(b, s): BELL.bar(b, KA.mel(s, oct=5))
def epc(b, pat, center=70): chord_tracks(S, EPC, b, pat, center)
def cut(b, pat, center=69): chord_tracks(S, CUT, b, pat, center)
def pad(b, center=63): chord_tracks(S, PAD, b, "x---------------", center)
def sub(b, pat="x---------------"): r = low_root(S.chords[b], 28); SUB.bar(b, grid(pat, lambda i: r))
def bass(b, pat, steps): walk(S, BASS, b, pat, steps, 28, SCL)
BF = (("x-----x---x--x--", "0 4 7 6 4"), ("x--x----x-x---x-", "0 0 4 2 a"), ("x-----x-x---x-x-", "0 7 4 6 4 2"), ("x--x--x---x-x---", "0 2 4 7 6 4"))
BL = (("x---------x-----", "0 4"), ("x-------x---x---", "0 7 4"))

# ================= ドラム =================
DR = {
    "bounce": [dict(k="X.....x...X.....", s="....X..o....X.o.", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...X...x.", s="....X.......X..o", h="x.x.x.x.x.x.x.xO")],
    "funk": [dict(k="X......x..X.....", s="....X..o.o..X...", h="x.xxx.xxx.xxx.xx"), dict(k="X......x..X...x.", s="....X..o....X.oo", h="x.xxx.xxx.xxx.xO")],
    "half": [dict(k="X.........x.....", s="........X.......", h="x...x...x...x..."), dict(k="X.....x...x.....", s="........X.....o.", h="x...x...x...x.O.")],
    "rim": [dict(k="X.........x.....", s=NO, h="..x...x...x...x.", c=NO), dict(k="X.......x.......", s=NO, h="..x...x...x...xO", c=NO)],
}
def dr(b, kind, i, crash_=False, fill=None, ride=False):
    g = DR[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": NO if ride else g["h"], "t": NO, "c": ("r.r.u.r.r.r.u.r." if ride else NO)}
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X..x.x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.5!")


# ================= 旋律（変イ長調: 1＝Ab4。ベルは1オクターブ上）=================
SABI = ["3:0.5 5:0.5 6:1 1':1.5 7:0.5", "6:1 5:0.5 6:0.5 2':2", "1':1 7:0.5 5:0.5 3:1 5:1", "6:3 R:1", "R:1 2:0.5 3:0.5 4:1 6:1", "5:1.5 4:0.5 2:2",
        "b7:0.5 1':0.5 2':1 3':1.5 2':0.5", "1':1 b7:0.5 6:0.5 5:2", "3':1 2':0.5 1':0.5 6:1 5:1", "6:1.5 5:0.5 2':2", "1':0.5 7:0.5 6:1 5:1 3:1", "3:3 R:1"]
YU = ["R:1 5:0.5 6:0.5 1':1 6:1", "5:4", "R:1 3:0.5 5:0.5 6:1 5:1", "3:3 R:1", "R:1 2:0.5 3:0.5 5:1 6:1", "1':4", "R:1 7:0.5 6:0.5 5:1 3:1", "2:3 R:1"]
KU1 = ["6:0.25 6:0.25 5:0.25 6:0.25 1':0.5 6:0.5 5:0.25 3:0.25 5:0.5 R:1", "3:0.25 3:0.25 2:0.25 3:0.25 5:0.5 3:0.5 2:0.25 1:0.25 2:0.5 R:1", "1:2 R:2",
       "6:0.25 6:0.25 5:0.25 6:0.25 2':0.5 1':0.5 6:0.25 5:0.25 6:0.5 R:1", "5:0.25 5:0.25 3:0.25 5:0.25 6:0.5 1':0.5 2':1 R:1", "3':2 R:2"]
AME = ["1':1.5 6:0.5 5:2", "3:2 R:1 5:0.5 6:0.5", "1':1.5 2':0.5 1':1 6:1", "5:2 R:1 3:0.5 5:0.5", "6:1.5 5:0.5 3:2", "2:2 R:1 2:0.5 3:0.5",
       "5:1.5 6:0.5 5:1 3:1", "2:2 R:1 5:0.5 6:0.5", "1':1.5 2':0.5 3':2", "2':2 R:1 1':0.5 7:0.5", "6:1.5 5:0.5 3:1 2:1", "#5:3 R:1"]
KADO = ["R:2 1:0.5 3:0.5 5:0.5 6:0.5", "5:2 3:2", "R:2 3:0.5 5:0.5 6:0.5 1':0.5", "7:2 5:2", "R:2 2:0.5 4:0.5 6:0.5 1':0.5", "2':2 1':2",
        "R:2 b7:0.5 1':0.5 2':0.5 3':0.5", "2':4", "R:2 1':0.5 b7:0.5 6:0.5 5:0.5", "5:3 R:1"]
CHIKA = ["6:0.5 1':0.5 2':1 R:2", "R:1 1':0.5 2':0.5 3':1 R:1", "5:0.5 6:0.5 1':1 R:2", "R:1 6:0.5 1':0.5 2':1 R:1", "1':0.5 2':0.5 3':1 R:2", "R:1 2':0.5 3':0.5 2':1 R:1", "1':0.5 6:0.5 5:1 R:2", "5:3 R:1"]
KU2 = ["5:0.25 5:0.25 5:0.25 5:0.25 2':1 1':0.5 6:0.5 5:1", "3:0.25 3:0.25 3:0.25 3:0.25 1':1 6:0.5 5:0.5 3:1", "6:0.25 6:0.25 6:0.25 6:0.25 3':1 2':0.5 1':0.5 6:1", "#5:0.25 #5:0.25 #5:0.25 #5:0.25 3':1 2':0.5 7:0.5 #5:1",
       "1':0.25 1':0.25 1':0.25 1':0.25 3':1 2':0.5 1':0.5 6:1", "2':0.25 2':0.25 2':0.25 2':0.25 5:1 6:0.5 1':0.5 2':1", "3':0.25 3':0.25 3':0.25 3':0.25 6:1 1':0.5 2':0.5 3':1", "#5:0.25 #5:0.25 #5:0.25 #5:0.25 7:1 2':0.5 3':0.5 7:1"]
KAE = ["3':1 2':0.5 1':0.5 6:1 5:1", "5:1 3:0.5 2:0.5 1:2", "2':1 1':0.5 6:0.5 4:1 2:1", "1':3 R:1", "5:0.5 6:0.5 1':1 3':1.5 2':0.5", "1':4"]      # 最後の2小節が「ありがとう」（新しい旋律・1回だけ）
assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in SABI + YU + KU1 + AME + KADO + CHIKA + KU2 + KAE)

# ================= 伴奏 =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "予告":                                                       # サビの旋律を、ガラスのベルで先に聞かせる（別の和音の上で）。雨だれが降りはじめる
        bell(b, SABI[i]); pad(b, 62); rain(b, 0.6 + i / 20)
        if i >= 3: epc(b, "x-------x-------", 69); sub(b, "x---------------")
        if i >= 6: lh(b, i); dr(b, "rim", i, fill="short" if last else None)
        if i >= 9: bass(b, *BL[i % 2])
        if last: FXB.add(b, 0, "riser", 4)
    elif n in ("フック", "ドアの前"):                                       # 主題を全員で（ドアの前は短く、主題を1オクターブ上で）
        up = n == "ドアの前"
        motif(b, i, shift=12 if up else 0); motif(b, i + 2, tr=EPC, keep={0, 6, 10, 14}); lh(b, i); bass(b, *BF[i % 4]); sub(b, "x-------x-------"); rain(b)
        dr(b, "bounce", i, crash_=i in (0, 4), fill="toms" if last else "short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2)
    elif n == "夕方":                                                     # 雨の夕方。休みから入って最後をのばす
        lead(b, YU[i]); motif(b, i, keep={0, 3, 6, 14}); lh(b, i); bass(b, *BL[i % 2]); sub(b); rain(b, 0.8)
        dr(b, "funk", i, crash_=i == 0, fill="short" if last else None)
    elif n in ("くり返す1", "くり返す2"):                                  # 言いたいことを頭の中でくり返す（16分の速い句）
        lead(b, (KU1 if n == "くり返す1" else KU2)[i]); epc(b, "x-----x---x-----", 70); lh(b, i); bass(b, *BF[(i + 1) % 4]); sub(b, "x-------x-------"); rain(b, 0.7)
        dr(b, "bounce", i, crash_=i == 0, fill="cresc" if last else None)
        if i % 3 == 2: FXB.add(b, 2, "glitch", 1)
    elif n == "雨の町":                                                   # 雨の町: 1拍早く食う句。ドラムはライド
        lead(b, AME[i]); pad(b, 63); lh(b, i); sub(b); bass(b, *BL[i % 2]); rain(b, 1.2)
        if i % 4 == 0: motif(b, i, keep={0, 6, 14})
        dr(b, "half", i, crash_=i == 0, ride=i >= 6, fill="short" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "かどを曲がる":                                              # 小節のまん中から入る句
        lead(b, KADO[i]); epc(b, "x---------x-----", 70); lh(b, i); bass(b, *BF[i % 4]); sub(b, "x-------x-------"); rain(b)
        dr(b, "funk", i, crash_=i == 0, fill="cresc" if last else None)
        if last: FXB.add(b, 2, "rev", 2)
    elif n in ("ドロップ1", "ドロップ2"):                                   # 足が速くなる: 主題を和音で16分に切る
        two = n == "ドロップ2"
        motif(b, i, shift=12 if two and i >= 4 else 0); cut(b, ("x..x..x.x.x..x.x", "x..x..x.x..x.x..")[i % 2], 69); lh(b, i)
        bass(b, *BF[i % 4]); sub(b, "X-..X-..X-..X-.."); rain(b, 1.3)
        dr(b, "funk", i, crash_=i in (0, 4), fill="toms" if last else None)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "subdrop", 2)
        if two and i in (2, 6): FXB.add(b, 0, "kira", 1)
        if last: FXB.add(b, 2, "rev", 2)
    elif n == "近づく":                                                   # 1小節の短い句をたたみかける
        lead(b, CHIKA[i]); cut(b, "x-x-x-x-x-x-x-x-" if i >= 4 else "x---x---x---x---", 68 + i); lh(b, i); sub(b, "x---x---x---x---" if i >= 4 else "x---------------"); bass(b, *BF[i % 4]); rain(b)
        dr(b, "bounce", i, fill="cresc" if last else None)
        if i == 4: FXB.add(b, 0, "riser", 4)
    elif n == "サビ":                                                     # 予告でベルが鳴らした旋律を、ここで主旋律が
        lead(b, SABI[i]); bell(b, SABI[i]) if i >= 8 else None
        motif(b, i, keep={0, 3, 6, 8, 11, 14}); epc(b, "x-------x-------", 71); lh(b, i); pad(b, 64); bass(b, *BF[(i + 2) % 4]); sub(b, "x-------x-------"); rain(b)
        dr(b, "bounce", i, crash_=i in (0, 4, 8), fill="cresc" if last else "short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "impact", 2); FXB.add(b, 0, "kira", 1)
    elif n == "返す":                                                     # 傘を返す: 雨だれが止む。高い所から下りる旋律、最後に新しい旋律を1回だけ（ありがとう）
        lead(b, KAE[i]); lh(b, i); pad(b, 63)
        if i < 4: motif(b, i, keep={0, 6}); sub(b); bass(b, *BL[i % 2]); dr(b, "half", i, crash_=i == 0, ride=True)
        if last: RAIN.bar(b, "R:2.5 G6:0.5 R:1")                                                  # 雨のあとの光が1回だけ
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。シティポップ × ファンク・エレクトロ（98・変イ長調・約4分29秒）。「下書きのまま」の仲間の曲（IV のリディアと vi の行き来・FM の電子ピアノの16分の主題・高く光る音）。"
          "借りたままの傘を返しに行く雨の夕方の話。サビの旋律をベルで先に聞かせて始まり、傘を返すと雨だれが止み、新しい旋律を1回だけ鳴らして終わる。形はくじ（種 4418）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)        # 歌はない（音符を置かないので書き出されない）
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"予告": 2.0, "雨の町": 1.0, "返す": 2.0}, swing=0.3, feel="laidback", human=0.38)
