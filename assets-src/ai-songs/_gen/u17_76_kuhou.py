#!/usr/bin/env python3
# U17-76「空砲」（くうほう・仮）— 重音テト（クリア・2人とも）の、西部劇のようなギターロック。126・イ短調。
# 2026-12-28 21:00 自分で決めた曲。作り方は、これまでの「良い」と同じ（はじめの2分だけ先に聞いてもらう）。直前の4曲（ピアノのロック・ゆれるロック・シンセのダンス・手紙のロック）と、音も流れも変える: 主役は、ふるえるギターと、アコギのかけ足
# 物語: 正午の鐘が12回鳴る。別れる2人が、背中あわせに立つ。約束は「十歩 あるいて、ふりむいて、撃つ」。弾は1つずつ。こめた言葉は「さよなら」。十歩めで、ふりむいて、引き金をひく。……「カチッ」。どちらの銃も、からだった。2人とも、けさ、同じ川に弾を捨てていた。だから、十歩を、もどる。鐘が、こんどは1回だけ鳴る（1時）
# この曲だけのもの:
#   ① 十歩＝十度。2人の音の高さのはなれ方が、歩いた数と同じ。前奏のギターは「タタ・ターン」で、低いラから、3度 → 5度 → 7度 → 十度と、だんだん遠くへ跳ぶ
#   ② 「十歩」の場面は、1小節が1歩。同じ高さ（1度）から始まって、1歩ごとに1つずつはなれ、十歩めで、ちょうど十度になる。声も、ギターも、足音も、左右へはなれていく
#   ③ 山は、大きな音ではなく「カチッ」。全員が十歩ぶん盛り上げて、ふりむいた所で、何も鳴らない。聞こえるのは、から撃ちの音だけ。よく聞くと、左と右で、2回鳴っている（あとの歌で「でも 音は ふたつ した」と種明かし）
#   ④ サビは撃ち合い。左のわたしが「撃って」、右のあなたが「撃って」。言葉の2つの音に合わせて、全員が「ダッ・ダーン」と打って、止まる
#   ⑤ 後半（つづき）は、十歩を、ぜんぶ逆にもどる。「撃って 撃って」は「言って 言って」になる
# 太鼓の一部は、本物のドラマーの演奏（Groove MIDI Dataset・CC BY 4.0）のずれと強さのまま
# 使わないもの: ジャズ・クラップ・上がっていく効果音・やまびこ・歌をなぞるリード・ミュートの刻み・オーケストラの楽器・ギターのビブラート・口笛
# 使い方: python3 u17_76_kuhou.py sing [voc・vb・dbl1・dbl2] | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
import mido, collections
TITLE = "空砲（仮）"; BPM = 126
SC = [("正午", 12), ("背中あわせ", 16), ("むこうの声", 8), ("撃って", 16), ("十歩", 10), ("カチッ", 2), ("空の銃", 8)]
KIND = {"正午": "intro", "背中あわせ": "verse", "むこうの声": "verse", "撃って": "chorus", "十歩": "bridge", "カチッ": "bridge", "空の銃": "verse"}
k = Kit(BPM, SC, KIND, "/tmp/song76", seed=176, tail=3.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z
for x_, n_, d_ in (("boots", "ブーツの足音", "かたい靴と、かかとの金具"), ("hammer", "から撃ち", "金属の部品が落ちる「カチッ」")): patches.add("効果音", x_, n_, d_, "foley")      # この曲の中だけで使う（見本帳の番号には入れていない）
for n, p in dict(kt=6, bh=31, bs=26, sub=36, ac=55, wl="wallL", wr=135, tw=54, tb=54, ny=58, sl=51, cl=123, hb=121, wd=108, mel=88).items(): s.use(n, p)
s.use("bl", "boots", fo=dict(seed=15)); s.use("br", "boots", fo=dict(seed=25)); s.use("hl", "hammer", fo=dict(seed=16)); s.use("hr", "hammer", fo=dict(seed=26))
k.chords({"正午": "Am|Am|Am|Am7|Em7|Dm7 E|Am|Am|Am|C/G|D/F#|Fmaj7 E", "背中あわせ": "Am|C/G|D/F#|Fmaj7|Am|Em7|Fmaj7|E7sus4 E7|Dm9|Am|Fmaj7|E7|C|G/B|D7/F#|E7", "むこうの声": "Fmaj7|G6|Em7|Am7|Dm7|G|Bbmaj7|E7sus4 E7",
          "撃って": "Am F|C G|Dm7|E7sus4 E7|F G|Am C/E|Bbmaj7|E7sus4 E7|Am F|C G|Dm7 Am/C|Bbmaj7 E7|F G|Am D/F#|F|E7", "十歩": "E5|F/E|Em|Am/E|E7|C/E|D/E|E|F/E|Em7", "カチッ": "Am|Am", "空の銃": "Fmaj7|C/E|Dm7|Am|F6|G6|Am|E7sus4"})
SHP = {"Am": "x-0-2-2-1-0", "Am7": "x-0-2-0-1-0", "C/G": "3-3-2-0-1-0", "D/F#": "2-x-0-2-3-2", "D7/F#": "2-x-0-2-1-2", "Fmaj7": "1-x-3-2-1-0", "F": "1-3-3-2-1-1", "F6": "1-x-3-2-3-1", "Em7": "0-2-2-0-3-0", "Em": "0-2-2-0-0-0", "E7sus4": "0-2-0-2-0-0", "E7": "0-2-0-1-0-0", "E": "0-2-2-1-0-0", "Dm9": "x-x-0-2-1-0", "Dm7": "x-x-0-2-1-1", "C": "x-3-2-0-1-0", "C/E": "0-3-2-0-1-0", "G/B": "x-2-0-0-3-3", "G": "3-2-0-0-3-3", "G6": "3-2-0-0-0-0", "Am/C": "x-3-2-2-1-0", "Bbmaj7": "x-1-3-2-3-1", "E5": "0-2-2-x-x-0", "F/E": "0-x-3-2-1-1", "Am/E": "0-0-2-2-1-0", "D/E": "0-x-0-2-3-2"}
PWR = {"Am": "x-0-2-2-x-x", "F": "1-3-3-x-x-x", "C": "x-3-5-5-x-x", "G": "3-5-5-x-x-x", "Dm7": "x-5-7-7-x-x", "E7sus4": "0-2-2-x-x-x", "E7": "0-2-2-x-x-x", "C/E": "x-3-5-5-x-x", "Bbmaj7": "x-1-3-3-x-x", "Am/C": "5-7-7-x-x-x", "D/F#": "x-5-7-7-x-x"}      # 左の壁
TRI = {"Am": "x-x-7-5-5-x", "F": "x-x-7-5-6-x", "C": "x-x-5-5-5-x", "G": "x-x-5-4-3-x", "Dm7": "x-x-7-7-6-x", "E7sus4": "x-x-7-4-5-x", "E7": "x-x-6-4-5-x", "C/E": "x-x-5-5-5-x", "Bbmaj7": "x-x-7-7-6-x", "Am/C": "x-x-7-5-5-x", "D/F#": "x-x-7-7-7-x"}      # 右の壁
assert all({(GT.TU[6 - i] + int(f)) % 12 for i, f in enumerate(S_[c].split("-")) if f != "x"} <= set(pcs(c)) for S_ in (PWR, TRI) for c in S_), "壁の形に、和音にない音がある"
def SH(b, i=0): return SHP[k.ch(b, i)]
R8 = lambda n: " | ".join(["r4"] * n)
# ============ 歌（わたし） ============
SING = {
    "正午": R8(12),
    "背中あわせ": "r.5 E4しょ.5 E4お.5 A4ご.75 G4の.25 r.5 A4か.5 C5ね.5 | B4が1 r.5 G4な.5 A4り.5 B4お.75 G4わ.25 E4る.5 | r.5 A4せ.5 A4な.5 D5か.75 C5お.75 r.5 C5あ.25 D5わ.25 | C5せ.5 A4て.25 r.25 A4た.5 C5つ.5 r.5 A4ふ.5 A4た.5 G4り.5 | "
               "r.5 A4と.5 A4お.5 E5く.75 D5で.75 r.5 D5す.25 E5な.25 | D5が1 r.5 B4まっ.5 D5て.75 C5い.25 B4る1 | r.5 C5だ.5 C5れ.5 F5も1 r.5 E5と.5 D5め.5 | C5て.5 B4わ.5 r.5 A4く.5 B4れ.5 A4な.5 G#4い1 | "
               "r1 F4や.5 A4く.5 D5そ.75 C5く.25 A4わ1 | r1 A4じゅっ.5 r.5 E5ぽ1.5 r.5 | r1 A4じゅっ.5 r.5 F5ぽ1 E5で.5 r.5 | r.5 D5ふ.5 D5り.5 B4む.75 G#4く1.25 r.5 | r1 G4た.5 G4ま.5 G5わ1.5 r.5 | r.5 E5ひ.5 D5と.5 B4つ1.5 r1 | "
               "F#4こ.5 A4め.5 D5た.5 r.5 D5こ.25 C5と.25 D5ば.5 A4わ1 | r1 E4さ.5 G#4よ.5 B4な.5 E5ら1 r.5",
    "撃って": "E5うっ.5 A5て1 r2.5 | r.5 E5そ.5 D5の.5 E5ひ.75 G5と.75 E5こ.5 D5と.5 | C5で.5 r.5 C5わ.5 D5た.5 F5し.75 E5の.75 D5ま.5 | E5ん.5 D5な.5 C5か.5 B4お1.5 r1 | "
            "C5うっ.5 A5て1 r2.5 | r.5 C5い.5 D5え.5 E5る.75 A5の.75 G5な.5 E5ら.5 | D5ば.5 r.5 D5さ.5 F5よ.5 A5な1 G5ら.5 F5と.5 | r.5 D5いっ.5 E5て2 r1 | "
            "r2 E5うっ.5 G5て1 r.5 | r4 | r4 | r4 | C5うっ.5 A5て1 r.5 B4うっ.5 G5て1 r.5 | C5さ.5 D5き.5 E5に.5 r.5 F#5な.5 F#5い.5 A5た.5 F#5ほ.5 | F5お.5 E5が.5 r1 C5ま.5 C5け.5 D5で.5 E5い.5 | D5い.5 D5か.5 B4ら1.5 r1.5",
    "十歩": "r.5 E4せ.5 E4な.5 E4か.75 E4が.25 E4は.5 E4な.5 E4れ.5 | r1 F4か.5 F4ぜ.5 F4が.5 F4は.25 E4いっ.25 F4て1 | r.5 G4く.25 G4つ.25 G4の.5 r.5 G4お.5 A4と.5 G4だ.5 G4け.5 | r1 A4よ.25 A4ん.25 A4だ.5 B4ら.5 A4ま.5 G4け.5 A4だ.5 | "
          "r.5 B4ま.5 B4だ.5 r.5 B4ま.25 B4に.25 C5あ.5 B4う.5 B4よ.5 | r.5 C5い.25 C5や.75 C5も.5 C5お.5 D5お.5 C5そ.5 C5い.5 | r.5 D5ゆ.25 D5び.25 D5が.5 r.5 E5ふ.5 D5る.5 D5え.5 D5る.5 | r1 E5き.25 E5み.25 E5も.5 E5そ.5 F5お.5 E5か.5 E5な.5 | "
          "r.5 F5い.5 F5き.5 F5お.75 r.25 G5と.5 F5め.5 F5て.5 | r1 G5ふ.5 G5り.5 G5む1 G5い.5 G5た.5",
    "カチッ": R8(2),
    "空の銃": "r1 A4わ.5 A4た.5 G4し.5 A4の.5 C5じゅ.5 C5う.5 | B4わ1 r.5 G4か.5 A4らっ.25 r.25 G4ぽ.5 E4で1 | r.5 A4た.5 A4ま.5 F4わ1 r.5 C5け.5 A4さ.5 | r.5 G4か.5 A4わ.5 G4に.5 E4す.5 G4て.5 E4た1 | "
            "r.5 A4い.5 A4え.5 C5な.5 D5い1 r.5 C5こ.5 | B4と.5 A4ば.5 G4わ.75 r.25 G4い.5 A4ら.5 B4な.5 A4い.5 | r1 A4で.5 G4も.5 A4お.5 C5と.5 B4わ1 | r.5 E4ふ.5 C5た.5 B4つ1 A4し.5 B4た1"}
# ============ 歌（あなた。低い声） ============
SINGB = {
    "むこうの声": "A4き.5 A4み.5 E4の1 r.5 F4せ.5 E4な.5 C4か.5 | D4わ1 r.5 D4あ.5 E4た.5 G4た.75 E4か.25 D4い.5 | r.5 G4こ.5 G4れ.5 D4か.75 E4ら.75 E4う.5 D4つ.5 | C4と1 r.5 D4ゆ.5 E4う.5 G4の.5 E4に.5 D4ね.5 | "
               "F4さ.5 F4き.5 C4に.5 r.5 D4い.5 D4い.5 E4だ.5 F4し.5 | G4た.5 F4の.5 D4わ1 r.5 D4どっ.5 G4ち1 | r1 F4も.5 F4お.5 A4お.5 G4ぼ.5 F4え.5 D4て.5 | r.5 E4い.5 D4な.5 E4い1.5 r1",
    "撃って": "r2 A4うっ.5 C5て1 r.5 | r4 | r4 | r4 | r2 G4うっ.5 D5て1 r.5 | r.5 A4い.5 A4え.5 C5る.75 E5の.75 C5な.5 C5ら.5 | A4ば.5 r.5 Bb4さ.5 D5よ.5 D5な1 D5ら.5 D5と.5 | r.5 A4いっ.5 B4て2 r1 | "
            "A4うっ.5 C5て1 r2.5 | r.5 E4は.5 E4ず.5 G4さ.75 E4な.75 D4い.5 E4よ.5 | F4お.5 D4に.5 r.5 D4め.5 E4お.5 A4そ.5 G4ら.5 E4さ.5 | F4な.5 D4い1 r.5 E4で1.5 r.5 | A4うっ.5 C5て1 r.5 G4うっ.5 D5て1 r.5 | "
            "A4さ.5 B4き.5 C5に.5 r.5 D5な.5 D5い.5 D5た.5 D5ほ.5 | C5お.5 C5が.5 r3 | r4"}
SINGB["十歩"] = re.sub(r"[A-G]\d(?=[ぁ-ゖ])", "E4", SING["十歩"])      # あなたは、はじめの高さ（ミ）のまま、同じ言葉を歌う → 1歩ごとに、わたしの声との間が1つずつひらく
NOTES = k.sung(SING); NB = k.sung(SINGB); k.lead(sorted(NOTES + NB))
STEP = [n2m(x) for x in "E4 F4 G4 A4 B4 C5 D5 E5 F5 G5".split()]; assert (STEP[-1] - STEP[0]) == 15, "十歩めが、十度になっていない"
for i in range(10): assert max(collections.Counter(e[2] for e in NOTES if (AT["十歩"] + i) * 4 - .01 <= e[0] < (AT["十歩"] + i + 1) * 4 - .01).items(), key=lambda x: x[1])[0] == STEP[i], ("歩いた数と、声のはなれ方が合っていない", i + 1)
# ============ 道具 ============
RG = np.random.default_rng(176)
def st_(g, b, pat, v=92, d=.96, sp=.014, sh=None, S_=None):
    """かき鳴らし（16分の型。D/U 強い・d/u ふつう・. のばす・- そこで止める）。1小節に和音が2つなら、半分ずつ"""
    pat = pat.replace(" ", ""); q = [sh] if sh else [(S_ or SHP)[c] for c in k.cs(b)]; w = 16 // len(q); I = [i for i, c in enumerate(pat) if c != "."]
    for n, i in enumerate(I):
        c = pat[i]
        if c == "-": continue
        nx = I[n + 1] if n + 1 < len(I) else 16; sh_ = q[i // w]; F = g.fr(sh_); L = sorted(F, reverse=True); dn = c in "Dd"; only = L if c == "D" else L[1:] if c == "d" else sorted(F)[:4] if c == "U" else sorted(F)[:3]
        g.strum(b * 4 + i / 4, (nx - i) / 4 * d, sh_, "D" if dn else "U", v * {"D": 1.08, "d": .84, "U": .94, "u": .70}[c] + RG.normal(0, 2.5), sp, only=only)
def arp(g, b, sh, pat, v=84, L=2.6, a=0, e=4):
    """ばらして弾く。1文字＝弦の番号・b＝その形のいちばん低い弦・> 強く"""
    F = g.fr(sh); T = pat.split(); N = len(T); lo = max(F)
    for i, tok in enumerate(T):
        q = i * 4 / N
        if tok == "." or not a - .01 <= q < e - .01: continue
        w = v + (9 if ">" in tok else 0)
        for j, c in enumerate(tok.replace(">", "")):
            x = lo if c == "b" else int(c)
            if x in F: g.note(b * 4 + q + j * .006, min(L, e - q), x, F[x], w - (4 if c not in "b1" else 0) + RG.normal(0, 3))
def line(g, b, txt, v=100, near=6, lo=1, hi=6, beat=0.0):
    """1音ずつのギター。音:長さ。/ 下からすべって入る・^ チョーキング・> 強く"""
    q = b * 4.0 + beat
    for w in txt.replace("|", " ").split():
        n, d = w.split(":"); d = float(d); m = n.rstrip("^/>")
        if m != "r":
            p = n2m(m); c = [(x, p - GT.TU[x]) for x in range(lo, hi + 1) if 0 <= p - GT.TU[x] <= 20]; st, f = min(c, key=lambda y: abs(y[1] - near)); near = .6 * near + .4 * f; a = v + (6 if q % 1 < .01 else 0) + (10 if ">" in n else 0) + RG.normal(0, 3)
            if "/" in n: g.note(q, .09, st, max(0, f - 2), a - 14); g.note(q + .09, d - .1, st, f, a)
            elif "^" in n: g.note(q, d * .98, st, f - 2, a, 2, .12)
            else: g.note(q + RG.normal(0, .005), d * .97, st, f, a)
        q += d
def D(b, v=1.0, st="kt", **I): s.dr(st, b, v=v, hum=.004, **I)
GM = {36: "K", 38: "S", 40: "S", 37: "SS", 48: "T1", 50: "T1", 45: "T2", 47: "T2", 43: "T3", 58: "T4", 46: "HH", 26: "HH", 42: "HC", 22: "HC", 44: "P", 49: "C1", 55: "C1", 57: "C2", 52: "C2", 51: "RD", 59: "RD", 53: "RB"}
def _gmd(f):
    m = mido.MidiFile(os.environ.get("GMD", "/tmp/vp25/gmd/groove") + "/" + f); o = []
    for tr in m.tracks:
        t = 0
        for x in tr:
            t += x.time
            if x.type == "note_on" and x.velocity > 0 and x.note in GM: o.append((t / m.ticks_per_beat, GM[x.note], x.velocity))
    return sorted(o)
MARCH, ROCK = _gmd("drummer5/session2/22_latin-brazilian-frevo_133_beat_4-4.mid"), _gmd("drummer1/session3/18_rock_128_beat_4-4.mid")      # 行進の小太鼓（汽車のように走る）と、サビのロック
CY = {"RD": .70, "RB": .60, "HH": .66, "HC": .8, "C1": .8, "C2": .8, "P": .8}
def real(R, b, src, n, v=1.0, drop=(), put=None, a=0.0, e=None, only=None):
    """本物の演奏の src 小節から n 小節ぶんを、b 小節へ。a〜e 拍だけ"""
    e = n * 4 if e is None else e
    for t, i, w in R:
        q = t - src * 4
        if a - .13 <= q < e - .13 and i not in drop and (only is None or i in only): s.hit("kt", b * 4 + max(a, q), (put or {}).get(i, i), float(np.clip(w * v * CY.get(i, 1), 12, 127)))
ac, wl, wr, tw, tb, ny, sl = (s.gtr(n, 7600 + i) for i, n in enumerate(("ac", "wl", "wr", "tw", "tb", "ny", "sl")))
GAL = ("D.duD.duD.duD.du", "D.duD.duD.uDuDdu", "D.duD.duD.duD.du", "D.duD.uDuDu.D.du")      # 馬のかけ足（タッカタ）。4小節で、少しずつちがう
def gallop(b, v=92, i=0, pat=None): st_(ac, b, pat or GAL[i % 4], v)
def calls(b, T, v=104, o=0, near=6):
    """「タタ・ターン」。T: 2拍ごとの、行き先の音。タタ（低いラ）は右のギター、ターンは左のギター（はじめは、2本が同じ場所にいる）"""
    for i, x in enumerate(T.split()):
        q = b * 4 + i * 2
        if x == ".": continue
        tb.note(q - .5, .22, 5, 12 + o, v - 22); tb.note(q - .25, .22, 5, 12 + o, v - 15); line(tw, 0, f"{x}:1.5", v + i * 2, near=near, beat=q)
# ============ 1. 正午（2人の足音が、左右から、まん中へ。鐘が12回。ギターが、鐘ごとに、遠くへ跳ぶ） ============
b0 = AT["正午"]
for i in range(12): q = b0 * 4 + i * 2; s.add("cl", q, 1.9, 57, 100 - (4 if i % 2 else 0)); s.add("cl", q, 1.9, 45, 74)
for i in range(4): s.add("bl", b0 * 4 + i * 2 + .5, 1, 60, 92 - i * 3); s.add("br", b0 * 4 + i * 2 + 1.5, 1, 62.5, 88 - i * 3)
s.add("wd", b0 * 4, 23, n2m("A3"), 70); s.add("wd", b0 * 4, 23, n2m("E4"), 58)
calls(b0 + 2, "C4 E4 G4 C5", 100); line(tw, b0 + 3, "r:3.5 C5:.25 A4:.25 | B4>:.75 A4:.75 G4:.5 E4:1.5 C4:.25 D4:.25 | F4>:.75 E4:.75 D4:.5 E4:1.9 r:.1", 102, near=7)
s.add("bh", (b0 + 4) * 4, 3.8, n2m("E2"), 84); s.add("bh", (b0 + 5) * 4, 1.9, n2m("D2"), 86); s.add("bh", (b0 + 5) * 4 + 2, 1.9, n2m("E2"), 88)
gallop(b0 + 6, 80, 0); gallop(b0 + 7, 92, 1); D(b0 + 7, .8, S="............o.oo", T4="........o.......")      # かけ足が、遠くから
for i in range(4, 8):
    b = b0 + 4 + i; gallop(b, 98, i, "D.duD.duD.du----" if i == 7 else None); i < 7 and real(MARCH, b, 4 + i, 1, .74, only=("S", "P")); D(b, .92, K="o...x...o...x..." if i < 7 else "o...x...o......."); k.bl("bh", b, ("r-----r-5---r---", "r-----r-5---7---", "r-----r-5---i---", "r---r---r---....")[i - 4], 104)
s.hit("kt", (b0 + 8) * 4, "C1", 112); D(b0 + 11, .9, S="....O.oo........", T4="........O......."); calls(b0 + 8, "C5 E5 G5 C6", 108, near=9)
line(tw, b0 + 9, "r:3.5 C6:.25 B5:.25 | A5>:.75 G5:.75 F#5:.5 D5:1.5 E5:.25 F#5:.25 | F5>:.75 E5:.75 D5:.5 E5:1 r:1", 106, near=12)
line(tb, b0 + 10, "F#5:.75 E5:.75 D5:.5 A4:1.5 r:.5 | C5:.75 C5:.75 A4:.5 B4:1 r:1", 92, near=9)
# ============ 2. 背中あわせ（前半: 「ドン・チャッ」と、ひと呼吸ずつ。後半: 小太鼓が、汽車のように走る。「十歩」の所は、足音だけ） ============
b0 = AT["背中あわせ"]
CHK = ("....D.....u.D...", "....D.......D.du", "....D.....u.D...", "....D...D.......", "....D.....u.D...", "....D.......D.du", "....D.....u.D.u.", "....D...D.......")
for i in range(8):
    b = b0 + i; st_(ac, b, CHK[i], 82 + i, d=.7); k.bl("bh", b, ("r-----..5-----..", "r-----..5---7---", "r-----..5-----..", "r-----..5---3---", "r-----..5-----..", "r-----..5---7---", "r-----..5---r-i-", "r---..r-r---..i-")[i], 98); D(b, .70, K="O.......O.......", SS="....O.......O..." if i < 7 else "....O.......O.oo")
for b, T in ((3, "r:2.5 E5:.25 E5:.25 G5:.5 E5:.5"), (7, "r:3 E4:.25 E4:.25 B4:.5")): line(tw, b0 + b, T, 92, near=9)
for b, sh in ((0, "x-x-7-5-5-x"), (1, "x-x-5-5-5-x"), (2, "x-x-4-2-3-x"), (3, "x-x-3-2-1-x"), (4, "x-x-7-5-5-x"), (5, "x-x-5-4-3-x"), (6, "x-x-3-2-1-x"), (7, "x-x-2-4-3-x")): tb.strum((b0 + b) * 4 + .02, 3.7 if b < 7 else 1.8, sh, "D", 66, .03)      # ふるえるギターの和音が、うしろで、うすく
for i in range(8, 16):
    b = b0 + i; j = i - 8
    if j in (0, 3, 4, 5, 6): real(MARCH, b, 12 + j, 1, .58 + j * .03, only=("S", "P")); D(b, .85, K="O...o...O...o..."); gallop(b, 84 + j, j); k.bl("bh", b, ("r---r---5---r---", "", "", "r---r---3---5-i-", "r---r---5---r---", "r---r---r---5---", "r---r---r-r-i-i-")[j], 102)
    elif j in (1, 2):      # 「じっ・ぽ」: 足音が2つ。ほかは、頭の1打だけ
        st_(ac, b, "D...-...........", 96); s.add("bh", b * 4, .9, k.rt(k.ch(b)), 104); D(b, .9, K="O..............."); s.add("bl", b * 4 + 1, 1, 60, 104); s.add("br", b * 4 + 2, 1, 62.5, 104)
        if j == 1: line(tw, b, "r:3 A3:.25 A3:.25 D4:.5", 96, near=7)
D(b0 + 14, .9, S="................", T4="............o.o."); s.hit("kt", (b0 + 12) * 4, "C1", 92); st_(ac, b0 + 15, "D...-...........", 100); s.add("bh", (b0 + 15) * 4, .9, n2m("E2"), 108); D(b0 + 15, 1.0, K="O...............", T4="O...............")      # 「さよなら」は、声だけ
# ============ 3. むこうの声（太鼓は休み。右のギターが、指で、やわらかく。背中ごしに、2人の心臓が聞こえる） ============
b0 = AT["むこうの声"]
NP = ("b> . 3 . 2 3 1 2", "b . 2 3> . 2 1 3", "b> . 3 2 . 1 2 3", "b . 2 3 1> . 2 .")
for i in range(8):
    b = b0 + i; arp(ny, b, SH(b), NP[i % 4], 82, e=4 if i < 7 else 2); s.add("hb", b * 4 + .02, 1.2, 60, 84); s.add("hb", b * 4 + 2.02, 1.2, 60, 72); s.add("bh", b * 4, 3.8 if i < 7 else 1.8, k.rt(k.ch(b)), 78)
arp(ny, b0 + 7, SHP["E7"], ". . . . b> 3 2 1", 88)
for b, T in ((0, "r:2 A4/:1.9 r:.1"), (2, "B4/:3 A4:1"), (4, "F4/:2 A4:2"), (6, "D5/:3.5 r:.5")): line(sl, b0 + b, T, 84, near=9, lo=2, hi=4)
D(b0 + 7, .95, S="..........o.o.OO", T3="............o...", T4="........o.....O.", K="........o.......")
# ============ 4. 撃って（撃ち合い。左「撃って」右「撃って」。全員が、言葉の2つの音を打って、止まる） ============
b0 = AT["撃って"]
def shots(b, v=110, wall=True, soft=False):
    for h in (0, 1):
        sh = SHP[k.ch(b, h)]; q = b * 4 + h * 2; r = k.rt(k.ch(b, h))
        for t, L in ((0, .40), (.5, 1.0)):
            g_ = [(ac, v - 12, .012, sh)] + ([(wl, v, .007, PWR[k.ch(b, h)]), (wr, v - 2, .007, TRI[k.ch(b, h)])] if wall else [])
            for g, w, sp, sh_ in g_: g.strum(q + t, L, sh_, "D", w + (6 if t else 0), sp)
            s.add("bs" if wall else "bh", q + t, L, r, 108 + (4 if t else 0)); s.add("sub", q + t, L, 24 + (r - 24) % 12, 96)
            s.hit("kt", q + t, "K", 110 if not soft else 96); s.hit("kt", q + t, "S", (92 if t == 0 else 114) if not soft else (70 if t == 0 else 92))
        if not soft: s.hit("kt", q + .5, "C1" if h == 0 else "C2", 100)
        tb.note(q + 1.5, .22, 5, 12, 88); tb.note(q + 1.75, .22, 5, 12, 94)      # タタ（つぎの一発へ）
WP = ("D..D..D.D..D..D.", "D.....D.D..D....", "D.....D.D..D..D.", "D.......D.....DD"); WR = ("D.....D.D.......", "D..D....D..D....", "D.......D..D....", "D.......D......."); BP = ("r--r--r-r--r--i-", "r--r--r-r--r----", "r--r--r-r--r--5-", "r-----r-r---r-i-")
def ride(b, i, src, v=108, wall=True, dr=True, g=None):
    """走る小節: 3・3・2 で押す壁と、かけ足のアコギ"""
    wall and (st_(wl, b, WP[i % 4], v, .95, .008, S_=PWR), st_(wr, b, WR[i % 4], v - 2, .95, .008, S_=TRI)); gallop(b, 96, i, g); k.bl("bs" if wall else "bh", b, BP[i % 4], 106); k.bl("sub", b, BP[i % 4], 88, lo=24); dr and real(ROCK, b, src, 1, .98)
shots(b0); [ride(b0 + i, i, 7 + i) for i in (1, 2)]; ride(b0 + 3, 3, 10); shots(b0 + 4); [ride(b0 + 4 + i, i, 13 + i) for i in (1, 2)]; ride(b0 + 7, 3, 17, dr=False); real(ROCK, b0 + 7, 17, 1, .98, e=3); D(b0 + 7, 1.0, S="............o.oo", T3="..............o.")
for b, T in ((3, "r:2.5 A3:.25 A3:.25 E4:.5 B4>:.5"), (7, "r:2.5 E4:.25 E4:.25 G#4:.5 D5>:.5")): line(tw, b0 + b, T, 108, near=7)
# 「はずさないように めを そらさないで」: あなたが歌う。壁が消えて、太鼓は半分の速さ
shots(b0 + 8, 100, wall=False, soft=True)
for i in (9, 10, 11): b = b0 + i; gallop(b, 88, i, "D.duD.duD.duD.du" if i < 11 else "D.duD...D.duDuDu"); k.bl("bh", b, ("", "r-----r-r-----5-", "r---r---r---r---", "r---r---r-r-r-r-")[i - 8], 102); D(b, .84, K="O.....o.........", SS="........O......." if i < 11 else "................", H="x...x...x...x...")
D(b0 + 11, .95, S="....o...o.o.oOoO", T4="..............O.", K="........O.......")
shots(b0 + 12, 112); ride(b0 + 13, 1, 8, 110); s.hit("kt", (b0 + 13) * 4, "C1", 96)
b = b0 + 14; q = b * 4      # 「まけで いいから」は、小さな声で。全員が、手を止める
for g, S__, v in ((wl, PWR, 112), (wr, TRI, 110)): g.strum(q, 1.35, S__["F"], "D", v, .008)
ac.strum(q, 1.4, SHP["F"], "D", 98, .012); s.add("bs", q, 1.35, n2m("F1"), 110); s.add("sub", q, 1.35, 29, 96); s.hit("kt", q, "K", 112); s.hit("kt", q, "C2", 104); s.hit("kt", q + .75, "S", 96); s.hit("kt", q + 1, "S", 112); s.hit("kt", q + 1, "K", 104)
arp(ac, b, SHP["F"], ". . . . b 3 2 1", 80, L=2.4); s.add("bh", q + 2, 1.9, n2m("F2"), 80); b += 1
ac.strum(b * 4, 3.0, SHP["E7"], "D", 78, .035); s.add("bh", b * 4, 2.9, n2m("E2"), 84); s.add("hl", b * 4 + 3.05, .3, 38, 100); s.add("hr", b * 4 + 3.55, .3, 38, 96)      # 銃を起こす音が、左と右で
# ============ 5. 十歩（1小節＝1歩。足音・声・ギターが、左右へはなれる。1歩ごとに、間が1つずつひらいて、太鼓がふえる） ============
b0 = AT["十歩"]
s.add("wd", b0 * 4, 39, n2m("E3"), 64)
TR = ("D...............",) * 6 + ("D.......D.......", "D...D...D...D...", "D.D.D.D.DuDuDuDu", "D...-...........")
for i in range(10):
    b = b0 + i; q = b * 4; s.add("bl", q, 1, 60, 96 + i); s.add("br", q + 2, 1, 62.5, 92 + i); f = STEP[i]
    tb.note(q - .5, .22, 6, 12, 82 + i * 3); tb.note(q - .25, .22, 6, 12, 90 + i * 3)      # タタ（あなた: ミのまま）
    line(tw, b, f"{('E4 F4 G4 A4 B4 C5 D5 E5 F5 G5').split()[i]}>:{1.0 if i < 9 else 3.4} r:{3.0 if i < 9 else .6}", 98 + i * 2, near=5 + i * .8)
    st_(ac, b, TR[i], 66 + i * 5, d=.98)
    if i < 9: s.add("bh", q, 3.9 if i < 4 else 1.9, n2m("E2"), 84 + i * 3); i >= 4 and s.add("bh", q + 2, 1.9, n2m("E2"), 84 + i * 3)
    if 2 <= i < 9: D(b, .5 + i * .055, T4=("O...............", "O...............", "O.......O.......", "O.......O.......", "O.......O.......", "O...o...O...o...", "O...O...O.o.O.o.")[i - 2])
    if 3 <= i < 9: real(MARCH, b, 20 + i, 1, .22 + (i - 3) * .115, only=("S",))
s.hit("kt", (b0 + 9) * 4, "K", 112); s.hit("kt", (b0 + 9) * 4, "T4", 112); s.add("bh", (b0 + 9) * 4, 1.0, n2m("E2"), 112)
# ============ 6. カチッ（全部消える。左と右で、から撃ちの音が2回。あとは、風だけ） ============
b0 = AT["カチッ"]; CL_ = (b0 * 4, b0 * 4 + 1.1); s.add("hl", CL_[0], .3, 36, 118); s.add("hr", CL_[1], .3, 37, 112); s.add("wd", b0 * 4 + 3, 38, n2m("A3"), 66); s.add("wd", b0 * 4 + 3, 38, n2m("E4"), 52)
for st in ("wd",): s.ev[st] = [(t, min(d, b0 * 4 - .6 - t) if t < b0 * 4 - 1 and t + d > b0 * 4 - .6 else d, p, v) for t, d, p, v in s.ev[st]]
BLINK = [(b0 * 4 - .32, .30), (CL_[0] + .36, .72), (CL_[1] + .36, 1.9)]
# ============ 7. 空の銃（わたしひとり。ふるえるギターが、ぽつり、ぽつり。「でも 音は ふたつ した」で、2回の音が、もう一度、遠くで鳴る） ============
b0 = AT["空の銃"]
for i, T in enumerate(("b> . . . 2 . . .", "b . . . . . 2 .", "b> . . . 2 . . .", "b . . . . . 1 .", "b> . . . 2 . . .", "b . . . . 3 2 .", "b> . . . . . . .", "b . . . . . . .")): arp(tw, b0 + i, SH(b0 + i), T, 78, L=3.6)
for i in (2, 4, 6): s.add("bh", (b0 + i) * 4, 3.6, k.rt(k.ch(b0 + i)), 70)
s.add("hl", (b0 + 7) * 4 + 3.5, .3, 36, 62); s.add("hr", (b0 + 7) * 4 + 4.3, .3, 37, 58)
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]
    if n == "撃って": return ("!" if x["head"] or L >= .95 else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .9 else "") + ("~" if L >= 1.4 else "")
    if n == "十歩": return "!" if x["head"] else ""
    return ("?" if L <= .5 and not x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 5 and L >= .9 else "") + ("~" if L >= 1.4 else "")
VX = k.vox(); VX.N["voc"] = NOTES; VX.N["vb"] = NB; CN = [e for e in NOTES if AT["撃って"] * 4 - .1 <= e[0] < FIN("撃って") - 6.5]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"背中あわせ": (-.22, -.04), "撃って": (.26, .34), "十歩": (-.28, .30), "空の銃": (-.34, -.38)}); DB = k.dyn({"むこうの声": (-.26, -.16), "撃って": (.2, .3), "十歩": (-.28, .28)}); CL = dict(hCons=1.9, zCons=2.0, sCons=1.3, consMain=1, burst=1.1); q_ = (AT["撃って"] + 14) * 4 + 1.7; DY = sorted([x for x in DY if not q_ - .1 <= x[0] < FIN("撃って")] + [[q_, -.2], [FIN("撃って") - 1, -.28]])      # 「まけで いいから」は、小さな声
    if W("voc"): VX.sing("voc", NOTES, "clear", tune, {"verse": 9, "chorus": 15, "bridge": 8}, DY, more=dict(human=.18) | CL)
    if W("vb"): VX.sing("vb", NB, "clear", tune, {"verse": 8, "chorus": 12, "bridge": 8}, DB, more=dict(human=.2, formant=.925) | CL)
    if W("dbl1"): VX.sing("dbl1", CN, "clear", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, .985) | dict(zCons=1.2))
    if W("dbl2"): VX.sing("dbl2", CN, "clear", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, 1.02) | dict(zCons=1.2))
k.melodize(sorted(NOTES + [e for e in NB if not any(abs(e[0] - x[0]) < .2 for x in NOTES)]))
# ============ 混ぜる ============
LOUD = {"正午": -14.4, "背中あわせ": -15.2, "むこうの声": -16.8, "撃って": -11.0, "十歩": -14.4, "カチッ": -23, "空の銃": -18}
KTGT = [-5.5, 0, -1.8, -3.6, -4.2, -5.2, -6.8, -10, -15]; TOP = 0.0; MONO = 130; KICKS = ("kt",); BASSES = ("bs", "bh"); LEADS = {"正午": ["tw"], "*": []}; SKIP = ("mel", "cl", "wd"); FADE = 2.4; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テトの、西部劇のようなギターロック。背中あわせで十歩はなれて、ふりむいて撃つ）"
A10, Z10, END_ = AT["十歩"] * 4, FIN("十歩"), FIN("空の銃") + 8
OUT = lambda x, c=0.0, far=None: [(A10 - .1, c), (Z10 - 4, x), (END_, x if far is None else far)]      # 十歩のあいだに、まん中から、はしへ
SHAPE = [(0, 0), (A10 - .1, 0), (A10, -4.5), (Z10 - 8, 1.5), (Z10 - 4.1, 3.0), (Z10 - 4, 0), (END_, 0)]
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc+vb", f, 1.5, a)) if vocal else {}
    return {"kt": d(lv=-17.2, eq=[("pk", 380, -2, 1), ("hs", 6000, 1)], tr=(2, 0), peak=13, rm=-17, pl=-23, au={"十歩": -2.5, "正午": -2.5}), "bh": d(lv=-18, eq=[H(36), ("pk", 240, -1.5, 1), ("pk", 900, 1.5, .8)], comp=(3, 2.2, 16, 140), peak=10.5, duck=1.0, rm=-24, au={"正午": -2}), "bs": d(lv=-16.8, eq=[H(34), ("pk", 230, -1.5, 1), ("pk", 850, 2, .8)], comp=(3, 2.3, 16, 140), peak=14, duck=.8, rm=-27), "sub": d(lv=-25, eq=[H(25), ("lpf", 900)], duck=1),
        "ac": d(lv=-20, eq=[H(120), ("pk", 260, -2, 1), ("pk", 3000, -1, 1), ("hs", 8000, 1)], eqs={"撃って": [("hpf", 300)]}, w=1.15, rm=-20, pl=-20, hl=-25, au={"撃って": -1.5}, **vk(2600, 3)),
        "wl": d(lv=-21, eq=[H(85), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=-.88, rm=-23, pl=-25, hl=-28, **vk(2500, 4)), "wr": d(lv=-20, eq=[H(85), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=.88, rm=-23, pl=-25, hl=-28, **vk(2500, 4)),
        "tw": d(lv=-17.5, eq=[H(90), ("pk", 280, -1.5, 1), ("pk", 1700, 1.5, .8), ("hs", 7000, -1)], w=.9, pm=[(0, -.08)] + OUT(-.75, -.08, -.3), rm=-19, pl=-15, hl=-15, au={"背中あわせ": -3, "撃って": -2, "十歩": -3.5}, **vk(2300, 2)), "tb": d(lv=-19.5, eq=[H(90), ("pk", 280, -1.5, 1), ("pk", 1700, 1.5, .8), ("hs", 7000, -1)], w=.9, pm=[(0, .08)] + OUT(.75, .08), rm=-19, pl=-16, hl=-16, au={"十歩": -3.5}),
        "ny": d(lv=-18, eq=[H(90), ("pk", 260, -2, 1), ("hs", 7000, 1)], pan=.38, w=1.05, rm=-18, pl=-17, hl=-19, **vk(2300, 2)), "sl": d(lv=-24, eq=[H(200), ("hs", 6000, -2)], pan=-.45, w=.9, rm=-24, pl=-13, hl=-11), "cl": d(lv=-21, eq=[H(70), ("hs", 6000, -2)], w=1.1, pl=-17, hl=-14), "hb": d(lv=-24, eq=[H(34)], rm=-28), "wd": d(lv=-29, eq=[H(160)], w=1.3, hl=-18, pt=[(0, 6), (24, 0), (AT["カチッ"] * 4 + 3.2, -40), (AT["カチッ"] * 4 + 5.5, 2), (AT["空の銃"] * 4 + 2, 5), (AT["空の銃"] * 4 + 8, 2)]),
        "bl": d(lv=-20, eq=[H(40)], pm=[(0, -.9), (7, -.12)] + OUT(-.92, -.12), rm=-17, pl=-24, hl=-24), "br": d(lv=-20, eq=[H(40)], pm=[(0, .9), (7, .12)] + OUT(.92, .12), rm=-17, pl=-24, hl=-24), "hl": d(lv=-19, pan=-.62, rm=-26), "hr": d(lv=-19, pan=.62, rm=-26), "_verbduck": dict(pl=1.0, hl=1.0, rm=.5)} | ({} if vocal else {"mel": d(lv=-18)})
VOX = dict(vx=VX, main="voc", duo=[("vb", [(0, -.5), (AT["撃って"] * 4 + 3.9, -.5), (AT["撃って"] * 4 + 4, -2.5), (AT["撃って"] * 4 + 31.9, -2.5), (AT["撃って"] * 4 + 32, -.5), (AT["撃って"] * 4 + 47.9, -.5), (AT["撃って"] * 4 + 48, -2.5), (A10 - 1, -2.5), (A10, -2.5), (Z10 - 6, -6.5), (END_, -6.5)], .32, .05), ("dbl1", -13.5, -.85, .2), ("dbl2", -13.5, .85, .2)], hold=2.0, bright=0, air=-20, target={"*": 2.4, "背中あわせ": 2.8, "むこうの声": 2.8, "撃って": 1.9, "十歩": 1.6, "空の銃": 4.0}, plate={"*": -19, "撃って": -20, "十歩": -17, "空の銃": -15}, hall={"*": -25, "撃って": -27, "十歩": -20, "空の銃": -18},
           pm={"voc": [(0, 0), (AT["撃って"] * 4 - .6, 0), (AT["撃って"] * 4 - .1, -.22), (FIN("撃って") - 14, -.22), (FIN("撃って") - 12, -.12), (A10, -.10), (Z10 - 4, -.62), (END_, -.45)], "vb": [(0, .32), (AT["撃って"] * 4, .32), (FIN("撃って") - 14, .3), (FIN("撃って") - 12, .2), (A10, .10), (Z10 - 4, .66), (END_, .66)]})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
