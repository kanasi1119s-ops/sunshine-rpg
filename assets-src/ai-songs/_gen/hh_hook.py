# HH フック先行のスケッチ（30秒 × 5案・仮）— Kawaii future bass × ヒップホップ。テンポ速め・鍵盤が主役。インスト（声なし）。
# 2026-12-03 人間（10案 v2 を聞いて）「なんか違うんだよな。…こう耳に残らないんだよね…記憶に残るような曲じゃないんだよね…」
#   「それもあるし、間とか緩急とかグルーヴとかもないんだよね」
# 直したこと:
#   1. フックを手で書く（2小節の呼びかけ＋2小節の答え）。目立つリズムの形を1つと、大きな跳躍を1か所。30秒の中で同じフックを何度もくり返す。
#   2. 間: フックのまわりは休符で空ける。止めの小節（全員が1拍めで止まる）、2拍ぶんの無音、ドラムなしで始める小節。
#   3. 緩急: 1曲の中でノリを切りかえる（指パッチンだけ → キックとハット → ふつう → 半分の速さ → 倍のハット → 止め → 転調して全開）。強さも小節ごとに書く。
#   4. グルーヴ: ドラムを格子どおりに置かず、人がたたいたように書く（スネアのあと乗り・ゴーストノート・ハイハットの強弱とわずかなずれ・
#      開いたハット）。ベースはキックと同じ所で鳴らし、短く切って間を作る。
#   5. 早弾きは主役の旋律ではなく、フックとフックのすき間の合いの手・止めの小節に入れる。
# 使い方: python3 hh_hook.py <番号 1〜5> <出力.json>
import sys, random, copy, json as _j
from cc4_lib import *
VOCAL = False
K = int(sys.argv.pop(1))
rnd = random.Random(500 + K)

# ---------------- フック（主音からの半音:拍）----------------
H = {
 1: ["R:0.5 0:0.5 R:0.25 9:0.25 R:0.5 7:0.5 4:0.5 R:1", "R:0.5 0:0.5 R:0.25 9:0.25 R:0.5 12:0.75 R:1.25",
     "R:0.5 0:0.5 R:0.25 9:0.25 R:0.5 7:0.5 4:0.5 2:0.5 R:0.5", "4:0.25 5:0.25 7:0.5 R:0.5 5:1.5 R:1"],
 2: ["0:0.25 R:0.25 0:0.25 R:0.25 3:0.25 R:0.75 10:1.5 R:0.5", "8:0.25 7:0.25 R:0.5 3:0.5 R:0.5 5:1 R:1",
     "0:0.25 R:0.25 0:0.25 R:0.25 3:0.25 R:0.75 10:1.5 R:0.5", "8:0.25 7:0.25 R:0.5 3:0.25 5:0.25 7:0.5 0:1.5 R:0.5"],
 3: ["4:0.75 2:0.25 0:0.5 R:0.5 7:0.5 R:0.25 4:0.25 R:1", "4:0.75 2:0.25 0:0.5 R:0.5 12:1 R:1",
     "5:0.75 4:0.25 2:0.5 R:0.5 9:0.5 R:0.25 5:0.25 R:1", "4:0.5 2:0.5 0:0.5 -1:0.5 0:1 R:1"],
 4: ["R:0.25 7:0.25 10:0.25 12:0.25 R:0.5 10:0.25 7:0.25 R:0.5 5:0.5 3:0.5 R:0.5", "R:2 12:0.25 R:0.25 12:0.25 15:0.75 R:0.5",
     "R:0.25 7:0.25 10:0.25 12:0.25 R:0.5 15:0.25 12:0.25 R:0.5 10:0.5 7:0.5 R:0.5", "R:2 7:0.25 R:0.25 5:0.25 3:0.75 R:0.5"],
 5: ["7:1.5 9:0.25 R:0.25 12:0.5 R:0.5 9:0.5 7:0.5", "4:0.5 2:0.5 R:0.5 -3:2.5",
     "7:1.5 9:0.25 R:0.25 14:0.5 R:0.5 12:0.5 9:0.5", "10:0.5 9:0.5 R:0.5 7:0.25 5:0.25 7:2"],
}
# ---------------- 5案 ----------------
# bar: (フックの番号 or None, ドラムの型, 強さ, その他)。その他: run=(弾き方, 拍, 長さ)・cut=この拍から無音・kfb・comp・nobass・fx
def P(n, d, v=0.9, **kw): return dict(h=n, d=d, v=v, **kw)
SK = {
 1: dict(slug="marble", title="ポケットの中のビー玉", en="A Marble in My Pocket", bpm=160, main="piano", ans="kfbToyPiano",
         keys=[("F", 65, ["Bbmaj9", "C7sus4", "Am7", "D7"]), ("Ab", 68, ["Dbmaj9", "Eb7sus4", "Cm7", "F7"])], mod_at=13, sw=(0.55, 0.3),
         story="ポケットの中のビー玉が、歩くたびにはねる。6度上へ跳ぶフック（ビー玉がはねる）。止めの小節で早弾き、半分の速さ、2拍の無音のあと3半音上へ（F → A♭）",
         bars=[P(0, "snap", 0.6, comp=None), P(1, "snap", 0.65), P(2, "kickhat", 0.75), P(3, "kickhat", 0.8, run=("gospel", 3.0, 1.0)),
               P(0, "groove", 0.9), P(1, "groove", 0.9), P(2, "groove", 0.92), P(3, "groove", 0.95, run=("chromatic", 2.5, 1.5)),
               P(None, "stop", 0.95, run=("gospel", 1.0, 3.0), ch="Gm9"), P(0, "half", 0.8), P(1, "half", 0.82), P(2, "half", 0.85),
               P(3, "none", 0.9, cut=2.0, run=("chromatic", 3.0, 1.0)),
               P(0, "groove2", 1.0, kfb=1, fx="impact"), P(1, "groove2", 1.0, kfb=1), P(2, "groove2", 1.0, kfb=1), P(3, "groove2", 1.0, kfb=1, run=("gospel", 3.0, 1.0)),
               P(0, "groove2", 1.0, kfb=1), P(1, "groove2", 1.0, kfb=1), P("end", "end", 1.0, kfb=1, ch="Dbmaj9")]),
 2: dict(slug="sneakers", title="真夜中のスニーカー", en="Midnight Sneakers", bpm=150, main="surgeKeysFmEPiano135", ans="kfbDxBell",
         keys=[("Dm", 74, ["Dm9", "Bbmaj7", "Gm9", "A7sus4"]), ("Em", 76, ["Em9", "Cmaj7", "Am9", "B7sus4"])], mod_at=11, sw=(0.6, 0.35),
         story="夜中にこっそり出かけるスニーカー。同じ音の3連打から7度上へ跳ぶフック（キュッと鳴る）。ドラムの一人の演奏で始まり、倍のハットで走り、無音から2半音上へ（Dm → Em）",
         bars=[P(None, "break", 0.85, nobass=1), P(None, "break", 0.9, nobass=1, run=("arp12", 3.0, 1.0)),
               P(0, "groove", 0.85), P(1, "groove", 0.85), P(2, "groove", 0.88), P(3, "groove", 0.9),
               P(0, "double", 0.95), P(1, "double", 0.97, run=("chromatic", 3.0, 1.0)),
               P(2, "stop", 0.9, comp=None), P(3, "kickhat", 0.8, run=("chromatic", 2.5, 1.5)),
               P(None, "none", 0.0, nobass=1, run=("arp12", 2.0, 2.0)),
               P(0, "groove2", 1.0, kfb=1, fx="impact"), P(1, "groove2", 1.0, kfb=1), P(2, "half", 0.95, kfb=1), P(3, "half", 0.95, kfb=1, run=("gospel", 3.0, 1.0)),
               P(0, "groove2", 1.0, kfb=1), P(1, "groove2", 1.0, kfb=1), P(2, "groove2", 1.0, kfb=1), P("end", "end", 1.0, kfb=1, ch="Em9")]),
 3: dict(slug="choco-lunch", title="チョコレート工場の昼休み", en="Lunch Break at the Chocolate Factory", bpm=146, main="kfbAnalogKeys", ans="kfbGlocken",
         keys=[("Ab", 68, ["Abmaj9", "Fm9", "Dbmaj9", "Eb7"]), ("A", 69, ["Amaj9", "F#m9", "Dmaj9", "E7"])], mod_at=11, sw=(0.8, 0.4),
         story="工場の機械が止まった昼休み、のんびり口ずさむ。強くはねるシャッフル、のばして下りる3音のフック。機械が止まる（テープストップ）と、半音上で午後がはじまる（A♭ → A）",
         bars=[P(0, "none", 0.7, nobass=1), P(1, "none", 0.72, nobass=1), P(2, "kickhat", 0.75), P(3, "kickhat", 0.8, run=("hanon", 3.0, 1.0)),
               P(0, "groove", 0.9), P(1, "groove", 0.9), P(2, "groove", 0.92), P(3, "groove", 0.9, cut=2.0, fx="brake"),
               P(0, "half", 0.7, hook_oct=12, comp=None), P(1, "half", 0.72, hook_oct=12, run=("hanon", 2.0, 2.0)),
               P(None, "stop", 0.9, run=("gospel", 0.5, 3.5), ch="Eb7"),
               P(0, "groove2", 1.0, kfb=1, fx="impact"), P(1, "groove2", 1.0, kfb=1), P(2, "groove2", 1.0, kfb=1), P(3, "groove2", 1.0, kfb=1, run=("hanon", 3.0, 1.0)),
               P(0, "groove2", 1.0, kfb=1), P(1, "groove2", 1.0, kfb=1), P("end", "end", 1.0, kfb=1, ch="Amaj9")]),
 4: dict(slug="signals", title="呼びあう信号機", en="Two Traffic Lights Calling", bpm=168, main="piano", ans="kfbToyPiano", call="kfbToyPiano",
         keys=[("Em", 76, ["Em9", "Cmaj9", "Am9", "Bm7"]), ("F#m", 78, ["F#m9", "Dmaj9", "Bm9", "C#m7"])], mod_at=13, sw=(0.5, 0.25),
         story="交差点の2つの信号機が、点滅で話をしている。トイピアノが呼んで（5音の上り下り）ピアノが答える（同じ音2つ→跳ぶ）。2拍の無音のあと2半音上へ（Em → F#m）",
         bars=[P(0, "snap", 0.65), P(1, "snap", 0.7), P(2, "kickhat", 0.75), P(3, "kickhat", 0.8),
               P(0, "groove", 0.9), P(1, "groove", 0.9), P(2, "groove", 0.92), P(3, "groove", 0.95, run=("bebop", 2.0, 2.0)),
               P(0, "double", 0.95), P(None, "double", 0.95, run=("sweep", 0.0, 4.0)), P(2, "double", 0.97), P(None, "stop", 0.95, cut=1.0, run=("chromatic", 3.0, 1.0), ch="Bm7"),
               P(None, "half", 0.85, run=("gospel", 1.0, 3.0), ch="Am9"),
               P(0, "groove2", 1.0, kfb=1, fx="impact"), P(1, "groove2", 1.0, kfb=1), P(2, "groove2", 1.0, kfb=1), P(3, "groove2", 1.0, kfb=1),
               P(0, "half", 1.0, kfb=1), P(1, "half", 1.0, kfb=1), P(2, "groove2", 1.0, kfb=1), P("end", "end", 1.0, kfb=1, ch="F#m9")]),
 5: dict(slug="sigh-jump", title="ため息のあとで跳ぶ", en="Jump After the Sigh", bpm=144, main="kfbDxTineEp", ans="kfbFmBellPluck",
         keys=[("Bb", 70, ["Ebmaj9", "Dm7", "Cm9", "Fm7"]), ("G", 67, ["Cmaj9", "Bm7", "Am9", "Dm7"])], mod_at=11, sw=(0.55, 0.3),
         story="長いため息（1拍半のばす）のあとに、ぴょんと跳ぶフック。半分の速さの重いノリで始まり、止め・2拍の無音・一気に駆け下りる早弾き。3半音下へ（B♭ → G）下がって明るく跳ぶ",
         bars=[P(0, "half", 0.8), P(1, "half", 0.8), P(2, "half", 0.82), P(3, "half", 0.85),
               P(0, "groove", 0.9), P(1, "groove", 0.92), P(2, "stop", 0.95), P(None, "none", 0.0, cut=0.0, run=("sweep", 2.0, 2.0), nobass=1),
               P(0, "double", 0.95), P(1, "double", 0.95), P(2, "double", 0.97, run=("gospel", 3.0, 1.0)),
               P(0, "half", 1.0, kfb=1, fx="impact"), P(1, "half", 1.0, kfb=1), P(2, "half", 1.0, kfb=1), P(3, "groove2", 1.0, kfb=1, run=("gospel", 3.0, 1.0)),
               P(0, "groove2", 1.0, kfb=1), P(1, "groove2", 1.0, kfb=1), P("end", "end", 1.0, kfb=1, ch="Cmaj9")]),
}
C = SK[K]; BARS = C["bars"]; NB = len(BARS)
k0, k1 = C["keys"]
def keyinfo(b): return k1 if b >= C["mod_at"] else k0
def chord_of(b):
    x = BARS[b]
    if x.get("ch"): return x["ch"]
    kn, ton, chs = keyinfo(b); h = x["h"]
    return chs[h if isinstance(h, int) else 0]
S = Song(str(80 + K), f"hook-{C['slug']}", f"{C['title']}（フックのスケッチ・仮）", C["en"], C["bpm"], 4, k0[0].rstrip("m"), "minor" if k0[0].endswith("m") else "major",
         "Kawaii future bass × ヒップホップ（フック先行の30秒スケッチ・インスト）")
S.no_depth = True; S.kit = "naked"; S.flags = S.flags + " --space room --space-wet 0.1"
S.scene("前半", C["mod_at"], "verse", [chord_of(b) for b in range(C["mod_at"])])
S.scene("転調のあと", NB - C["mod_at"], "drop", [chord_of(b) for b in range(C["mod_at"], NB)])
D = S.drumkit(); LY = Lyrics(S)
MAJ, MIN = (0, 2, 4, 5, 7, 9, 11), (0, 2, 3, 5, 7, 8, 10)
def scl(b): kn, ton, _ = keyinfo(b); return {(ton + x) % 12 for x in (MIN if kn.endswith("m") else MAJ)}

# ---------------- 音色 ----------------
def T(name, patch, vol, pan=0.0, rv=0.2, mono=False, fx=None, kind="keys"):
    if patch == "piano": return S.track(name, "piano", volume=vol * 1.25, pan=pan, reverb=rv, mono=mono, sustain=0.55)
    return S.track(name, "lead" if mono else kind, patch=patch, volume=vol, pan=pan, reverb=rv, mono=mono, fx=fx if fx is not None else [LP(6500)])
HOOK = T("フック（鍵盤）", C["main"], 0.078, 0.04, 0.17, True, [LP(7200), DL(0.75, 0.07, 0.15)])
CALL = T("フックの呼びかけ（トイピアノ）", C["call"], 0.07, -0.18, 0.2, True, [LP(6800), DL(0.5, 0.1, 0.2)]) if C.get("call") else None
FILL = T("合いの手の早弾き", C["main"], 0.058, 0.2, 0.18, True, [LP(7200)])
ANS = T("こたえる音", C["ans"], 0.04, -0.24, 0.26, True, [LP(6200), DL(0.5, 0.14, 0.22)])
COMP = [T(f"左手の和音{i + 1}", C["main"], 0.034, (-0.16, -0.02, 0.12)[i], 0.16) for i in range(3)]
KFB = [S.track(f"KFB の和音{i + 1}", "pad", patch="kfbPowanChord", volume=0.02, pan=(-0.3, -0.12, 0.0, 0.12, 0.3)[i], reverb=0.15, duck=DUCK, fx=rack_supersaw(180, 4800)) for i in range(5)]
BASS = S.track("ベース", "bass", patch="surgeBassWarmSquare", volume=0.064, pan=0, duck=0.2, fx=[LP(1900)])
SUB = S.track("サブベース", "bass", patch="kfbSub", volume=0.08, pan=0, duck=0.3)
FX = S.track("効果音", "guitar", patch="kawaiiFx", volume=0.036, pan=0.05, reverb=0.3, modulate=False)
SNAP = S.track("指パッチンと手びょうし", "guitar", patch="kawaiiFx", volume=0.055, pan=0.12, reverb=0.16, modulate=False)
VX = S.track("レコードの音", "guitar", patch="kfbVinylFx", volume=0.05, pan=0.0, reverb=0.12, modulate=False)

# ---------------- 道具 ----------------
def tones(b, lo, hi): pcs = chord_pcs(chord_of(b)); return [m for m in range(lo, hi + 1) if m % 12 in pcs]
def ok(b):
    cp = chord_pcs(chord_of(b)); sc = scl(b)
    return cp | {pc for pc in sc if not any((pc - c) % 12 in (1, 11) for c in cp)}
def ladder(b, lo, hi): o = ok(b); return [m for m in range(lo, hi + 1) if m % 12 in o]
def mel(tr, b, s, ton):
    out, tot = [], 0.0
    for tok in s.split():
        n, L = tok.split(":"); tot += float(L)
        out.append(f"R:{L}" if n == "R" else f"{N(ton + int(n))}:{L}")
    assert abs(tot - 4) < 0.02, (b, tot, s)
    tr.bar(b, " ".join(out))
def run(b, style, at, beats):
    ev = []; L = ladder(b, 60, 98); ts = tones(b, 60, 98); kn, ton, _ = keyinfo(b)
    pent = [m for m in range(60, 99) if (m - ton) % 12 in ((0, 2, 4, 7, 9) if not kn.endswith("m") else (0, 3, 5, 7, 10))]
    if style == "gospel":
        top = max(m for m in pent if m <= 93); i = pent.index(top); ev = [(top - 1, 1 / 12), (top, 1 / 12)] + [(pent[max(0, i - 1 - q)], 1 / 6) for q in range(int(round(beats * 6)) - 1)]
    elif style == "chromatic":
        tgt = min([m for m in ts if m >= 79], default=84); n = int(beats * 4); ev = [(tgt - n + 1 + q, 0.25) for q in range(n)]
    elif style == "arp12":
        up = [m for m in ts if m >= 62][:int(beats * 6)]; seq = (up + up[::-1])[:int(beats * 12)]
        while len(seq) < int(beats * 12): seq.append(seq[-1])
        ev = [(m, 1 / 12) for m in seq]
    elif style == "hanon":
        st = [m for m in L if m >= 67][:9]; seq = (st + st[-2::-1])[:int(beats * 4)]; ev = [(m, 0.25) for m in seq]
    elif style == "bebop":
        for t_ in [m for m in ts if m >= 72][:int(beats)]: up = next((m for m in L if m > t_), t_ + 2); ev += [(up, 1 / 3), (t_ - 1, 1 / 3), (t_, 1 / 3)]
    elif style == "sweep":
        st = [m for m in L if 62 <= m <= 96][::-1]; ev = [(m, 0.125) for m in (st * 3)[:int(beats * 8)]]
    tot = sum(x for _, x in ev); s = (f"R:{at:g} " if at else "") + " ".join(f"{N(m)}:{x:.6f}" + ("!" if q == 0 else "") for q, (m, x) in enumerate(ev))
    if 4 - at - tot > 1e-3: s += f" R:{4 - at - tot:.6f}"
    FILL.bar(b, s)
def comp(b, pat):
    v = sorted(voice(chord_of(b), 58, 3))
    for j, t in enumerate(COMP): t.bar(b, grid(pat, lambda i, j=j: v[j]))
def kfb(b, pat): v = wide9(chord_of(b), 60, 5); [t.bar(b, grid(pat, lambda i, j=j: v[j])) for j, t in enumerate(KFB)]
HITS = {}
def hit(tr, b, at, key, L): HITS.setdefault(id(tr), (tr, {}))[1].setdefault(b, []).append((at, key, L))
def flush():
    for tr, Hh in HITS.values():
        for b, hs in Hh.items():
            out, t = [], 0.0
            for at, k, L in sorted(hs):
                if at < t - 1e-6: continue
                if at > t + 1e-6: out.append(f"R:{at - t:g}")
                L = min(L, 4 - at); out.append(f"{k}:{L:g}"); t = at + L
            if t < 4 - 1e-6: out.append(f"R:{4 - t:g}")
            tr.bar(b, " ".join(out))

# ---------------- 人がたたいたようなドラム ----------------
# 型: キック X=110 x=90／スネア X=118 x=100 g=ゴースト(40)／ハット A=アクセント(86) h=60 s=弱い16分(42) O=開く(76)
DG = {
 "kickhat": [dict(k="X.......X.......", s=NO, h="A.h.A.h.A.h.A.h.")],
 "groove": [dict(k="X.....x.x.....x.", s="....X..g.g..X..g", h="A.hsA.hsA.hsA.hO"), dict(k="X..x......X..x..", s="....X.g.....X.g.", h="A.h.A.hsA.h.A.hs")],
 "groove2": [dict(k="X.....x.x.x.....", s="....X..g....X.gg", h="AshsAshsAshsAshO"), dict(k="X..x..x...X..x..", s="..g.X..g..g.X...", h="AshsAshsAshsAshs")],
 "half": [dict(k="X.....x...x.....", s="........X......g", h="A.h.A.h.A.h.A.h."), dict(k="X.........x..x..", s="......g.X.......", h="A.h.A.h.A.hsA.hO")],
 "double": [dict(k="X.....x.x.....x.", s="....X..g....X..g", h="AsssAsssAsssAsss"), dict(k="X..x......x.x...", s="....X.g.....X.gg", h="AsssAsssAsssAsOs")],
 "break": [dict(k="X..x....x.x..x..", s="..g.X.g..g.gX.g.", h="A.hsA.h.AshsA.hO"), dict(k="X.....x.x..x....", s=".g..X..g.g..X.gX", h="A.hsA.hsA.h.Ashs")],
 "stop": [dict(k="X" + NO[1:], s="X" + NO[1:], h=NO, c=1)], "end": [dict(k="X" + NO[1:], s=NO, h=NO, c=1)], "none": [dict(k=NO, s=NO, h=NO)], "snap": [dict(k=NO, s=NO, h=NO)],
}
VEL = {"k": {"X": 110, "x": 88}, "s": {"X": 118, "x": 100, "g": 40}, "h": {"A": 84, "h": 60, "s": 42, "O": 74}}
EV = {"kick": [], "snare": [], "hihat": [], "crash": []}
def drums(b, mode, vscale, i, cut=None, fill=False):
    g = DG[mode][i % len(DG[mode])]; sw8, sw16 = C["sw"]
    for lane, part in (("k", "kick"), ("s", "snare"), ("h", "hihat")):
        pat = g[lane]
        if fill and lane == "s": pat = pat[:12] + "gxxX"
        for p, c in enumerate(pat):
            if c == ".": continue
            t = p / 4 + (sw8 / 6 if p % 4 == 2 else 0) + (sw16 / 12 if p % 2 == 1 else 0)
            if part == "snare": t += 0.018 if c in "Xx" else -0.006 + rnd.gauss(0, 0.004)          # スネアはあと乗り、ゴーストはわずかに前
            elif part == "hihat": t += -0.006 + rnd.gauss(0, 0.007)
            else: t += rnd.gauss(0, 0.004)
            if cut is not None and t >= cut: continue
            v = VEL[lane][c] * (0.82 + 0.18 * vscale) + rnd.gauss(0, 5)
            if part == "hihat" and p % 4 == 0 and p % 8 == 0: v += 5                               # 1・3拍めのハットは少し強く
            EV[part].append((b * 4 + max(0.0, t), max(18, min(140, round(v))), "*" if c == "O" else ""))
    if g.get("c"): EV["crash"].append((b * 4, round(118 * vscale), ""))
def drum_tokens(evs, total, name="x"):
    evs.sort(); out = []; t = 0.0
    for q, (st, v, mk) in enumerate(evs):
        if st < t - 1e-4: continue
        if st > t + 1e-4: out.append(f"R:{st - t:.4f}")
        nx = evs[q + 1][0] if q + 1 < len(evs) else total; d = max(0.02, min(nx - st, 1.0))
        out.append(f"{name}:{d:.4f}{mk}%{v}"); t = st + d
    if t < total - 1e-4: out.append(f"R:{total - t:.4f}")
    return " ".join(out)
def bass_from_kick(b, mode, i):
    g = DG[mode][i % len(DG[mode])]; r = low_root(chord_of(b), 33); hits = [p for p, c in enumerate(g["k"]) if c != "."]
    if not hits: return
    out = []; t = 0
    for q, p in enumerate(hits):
        nx = hits[q + 1] if q + 1 < len(hits) else 16
        if p > t: out.append(f"R:{(p - t) / 4:g}")
        n = r + (12 if (p % 4 != 0 and q % 2 == 1) else 0) + (7 if (p == 10 and q == len(hits) - 1) else 0)
        L = max(1, int((nx - p) * 0.7)); out.append(f"{N(n)}:{L / 4:g}"); t = p + L
    if t < 16: out.append(f"R:{(16 - t) / 4:g}")
    BASS.bar(b, " ".join(out))

# ---------------- 書く ----------------
COMPP = ("..x.....x.....x.", "......x...x.....", "..x...x.....x...", "x.........x..x..")
for b, x in enumerate(BARS):
    kn, ton, _ = keyinfo(b); h = x["h"]; mode = x["d"]; v = x["v"]; cut = x.get("cut")
    fill = (b + 1) % 4 == 0 and mode in ("groove", "groove2", "double") and not x.get("run")
    drums(b, mode, v, b, cut, fill)
    if mode == "snap":
        for at in (1, 3): hit(SNAP, b, at + C["sw"][0] / 6 * 0, FXK["snap"], 0.5)
    if mode in ("groove2",) or (x.get("kfb") and mode == "half"):
        for at in (1, 3): hit(SNAP, b, at + 0.012, FXK["clap"], 0.5)
    if isinstance(h, int):
        tr = CALL if (CALL and h in (0, 2)) else HOOK
        mel(tr, b, H[K][h], ton + x.get("hook_oct", 0))
        if h in (1, 3) and not x.get("run") and not CALL:
            vs = tones(b, 79, 94)
            if vs: ANS.bar(b, f"R:3 {N(vs[-2])}:0.25 R:0.25 {N(vs[-1])}:0.5")
    elif h == "end":
        HOOK.bar(b, f"{N(ton + (12 if K != 5 else 7))}:0.5 R:3.5"); FX.bar(b, f"{FXK['kira']}:2 R:2")
    if x.get("run"): run(b, *x["run"])
    if mode in ("snap", "none") and isinstance(h, int):                                   # ドラムなしの始まり: 和音をのばして支える（小さくなりすぎないように）
        v_ = sorted(voice(chord_of(b), 58, 3)); [t.bar(b, grid("x---------------", lambda i, j=j: v_[j])) for j, t in enumerate(COMP)]
        SUB.bar(b, f"{N(low_root(chord_of(b), 26))}:4"); x = dict(x, comp=None)
    if mode not in ("none", "snap") and h != "end":
        if x.get("comp", "x") is not None and not x.get("kfb"): comp(b, COMPP[b % 4])
        elif x.get("kfb"): kfb(b, ("x-------x--x----", "x-----x---x-----")[b % 2]); comp(b, "..x.......x.....")
    if h == "end": kfb(b, "x---------------"); SUB.bar(b, f"{N(low_root(chord_of(b), 26))}:2 R:2")
    if not x.get("nobass") and mode not in ("none", "snap", "end"):
        if mode == "stop": BASS.bar(b, f"{N(low_root(chord_of(b), 33))}:0.5 R:3.5")
        else: bass_from_kick(b, mode, b)
        if x.get("kfb") and b % 2 == 0: SUB.bar(b, grid("x-------x-------", lambda i: low_root(chord_of(b), 26)))
    if x.get("fx") == "impact": FX.bar(b, f"{FXK['impact']}:2 R:2")
    if x.get("fx") == "brake": hit(VX, b, 2.0, "A4", 2.0)
    if b == C["mod_at"] - 1: FX.bar(b, (f"R:{cut:g} " if cut and cut > 0 else "") + f"{FXK['riser']}:{4 - (cut or 0):g}") if not x.get("fx") else None
    if cut is not None:                                                                      # 間: この拍から無音（早弾きの合いの手だけは残す）
        for tr in [HOOK, ANS, BASS, SUB] + COMP + KFB + ([CALL] if CALL else []):
            tr.ev = [e for e in tr.ev if not (b * 4 + cut <= e[0] < b * 4 + 4)]
            tr.ev = [(st, min(L, b * 4 + cut - st) if st < b * 4 + cut else L, n) for st, L, n in tr.ev]
flush()
S.fade_out = 0
S.desc = f"仮: フック先行の30秒スケッチ（インスト・声なし）。Kawaii future bass × ヒップホップ・{C['bpm']}・鍵盤が主役。{C['story']}"
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="popLeadClear", low=False)
finish(S, LY, V, 0, flat=True)
post(sys.argv[1], S, False, "clear", gains={}, swing=C["sw"][1], feel="laidback", human=0.2, kick=0.72)
js = _j.load(open(sys.argv[1])); js["swing"] = C["sw"][0]
ref = {p["instrument"]: p for p in _j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "drum-refs", "prog100-naked.json")))["parts"]}
js["parts"] = [p for p in js["parts"] if not (p["instrument"] in ("kick", "snare", "hihat", "tom", "crash") and p["notes"].startswith("g:"))]   # 格子のドラムは使わない
TB = NB * 4
for part, inst, nm_, vol in (("kick", "kick", "x", 0.85), ("snare", "snare", "x", 0.85), ("hihat", "hihat", "x", 0.85), ("crash", "crash", "C2", 0.8)):
    if not EV[part]: continue
    p = copy.deepcopy(ref[inst]); p["role"] = {"kick": "キック（人のノリ）", "snare": "スネア（人のノリ）", "hihat": "ハイハット（人のノリ）", "crash": "シンバル"}[part]
    p["notes"] = drum_tokens(EV[part], TB, nm_); p["volume"] = round(p["volume"] * vol, 4); p["human"] = 0.15; p.pop("push", None)
    js["parts"].append(p)
js.setdefault("drumMix", {})["kick"] = {"level": 0.72}; js["drumMix"]["snare"] = {"level": 0.8}; js["drumMix"]["hat"] = {"level": 0.72}; js["drumMix"]["crash"] = {"level": 0.7}
_j.dump(js, open(sys.argv[1], "w"), ensure_ascii=False)
from cc_fix import fix as _fix; _fix(sys.argv[1])
