"""pk_lib の Kit で書く曲の、共通の道具（u18_03「ゴーストライター」で書いたものを、次の曲でも使えるようにまとめた。2026-12-30）
使い方: k＝Kit(…)・s＝k.s・PEDAL＝[] と、パートの名前（bs sub sm cr wl wr ol gk gs gl kt）を決めたあとに、台本の中で
  exec(compile(open(os.path.dirname(os.path.abspath(__file__)) + "/pk_parts.py").read(), "pk_parts.py", "exec"))
中身: 和音 ch・低音 bass/sub・かき鳴らし seq/wall・ピアノ PN/FORM/ped・オクターブ octv/octg・分散 arp・全員で打つ hits・ハイハットのアクセント hhf・ゴスペルの太鼓 gchop・刻んだ声 vch・光の粒 birds"""
RG = np.random.default_rng(globals().get("SEED", 1803)); TUNE = {1: 64, 2: 59, 3: 55, 4: 50, 5: 45, 6: 40}
def ch(st, b, pat, v, lo=57, hi=76, n=4, gate=.88, reg=None, **o): k.comp(st, b, pat, v=v, reg=reg or st, lo=lo, hi=hi, n=n, gate=gate, **o)
def av_(b): return tuple([(split_(c)[0] + 11) % 12 for c in k.cs(b) if "maj" in c] + [(split_(c)[0] + 3) % 12 for c in k.cs(b) if re.search(r"m9$", c)])      # 長7度の和音では、根音のほうをぬく（低音が弾いている。旋律と声の幽霊は、長7度の音を使う）。m9 では、9番めをぬく
def avr_(b): return tuple([split_(c)[0] for c in k.cs(b) if "maj" in c] + [(split_(c)[0] + 3) % 12 for c in k.cs(b) if re.search(r"m9$", c)])      # ギターが根音を鳴らしている所では、反対に、長7度のほうをぬく
def dr(b, v=1.0, st="kt", **K): s.dr(st, b, v=v, **K)
def bass(b, pat, v=98, lo=None, gate=.94): k.bl("bs", b, pat, v, gate=gate, lo=lo)
def sub(b, pat="r---------------", v=86): k.bl("sub", b, pat, v, gate=.98, lo=26)
gS, gC, gW, gX, gO, gL = (s.gtr(n, 60 + i) for i, n in enumerate(("sm", "cr", "wl", "wr", "ol", "ld")))
def PW(c):      # 左の壁: 根音と5度
    r0, q, nm_, _ = split_(c); f6 = (r0 - 4) % 12; b5 = 7 not in q; f5 = (r0 - 9) % 12
    return (f"{f6}-x-{f6 + 2}-x-x-x" if b5 else f"{f6}-{f6 + 2}-{f6 + 2}-x-x-x") if f6 <= 7 else (f"x-{f5}-x-{f5 + 2}-x-x" if b5 else f"x-{f5}-{f5 + 2}-{f5 + 2}-x-x")
def seq(g, b, pats, v=100, sh=PW, sp=.010, d=.97, z=None, strings=None):      # 何小節かを続けて、かき鳴らす。D/U 強い・d/u ふつう・N＝次の小節の和音を先に弾く・- そこで止める・. のばす
    E = [(b * 4 + i * 4 + j * 4 / len(P.replace(" ", "")), c) for i, P in enumerate(pats) for j, c in enumerate(P.replace(" ", "")) if c != "."]; end = z if z is not None else (b + len(pats)) * 4
    for n, (q, c) in enumerate(E):
        if c == "-": continue
        nx = E[n + 1][0] if n + 1 < len(E) else end; nm_ = k.at((q // 4 + 1) * 4 + .01) if c == "N" else k.at(q + .01); S_ = sh(nm_); F = g.fr(S_); dn = c in "DdN"; o = sorted(F, reverse=True) if dn else sorted(F)[:4]
        if strings: o = [x for x in o if x in strings]
        chg = next((x for x in np.arange(np.floor(q * 2 + 1.001) / 2, nx, .5) if k.at(x + .01) != nm_ and not (c == "N" and x < (q // 4 + 1) * 4)), nx)      # 次の和音の上に、前の和音をのこさない
        g.strum(q, (min(nx, chg) - q) * d, S_, "D" if dn else "U", v * {"D": 1.06, "N": 1.08, "d": .88, "U": .94, "u": .74}[c] + RG.normal(0, 2.5), sp, only=o)
SH = lambda c: k.shape(re.sub(r"maj[79](#11)?(?=$|/)", "", re.sub(r"m9(?=$|/)", "m7", c)))      # かき鳴らしと壁は、ふつうの和音で（根音と長7度が、となりでぶつからないように）
def PWU(c): r0 = split_(c)[0]; f5 = (r0 - 9) % 12; return PW(c) if "#11" not in c else f"x-{f5}-{f5 + 2}-x-x-x"      # 前奏の和音: 左は根音と5度だけ
def SHU(c): r0 = split_(c)[0]; return SH(c) if "#11" not in c else "x-7-9-9-8-7" if r0 == 0 else k.shape(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][(r0 + 4) % 12] + "m")      # 右と、澄んだギターは、その上の短三和音（長7度のひびきを、2本のギターで作る）
def wall(b, pats, v=104): seq(gW, b, pats, v, PWU); seq(gX, b, pats, v - 4, SHU, strings=(4, 3, 2))
def tone_(c, w, lo):      # 和音の役わり（1 3 5 7 9・b＝低い音）と、オクターブ（+）
    r0, _, _, bs_ = split_(c); q = set(pcs(c)); f = lambda C, z_: next((x for x in C if (r0 + x) % 12 in q), z_); iv = {"b": (bs_ - r0) % 12, "1": 0, "3": f((4, 3, 5, 2), 0), "5": f((7, 6, 8), 0), "7": f((11, 10, 9), 0), "9": f((2,), 0)}[w[0]]
    return lo + (r0 + iv - lo) % 12 + 12 * w.count("+")
def FORM(st, b, form, v=78, lo=34, top=64, d=1.0):      # 小節を等分した型（. ＝休み、, ＝同時に）
    T = form.split(); N = len(T)
    for i, w in enumerate(T):
        if w == ".": continue
        q = b * 4 + i * 4 / N; j = next((x for x in range(i + 1, N) if T[x] != "."), N); c = k.at(q + 1e-6)
        for y in w.split(","): m = tone_(c, y, lo); m -= 12 * (m > top); s.add(st, q, (j - i) * 4 / N * d, m, v + (7 if i == 0 else 2 if i % 4 == 0 else -4) + RG.normal(0, 2))
def spec_(spec):
    q = 0.0
    for w in spec.split():
        n, d = w.split(":"); d = float(d[:-1]) / 3 if d.endswith("t") else float(d)
        if n != "r": yield q, d, n
        q += d
def PN(b, spec, v=82, oct_=False, tr=0, st="pn", beat=0.0, g=.98):      # 鍵盤の旋律。"F5:1 D5,A5:.5 r:1 …"
    for q, d, n in spec_(spec):
        for y in n.split(","): m = n2m(y) + tr; p_ = v + (5 if q % 1 < .01 else 0) + RG.normal(0, 2); s.add(st, b * 4 + beat + q, d * g, m, p_); oct_ and s.add(st, b * 4 + beat + q, d * g, m + 12 if m + 12 <= 98 else m - 12, p_ - 5)
def ped(b): c = k.cs(b); w = 4 / len(c); [PEDAL.append((b * 4 + i * w + .07, b * 4 + (i + 1) * w - .02)) for i in range(len(c))]
def octv(st, b, form, v=66, lo=57, top=91, d=.21):      # オクターブ移動（16分）
    for i, w in enumerate(form.split()):
        if w == ".": continue
        c = k.at(b * 4 + i / 4 + 1e-6); m = tone_(c, w, lo); m -= 12 * (m > top); s.add(st, b * 4 + i / 4, d if i % 2 else d * 1.8, m, v + (9 if w.count("+") else -8) + (4 if i % 4 == 0 else 0))
def octg(g, b, spec, v=88, tr=0, beat=0.0):      # オクターブ奏法（書くのは、低い方の音）
    for q, d, n in spec_(spec): m = n2m(n) + tr; a_, z_ = (3, 1) if m >= 62 else (4, 2) if m >= 55 else (5, 3); g.note(b * 4 + beat + q, d, a_, m - TUNE[a_], v); g.note(b * 4 + beat + q + .012, d, z_, m + 12 - TUNE[z_], v + 3)
def arp(b, seq_, v=78, step=.5):      # 澄んだギター: 弦の番号（1＝いちばん細い）を、順に
    F = k.shape(k.cs(b)[0]); fr = gC.fr(F); K_ = sorted(fr)
    for i, x in enumerate(seq_.split()):
        if x != ".": st = K_[min(int(x) - 1, len(K_) - 1)]; q = i * step; q < 4 and gC.note(b * 4 + q, min(1.6, 4 - q), st, fr[st], v + (5 if i % 4 == 0 else 0) + RG.normal(0, 2))
GH = []
def ghost(b, spec, beat=0.0, tr=0): [GH.append((b * 4 + beat + q, d * .97, n2m(n) + tr, "ういえいあ"[i % 5])) for i, (q, d, n) in enumerate(spec_(spec))]
# 場面の変わり目: ハイハットが、開いて（O）→ 閉じる（X）。開く所で、キックとスネアもいっしょに打つ。6つの形
HF = {"ラスト": ("........O...O...", "..........x...x.", "........O...O..."), "ひとつ": ("........O.......", "............x...", "........O......."), "三つ": ("......O..O..", "........x..x", "......O..O.."), "おそい": ("..........O.....", "..............x.", "..........O....."),
      "ふたつ": ("..........O...O.", "............x..x", "..........O...O."), "のび": ("....O.......O...", "..........x....x", "....O.......O...")}
def hhf(b, form, v=1.12, body=True): O_, X_, B_ = HF[form]; dr(b, v, O=O_, H=X_); body and dr(b, v * .95, K=B_, S=B_)
def hits(b, pat, v=1.0, crash=None, w="D", stop=None):      # 全員で打つ。stop＝そこで、のびている音を止める（16分の番号）
    dr(b, v, K=pat, S=pat); P = pat.replace("O", w); P = P if stop is None else P[:stop] + "-" + P[stop + 1:]; wall(b, (P,), 108 * v); seq(gS, b, (P,), 94 * v, SHU); crash and [s.hit("kt", b * 4 + i / 4, crash, 108 * v) for i, c in enumerate(pat) if c == "O"][:1]
import gospel as GP
def gchop(beat, per, txt, v0=0, v1=None, push=0.0, st="gk"):      # gs＝太鼓だけになる所（大きめに混ぜる）
    T = GP.parse(txt); v1 = v0 if v1 is None else v1; pv = None
    for i, c in enumerate(T):
        u = i / max(1, len(T) - 1); acc = c.startswith("!"); same = pv is not None and c == pv and c not in ".[" and per >= 4
        for z_ in c.strip("!"):
            if z_ == ".": continue
            n_, v = GP.LET[z_]; v = min(125, v + 22) if acc else v; s.ev[st].append((float(beat + i / per - push / 1000 / s.b * np.sin(np.pi * u) + RG.normal(0, .006)), n_, float(np.clip(v + v0 + (v1 - v0) * u - (8 if same else 0) + RG.normal(0, 3), 10, 126))))
        pv = c
CP = []      # 声のかけら: (拍, 長さ, 高さ, かな, 強さ, 左右)
def vch(b, sy, pi, v=100, pan=.22):      # 1小節を16に分けて、テトの声を 1文字ずつ刻む（. 休み・- のばす）
    S_, P_ = sy.split(), pi.split(); assert len(S_) == len(P_) == 16, (sy, len(S_), len(P_))
    for i, (a, p_) in enumerate(zip(S_, P_)):
        if a in ".-": continue
        L = 1
        while i + L < 16 and S_[i + L] == "-": L += 1
        CP.append((b * 4 + i / 4, L / 4 * .93, n2m(p_), a, v * (1.0 if i % 3 == 0 else .86), pan * (1 if len(CP) % 2 else -1) * (0 if L > 2 else 1)))
def cbase(p_): return p_ if 62 <= p_ <= 81 else p_ - 12 if p_ > 81 else p_ + 12
def cbank(): K_ = sorted({(a, cbase(p_)) for _, _, p_, a, _, _ in CP}); return [(1 + 3 * i, 2.0, p_, a) for i, (a, p_) in enumerate(K_)]      # かけらの もと（1文字ずつ、ていねいに歌わせる）
def birds(b, v=70, n=16, lo=74, hi=91, seed=0):      # 羽ばたき: 高い和音の音を、左右に散らしながら、ふるえるように
    R_ = np.random.default_rng(seed + int(b * 7)); P_ = [p_ for p_ in range(lo, hi + 1) if p_ % 12 in pcs(k.cs(b)[0]) and p_ % 12 != split_(k.cs(b)[0])[0]]
    for i in range(n): i % 4 != 3 and s.add("gl", b * 4 + i * 4 / n, .22, int(P_[(i * 3 + R_.integers(0, 3)) % len(P_)]), v - 14 * (i % 4) + R_.normal(0, 4))
