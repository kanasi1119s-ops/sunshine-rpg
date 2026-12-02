# キュートコア（3回め・2026-12-02）の道具。人間「もう一度1から作り直しましょう。参考の音に下書きを使いましょう。」→「音色と鳴らし方を土台に」
#   下書き＝ SC01「下書きのまま」（sc_01_shitagaki.py・8.0）の音色と鳴らし方:
#     FM の電子ピアノ（右手は16分ではずむ2音の重ね・左手は根音と5度）／DX の電子ピアノ（こだま・16分で切る和音）／まるい音のシンセ（主旋律）／
#     矩形波の点滅（同じ高い音の16分の連打）／クリスタルのパッド（少し）／温かい矩形波のベース＋サブ／Naked のドラム（ファンクの16分・開いたハイハット）。
#   そこに docs/sound/cutecore-rules.md の芯（KFB のドロップ・浅いポンプ・声のチョップの掛け合い・かわいい × 過激）を足す。
#   ここにあるのは「音を書く道具」と「土台の音のパートの作り方」だけ。曲の中身は曲ごとの台本に書く（全曲に同じ処理を入れない）。
from cc3_lib import *
from vocalo_lib import fill_cresc

LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}


class Base:
    """下書きの音の土台のパート。use で使うものだけ作る（チャンネルが足りなくならないように）"""
    def __init__(self, S, use=("epr", "epl", "cut", "lead", "blink", "pad", "bass", "saw"), lead_patch="picoLeadRound", lead_vol=0.072, epr_vol=0.06, saw_patch="kfbSupersaw"):
        self.S = S
        if "epr" in use: self.EPR = [S.track(f"FM の電子ピアノ（右手）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=epr_vol, pan=0.18, reverb=0.22, fx=[LP(6200)]) for i in range(3)]
        if "echo" in use: self.EPR2 = [S.track(f"DX の電子ピアノ（こだま）{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.042, pan=-0.24, reverb=0.25, fx=[LP(5800), {"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.25}]) for i in range(3)]
        if "epl" in use: self.EPL = [S.track(f"FM の電子ピアノ（左手）{i + 1}", "keys", patch="surgeKeysFmEPiano135", volume=0.062, pan=-0.1, reverb=0.18, fx=[LP(3200)]) for i in range(2)]
        if "cut" in use: self.CUT = [S.track(f"DX の電子ピアノ（16分で切る和音）{i + 1}", "keys", patch="surgeKeysDxEp", volume=0.045, pan=0.0, reverb=0.15, duck=0.25, fx=[LP(5600)]) for i in range(3)]
        if "lead" in use: self.LEAD = S.track("まるい音のシンセ（主旋律）", "lead", patch=lead_patch, volume=lead_vol, mono=True, pan=0.0, reverb=0.25, fx=[LP(5400), DL(0.75, 0.14, 0.25)])
        if "blink" in use: self.BLINK = S.track("矩形波の点滅（高い音の16分の連打）", "lead", patch="kfbSquarePluck", volume=0.044, pan=0.3, reverb=0.2, fx=[LP(5800), DL(0.75, 0.22, 0.3)])
        if "pad" in use: self.PAD = [S.track(f"クリスタルのパッド{i + 1}", "pad", patch="surgePadCrystals", volume=0.028, pan=0.0, reverb=0.4, fx=[LP(5000)]) for i in range(3)]
        if "bass" in use:
            self.BASS = S.track("温かい矩形波のベース", "bass", patch="surgeBassWarmSquare", volume=0.058, pan=0, duck=0.25, fx=[LP(1800)])
            self.SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.1, pan=0, duck=0.3)
        if "saw" in use: self.SAW = [S.track(f"KFB のスーパーソウ（ドロップの下）{i + 1}", "lead", patch=saw_patch, volume=0.016, pan=0.0, reverb=0.14, duck=DUCK, fx=rack_supersaw(180, 4200)) for i in range(5)]

    # ---- 下書きの鳴らし方 ----
    def dyads(self, b, pat, lo=64, hi=84, shine=None, tr=None, k=0):
        """右手: 16分ではずむ2音の重ね（下書きの主題の鳴らし方）。pat の x の所で、和音の音の2つ（上は shine＝光る音があればそれ）を重ねる"""
        S = self.S; tr = tr or self.EPR; hi = min(hi, 84); ts = [m for m in range(lo, hi + 1) if m % 12 in {v % 12 for v in voice(S.chords[b], 60, 4)}]
        hits = [i for i, c in enumerate(pat) if c in "xX"]; outs = [[] for _ in tr]; pos = 0; NP = len(pat)
        for q, o in enumerate(hits):
            nx = hits[q + 1] if q + 1 < len(hits) else NP
            j = (q * 2 + k) % max(1, len(ts) - 2); notes = [ts[j], ts[j + 2]] if q % 3 != 2 else [ts[j + 1]]
            if shine is not None and q % 4 == 3: notes = [min(shine, 84)]
            for t_i in range(len(tr)):
                if o > pos: outs[t_i].append(f"R:{(o - pos) / 4:g}")
                outs[t_i].append(f"{N(notes[t_i])}:{(nx - o) / 4:g}" if t_i < len(notes) else f"R:{(nx - o) / 4:g}")
            pos = nx
        if pos < NP:
            for o_ in outs: o_.append(f"R:{(NP - pos) / 4:g}")
        if hits and hits[0] > 0: pass
        for t, o_ in zip(tr, outs): t.bar(b, " ".join(o_) if hits else f"R:{NP / 4:g}")
    def lh(self, b, k=0):
        """左手: 根音 → 5度 → 和音の音（下書きの左手の弾き方）"""
        S = self.S; ch = S.chords[b]; r = low_root(ch, 40); v = sorted(voice(ch, 55, 2))
        self.EPL[0].bar(b, (f"{N(r)}:1 {N(r + 7)}:1 {N(v[1])}:2", f"{N(r)}:1.75 {N(r)}:0.75 {N(r + 7)}:0.25 {N(v[0])}:1.25", f"{N(r)}:2.5 {N(v[1])}:0.5 {N(v[1])}:1")[k % 3])
        if k % 3 == 0: self.EPL[1].bar(b, f"R:1 {N(v[0])}:1 R:2")
    def cut(self, b, pat, center=70): chord_tracks(self.S, self.CUT, b, pat, center)
    def echo(self, b, pat, center=72): chord_tracks(self.S, self.EPR2, b, pat, center)
    def pad(self, b, center=64): chord_tracks(self.S, self.PAD, b, "x---------------", center)
    def sub(self, b, pat="x---------------"): r = low_root(self.S.chords[b], 28); self.SUB.bar(b, grid(pat, lambda i: r))
    def bass(self, b, pat, steps_, scl): walk(self.S, self.BASS, b, pat, steps_, 28, scl)
    def blink(self, b, note, k=0):
        """点滅: 同じ高い音の16分の連打（下書きの A#5 の刻みの鳴らし方）"""
        n = N(note) if isinstance(note, int) else note
        self.BLINK.bar(b, (f"R:3 {n}:0.25 {n}:0.25 {n}:0.25 {n}:0.25", f"R:0.5 {n}:0.25 R:0.75 R:2.5", f"R:0.5 {n}:0.5 R:0.75 {n}:0.25 {n}:0.5 {n}:0.25 {n}:0.25 {n}:0.25 {n}:0.25 R:0.5",
                           f"{n}:0.25 R:0.5 {n}:0.25 R:0.75 {n}:0.25 R:2")[k % 4])
    def saw(self, b, pat="x-------x-------", lo=60): pump_chords(self.S, self.SAW, b, pat, lo)


# ---- Naked のドラム（下書きの型を土台に）----
NO = "." * 16
DR = {
    "funk": [dict(k="X..x....X.x...x.", s="....X..o.o..X..o", h="x.xxx.xxx.xxx.xO"), dict(k="X......xX.x.....", s="....X..o....X.o.", h="x.xxx.xxx.xxx.xx")],
    "score": [dict(k="X.......X.....x.", s="..o..x....o.X..x", h="xXxxxXxxxXxxxXxx"), dict(k="X.x.....X.......", s="..o..x....o.X.xx", h="xXxxxXxxxXxxxXxO")],
    "bounce": [dict(k="X.....x...X.....", s="....X..o....X.o.", h="x.X.x.X.x.X.x.X."), dict(k="X.....x...X...x.", s="....X.......X..o", h="x.X.x.X.x.X.x.XO")],
    "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.xO")],
    "four": [dict(k="X...X...X...X...", s="....X.......X...", h="..x...x...x...x."), dict(k="X...X...X...X...", s="....X..o....X...", h="..x...x...x...xO")],
    "two": [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.......X.....x.", s="....X.......X..o", h="x.x.x.x.x.x.x.xO")],
    "twostep": [dict(k="X.......x.x.....", s="....X.......X...", h="..x...x...x...x."), dict(k="X.....x...x.....", s="....X.......X..o", h="..x...x...x.x.xO")],
    "tres": [dict(k="X.....x.....x...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.....x.x.", s="....X.......X..o", h="x.xxx.x.x.xxx.xO")],
    "drive": [dict(k="X.....x.x.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.......x.x.....", s="....X.......X..o", h="x.x.x.x.x.x.xxxO")],
    "soft": [dict(k="X.........x.....", s="........o.......", h="x...x...x...x..."), dict(k="X.....x...x.....", s="....o.......o...", h="x...x...x...x...")],
}
def dr(D, b, kind, i, crash_=False, fill=None):
    g = DR[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": "C" + NO[1:] if crash_ else NO}
    if crash_: bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
    if fill == "cresc": fill_cresc(D, b, 2, True)
    elif fill == "short": fill_cresc(D, b, 1, False)
    elif fill == "toms": D.S[b] = D.S[b][:8] + "X.x..x.."; D.H[b] = D.H[b][:8] + "........"; D.tom(b, "R:3 C4:0.25 A3:0.25! F3:0.5!")


# ---- 声は入れない（2026-12-02 人間「ボカロは入れないで」）----
# 前の版で声のチョップが受け持っていた「こたえる役」は、楽器が受け持つ。台本では CH[小節] に今までと同じ書き方（"音:長さ:字"）で書き、
# 最後に put_answers で楽器のパートへ移す（字は捨てる。C4 より低い音は1オクターブ上げる）。
def answer_track(S, name, patch, vol=0.05, pan=-0.18, rv=0.24, fx=None):
    return S.track(name, "lead", patch=patch, volume=vol, mono=True, pan=pan, reverb=rv, fx=fx if fx is not None else [LP(5600), DL(0.5, 0.14, 0.22)])
def put_answers(tr, CH, lo=60):
    for b, s in CH.items():
        out = []
        for tok in s.split():
            q = tok.split(":")
            if q[0] == "R": out.append(f"R:{q[1]}"); continue
            m = midi(q[0])
            while m < lo: m += 12
            out.append(f"{N(m)}:{q[1]}")
        tr.bar(b, " ".join(out))
