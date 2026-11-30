# SC 06「ハンドドリップ」（仮）Hand Drip — インスト。ネオソウル。4分の4・77・ホ長調。87小節・約4分31秒。
# 2026-11-30 人間「曲作ってみて」（楽譜5つ。これは 1つめ: Transcription - ScreenRecording 2026-11-30 10:19 (1)・6小節・76.75 BPM・シャープ4つ・Guitar）
#   5つの楽譜の時刻（10:19〜10:24）から「午前10時台の同じ5分間、町の5か所」の5曲にした（これは 10:19 の喫茶店）。
# 楽譜から読みとった素材（人間が作ったもの。この曲の芯）:
#   ・上で B4 を16分で鳴らしつづけ、その下で A4・F#4・G#4 と、上の F#5・A5 を入れかえる（E と A/E の行き来）。ときどき低い E2・G#2・C#3 を親指で
# 形: くじ（form_dice.py --skeleton 1019 270 77）。始まりは「手びょうしと声の切れはし」が出たが、前の曲（じゃがいもフェスティバル）と同じなので、
#   「楽譜のギターだけ」で始める形に人が直した。終わり＝新しい旋律を最後に1回だけ弾いて終わる。
# 物語: 10時19分。開店前の喫茶店。マスターがお湯を細く落とす → 豆がふくらむ → 一杯目を味見する → 窓を開けて看板を出す。
# この曲だけのもの: 楽譜の「B を鳴らしつづける」弾き方が、お湯を細く落としつづける音。曲のあいだずっと、どこかで B4 が鳴っている
#   （止まる・立ち上げの所だけ消えて、サビでもどる）。
# 楽器: クリーンのエレキ（FSBS clean・コーラスなし）2本＝楽譜の弾き方の伴奏と主旋律、電子ピアノ、指弾きのベース（録音）、ドラム（naked）、パッド。オーケストラの楽器は使わない。
from kp10_lib import *
from vp25_lib import midi
VOCAL = False

S = Song("70", "drip", "ハンドドリップ（仮）", "Hand Drip", 77, 4, "E", "major", "ネオソウル（インスト）")
S.kit = "naked"; S.flags = "--bass finger --guitar fsbs-clean " + S.flags + " --space room --space-wet 0.12"
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
E, AE, CM, FM, AM, GM, G7, BS, B13, C11, B6 = "Emaj9", "A/E", "C#m9", "F#m11", "Amaj9", "G#m7", "Gmaj7", "B7sus4", "B13", "Cmaj7#11", "B6"
scene("お湯を落とす", 6, "intro", [E, AE, E, AE, C11, BS])
scene("止まる", 2, "bridge", [BS, BS])
scene("豆がふくらむ", 10, "verse", [E, AE, E, AE, CM, FM, AM, GM, G7, BS])
scene("湯気", 12, "bridge", [AM, GM, CM, CM, FM, B13, E, E, AM, GM, G7, FM])
scene("ギターのソロ", 12, "solo", [E, AE] * 4 + [CM, FM, G7, BS])
scene("窓の光", 6, "bridge", [C11, C11, AM, AM, BS, BS])
scene("立ち上げ", 8, "pre", [CM, CM, FM, FM, AM, AM, BS, B13])
scene("一杯目", 8, "chorus", [AM, B6, GM, CM, FM, G7, AM, BS])
scene("鍵盤のソロ", 4, "solo", [E, AE, E, AE])
scene("看板を出す", 12, "chorus", ["Cmaj7", "D6", E, CM] * 2 + [AM, B6, G7, BS])
scene("開店", 7, "verse", [E, AE, E, AE, AM, BS, E])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.2
SCL = {4, 6, 8, 9, 11, 1, 3}

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
GSPEC = lambda v, pn, rv: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.4, "bright": -0.2, "reverb": rv}
GC = [S.track(f"伴奏ギター（楽譜の弾き方）{i + 1}", "guitar", **GSPEC(0.085, (-0.42, -0.3, -0.52)[i], 0.16)) for i in range(3)]
LEAD = S.track("主旋律のギター（クリーン）", "guitar", mono=True, fx=[DL(0.75, 0.13, 0.25)], **GSPEC(0.14, 0.18, 0.22))
EP = [S.track(f"電子ピアノ{i + 1}", "keys", patch="surgeKeysDxTonez", volume=0.045, pan=(0.3, 0.42, 0.22)[i], reverb=0.22, fx=[LP(4200)]) for i in range(3)]
KSOLO = S.track("鍵盤のソロ（電子ピアノ）", "keys", patch="surgeKeysDxTonez", volume=0.075, mono=True, pan=0.1, reverb=0.2, fx=[LP(5200)])
PAD = [S.track(f"パッド{i + 1}", "pad", patch="surgePadVerbPad", volume=0.02, pan=(-0.35, 0.35)[i], reverb=0.4, fx=[LP(3800)]) for i in range(2)]
BASS = S.track("エレキベース（録音・指弾き）", "bass", volume=0.19, pan=0, duck=0.08, fx=[{"type": "eq", "low": 1, "mid": 1.5, "midHz": 700, "high": 0}])
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "keys", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・逆回し）", 0.035, 0.1, 0.3), FXT("効果音の重ね2（針の音・きらめき）", 0.03, -0.15, 0.35)])

# ================= 楽譜のギターの弾き方（B4 を鳴らしつづける）=================
def M(d): return {k: [midi(x) for x in v.split("+")] for k, v in d.items()}
GP = [M({1: "A4", 2: "B4", 3: "F#4+A4+A5", 6: "B4", 7: "A4", 8: "B4", 9: "B4+F#5", 10: "B4", 11: "F#5", 12: "B4", 14: "B4"}),                 # 楽譜 1〜2 小節め
      M({0: "B4", 2: "F#4", 3: "F#4", 4: "A5", 5: "B4", 6: "A4", 7: "B4", 8: "B4+F#5", 9: "F#4+B4", 10: "G#4", 11: "F#4+A4", 12: "B4+F#5", 13: "A4", 14: "B4+F#5", 15: "B4"}),
      M({1: "B4", 2: "B4+B5", 3: "A4", 4: "B4", 5: "B4", 6: "B4", 7: "A4+B4", 8: "G#5", 10: "A4", 11: "B4", 12: "B4+F#5", 13: "B4+F#5", 14: "B4+F#5", 15: "B4+F#5"}),
      M({0: "B4", 2: "A5", 3: "A4", 4: "B4", 5: "B4", 6: "B4", 7: "F#4", 8: "B4", 10: "F#5+B4", 11: "F#5", 12: "B4", 13: "B4", 15: "A4"})]
THUMB = {"Emaj9": "E2", "A/E": "E2", "B7sus4": "B2", "C#m9": "C#3", "F#m11": "F#2", "Amaj9": "A2", "G#m7": "G#2", "B6": "B2", "Gmaj7": "G2", "Cmaj7#11": "C3", "B13": "B2", "Cmaj7": "C3", "D6": "D3"}
def figure(b, k, keep=None, thumb=True):
    """楽譜の弾き方。B4 はどの和音でもそのまま（ペダル）、A4・F#4・G#4・F#5・A5 は和音に合わせて近い和音の音へ"""
    m = MOT_FIT(GP[k % 4], S.chords[b]); ons = sorted(o for o in m if keep is None or o in keep)
    if thumb: ons = sorted(set(ons) | {0})
    for j, t in enumerate(GC):
        out, pos = [], 0
        for q, o in enumerate(ons):
            nx = ons[q + 1] if q + 1 < len(ons) else 16
            if o > pos: out.append(f"R:{(o - pos) / 4:g}")
            ch = m.get(o, [])
            if o == 0 and thumb and j == 2: out.append(f"{THUMB.get(S.chords[b], 'E2')}:{(nx - o) / 4:g}")
            elif j < len(ch):
                out.append(f"{N(ch[j])}:{min(nx - o, 3) / 4:g}")
                if nx - o > 3: out.append(f"R:{(nx - o - 3) / 4:g}")
            else: out.append(f"R:{(nx - o) / 4:g}")
            pos = nx
        if pos < 16: out.append(f"R:{(16 - pos) / 4:g}")
        t.bar(b, " ".join(out))


def MOT_FIT(m, ch):
    tones = set(x % 12 for x in voice(ch, 64, 5)) | {11}                          # B（11）はいつも残す
    out = {}
    for o, ns in m.items():
        fixed = []
        for x in ns:
            if x % 12 in tones: fixed.append(x)
            else: fixed.append(min((x + d for d in (-2, -1, 1, 2) if (x + d) % 12 in tones), key=lambda y: abs(y - x), default=x))
        out[o] = fixed
    return out


def bass(b, pat, steps): walk(S, BASS, b, pat, steps, 28, SCL)
def ep(b, pat, center=64): chord_tracks(S, EP, b, pat, center)
def pad(b, center=60): chord_tracks(S, PAD, b, "x---------------", center)
BP = [("x-----x-..x--x--", "0 0 4 2 1"), ("x--x----x-x-...x", "0 2 4 a b"), ("x-------x--x-x--", "0 4 2 1"), ("x----x--x-----x-", "0 7 4 b")]

# ================= ドラム（あと乗り・はね16分・ゴースト）=================
DR = {
    "neo": [dict(k="X......x..x.....", s="....X..o.o..X...", h="x.xxx.x.x.xxx.x."), dict(k="X.....x...x..x..", s="....X..o....X.oo", h="x.x.x.xxx.x.x.xO")],
    "ride": [dict(k="X......x..x.....", s="....X..o....X..o", h=NO, c="r.rrr.r.r.rrr.r."), dict(k="X.....x...x.....", s="....X..o.o..X...", h=NO, c="r.r.r.rrr.r.r.ru")],
    "rim": [dict(k="X.........x.....", s="....o.......o...", h="..x...x...x...x."), dict(k="X.......x.......", s="....o.....o.o...", h="..x...x...x..xx.")],
    "dbl": [dict(k="X.....x.X.x.....", s="....X..o....X..o", h="xxxxxxxxxxxxxxxx"), dict(k="X.....x...x.X...", s="....X..o.o..X.o.", h="xxxxxxxxxxxxxxxO")],
}
def dr(b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; c = g.get("c", NO)
    if crash_: c = "C" + c[1:]
    put_bar(D, b, {"k": g["k"], "s": g["s"], "h": ("." + g["h"][1:]) if crash_ else g["h"], "t": NO, "c": c})
    if fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X..x.x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25! A3:0.25 F3:0.5!")

# ================= 主旋律 =================
HOOK = ["B4:0.5 G#4:0.25 B4:0.25 C#5:0.5 E5:1 D#5:0.5 B4:1", "C#5:0.75 B4:0.25 A4:0.5 F#4:0.5 E4:2", "B4:0.5 G#4:0.25 B4:0.25 C#5:0.5 F#5:1 E5:0.5 C#5:1", "E5:1.5 C#5:0.5 B4:2",
        "R:0.5 G4:0.5 B4:0.5 E5:0.5 F#5:1 E5:1", "E5:1 F#5:0.5 A5:0.5 E5:2"]
AM_ = ['R:1.5 G#4:0.5 B4:1 E5:1', 'D#5:2.5 C#5:1.5', 'B4:1.5 G#4:2.5', 'A4:3 R:1', 'R:0.5 E4:0.75 G#4:0.75 B4:2', 'C#5:2.5 B4:0.5 R:1', 'A4:0.75 B4:0.75 C#5:0.5 E5:2', 'D#5:3.5 R:0.5', 'R:1.5 D5:0.5 B4:1 F#4:1', 'E4:1.5 F#4:2.5']
QUI = ['E5:0.75 C#5:0.75 B4:0.5 G#4:1.5 E4:0.5', 'F#4:2.5 R:1.5', 'G#5:0.75 E5:0.75 D#5:0.5 C#5:1.5 B4:0.5', 'G#4:2.5 R:1.5', 'A5:0.75 G#5:0.25 E5:0.5 C#5:0.75 B4:1.75', 'A4:1.5 G#4:2.5', 'F#5:0.75 E5:0.75 D#5:0.5 B4:1.5 G#4:0.5', 'B4:3.5 R:0.5', 'E5:0.75 D#5:0.25 C#5:0.5 B4:0.75 A4:1.75', 'G#4:1.5 F#4:1.5 R:1', 'F#5:0.75 D5:0.75 B4:0.5 A4:1.5 G4:0.5', 'E4:3 R:1']
SOLO = ["B4:0.25 C#5:0.25 E5:0.5 F#5:0.25 G#5:0.25 F#5:0.5 E5:0.5 C#5:0.5 B4:1", "A4:0.25 B4:0.25 C#5:0.5 E5:1 C#5:0.5 B4:0.5 A4:1", "G#4:0.5 B4:0.5 D#5:0.5 F#5:0.5 G#5:1 F#5:0.5 D#5:0.5",
        "E5:1.5 C#5:0.5 A4:1 B4:1", "R:0.5 E5:0.25 F#5:0.25 G#5:0.5 B5:0.5 A5:0.5 G#5:0.5 F#5:1", "E5:0.5 C#5:0.5 A4:0.5 C#5:0.5 E5:2",
        "B4:0.25 D#5:0.25 F#5:0.25 B5:0.25 A5:1 G#5:0.5 F#5:0.5 E5:1", "C#5:3 R:1", "G#4:0.5 B4:0.5 D#5:0.5 E5:0.5 G#5:1 E5:1", "A5:0.5 G#5:0.5 E5:0.5 C#5:0.5 B4:2",
        "D5:0.5 F#5:0.5 A5:0.5 B5:0.5 A5:1 F#5:1", "E5:2 F#5:2"]
MADO = ["E4:0.5 C5:1.5 B4:1 G4:1", "F#4:3 R:1", "C#4:0.5 A4:1.5 G#4:1 E4:1", "B4:3 R:1", "E4:0.5 C#5:1.5 B4:1 A4:1", "B4:4"]
ICHI = ["C#5:1 E5:1 G#5:1.5 F#5:0.5", "F#5:1.5 D#5:0.5 B4:2", "D#5:1 B4:0.5 G#4:0.5 B4:1 C#5:1", "E5:1 G#5:1 B5:1.5 G#5:0.5", "A5:1.5 E5:0.5 C#5:2", "B4:1 D5:1 F#5:1 E5:1",
        "E5:1 C#5:1 B4:1.5 C#5:0.5", "B4:4"]
KS = ["G#5:0.5 F#5:0.5 E5:0.25 D#5:0.25 B4:0.5 C#5:1 B4:1", "A4:0.5 C#5:0.5 E5:0.5 A5:0.5 G#5:2", "B5:0.5 G#5:0.5 F#5:0.5 D#5:0.5 E5:2", "C#5:1 B4:1 A4:2"]
KAN = ['R:2.5 G4:0.5 B4:0.5 E5:0.5', 'F#5:1.5 E5:1 D5:1.5', 'R:2.5 B4:0.5 E5:0.5 G#5:0.5', 'F#5:1 E5:0.5 D#5:2.5', 'R:2.5 E5:0.5 G5:0.5 B5:0.5', 'A5:1.5 F#5:1 D5:1.5', 'R:2.5 G#5:0.5 F#5:0.5 E5:0.5', 'D#5:1.5 B4:2.5', 'R:2.5 C#5:0.5 E5:0.5 A5:0.5', 'G#5:1.5 F#5:1 D#5:1.5', 'R:2.5 B4:0.5 D5:0.5 F#5:0.5', 'E5:1.5 F#5:2.5']
OPEN = ["B3:0.25 G#4:0.25 B4:0.5 E5:0.5 D#5:0.5 B4:0.5 G#4:0.5 F#4:1", "C#4:0.25 A4:0.25 C#5:0.5 E5:0.5 C#5:0.5 B4:0.5 A4:0.5 G#4:1",
        "E4:0.25 B4:0.25 E5:0.5 G#5:0.5 F#5:0.5 E5:0.5 D#5:0.5 B4:1", "A4:0.25 C#5:0.25 E5:0.5 A5:1 G#5:0.5 E5:0.5 C#5:1",
        "E5:1 G#5:1 B5:1 A5:1", "F#5:1.5 E5:0.5 F#5:1 A5:1", "G#5:3 R:1"]
for L_ in (HOOK, AM_, QUI, SOLO, MADO, ICHI, KS, KAN, OPEN): assert all(abs(sum(float(x.split(":")[1]) for x in s.split()) - 4) < 1e-6 for s in L_), L_
def lead(b, s): LEAD.bar(b, s)

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "お湯を落とす":                                                # 楽譜のギターだけで始まる（2小節）→ 主旋律のフック
        figure(b, i)
        if i == 0: FXB.add(b, 0, "vinyl", 1)
        if i >= 2: lead(b, HOOK[i]); bass(b, *BP[i % 4]); dr(b, "rim" if i < 4 else "neo", i, fill="short" if last else None); ep(b, "x-----x---------", 63)
        else: lead(b, HOOK[i]) if i == 1 else None
    elif n == "止まる":                                                    # 止まる: 電子ピアノの和音が1つ響くだけ
        if i == 0: ep(b, "x---------------", 64); pad(b)
        if last: FXB.add(b, 2, "rev", 2)
    elif n in ("豆がふくらむ", "開店"):
        if n == "豆がふくらむ": lead(b, AM_[i]); figure(b, i, keep={0, 2, 6, 8, 10, 12, 14}); bass(b, *BP[i % 4]); ep(b, "x-----x---x-----" if i % 2 == 0 else "..x---x-----x---", 63)
        else: lead(b, OPEN[i]); figure(b, i); bass(b, *BP[(i + 1) % 4]) if i < 6 else BASS.bar(b, "E1:3 R:1"); ep(b, "x-------..x-----", 64) if i < 6 else ep(b, "x---------------", 64)
        if n == "豆がふくらむ": dr(b, "neo", i, crash_=i == 0, fill="short" if i % 4 == 3 else None)
        elif i < 6: dr(b, "dbl", i, crash_=i in (0, 4), fill="short" if i == 3 else None)
        else: D.set(b, "X...............", NO, NO); D.cym(b, "C2:4!")
    elif n == "湯気":                                                      # 静か: 高い所から下りてくる。リムとパッド
        lead(b, QUI[i]); figure(b, i, keep={0, 4, 8, 12}); bass(b, "x-------x-------", "0 4"); ep(b, "x---------------", 63); pad(b)
        dr(b, "rim", i, fill="cresc" if last else None)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "ギターのソロ":                                              # ギターのソロ（ライド）
        lead(b, SOLO[i]); figure(b, i, keep={0, 2, 4, 6, 8, 10, 12, 14}); bass(b, *BP[i % 4]); ep(b, "x-----x---x-----", 63)
        dr(b, "ride", i, crash_=i in (0, 8), fill="toms" if last else "short" if i % 4 == 3 else None)
    elif n == "窓の光":                                                    # 静か2: 低い所から跳ぶ。伴奏ギターは消えて、電子ピアノとパッド
        lead(b, MADO[i]); ep(b, "x-------x-------", 63); pad(b, 61); bass(b, "x---------------", "0")
        if i >= 2: dr(b, "rim", i)
        if last: FXB.add(b, 0, "riser", 4)
    elif n == "立ち上げ":                                                  # 立ち上げ（主旋律なし）: 電子ピアノの刻みが細かくなる
        ep(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "xxxxxxxxxxxxxxxx")[i // 2], 63 + i // 2); bass(b, ("x-------x-------", "x---x---x---x---", "x-x-x-x-x-x-x-x-", "x-x-x-x-x-x-x-x-")[i // 2], "0 4 2 4")
        D.set(b, "X.......X.......", NO if i < 2 else ("....X.......X..." if i < 6 else "x.x.x.x.xxxxXXXX"), "x.x.x.x.x.x.x.x.")
        if i == 4: FXB.add(b, 0, "riser", 4)
    elif n in ("一杯目", "看板を出す"):                                     # サビ: 楽譜の弾き方を全部、ライド
        lead(b, (ICHI if n == "一杯目" else KAN)[i]); figure(b, i); bass(b, *BP[(i + 2) % 4]); ep(b, "x-----x---x-----" if i % 2 == 0 else "..x---x-----x---", 64); pad(b, 62)
        dr(b, "ride" if n == "看板を出す" else "neo", i, crash_=i % 4 == 0, fill="toms" if last else "short" if i % 4 == 3 else None)
        if i == 0: FXB.add(b, 0, "kira", 1)
    elif n == "鍵盤のソロ":                                                # 鍵盤のソロ
        KSOLO.bar(b, KS[i]); figure(b, i, keep={0, 4, 8, 12}); bass(b, *BP[i % 4]); dr(b, "neo", i, fill="short" if last else None)
FXB.write()
S.fade_out = 0
S.desc = ("仮: インスト。ネオソウル（77・ホ長調・約4分31秒）。人間が作った楽譜（10:19 (1)。B4 を16分で鳴らしつづけ、その下で和音の音を動かすギター）を素材にした曲。"
          "開店前の喫茶店で、マスターがお湯を細く落とす。楽譜のギターだけで始まり、最後は新しい旋律を1回だけ弾いて終わる。形はくじ（種 1019）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={"お湯を落とす": 6.5, "止まる": 4.0, "湯気": 1.0, "窓の光": 1.5}, swing=0.22, feel="laidback", human=0.38)
