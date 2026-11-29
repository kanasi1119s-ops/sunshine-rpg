# K-POP × Kawaii future bass のボカロ10曲（2026-11-30）で使う、手の道具だけをまとめたもの。
#   人間「ボカロ、k popを10曲作りましょうか。kawaiifutureベース要素入れて、音を伸ばすことと、切ってリズムとることを意識して。
#         喜怒哀楽で4種類。春夏秋冬で4種類。私に全てちょうだいで1種類。最後の約束で1種類」
# ここにあるのは「音を書くための道具」だけ。曲の中身（形・和音・旋律・刻み・音色・ドラムの型）は、曲ごとの台本に書く（全曲に同じ処理を入れない）。
import re as _re
from vocalo_lib import *
from loud25_drums import Library

PCX = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
def root(ch): return _re.match(r"([A-G][#b]?)", ch)[1]
def low_root(ch, lo=25): pc = PCX[root(ch)]; return lo + ((pc - lo) % 12)
N = lambda m: nm(m)


def grid(pat, pitch_of):
    """16マスの型を音にする。x/X＝打つ（X は強く）、-＝のばす、.＝休み。pitch_of(i) は音の高さ（数字）か、和音（数字のリスト）"""
    out = []; i = 0
    while i < 16:
        L = 1
        if pat[i] in "xX":
            while i + L < 16 and pat[i + L] == "-": L += 1
            out.append(f"{N(pitch_of(i))}:{L * 0.25:g}" + ("!" if pat[i] == "X" else "")); i += L
        else:
            while i + L < 16 and pat[i + L] not in "xX": L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)


def chord_tracks(S, tracks, b, pat, center, n=None):
    """和音をトラックの数に分けて鳴らす（1トラック1音）"""
    n = n or len(tracks); v = sorted(voice(S.chords[b], center, n))
    for j, t in enumerate(tracks): t.bar(b, grid(pat, lambda i, j=j: v[j % len(v)]))


def scale_ladder(S, b, lo, scale_pcs):
    """根音から上下に、使える音（調の音＋和音の音。和音に半音でぶつかる音は外す）を並べる。返り値 (並び, 根音の位置)"""
    ch = S.chords[b]; r = low_root(ch, lo); cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in scale_pcs if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]
    return L, L.index(r)


def walk(S, track, b, pat, steps, lo, scale_pcs):
    """音階の上を歩く線（ベースなど）。steps は打つ音ごとの段（a＝1段下・b＝2段下）"""
    L, z = scale_ladder(S, b, lo, scale_pcs); st = steps.split(); n = pat.count("x") + pat.count("X")
    seq = [L[z - 1] if x == "a" else L[z - 2] if x == "b" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); track.bar(b, grid(pat, lambda i: next(it)))


# ---- ドラム ----
TOMQ = {"1": "C4", "2": "A3", "3": "F3", "4": "D3", "a": "C4", "b": "A3", "c": "F3", "d": "D3"}
CYMP = {"c": "C2", "g": "G2", "s": "A2", "n": "B2"}; RIDEP = {"r": "D2", "u": "F2"}
def lane(s, table, ring):
    out = []; hits = [k for k, c in enumerate(s) if c.lower() in table]
    if not hits: return None
    if hits[0] > 0: out.append(f"R:{hits[0] * 0.25:g}")
    for j, k in enumerate(hits):
        e = hits[j + 1] if j + 1 < len(hits) else 16; L_ = (e - k) if ring else min(e - k, 2)
        out.append(f"{table[s[k].lower()]}:{L_ * 0.25:g}" + ("!" if s[k].isupper() else ""))
        if not ring and e - k > L_: out.append(f"R:{(e - k - L_) * 0.25:g}")
    return " ".join(out)
def put_bar(D, b, bar):
    """{k,s,h,t,c} の1小節（フレーズ集と同じ書き方）を書く"""
    D.set(b, bar["k"], bar["s"], bar["h"])
    tm = lane(bar.get("t", "." * 16), TOMQ, False); cy = lane(bar.get("c", "." * 16), CYMP, True); rd = lane(bar.get("c", "." * 16), RIDEP, True)
    if tm: D.tom(b, tm)
    if cy: D.cym(b, cy)
    if rd: D.R.bar(b, rd)


# ---- 歌 ----
class Singer:
    """rows: [(16マスの型, 度数, 歌詞)]。型の x の数 = 度数の数 = 歌詞の拍（モーラ）の数。("R","","") は1小節休み"""
    def __init__(self, S, KA, V, LY, oct=3):
        self.S, self.KA, self.V, self.LY, self.oct = S, KA, V, LY, oct; self.BAD = []
    def sing(self, name, rows, start=0):
        bars = self.S.sc(name)[start:start + len(rows)]; assert len(bars) == len(rows), (name, len(rows), len(bars))
        ml, segs = [], []
        for (g, ds, ly) in rows:
            if g == "R": ml.append("R:4"); continue
            dl = ds.split(); nx = g.count("x")
            if nx != len(dl) or (ly and nx != mora(ly)): self.BAD.append((name, g, ds, ly, nx, len(dl), mora(ly)))
            out = []; i = 0; k = 0
            while i < 16:
                L = 1
                if g[i] == "x":
                    while i + L < 16 and g[i + L] == "-": L += 1
                    out.append(f"{dl[k] if k < len(dl) else '1'}:{L * 0.25:g}"); k += 1; i += L
                else:
                    while i + L < 16 and g[i + L] != "x": L += 1
                    out.append(f"R:{L * 0.25:g}"); i += L
            ml.append(self.KA.mel(" ".join(out), oct=self.oct)); segs.append(ly)
        for b, m in zip(bars, ml):
            if m != "R:4": self.V.bar(b, m)
        self.LY.flow(bars, ml, "/".join(s_ for s_ in segs if s_), name)


# ---- 効果音の重ねがけ（kawaiiFx の鍵盤）----
FXK = {"riser": "F#4", "down": "G4", "rev": "G#4", "impact": "G5", "subdrop": "G#5", "kira": "D4", "kiradn": "D#4", "glitch": "D#6",
       "snap": "C5", "clap": "B4", "rim": "D#5", "bubble": "C4", "drop": "C#4", "vinyl": "A#5", "shaker": "C6", "tamb": "B5", "hardkick": "F#5"}
class FxBus:
    def __init__(self, tracks, first=("riser", "impact", "subdrop", "down")):
        self.tracks = tracks; self.first = first; self.H = {}
    def add(self, b, at, name, L): self.H.setdefault(b, []).append((at, name, min(L, 4 - at)))
    def write(self):
        for b, hits in self.H.items():
            A_, B_ = [], []
            for at, name, L_ in sorted(hits): (A_ if name in self.first else B_).append((at, name, L_))
            for tr, lst in ((self.tracks[0], A_), (self.tracks[1], B_)):
                out, t = [], 0.0
                for at, name, L_ in lst:
                    if at < t - 1e-6: continue
                    if at - t > 1e-6: out.append(f"R:{at - t:g}")
                    out.append(f"{FXK[name]}:{L_:g}"); t = at + L_
                if 4 - t > 1e-6: out.append(f"R:{4 - t:g}")
                if lst: tr.bar(b, " ".join(out))


def post(path, S, VOCAL, voice_name, gains=None, kick=0.85, swing=None, feel=None, human=0.35):
    """書き出し前の仕上げ（歌の印・声・伴奏 0.9 倍・キック 0.85・歌をなぞる正弦波は外す）。音の中身は変えない"""
    from vt3x_lib import load, save, final_gain, backing, remark, std_mark, vocal_polish, voice_by_scene, sing_ends
    if gains: final_gain(path, gains)
    if VOCAL:
        backing(path, 0.9)
        remark(path, S, std_mark(("chorus",)))
        remark(path, S, lambda x: x["mark"].replace("!", "").replace("?", ""))
        vocal_polish(path, S, {"intro": 8, "verse": 8, "pre": 12, "chorus": 16, "bridge": 6, "outro": 6, "break": 8, "drop": 8, "solo": 8}, scoop=0.06, slash=0.25, vib_min_beats=1.5, vib_start=0.45, auto=0.6, breaths=0.0)
        voice_by_scene(path, S, {}, default=voice_name)
        sing_ends(path, S, human=0.3)
        js = load(path)
        for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
        save(path, js)
    js = load(path); drum_center(js); js["human"] = human; js["guitarWobble"] = False
    if swing is not None: js["swing16"] = swing
    if feel: js["grooveFeel"] = feel
    js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = kick                        # 人間「バスドラ85にしよう」
    js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
    save(path, js)
