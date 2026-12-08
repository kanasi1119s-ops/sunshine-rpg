# GB03「坂の上の鐘（仮）」— 2026-12-08 人間「ギターのアルペジオとベースだけで完結する曲をください」→ GB01・GB02 のアルペジオが「酷い」「これアルペジオか？」
#   →「一から曲自体作り直して。あとアルペジオ学んできて」。学んだこと: docs/sound/arpeggio-guide.md。GB02「灯台の光」と差しかえる。
# この曲で使う、学んだこと（番号は arpeggio-guide.md の節）:
#   1 アルペジオの中に旋律: クリーンの型の「m」の音（3弦）が和音ごとに動き、それが旋律になる。いちばん上（1・2弦の開放）は動かさない
#   2 開放弦を鳴らし続ける: どの和音にも 2弦 B3・1弦 E4 の開放を残す（Aadd9・Fmaj7#11・D6/9・Bm11・C#m7・Cmaj7…）。和音が変わってもこの2本は止めない
#   3 カンパネラ: 高いギターの旋律は、続く2音を同じ弦に置かない（自動で弦を割りふる）→ 前の音が消えずに鐘のように重なる。フックの最後は16分で駆け上がる
#   4 鳴らしっぱなし／1音ずつ止める: 「坂の下で」は1音ずつ止める（指をゆるめる）16分。ほかは鳴らしっぱなし
#   5 指の順番: p-m-b-e（上がる）だけにせず、上から入る・行って戻る・ピンチ（2音同時）を混ぜる。親指の根音を強く出すのは2小節に1回
#   6 付点8分のやまびこ: クリーンは8分で弾き、付点8分のディレイが間を埋める（16分で埋めない）
#   7 膨らむ音: うすい歪みが「ボリュームペダルの係」で、和音が変わる所だけ和音をまとめて膨らませる。クリーンは霧の場面だけ、句の頭の音を膨らませる
#   8 2本の役: クリーン＝上の弦（i・m・a）、アコギ＝親指（低い弦）とピンチ。1つの指弾きを2本で分ける。高いギターはクリーンより上の高さ
# 物語: 坂の町の朝。鐘が鳴りはじめ（いきなり全員）、坂の下からひとりで上りはじめ、霧が出て、上りきると町じゅうの鐘が鳴り、最後に1回鳴らして止まる。
# 形: くじ（form_dice.py --skeleton 4411 272 96 --min-chorus 2）。始まり＝歌なしのフックを全員で／終わり＝全員で1打して止まる。
#   旋律の芯（くじ）: 旋律は1つの音に居すわり、下の和音だけが動く（開放弦のアルペジオにぴったり）。崩し: 分散和音で一気にかけ上がる（16分）・句の長さを 5・3 小節にする
from kp10_lib import *
from vp25_lib import rock_gtr_spec, nm
import os as _os, sys as _sys, random as _r
VOCAL = False

S = Song("99", "gb-03", "坂の上の鐘（仮）", "Bells on the Hill", 96, 4, "A", "major", "ギターのアルペジオとベースだけの曲（インスト）")
S.kit = "naked"; S.flags = "--bass bnb " + S.flags + " --space hall --space-wet 0.14"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}
def chk(name, bars):
    for k, s in enumerate(bars):
        t = sum(float(x.split(":")[1].rstrip("!")) for x in s.split())
        assert abs(t - 4) < 1e-6, (name, k, t, s)
    return bars

A9, F7, D69, DM9, DM7, ES, E, FS, BM, CS, C7 = "Aadd9", "Fmaj7#11", "D6", "Dmaj9", "Dmaj7", "Esus4", "E", "F#m11", "Bm11", "C#m7", "Cmaj7"
HOOK = [A9, F7, D69, ES]
CH1 = [DM9, ES, CS, FS, BM, ES, "A", "A", D69, E, CS, FS, BM, C7, ES, E]
CH2 = CH1[:12] + [BM, C7, DM9, ES]
SCN = [("鐘が鳴る", "verse", HOOK),
       ("坂の下で", "verse", [FS, FS, DM7, DM7, BM, BM, ES, E]),
       ("A", "verse", ["A", CS, FS, D69, BM, C7, DM9, ES, "A", CS, F7, ES]),
       ("サビ", "chorus", CH1),
       ("鐘のフック", "drop", HOOK * 2),
       ("サビ2", "chorus", CH2),
       ("止まる", "break", [F7, F7]),
       ("霧の中", "outro", [FS, DM9, FS, DM9]),
       ("上る", "pre", [BM, CS, DM9, E, F7, ES]),
       ("鐘のフック2", "drop", HOOK * 2 + [D69, ES]),
       ("新しい道", "verse", [C7, C7, DM9, DM9, BM, BM, ES, E]),
       ("上る2", "pre", [FS, ES, DM9, CS, BM, C7, DM9, ES]),
       ("最後の鐘", "chorus", HOOK + ["Aadd9"])]
for n, k, chs in SCN: S.scene(n, len(chs), k, chs)
S.plain_scenes = tuple(n for n, *_ in SCN)
LY = Lyrics(S)
c0 = lambda b: S.chords[b].split("|")[0]

# ================= 押さえ方（弦: 0＝6弦 E2 … 5＝1弦 E4）。2弦 B3・1弦 E4 は開放のまま、3弦（4番め）は旋律の弦 =================
TUN = [40, 45, 50, 55, 59, 64]
VO = {  # 3弦は「m」（旋律）で弾くので、ここでは和音の音を3弦に入れない（3弦の既定の音は G3 のとき以外は書かない）
    "Aadd9": {1: 45, 2: 52, 4: 59, 5: 64},            # A2 E3 | B3 E4
    "A": {1: 45, 2: 52, 4: 59, 5: 64},
    "Fmaj7#11": {0: 41, 1: 48, 2: 53, 4: 59, 5: 64},  # F2 C3 F3 | B3 E4
    "D6": {1: 50, 2: 54, 4: 59, 5: 64},             # D3 F#3 | B3 E4
    "Dmaj9": {1: 50, 2: 54, 4: 59, 5: 64},
    "Dmaj7": {1: 50, 2: 54, 4: 59, 5: 64},
    "Esus4": {0: 40, 1: 47, 2: 52, 4: 59, 5: 64},     # E2 B2 E3 | B3 E4
    "E": {0: 40, 1: 47, 2: 52, 4: 59, 5: 64},
    "F#m11": {0: 42, 1: 49, 2: 52, 4: 59, 5: 64},     # F#2 C#3 E3 | B3 E4
    "Bm11": {1: 47, 2: 54, 4: 59, 5: 64},             # B2 F#3 | B3 E4
    "C#m7": {1: 49, 2: 56, 4: 59, 5: 64},             # C#3 G#3 | B3 E4
    "Cmaj7": {1: 48, 2: 52, 4: 59, 5: 64},            # C3 E3 | (G3) B3 E4
}
INNER = {"Aadd9": 61, "A": 61, "Fmaj7#11": 57, "D6": 57, "Dmaj9": 61, "Dmaj7": 57, "Esus4": 57, "E": 56, "F#m11": 57, "Bm11": 57, "C#m7": 61, "Cmaj7": 55}  # 3弦の既定の音

# ================= ギター1本＝6本の弦のパート。弦ごとに「次に弾くまで鳴る」 =================
class Gtr:
    def __init__(self, name, inst, spec, seed):
        self.tr = [S.track(f"{name}{6 - i}弦", inst, **spec) for i in range(6)]
        self.ring = {}; self.rng = _r.Random(seed)
    def stop(self, s, t):
        if s in self.ring:
            t0, m, v, mk, mx = self.ring.pop(s); L = max(0.08, min(t - t0, mx))
            self.tr[s].ev.append((t0, L, f"{nm(m)}:{L:.3f}{mk}%{int(max(30, min(125, v)))}"))
    def stop_all(self, t):
        for s in list(self.ring): self.stop(s, t)
    def pluck(self, s, t, m, v, mk="", mx=16.0):
        t = max(0.0, t); self.stop(s, t - 0.004); self.ring[s] = (t, m, v, mk, mx)
    def change(self, voi, t, keep=()):
        """和音が変わる: 音が変わる弦・形に無い弦は、指をはなすので少し前で止まる（開放の B3・E4 は同じ音なので鳴りつづける）"""
        for s in list(self.ring):
            if s in keep: continue
            if s not in voi or voi[s] != self.ring[s][1]: self.stop(s, t - 0.04)

CL = lambda: [{"type": "filter", "kind": "highpass", "freq": 130, "q": 0.7}, {"type": "eq", "low": 0, "mid": -2.5, "midHz": 350, "high": 1.0}, {"type": "delay", "beats": 0.75, "mix": 0.2, "feedback": 0.34}]
CSP = {"amp": "crystal", "chorus": 0, "reverb": 0.3, "humanPitch": 0, "sustain": 2.4, "release": 1.1, "fx": CL()}
AGS = {"amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.6, "bright": -0.4, "reverb": 0.2, "fx": [{"type": "filter", "kind": "highpass", "freq": 100, "q": 0.7}, {"type": "eq", "low": 0, "mid": -3.0, "midHz": 300, "high": 0}, {"type": "filter", "kind": "lowpass", "freq": 7000, "q": 0.6}]}
ODS = {**{k: v for k, v in rock_gtr_spec(0.05, 0).items() if k not in ("guitarTone", "fx", "volume", "pan")}, "amp": "overdrive", "chorus": 0, "sustain": 3.2, "release": 1.4, "reverb": 0.4,
       "fx": [{"type": "filter", "kind": "highpass", "freq": 200, "q": 0.7}, {"type": "eq", "low": 0, "mid": -2.0, "midHz": 400, "high": 0}, {"type": "delay", "beats": 0.75, "mix": 0.24, "feedback": 0.4}]}
GC = Gtr("Rギター（クリーン・アルペジオ）", "guitar", {"volume": 0.13, "pan": 0.25, **CSP}, 3)
GA = Gtr("Lギター（アコギ・親指とピンチ）", "guitar", {"volume": 0.11, "pan": -0.3, **AGS}, 5)
GH = Gtr("リードギター（クリーン・高い鐘）", "guitar", {"volume": 0.12, "pan": -0.12, **{**CSP, "reverb": 0.36}}, 7)
GSL = Gtr("Lギター（うすい歪み・膨らむ和音）", "distGuitar", {"volume": 0.05, "pan": -0.7, **ODS}, 9)
GSR = Gtr("Rギター（うすい歪み・膨らむ和音）", "distGuitar", {"volume": 0.048, "pan": 0.7, **ODS}, 11)
# v2（人間「ベースはもうちょい低音でギターが表に出るように」）: 1オクターブ下（E1〜D#2）に下ろし、低い所を足して、ギターの居る中〜高い所（1kHz より上）をけずる
# ミックスダウン（tools/vt3/mixdown.py）: ベースが和音・旋律の楽器ぜんぶより +8.4dB 大きかった → -9dB（0.22 → 0.078）、2回めに -0.2dB → さらに -4.3dB（0.048）。目安は -6〜-3dB
# E1 は音の出だしにプチッが出た（ベースのステムだけで2か所・どちらも E1）ので、いちばん低い音を F1 にした（E の和音は E2）
BASS = S.track("指弾きのベース（5弦）", "bass", volume=0.048, pan=0, fx=[{"type": "eq", "low": 3.0, "mid": -2.0, "midHz": 700, "high": -4.0}, {"type": "filter", "kind": "lowpass", "freq": 1000, "q": 0.6},  # 指が当たる高い「チッ」がプチッに聞こえた（87秒）ので 1600 → 1000Hz
                                                                         {"type": "compressor", "threshold": -18, "ratio": 2.5, "attack": 0.012, "release": 0.18}])

def pick(g, b, pat, mel=None, base=78, swell_first=None, mx=16.0, accent_p=True):
    """クリーンのアルペジオ。pat は16分のマス: p＝いちばん低い弦（親指）、q＝2番めに低い弦、m＝3弦の旋律の音、b＝2弦 B3、e＝1弦 E4、
    P＝p と e を同時（ピンチ）、-＝鳴らしたまま、.＝その時鳴っている3弦より低い弦を止める（1音ずつ止める弾き方）"""
    ch = c0(b); voi = VO[ch]; t0 = S.bar_beat(b); low = sorted(s for s in voi if s < 3)
    m = INNER[ch] if mel is None else mel
    g.change({**voi, 3: m}, t0)
    first = True
    for i, c in enumerate(pat.replace(" ", "")):
        t = t0 + i * 0.25 + g.rng.uniform(-0.006, 0.008)
        if c == "-": continue
        if c == ".":
            for s in list(g.ring):
                if s <= 3: g.stop(s, t)
            continue
        hits = {"p": [low[0]], "q": [low[1] if len(low) > 1 else low[0]], "m": [3], "b": [4], "e": [5], "P": [low[0], 5]}[c]
        for k, s in enumerate(hits):
            pitch = m if s == 3 else voi[s]
            v = base + g.rng.uniform(-7, 5)
            if s == 3: v += 12                                            # 旋律の音（内側の旋律）はいちばんはっきり
            elif s in (4, 5): v -= 8                                      # 開放の B・E は鳴らし続ける土台なので弱く
            if c in "pP" and i == 0 and accent_p and b % 2 == 0: v += 10    # 根音の拍頭を強く出すのは2小節に1回
            mk = f"<@{swell_first}" if (swell_first and first and s == 3) else ""
            g.pluck(s, t + 0.01 * k, pitch, v, mk, mx)
            if s == 3: first = False

def camp(g, beat, text, base=80, mx=3.0, mk_long=None):
    """カンパネラ: 旋律の音を、前の音と同じ弦に置かない（前の音が鳴ったまま重なる）。! ＝強く。mk_long＝この長さ以上の音を膨らませる（拍）"""
    t = float(beat); prev = None
    for x in text.split():
        nmx, d = x.split(":"); L = float(d.rstrip("!"))
        if nmx != "R":
            mm = midi(nmx)
            cand = [s for s in range(1, 6) if s != prev and 0 <= mm - TUN[s] <= 17] or [s for s in range(1, 6) if 0 <= mm - TUN[s] <= 19]   # 高すぎて別の弦が無い時だけ、同じ弦
            cand.sort(key=lambda s: (s not in g.ring, mm - TUN[s]))       # いま鳴っていない弦を優先し、なるべく低いフレットで
            free = [s for s in cand if s not in g.ring] or cand
            s = free[0]; v = base + g.rng.uniform(-5, 5) + (12 if d.endswith("!") else 0)
            g.pluck(s, t + g.rng.uniform(0.0, 0.01), mm, v, f"<@{0.5}" if mk_long and L >= mk_long else "", max(mx, L))
            prev = s
        t += L
    return t

def swell(g, b, top=4, beats=1.5, v=82, dur=4.0):
    """ボリュームペダルの係: 和音の上の3本をまとめて弾き、音量を 0 から上げる"""
    ch = c0(b); voi = {**VO[ch], 3: INNER[ch]}; t0 = S.bar_beat(b)
    g.stop_all(t0 - 0.03)
    for k, s in enumerate(sorted(voi)[-top:]):
        g.pluck(s, t0 + 0.012 * k, voi[s], v + g.rng.uniform(-4, 4), f"<@{beats}", dur)

def thumb(g, b, pat, base=80):
    """アコギの親指: p＝根音（低い弦）、q＝2番めに低い弦、P＝根音と 1弦をいっしょに（ピンチ）、-＝鳴らしたまま"""
    ch = c0(b); voi = VO[ch]; t0 = S.bar_beat(b); low = sorted(s for s in voi if s < 3)
    g.change(voi, t0)
    for i, c in enumerate(pat.replace(" ", "")):
        if c == "-": continue
        t = t0 + i * 0.25 + g.rng.uniform(-0.004, 0.008)
        hits = {"p": [low[0]], "q": [low[1] if len(low) > 1 else low[0]], "P": [low[0], 5], "e": [5]}[c]
        for k, s in enumerate(hits):
            g.pluck(s, t + 0.012 * k, voi[s], base + g.rng.uniform(-6, 4) + (8 if i == 0 else 0) - (6 if s == 5 else 0), "", 3.0)

def bass(b, kind, txt=None):
    r = low_root(c0(b), 29)
    BASS.bar(b, txt or {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(r + 7)}:2", "lift": f"{N(r)}:3 {N(r + 7)}:1",
                        "sync": f"{N(r)}:1.5 {N(r + 12)}:0.5 R:0.5 {N(r + 7)}:1 R:0.5", "push": f"{N(r)}:2.5 {N(r + 7)}:0.5 {N(r + 12)}:1",
                        # この曲だけのベースの形（似た曲チェックで、のばす2分・押す形がほかの曲と 56% 同じだった）
                        "toll": f"{N(r)}:1.5 {N(r + 12)}:1 {N(r + 7)}:1.5",                  # 鐘: 3＋2＋3（8分）でつく
                        "climb": f"{N(r)}:1 {N(r + 7)}:0.75 {N(r + 12)}:1.25 {N(r + 7)}:1",    # サビ: 付点のやまびこに合わせて上る
                        "wait": f"{N(r)}:3.5 {N(r + 7)}:0.5"}[kind])                          # A: のばして、次の和音へ1音で渡す

# ================= 旋律（高いギター）=================
# v2（2026-12-09 人間「旋律クソつまらないよ」）: E5 に居すわるだけで、音域 7 半音・休み 63% の動かない旋律だった。作り直す。
#   動機（モチーフ）: 3＋3＋2（16分）の付点のリズムで「3度上がって、4度跳び、下りる」。付点8分のやまびこと同じ間合いなので、やまびこが旋律を追いかける。
#   問い（16分で上がって、のばす）と答え（付点で下りて、のばす）を交互に。サビは2回めの問いを1つずつ高くして、13〜15小節めで Cmaj7 の G5 と A5 に届く山を作る。
#   居すわり（くじの芯）は、サビの終わりの G#5 と、霧の中の A3 だけに残す
MHOOK = chk("鐘", ["C#5:0.75 E5:0.75 A5:1.5! G#5:0.5 E5:0.5", "R:0.5 A4:0.5 C5:0.75 E5:0.75 G5:1.5", "F#5:0.75 E5:0.75 D5:0.5 B4:1 A4:1", "B4:0.75 C#5:0.75 E5:0.5 F#5:0.5 G#5:1.5"])
MHOOK2 = chk("鐘2", ["C#5:0.75 E5:0.75 A5:1.5! G#5:0.5 E5:0.5", "R:0.5 A4:0.5 C5:0.75 E5:0.75 A5:1.5!", "F#5:0.75 A5:0.75 F#5:0.5 E5:1 D5:1", "C#5:0.75 B4:0.75 G#4:0.5 B4:2"])
MCH = chk("サビ", ["R:0.5 A4:0.5 C#5:0.5 E5:0.5 F#5:1.5 E5:0.5", "E5:0.75 D5:0.75 B4:2.5", "R:0.5 G#4:0.5 B4:0.5 E5:0.5 G#5:1.5 F#5:0.5", "F#5:0.75 E5:0.75 C#5:2.5",
                   "R:0.5 B4:0.5 D5:0.5 F#5:0.5 A5:2!", "G#5:0.75 F#5:0.75 E5:0.5 B4:2", "C#5:1.5 E5:0.5 A5:1 G#5:1", "A5:3 R:1",
                   "R:0.5 B4:0.5 D5:0.5 F#5:0.5 A5:1.5 F#5:0.5", "G#5:0.75 F#5:0.75 E5:2.5", "R:0.5 C#5:0.5 E5:0.5 A5:0.5 G#5:1.5! E5:0.5", "F#5:0.75 E5:0.75 C#5:0.5 E5:2",
                   "D5:0.75 C#5:0.75 B4:0.5 D5:1 F#5:1", "G5:1.5! E5:0.5 C5:1 B4:1", "A4:0.75 B4:0.75 E5:0.5 F#5:1 A5:1", "G#5:4"])
MCH2 = MCH[:12] + chk("サビ2", ["D5:0.75 C#5:0.75 B4:0.5 D5:1 F#5:1", "G5:1.5! E5:0.5 C5:1 B4:1", "C#5:0.75 E5:0.75 A5:1.5! G#5:0.5 E5:0.5", "R:1 E5:3"])
# 新しい道: 低めの音域で、問いの形を1段ずつ下げていく（下りの連なり）。サビとは高さを変える
MNEW = chk("新しい道", ["R:0.5 G4:0.5 B4:0.5 E5:2.5", "D5:0.75 C5:0.75 B4:0.5 G4:2", "R:0.5 A4:0.5 C#5:0.5 F#5:2.5", "E5:0.75 C#5:0.75 A4:2.5",
                         "R:0.5 F#4:0.5 B4:0.5 D5:2.5", "C#5:0.75 B4:0.75 A4:0.5 F#4:2", "R:0.5 E4:0.5 A4:0.5 B4:2.5", "G#4:4"])
# 3弦の旋律（クリーンのアルペジオの中の旋律）
IN_A = [61, 64, 66, 62, 66, 64, 61, 57, 64, 68, 64, 57]                     # v2: 和音ごとに上下に動く線（C#4 → E4 → F#4 → D4 → F#4 → E4 → C#4 → A3 …）
IN_TALK = [57, 61, 57, 62, 57, 62, 57, 56]  # v2: A3 と上の音を行き来する                                   # A3 に居すわったまま、F#m11 → Dmaj7 → Bm11 → Esus4 と下が動き、最後だけ G#3（sus4 が解ける）

P8 = ["p-m-b-e-m-b-q-m-", "p-e-m-b-q-m-e-b-", "P-m-b-m-q-e-m-b-", "p---m-e-b-m-q-e-"]           # 8分（付点8分のやまびこが間を埋める）。上がるだけ・下がるだけにしない
P16 = ["p..m.e.b.m..q.m.", ".p.m..e.b.m.q..m"]                                                  # 坂の下で: 16分のずらし、1音ずつ止める
P332 = "p--m--b-e--m--b-"
rng = _r.Random(4411)

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n in ("鐘が鳴る", "鐘のフック", "鐘のフック2", "最後の鐘"):
        if n == "最後の鐘" and last:                                       # 全員で1回鳴らして止まる
            t0 = S.bar_beat(b)
            for g in (GC, GA, GH): g.stop_all(t0 - 0.02)
            voi = {**VO[A9], 3: 61}
            for k, s in enumerate(sorted(voi)): GC.pluck(s, t0 + 0.02 * k, voi[s], 92 - 2 * k, "", 4.0)
            for k, s in enumerate(sorted(VO[A9])[:2]): GA.pluck(s, t0 + 0.015 * k, VO[A9][s], 90, "", 4.0)
            GH.pluck(5, t0 + 0.06, midi("E5"), 88, "", 4.0)
            BASS.bar(b, "A1:4"); continue
        j = i % 4; second = (i // 4) % 2 == 1
        pick(GC, b, P8[j if not second else (j + 1) % 4], mel=INNER[c0(b)] if c0(b) != D69 else 57)
        thumb(GA, b, "P-------p---q---" if j % 2 == 0 else "p-------P-------")
        if n == "鐘のフック2" and i >= 8: camp(GH, S.bar_beat(b), ["R:1 A5:3", "G#5:4"][i - 8], base=82, mx=4.0, mk_long=2)
        else: camp(GH, S.bar_beat(b), (MHOOK2 if second else MHOOK)[j], base=84)
        if n != "鐘が鳴る" or j >= 2: swell(GSL if j % 2 == 0 else GSR, b, beats=1.5)          # 鐘が鳴る間、光のように左右で膨らむ（左 → 右）
        bass(b, "toll" if j != 3 else "wait")
    elif n == "坂の下で":                                                    # クリーン1本とベースだけ。1音ずつ止める16分
        pick(GC, b, P16[i % 2], mel=IN_TALK[i], base=72, mx=0.6, accent_p=False)
        bass(b, "sync" if i % 2 == 0 else "long")
    elif n == "A":
        pick(GC, b, P8[i % 2] if i != 7 else P8[3], mel=IN_A[i], base=76)
        bass(b, "wait" if i % 4 != 3 else "toll")
        if i >= 8: thumb(GA, b, "p-------q-------", base=72)                 # A の後半: アコギの親指だけが入る
    elif kd == "chorus":
        mel = MCH if n == "サビ" else MCH2
        pick(GC, b, P8[(i + (1 if n == "サビ2" else 0)) % 3], mel=INNER[c0(b)], base=74)
        thumb(GA, b, "P-------p---q---" if i % 2 == 0 else "p-----q-P-------")
        camp(GH, S.bar_beat(b), mel[i], base=82)
        if n == "サビ2" or i in (4, 12): swell(GSL if i % 2 == 0 else GSR, b, beats=1.25, v=78)
        bass(b, "climb" if i % 4 != 3 else "wait")
    elif n == "止まる":
        for g in (GC, GA, GH): g.stop_all(S.bar_beat(b) - 0.02)
        if i == 0: swell(GSL, b, top=5, beats=2.5, v=86, dur=4.4); swell(GSR, b, top=5, beats=2.5, v=84, dur=4.4); BASS.bar(b, "F1:4")  # 2小節めは無音（ふっと引く間）
    elif n == "霧の中":                                                       # 開放の B・E と、3弦の旋律の音だけ。句の頭を膨らませる
        pick(GC, b, "m---b-------e---" if i % 2 == 0 else "b-------m---e---", mel=[57, 61, 57, 61][i], base=70, swell_first=0.75)
        bass(b, "long")
    elif n == "上る":
        pick(GC, b, P8[i % 2] if i >= 2 else P332, mel=INNER[c0(b)], base=72 + 2 * i)
        if i >= 3: thumb(GA, b, "p-------q-------", base=74)
        if i >= 4: swell(GSL if i == 4 else GSR, b, beats=2.0)
        bass(b, "wait" if i < 4 else "climb")
    elif n == "新しい道":                                                     # 鳴らしっぱなしの 3・3・2。高いギターがのばす長い句、ベースが歌う
        pick(GC, b, P332, mel=INNER[c0(b)], base=70)
        camp(GH, S.bar_beat(b), MNEW[i], base=78, mx=4.0, mk_long=2)
        r = low_root(c0(b), 29)
        BASS.bar(b, [f"{N(r)}:2 {N(r + 7)}:1 {N(r + 11)}:1", f"{N(r + 12)}:2 {N(r + 7)}:1 {N(r + 4)}:1", f"{N(r)}:2 {N(r + 7)}:1 {N(r + 9)}:1", f"{N(r + 11)}:2 {N(r + 9)}:1 {N(r + 7)}:1"][i % 4])
    elif n == "上る2":
        pick(GC, b, P8[(i + 2) % 4], mel=INNER[c0(b)], base=76)
        thumb(GA, b, "P-------p---q---" if i % 2 == 0 else "p-------P-------")
        swell(GSL if i % 2 == 0 else GSR, b, beats=1.5)
        if i >= 6: camp(GH, S.bar_beat(b), ["R:1 E4:0.25 A4:0.25 B4:0.25 C#5:0.25 E5:0.25 F#5:0.25 A5:1.5!", "R:0.5 B4:0.25 C#5:0.25 E5:0.25 F#5:0.25 G#5:0.25 B5:0.25 A5:2"][i - 6], base=84)
        bass(b, "climb" if i % 2 == 0 else "toll")
end_b = S.nb
for g in (GC, GA, GH, GSL, GSR): g.stop_all(S.bar_beat(end_b))
S.fade_out = 0
S.desc = ("仮: インスト。ギターのアルペジオ（クリーン・アコギ・高いクリーン・左右のうすい歪み）と指弾きのベースだけ（96・イ長調）。"
          "開放弦の B・E を鳴らし続け、アルペジオの中の3弦が旋律を歌う。坂の町の朝、鐘が鳴りはじめ、上りきると町じゅうの鐘が鳴って、1回鳴らして止まる。形はくじ（種 4411）")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, scene_gain
post(_sys.argv[1], S, False, "clear", gains={}, swing=0.0, feel="laidback", human=0.3)
# 場面ごとの強さ（曲を決める表どおりに）: 1回めの書き出しでは、どの場面も -17dB 前後で平らだった（山が「上る」に来ていた）
scene_gain(_sys.argv[1], S, {"A": 0.9, "上る": 0.84, "サビ2": 1.08, "鐘のフック2": 1.14, "最後の鐘": 1.16})
js = load(_sys.argv[1])
MIXDB = {k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)}
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]:                                   # ベースは音と音の間に 40ms の切れ目（途切れ）ができていた（87秒）→ 少しだけ長く鳴らして（_）つなぐ
    if p_["instrument"] == "bass":
        p_["notes"] = " ".join(t if t.startswith("R") or "_" in t else (t.replace("%", "_%", 1) if "%" in t else t + "_") for t in p_["notes"].split())
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "popLeadClear"]
save(_sys.argv[1], js)
