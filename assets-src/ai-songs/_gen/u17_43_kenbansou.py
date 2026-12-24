#!/usr/bin/env python3
# U17-43「鍵盤荘、空室あり」（仮）— ボカロ・重音テト（2026-12-24）
# 人間「窓口みたいな曲調で明るくキーボードも混ぜようか」→ 曲を決める表を見せて、そのまま作った（新しい曲。「夜明けの窓口」は変えていない）
#
# 物語: 空き部屋ばかりのアパートの管理人さん。毎朝、名前のない札に「おはよう」と言って歩く。春、夏、秋と住む人が1人ずつふえて、
#   鍵の束は軽くなっていく。冬、最後の1本の鍵と、だれのものでもない部屋。そこへノックが3つ。「どうぞ」→ ひとり・ふたり・さんにん・「あなた」。
#   次の朝の廊下には、靴の音が四人分。（題名の「鍵盤荘」＝白いドアと黒いドアがならぶ家。題名の言葉は、歌詞に入れない）
# 形: 階を上がる。1階 変ホ長調 → 2階 嬰ヘ長調 → 3階 イ長調 → 4階 ハ長調 → 次の朝 変ホ長調（3半音ずつ上がって、ひと回りして帰ってくる。
#   4階は、キーボードの白い鍵盤だけ＝まだ何も書いていない白い札）
#   合図8 春12 サビ1 8 階段1 8 サビ2 16 夏8 階段2 8 サビ3 8 連弾12 冬8 空き部屋9 ラスサビ24 朝8 おわり4 ＝141小節（約4分11秒）
#   くじ（tools/vt3/form_dice.py 種4378 --skeleton）の「最後のサビの旋律を、別の楽器で先に聞かせる」で始まり、「全員で1打して止まる」で終わる。
#   途中の骨組みは、お話（階を上がる）に合わせて並べかえた
# この曲だけのもの:
#   ① サビの合図「ひとり・ふたり・さんにん・（空き）」。階が上がるたびに1人ずつふえ、いつも4つめが空いている。最後のサビで「あなた」が入る。
#      空いている所には、跳ぶシンセが1オクターブずつ上へ跳ねかえる（だれもいない階段のこだま）。人がふえるほど、こだまは短くなる
#   ② 階と階の間は「同じ1つの音」でつなぐ: 前の階の5度の音（ラ）を、歌とキーボードがのばしたまま、下の和音だけが動いて、次の階の3度の音になる。
#      和音は ♭VI maj7 → ♭VII 6 → 次の階の I。調べたこと: 共通の音でつなぐ転調では、その音だけを残してから新しい調へ入る。
#      日本のアニメソングには、サビで3半音上がり、♭VI・♭VII で準備する作りが多い（Music Theory Online 32.1 の論文）
#   ③ 階の数だけ、キーボードの音が重なる: 1階は1音ずつ → 2階は2音 → 3階は3音の和音 → 4階は両手の厚い和音
# 旋律の芯（くじ）: 1拍めを休んで、2拍めの裏から細かく入る（サビの答えの句・Aメロ）。崩し（くじ）: 旋律は1つの音に居すわり、下の和音だけが動く（階段）・
#   同じ句の最後だけ答えを変える（合図の「あなた」）・分散和音で一気にかけ上がる（階段1の「あかりが ともる」・連弾の終わり）
# 窓口と同じ所: 跳ぶシンセ kfbPulseGlide・ソウの鍵盤・しっぽのベース・電子ドラム・曲1の弾き方（song1_expr）・低く話すAメロ・4度で跳ぶサビ
# 窓口と変える所: テンポ135・ずっと長調・キーボード（録音のピアノ＋ガラスの電子ピアノ）が主役の1人・合図の小節は全員が止まる
# 跳ぶシンセの形も新しい: 「同じ名前の2音」（1オクターブ離れた2つの16分）の組を 3・3・4・3・3 に置く
# 使わないもの: 上がる音（キュイーン）・クラップ・歌の旋律をなぞるリード・オーケストラの楽器・裏拍のオープンハイハット
# 声: キュート（1曲通して1種類）。歌詞に「っ」「ー」は使わない
# 結果（2026-12-24・自動の採点と測定。耳では確かめていない）: 点 歌入り 8.31・伴奏だけ 8.33（場面ごとは 8.09〜8.47。いちばん低いのは空き部屋）。
#   雑音・音割れ 0。音程のずれ 60セントより大きい音 0 / 350。似た曲の目安をこえる曲なし（旋律 3.7%・リズム 18.6%・ベース 14.3% まで）。
#   歌 − 伴奏は、どの場面も −2〜−3dB（空き部屋だけ 0dB）。音声認識で歌詞を聞き取れた割合は 41%（元の「夜明けの窓口」24%・別バージョン 33%。数字は目安）
# 使い方:
#   python3 assets-src/ai-songs/_gen/u17_43_kenbansou.py 出力.json            … 歌入り（VB_VOCAL=0 で伴奏だけ）
#   （伴奏だけの版は、歌入りのステムから歌を抜いて、VB_VOCAL=0 で描いた「歌のかわりのガラスの電子ピアノ」だけを足す）
#   （そのとき、歌のかわりの音は、空き部屋で +1dB・ラスサビの最後の1音で +5dB。春 +1dB・階段2の5〜6小節め +2dB・冬の5〜8小節め +1.5dB も持ち上げる。歌がないぶん、急に小さく聞こえるため）
#   python3 assets-src/ai-songs/_gen/u17_43_kenbansou.py --after 曲.stems.json … 書き出したステムに、場面ごとの音量（MIX）と音色（EQ）をかける（ミックスダウンの前に1回だけ）
import sys, os, json, zlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
import song1_expr as SX
SX.QUAL[:0] = [("maj7#11", [0, 4, 11, 6, 2]), ("m11", [0, 3, 7, 10, 2, 5])]             # maj7#11 は5度を抜く（#11 と半音でぶつかるため）
from song1_expr import Song1, chord as pc_chord

BPM = 135; BEATS = 4; VOCAL = os.environ.get("VB_VOCAL", "1") == "1"
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)
def TR(name, tr):
    if not tr: return name
    def f(x):
        r = x[:2] if len(x) > 1 and x[1] == "#" else x[:1]; return NAMES[(NAMES.index(r) + tr) % 12] + x[len(r):]
    a = name.split("/"); return f(a[0]) + ("/" + f(a[1]) if len(a) > 1 else "")

# ================= 場面と和音 =================（全部ニ長調で書いて、T0 と階の数だけ上げる。「*」＝次の階の調から借りた和音）
T0 = int(os.environ.get("T0", "1"))                                                  # 曲全体の高さ（ニ長調からの半音）。0・1・2 で歌だけを描いてくらべた（声の点数はほぼ同じ）→ 4階がハ長調（白い鍵盤だけ＝何も書いていない白い札）になる 1
F1, F2, F3, F4 = T0, T0 + 3, T0 + 6, T0 + 9                                          # 1階〜4階（3半音ずつ上がる）
CH16 = ["D", "Gmaj9", "A6", "Bm9", "D/F#", "Gadd9", "Cmaj7#11", "A7sus4", "Bm7", "Em9", "A7sus4", "Dmaj9", "Gmaj9", "Gm6", "D/A", "A7sus4"]
CHS = [("合図", "intro", F1, ["D", "Gmaj9", "Bm7", "A6", "D/F#", "Gmaj9", "Cmaj7#11", "A7sus4"]),
       ("春", "verse", F1, ["Dadd9", "Dadd9", "Cmaj9", "Cmaj9", "Gmaj9", "Gmaj9", "D/F#", "A7sus4", "Bm7", "Cmaj9", "Gmaj9", "A7sus4"]),
       ("サビ1", "chorus", F1, CH16[:8]),
       ("階段1", "pre", F1, ["Em11", "F#m7", "Gmaj9", "D/A", "A#maj7*", "A#maj7*", "C6*", "C6*"]),
       ("サビ2", "chorus", F2, CH16),
       ("夏", "verse", F2, ["Dadd9", "D#maj7*", "F#m7", "Aadd9", "Bm7", "E9*", "Gmaj9", "A7sus4"]),
       ("階段2", "pre", F2, ["Gmaj9", "F#m7", "Em11", "Bm7", "A#maj7*", "A#maj7*", "C6*", "C6*"]),
       ("サビ3", "bridge", F3, ["Dmaj9", "Gmaj9", "F#m7", "Bm7", "Gmaj9", "Gm6", "D/F#", "A7sus4"]),
       ("連弾", "solo", F3, ["Gmaj9", "A6", "F#m7", "Bm9", "Em9", "F#m7", "Gmaj9", "A7sus4", "Gmaj9", "A6", "Bm9", "D/F#"]),
       ("冬", "verse", F3, ["Gmaj9", "D/F#", "Em9", "Bm9", "Gmaj9", "A7sus4", "A#maj7*", "C6*"]),
       ("空き部屋", "bridge", F4, ["Dsus2", "Dsus2", "Bm7", "Gmaj9", "D/F#", "Em9", "Gmaj9", "A7sus4", "A7sus4"]),
       ("ラスサビ", "chorus", F4, CH16 + ["Gmaj9", "A6", "F#m7", "Bm9", "Em9", "A7sus4", "A#maj7*", "C6*"]),
       ("朝", "verse", F1, ["Dadd9", "Dadd9", "Cmaj9", "Cmaj9", "Gmaj9", "D/F#", "Em9", "A7sus4"]),
       ("おわり", "outro", F1, ["Gmaj9", "Gmaj9", "Dadd9", "Dadd9"])]
SC = [(n_, len(c_), k_) for n_, k_, _, c_ in CHS]
B0 = {}; TOTAL = 0; CN = []; TRB = []; KEYB = []
DMAJ = [1, 2, 4, 6, 7, 9, 11]
def keyof(c, tr):
    base = c.replace("*", "")
    if base == "D#maj7": ks = [2, 3, 5, 7, 8, 10, 0]                                  # となりの半音上の和音（夏の「ぶつかる」）
    elif base == "E9": ks = [2, 4, 6, 8, 9, 11, 1]                                    # イ長調から借りた和音
    elif c.endswith("*"): ks = [(p + 3) % 12 for p in DMAJ]                           # 次の階の調
    elif base == "Gm6": ks = [1, 2, 4, 7, 9, 10, 0]
    elif base == "Cmaj7#11" or base == "Cmaj9": ks = [0, 2, 4, 6, 7, 9, 11]
    else: ks = DMAJ
    return [(p + tr) % 12 for p in ks]
for n_, k_, tr_, c_ in CHS:
    B0[n_] = TOTAL; TOTAL += len(c_); CN += [TR(x.replace("*", ""), tr_) for x in c_]; TRB += [tr_] * len(c_); KEYB += [keyof(x, tr_) for x in c_]
assert TOTAL == 141, TOTAL
LEN = {n_: L_ for n_, L_, _ in SC}
PC = [pc_chord(c) for c in CN]                                                       # (根音, 和音の音, ベース)
def where(b):
    for n_, L_, k_ in SC:
        if B0[n_] <= b < B0[n_] + L_: return n_, b - B0[n_], L_, k_

# ================= 音を置く道具 =================
ROLES = {}
def ev(role, t, L, p, v, mk=""): ROLES.setdefault(role, []).append((round(t, 4), L, int(p), int(max(30, min(120, v))), mk))
def jit(t, p, n):
    """強さの小さなゆらぎ（-n〜+n）。拍と高さで決まる（ほかの所を書き直しても、この音の強さは変わらない）"""
    return zlib.crc32(f"{t:.3f}/{p}".encode()) % (2 * n + 1) - n
S1 = Song1()
def s1(b, hand, role, src, vs=1.0, lo=None, hi=None, chord=None, pick=None):
    """曲1の src 小節の弾き方（リズム・強さ・和音の中の役わり）を、その小節の和音に当てはめて置く。pick: 使う拍の条件"""
    for t, L, p, v in S1.part(hand, src, chord or CN[b], KEYB[b], b * BEATS, vel_scale=vs, lo=lo, hi=hi):
        if pick is None or pick(t - b * BEATS): ev(role, t, L, p, v)
GRID = {}
def dr(b, k="", s="", h="", c="", t=""):
    """ドラムの1小節（16マス）。k キック・s スネア・h ハット・c クラッシュ・t タム（1 高い 〜 4 低い）。ハットの 3・7・11・15 マスは、この音源では開いた音になるので使わない"""
    for inst, pat in (("kick", k), ("snare", s), ("hihat", h), ("crash", c), ("tom", t)):
        if not pat: continue
        assert len(pat) == 16, (inst, b, pat, len(pat)); g = GRID.setdefault(inst, {})
        for i, ch in enumerate(pat):
            if ch != ".":
                assert not (inst == "hihat" and i % 4 == 3), ("ハットの位置", b, pat); g[b * 16 + i] = ch
def cells(s, b=None):
    cs = s.split(); assert len(cs) == 16, (b, len(cs), s); out = []; i = 0
    while i < 16:
        if cs[i] in ".-": i += 1; continue
        L = 1
        while i + L < 16 and cs[i + L] == "-": L += 1
        out.append((i, L, cs[i].split("+"))); i += L
    return out
def jump(b, s, tr=None, v=0, head=(0, 3, 6, 10, 13), gain=1.0, role="jump"):
    """跳ぶシンセ（1本で弾く。「+」の2つめからは重ねの役へ）。head: 強く打つマス。大きく跳び上がる所は少し強く"""
    tr = TRB[b] if tr is None else tr; prev = None
    for i, L, ns in cells(s, b):
        ps = [N(x) + tr for x in ns]; p = ps[0]; t = b * 4 + i * 0.25
        a = (106 if i in head else 78) + (6 if i == 0 else 0) + (6 if prev is not None and p - prev >= 8 else 0) + jit(t, p, 5) + v
        ev(role, t, L * 0.25, p, a * gain, ">" if L >= 3 else "")
        for q in ps[1:]: ev(role + "2", t, L * 0.25, q, (a - 14) * gain, ">" if L >= 3 else "")
        prev = p

# ---- キーボード: ピアノの右手 pR・左手 pL と、ガラスの電子ピアノ gR（右手に重ねる） ----
GL = [0.92]                                                                          # ガラスの強さ（ピアノに対して）。場面で変える
def kR(t, L, ps, v, mk="", roll=0.0, g=None):
    """右手: 和音は下から上へ roll 拍ずつずらす。いちばん上の音を少し強く"""
    ps = sorted(ps); g = GL[0] if g is None else g
    for i, p in enumerate(ps):
        w = v + (6 if i == len(ps) - 1 else -3 if len(ps) > 1 else 0) + jit(t, p, 3)
        ev("pR", t + roll * i, L - roll * i, p, w, mk)
        if g > 0: ev("gR", t + roll * i, L - roll * i, p, w * g, mk)
def kL(t, L, ps, v, mk=""):
    for p in ps: ev("pL", t, L, p, v + jit(t, p, 3), mk)
# 和音の種類ごとに、右手（RH）とのばす和音（PADS）で使ってよい音（根音からの半音）。長7度の下に根音、9度の下に短3度のような「半音＋1オクターブ」の重なりを避ける
RH = {"maj9": (4, 7, 11, 2), "maj7": (4, 7, 11, 2), "maj7#11": (4, 11, 6, 2), "m9": (3, 7, 10, 2), "m11": (3, 7, 10, 5), "m7": (0, 3, 7, 10), "9": (4, 7, 10, 2), "add9": (0, 4, 7, 2), "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9), "7sus4": (0, 5, 7, 10), "sus2": (0, 2, 7), "": (0, 4, 7, 2)}
PADS = {"maj9": (4, 7, 2), "maj7": (4, 7, 2), "maj7#11": (4, 2, 11), "m9": (0, 7, 10), "m11": (0, 7, 10), "m7": (3, 7, 10), "9": (4, 10, 2), "add9": (4, 7, 2), "6": (0, 4, 7), "m6": (0, 3, 9), "7sus4": (0, 5, 7), "sus2": (0, 2, 7), "": (0, 4, 7)}
def qual(b): c = CN[b].split("/")[0]; return c[2:] if len(c) > 1 and c[1] == "#" else c[1:]
def allow(b, table): r = PC[b][0]; return sorted({(r + x) % 12 for x in table[qual(b)]})
_kv = {}
def kv(b, n, lo=57, hi=79, top=None, mem=None, move=True, table=None):
    """右手の和音を選ぶ（n 声）。前の和音から近い所へ動く。3度（sus は4度）を必ず入れ、ベースが弾く根音はなるべくはぶく"""
    r = PC[b][0]; pcs = allow(b, table or RH); mem = mem or n
    third = next((x for x in (4, 3, 5, 2) if (r + x) % 12 in pcs), 4)                 # 3度 → sus4 → sus2
    must = {(r + third) % 12} & set(pcs) or set(pcs); ps = [p for p in range(lo, hi + 1) if p % 12 in pcs]; best = None; pv = _kv.get(mem)
    for c in itertools.combinations(ps, n):
        if top is not None and c[-1] != top: continue
        s = {p % 12 for p in c}
        if len(s) < min(n, len(pcs)) or (n >= 2 and not must & s): continue
        gaps = [y - x for x, y in zip(c, c[1:])]
        if gaps and (min(gaps) < (3 if n == 2 else 2) or max(gaps) > 9): continue
        if n == 2 and gaps[0] == 6: continue
        if any((y - x) % 12 == 1 for x, y in itertools.combinations(c, 2)): continue      # 半音・半音＋1オクターブの重なりは使わない
        cost = sum(abs(x - y) for x, y in zip(c, pv)) if move and pv and len(pv) == n else abs(sum(c) / n - (lo + hi) / 2) * 2
        cost += 0.35 * abs(sum(c) / n - (lo + hi) / 2) + 3 * sum(1 for g in gaps if g == 2) + (2.5 if len(pcs) > n and r in s else 0)
        if move and pv and len(pv) == n and tuple(c) == tuple(pv): cost += 1.0           # まったく同じ和音が続きすぎないように
        if best is None or cost < best[0]: best = (cost, c)
    assert best, (b, CN[b], n, top); _kv[mem] = best[1]; return list(best[1])
def revoice(b, base, step, lo, hi):
    """いちばん上の音を、和音の音の階段で step 段動かし、下の音は近い所で支え直す（同じ和音を同じ形で打ち続けない）"""
    n = len(base); pcs = allow(b, RH); lad = [p for p in range(lo - 1, hi + 6) if p % 12 in pcs]; i = min(range(len(lad)), key=lambda k: abs(lad[k] - base[-1]))
    top = lad[max(n - 1, min(len(lad) - 1, i + step))]
    if n == 1: return [top]
    r = PC[b][0]; third = next((x for x in (4, 3, 5, 2) if (r + x) % 12 in pcs), 4); best = None
    for c in itertools.combinations([p for p in lad if top - 19 <= p < top], n - 1):
        full_ = c + (top,); gaps = [y - x for x, y in zip(full_, full_[1:])]
        if min(gaps) < (3 if n == 2 else 2) or max(gaps) > 9 or (n == 2 and gaps[0] == 6) or any((y - x) % 12 == 1 for x, y in itertools.combinations(full_, 2)) or len({p % 12 for p in full_}) < min(n, len(pcs)): continue
        cost = sum(abs(x - y) for x, y in zip(c, base)) + (0 if any(p % 12 == (r + third) % 12 for p in full_) else 4)
        if best is None or cost < best[0]: best = (cost, full_)
    return list(best[1]) if best else base
def comp(b, pat, n, v=84, lo=57, hi=79, top=None, mk="", roll=0.0, g=None, mem=None, line=(0,)):
    """右手の伴奏の型（16マス）。X 強く・x ふつう・o 小さく短い合いの手（いちばん下の1音）・- のばす・. 休む。N/n＝次の小節の和音を先に弾く（食い）。
    line: 打つごとの、いちばん上の音の動き（和音の音の階段で何段上か下か）。伴奏の上に、小さな旋律ができる"""
    assert len(pat) == 16, (b, pat, len(pat)); here = kv(b, n, lo, hi, top, mem); nxt = None; i = 0; h = 0
    while i < 16:
        ch = pat[i]
        if ch in ".-": i += 1; continue
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        t = b * 4 + i * 0.25
        if ch == "o": kR(t, 0.16, [here[0]], v - 26 - (0 if i % 2 == 0 else 3), "'", g=g); i += L; continue
        if ch in "Nn":
            if nxt is None: nxt = kv(b + 1, n, lo, hi, None, mem)
            ps = nxt
        else: ps = revoice(b, here, line[h % len(line)], lo, hi) if line[h % len(line)] else here
        w = {"X": 14, "N": 14, "x": 0, "n": 0}[ch] + v + (4 if i == 0 else 0) - (0 if i % 2 == 0 else 3); h += 1
        kR(t, L * 0.25 - (0.03 if L > 1 else 0.06), ps, w, mk if L >= 6 else "'" if L == 1 else "", roll if L >= 4 else 0, g); i += L
def left(b, pat, v=78, lo=43, oct_=False):
    """左手の型（16マス）。R/r 根音（強い・ふつう）・8 1オクターブ上・5 5度上・t 10度上・a 次の根音へ近づく音（調の音）・c 半音で近づく音・- のばす"""
    assert len(pat) == 16, (b, pat, len(pat)); r, pcs, bs = PC[b]; root = lo + ((bs - lo) % 12); i = 0; k = KEYB[b]
    fifth = next((x for x in (7, 8, 6, 5) if (bs + x) % 12 in pcs), 7); tenth = next((x for x in (16, 15, 17, 14) if (bs + x) % 12 in pcs), 12)
    nb = min(b + 1, TOTAL - 1); nr = lo + ((PC[nb][2] - lo) % 12); nr += 12 if nr < root - 6 else -12 if nr > root + 6 and nr - 12 >= lo - 5 else 0
    while i < 16:
        ch = pat[i]
        if ch in ".-": i += 1; continue
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        if ch == "a": p = next((q for q in ([nr - 1, nr - 2] if nr >= root else [nr + 1, nr + 2]) if q % 12 in k), root)
        elif ch == "c": p = nr - 1 if nr >= root else nr + 1
        else: p = root + {"R": 0, "r": 0, "8": 12, "5": fifth, "t": tenth}[ch]
        kL(b * 4 + i * 0.25, L * 0.25 - 0.03, [p] + ([p + 12] if oct_ and ch in "Rr" else []), v + (12 if ch == "R" else 0) + (3 if i % 4 == 0 else 0), ">" if L >= 8 else ""); i += L
def lick(b, s, v=88, tr=None, g=None, mk=""):
    """右手の書いた句（16マス・「+」で重ねる）"""
    tr = TRB[b] if tr is None else tr; prev = None
    for i, L, ns in cells(s, b):
        ps = [N(x) + tr for x in ns]; w = v + (12, -8, 2, -10)[i % 4] + (5 if prev is not None and max(ps) - prev >= 5 else 0)
        kR(b * 4 + i * 0.25, L * 0.25 - (0.0 if L == 1 else 0.03), ps, w, mk if mk else ">" if L >= 4 else "", g=g); prev = max(ps)
# ---- ソウの鍵盤（のばす和音） ----
def pad(b, v=54, L=4.0, t=0.0, mk="", n=3, lo=55, hi=74, role="keys", up=0):
    for p in kv(b, n, lo, hi, mem=role, table=PADS): ev(role, b * 4 + t, L, p + up, v, mk)
def root(b, lo=28): return lo + ((PC[b][2] - lo) % 12)
def bs(b, pat, v=92, lo=28, role="bass"):
    """ベースの型（16マス）。R/r 根音・8 オクターブ上・5 5度・a 次の根音へ近づく音"""
    assert len(pat) == 16, (b, pat, len(pat)); r = root(b, lo); nb = min(b + 1, TOTAL - 1); nr = root(nb, lo); i = 0; k = KEYB[b]; pcs = PC[b][1]
    f5 = next((x for x in (7, 8, 6, 5) if (PC[b][2] + x) % 12 in pcs), 7); f5 = f5 if r + f5 <= 45 else f5 - 12 if r + f5 - 12 >= 26 else f5
    while i < 16:
        ch = pat[i]
        if ch in ".-": i += 1; continue
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        if ch == "a": p = next((q for q in ([nr - 1, nr - 2] if nr > r else [nr + 1, nr + 2]) if q % 12 in k), r)
        elif ch == "c": p = nr - 1 if nr > r else nr + 1
        else: p = r + {"R": 0, "r": 0, "8": 12, "5": f5}[ch]
        ev(role, b * 4 + i * 0.25, L * 0.25 - (0.04 if L < 6 else 0), p, v + (14 if ch == "R" else 0) + (4 if i == 0 else 0) + jit(b * 4 + i * 0.25, p, 3), ">" if L >= 10 else ""); i += L

# ---- サビの合図: ひとり・ふたり・さんにん・（空き／あなた） ----
STEP = ["A4", "D5", "F#5", "A5"]                                                     # 1つずつ積み上がる音（5度・根音・3度・1オクターブ上の5度）
WORD = [(0, 0.25, -8), (0.25, 0.25, -14), (0.5, 0.42, 4)]                              # 「ひ・と・り」の弾き方（16分・16分・8分）
WORD4 = [(0, 0.24, -4), (0.25, 0.24, -14), (0.5, 0.24, -2), (0.75, 0.24, -12)]          # 「さ・ん・に・ん」
def call(b, k, tr, v=92, g=None, only=None, bass=True, low=False, v2=6):
    """k 人ぶんの合図をキーボードで（拍ごとに1音ずつ重なる）。tr: 高さ。bass: 拍の頭でベースも打つ"""
    ps = [N(x) + tr for x in STEP]
    for i in range(k):
        for t, L, dv in (WORD4 if i == 2 else WORD):
            kR(b * 4 + i + t, L, ps[:i + 1], v + dv + i * v2, "'" if L < 0.3 else "", g=g)
            if low: kR(b * 4 + i + t, L, [p - 12 for p in ps[:i + 1]], v + dv + i * v2 - 6, "'" if L < 0.3 else "", g=0)
        if bass: ev("bass", b * 4 + i, 0.42, root(b), 104 + i * 3)
def echo(b, k, tr, v=80, step=-13):
    """空いている拍に、跳ぶシンセが1オクターブずつ上へ跳ねかえる（だれもいない階段のこだま）"""
    ps = [N(x) + tr for x in STEP[:k]]
    for j in range(4 - k):
        for t, L, dv in WORD:
            for q, p in enumerate(reversed(ps)): ev("jump" if q == 0 else "jump2", b * 4 + k + j + t, L if L < 0.3 else 0.4, p + 12 * j, v + dv * 0.7 + j * step - (6 if q else 0))
def full(b, tr, v=96, last=1.4):
    """4人そろった合図の、跳ぶシンセ。同じ名前の音を1オクターブで跳ばす"""
    ps = [N(x) + tr for x in STEP]
    for i, p in enumerate(ps):
        hi = p + 12 if p + 12 <= N("A#6") else p
        for t, L, q, dv in (((0, 0.25, hi, 4), (0.25, 0.25, hi - 12, -10), (0.5, 0.25, hi, -2), (0.75, 0.25, hi - 12, -12)) if i == 2 else ((0, 0.25, hi, 4), (0.25, 0.25, hi - 12, -10), (0.5, 0.45, hi, 6))):
            ev("jump", b * 4 + i + t, L, q, v + dv + i * 2)
            if i: ev("jump2", b * 4 + i + t, L, q - (ps[i] - ps[i - 1]), v + dv - 14)

SRC = (13, 14, 15, 16, 17, 18, 19, 20)
U1, U2, U3, U4 = F1, F2, F3, F4 - 12                                                 # 書いた句を弾く高さ（4階は1オクターブ下げて、歌と同じ高さに）
# ================= 伴奏 =================
# ---------- 合図: 4人そろった合図（結末を先に、歌なしで聞かせる）。1・3・5・7小節めが合図、2・4・6・8小節めは「同じ名前の2音」の跳ぶシンセ ----------
b = B0["合図"]
A_J = {1: "D5 D6+B5 . B4 B5 . F#5 F#6+B5 . . A4 A5 . D6 B5 .",
       3: "E5 E6+A5 . C#5 C#6 . A4 A5+E5 . . F#5 F#6 . E6 C#6 .",
       5: "B4 B5+G5 . D5 D6 . G4 G5+B4 . . B5 B4 . D6 F#5 A5",
       7: "A4 A5+E5 . D5 D6 . E5 E6+B5 - - . . . . . ."}
A_C = {1: ("X-oX-oX-oX-oX-x-", (0, 1, 2, 1, 0, -1)), 3: ("X-oX-oX-oX-ox-N-", (0, -1, 1, 0, 2)), 5: ("X-x-ox-X-ox-X-x-", (2, 1, 0, 1, 0, 1, 2)), 7: ("X--X--X-----....", (0, 1, 2))}
GL[0] = 0.9
for i in range(8):
    x = b + i
    if i % 2 == 0:
        call(x, 4, U1, 90, low=True); full(x, U1, 94); left(x, "R---R---R---R---", 82, oct_=False)
        dr(x, k="X...X...X...X...", s="....X.......X...", h="xxX.xxX.xxX.xxX.", c="X..............." if i in (0, 4) else "")
    else:
        jump(x, A_J[i], v=2); comp(x, A_C[i][0], 4, 80, 59, 78, line=A_C[i][1]); pad(x, 54, 3.5 if i < 7 else 2.0, mk=">")
        left(x, ("R-----8-R---5-a-", "R-----8-R---5-a-", "R---8---R-5-8---", "R--R--R---------")[i // 2], 78)
        if i < 7: s1(x, "B", "bass", SRC[i], 1.0, lo=28, hi=47); dr(x, k="X...X...X...X.x.", s=("....X.......X..o", "....X..o....X...", "....X.......X.o.")[i // 2], h="x.X.x.X.x.X.x.X.")
        else: bs(x, "R--R--R---------", 96); dr(x, k="X..X..X.........", s="X..X..X.........", h="........x.......")
# ---------- 春（1階）: 自分の足音だけの廊下。キーボードは片手で1音ずつ。足音＝やわらかい4つ打ち。4小節ごとに、左手の刻みと、うすい和音が増える ----------
b = B0["春"]
ONE = ["D3 - - - . . A3 - - - E4 - . . F#4 -", "A3 - - - - - D4 - E4 - - - A4 - F#5 -", "C3 - - - . . G3 - - - D4 - . . E4 -", "B3 - - - - - E4 - G4 - - - D5 - B4 -",
       "G2 - - - . . D3 - - - A3 - . . B3 -", "D4 - - - F#4 - - - B4 - . A5 - . D6 -", "F#2 - - - . . D3 - - - A3 - D4 - - -", "A2 - - - E3 - - - G3 - D4 - E4 - A4 -",
       "B2 - - F#3 - - A3 - - D4 - - F#4 - A3 -", "C3 - - G3 - - B3 - - D4 - - E4 - G4 -", "G2 - - D3 - - F#3 - - A3 - - B3 - D4 -", "A2 - - E3 - - G3 - - D4 - - E5 - . ."]
for i in range(12):
    x = b + i; part = i // 4
    for k, L, ns in cells(ONE[i], x): ev("pL" if N(ns[0]) + U1 < 60 else "pR", x * 4 + k * 0.25, L * 0.25 + (0.25 if L >= 3 else 0.1), N(ns[0]) + U1, 84 + (8 if k == 0 else 0) + jit(x * 4 + k * 0.25, N(ns[0]), 4), ">" if L >= 4 else "")
    bs(x, ("R---------r---5-", "R---------5---r-", "R-----r---5-r-a-")[part] if i < 11 else "R-----r-5-......", 84 + part * 3)
    if part >= 1 and i < 11: s1(x, "L", "left", (5, 6, 7, 8, 9, 10, 11)[i - 4], 0.8 + part * 0.04, lo=38, hi=62)
    if part == 2: pad(x, 44 + (i - 8) * 4, 4.0 if i < 11 else 2.5, mk="<" if i == 8 else "")
    dr(x, k="x...x...x...x..." if i < 11 else "x...x...x.......", h=("", "..x...x...x...x.", "x.x.x.x.x.x.x.x.")[part] if i < 11 else "x.x.x.x.........", s="" if part == 0 else "............x..." if part == 1 else "....x..o....x..." if i < 11 else "....x...x.......")
jump(b + 3, ". . . . . . . . E5 E6 . . B4 B5 . .", v=-24); jump(b + 7, ". . . . . . . . . A4 A5 . D5 D6 . .", v=-22)
ev("fx", (b + 5) * 4 + 1.5, 1.0, N("D4"), 92)                                          # 鍵の束が「ちりん」（この歌詞の所だけ）
# ---------- サビ1（1階）: 「ひとり」。空いた3拍に、こだまが3つ跳ねる。答えの句は、1音ずつのキーボードと、裏で弾むベース ----------
b = B0["サビ1"]
S1K = {1: "D4 - - B3 - - D4 - - F#4 - - A4 - D4 -", 2: "C#4 - - E4 - - A4 - F#4 - - C#5 - - A4 -", 3: "F#5 - - D5 - B4 - - A4 - . F#5 - A5 . B5",
       5: "D4 - - B3 - - D4 - - G4 - - A4 - B4 -", 6: "B3 - - E4 - - G4 - F#4 - - B4 - - G4 -", 7: "E5 - - D5 - B4 - - A4 - - - . . . ."}
for i in range(8):
    x = b + i
    if i % 4 == 0:
        call(x, 1, U1 - 12, 100, g=0, bass=False); ev("gR", x * 4 + 0.5, 0.45, N("A4") + U1, 70); ev("bass", x * 4, 0.9, root(x), 104, ">"); echo(x, 1, U1, 84)
        dr(x, k="X...............", h="....o.x.o.x.o.x.", c="X..............." if i == 0 else "")
    else:
        lick(x, S1K[i], 80, tr=U1 + (12 if i in (1, 2, 5, 6) else 0), g=0.6); kL(x * 4, 1.4, [43 + ((PC[x][2] - 43) % 12)], 82); kL(x * 4 + 2, 1.4, [43 + ((PC[x][2] - 43) % 12)], 72)
        bs(x, "..R-..r-..R-..8-" if i not in (3, 7) else "..R-..r-..8-r-a-", 92)
        pad(x, 48 + i, 4.0 if i != 7 else 3.0, mk="<" if i in (1, 5) else ">" if i in (3, 7) else "")
        dr(x, k="X...X...X...X...", s="....x.......x..." if i != 7 else "....x.......x.o.", h="x.X.x.X.x.X.x.X.")
jump(b + 3, ". . . . . . . . . . D5 D6 . B4 B5 .", v=-18)
# ---------- 階段1（1階→2階）: 歌とキーボードは「ラ」に居すわり、ベースが1段ずつ上がる（E F# G A B♭ C → F）。5小節めで、次の階の光がさす ----------
b = B0["階段1"]
for i in range(8):
    x = b + i; t0 = x * 4
    if i < 4:
        for q in range(8):
            ps = [N("A5") + U1] if i < 2 else [N(("F#5", "D5")[i - 2]) + U1, N("A5") + U1]              # 右手はずっと A5（歌の1オクターブ上）。3小節めから2音に
            kR(t0 + q * 0.5, 0.4 if q % 3 else 0.48, ps, 72 + i * 4 + (16 if q in (0, 3, 6) else 0), "'" if q not in (0, 3, 6) else "")
        left(x, "R---r-5-R---r-c-", 76 + i * 3, lo=40); bs(x, "R---r---R---r-c-", 90 + i * 3)
        dr(x, k="X...x...X...x...", s=("", "............o...", "....o.......x...", "....x.......x.oo")[i], h=("x...x...x...x...", "x.o.x.o.x.o.x.o.", "x.x.x.x.x.x.x.x.", "x.X.x.X.x.X.x...")[i])
    elif i < 6:                                                                        # B♭maj7: 光。分けて弾く和音とのびるソウの鍵盤
        arp = ["D5", "F5", "A5", "D5", "F5", "A5", "D6", "A5", "F5", "A5", "D5", "F5", "A5", "F5", "D5", "A4"] if i == 4 else ["F5", "A5", "D6", "F5", "A5", "D6", "F6", "D6", "A5", "D6", "F5", "A5", "D6", "A5", "F5", "D5"]
        for q, s_ in enumerate(arp): kR(t0 + q * 0.25, 0.5, [N(s_) + U1], 74 + (12 if q % 4 == 0 else 0) + (i - 4) * 5)
        left(x, "R-------5-------" if i == 4 else "R-------8---5---", 80, lo=40); bs(x, "R---------------" if i == 4 else "R-------r---5-c-", 94); pad(x, 58 + (i - 4) * 4, 4.0, mk="<" if i == 4 else "")
        dr(x, k="X..............." if i == 4 else "X.......x.......", h="..o...o...o...o." if i == 4 else "..x...x...x...x.")
    elif i == 6:                                                                       # C6: 8分で押し上げる
        for q in range(8): kR(t0 + q * 0.5, 0.44, [N(q_) + U1 for q_ in ("E5", "G5", "A5")], 80 + q * 2 + (10 if q % 2 == 0 else 0))
        left(x, "R---R---R---R---", 88, lo=40); bs(x, "R-R-R-R-R-R-R-R-", 92); pad(x, 66, 4.0)
        dr(x, k="X...X...X...X...", s="....X.......X.x.", h="x.X.x.X.x.X.x.X.")
    else:                                                                              # 最後の小節: 3拍めの頭で全員が止まり、「ラ」だけが残る
        for q in range(4): kR(t0 + q * 0.5, 0.44, [N(q_) + U1 for q_ in ("E5", "G5", "A5")], 96 + q * 2)
        kR(t0 + 2, 1.5, [N("A5") + U1], 92, ">"); left(x, "R---R---R-......", 92, lo=40); bs(x, "R-R-R-R-R-......", 96); pad(x, 70, 2.25)
        dr(x, k="X...X...X.......", s="..x.X.xxX.......", h="x.X.x.X.........", t="")
# ---------- サビ2（2階）: 「ひとり・ふたり」。キーボードは2音ずつ。ここで初めて全員の音になる ----------
def chorus_bar(x, sr, riff=0.0, left_v=0.92, bass=True, hats=None, pk=("kick", "snare")):
    """曲1の本編の弾き方（左手・ベース・ドラム。riff で右手も）を、その場面の和音で"""
    if riff: s1(x, "R", "riff_bg", sr, riff, hi=89)
    s1(x, "L", "left", sr, left_v, lo=38, hi=62)
    if bass: s1(x, "B", "bass", sr, 1.0, lo=28, hi=47)
    for t, inst, v in S1.drums(sr, 0):
        if inst in pk:
            k = int(round(t * 4)); GRID.setdefault(inst, {})[x * 16 + k] = "X" if k % 4 == 0 else "x"
    dr(x, h=hats or "x.X.x.X.x.X.x.X.")
b = B0["サビ2"]; GL[0] = 0.95; _kv.clear()
C2 = {1: ("X--x.oX--x.oX-x-", (0, 1, 2, 1, 0, 1)), 2: ("X--x--X-x-ox-oX-", (1, 0, -1, 0, 1, 2)), 5: ("x-X-ox-X-ox-X-N-", (0, 1, 0, 2, 1, 0)), 6: ("X--x--X-x-ox-oX-", (2, 1, 0, 1, 0, -1)),
      9: ("X--x.oX--x.oX-x-", (0, 1, 0, 2, 1, 2)), 10: ("X-x-X-x-X---n---", (-1, 0, 1, 2, 1)), 13: ("X-----x--x--X---", (1, 0, -1, 0)), 14: ("X--x--X-x--x--X-", (0, 1, 2, 1, 0, -1))}
L2 = {3: "F#5 - . B5+D5 - . A5+F#5 . E5 . D5 . F#5 . A4 B4", 7: ". . E5 G5 A5 . B5+E5 - . A5+D5 . G5 E5 D5 . E5",
      11: "A5+F#5 - . E5 F#5 . A5 C#6 - . A5+E5 . F#5 D5 . E5", 15: "B5+G5 . A5 G5 E5 D5 B4 A4 G5+D5 - - . . . . ."}
LH2 = {1: "R---8-5-R---8-5-", 2: "R--5--8-R--5--8-", 3: "R---5---8---5-a-", 5: "R---8-5-R---8-5-", 6: "R--5--8-R--5--8-", 7: "R---5---8---5-a-",
       9: "R-----8-5---8---", 10: "R---5---8---5---", 11: "R---8-5-R---5-a-", 13: "R-----5-8-------", 14: "R--5--8-R--5--8-", 15: "R-------R--....."}
for i in range(16):
    x = b + i; sr = SRC[i % 8]
    if i % 4 == 0:
        call(x, 2, U2, 98, bass=True); call(x, 2, U2 - 12, 92, g=0.6, bass=False); echo(x, 2, U2, 84); left(x, "R---R---........", 86)
        dr(x, k="X...X...........", s="....X...........", h="xxX.xxX.o.x.o.x.", c="X..............." if i in (0, 8) else "")
        continue
    chorus_bar(x, sr, riff=0.0 if i < 8 else 0.78, hats=("x.X.x.X.x.X.x.X.", "x.X.xoX.x.X.xoX.")[i // 8])
    if i in C2: comp(x, C2[i][0], 2, 88, 62, 84, line=C2[i][1])
    else: lick(x, L2[i], 92)
    left(x, LH2[i], 78); pad(x, 56 + i // 4, 4.0 if i != 15 else 2.5, mk=("", "<", "", ">")[i % 4])
for i, c in ((1, "D5 D6 . B4 B5 . . . . . . . . . . ."), (5, "D5 D6 . G5 G4 . . . . . . . . . . ."), (9, "B4 B5 E5 . . . . . . . . . . . . ."), (13, "D5 D6 . A#5 A#4 . . . . . . . . . . .")): jump(b + i, c, v=4, head=(0, 1, 3))
dr(b + 7, s="..............o."); dr(b + 11, t="..........2.3...")
x = b + 15                                                                             # 最後の小節: 2拍半で止まる（夏の話し声へ）
for inst in ("kick", "snare", "hihat"): GRID[inst] = {k: c for k, c in GRID[inst].items() if not (x * 16 + 10 <= k < x * 16 + 16)}
for role in ("bass", "left", "riff_bg"): ROLES[role] = [e for e in ROLES[role] if not (x * 4 + 2.5 <= e[0] < x * 4 + 4)]
# ---------- 夏（2階）: となりどうしは半音でぶつかり（つぶした前打ち）、ひとつ飛ばせば3度でなかがいい。手をはなした短い2音・はずむベース ----------
b = B0["夏"]
NATSU = ["F#5+A5 . . F#5+A5 . . E5+A5 . . . F#5 . . A5+D5 . .", "D#5+G5 . . . D#5+G5 . . . D#5+G5 . . . G5+D5 - - .",
         "F#4+A4 . . A4+C#5 . . C#5+E5 . . . E5+A5 . . . . .", "C#5+A5 - - C#5+E5 - - B4+E5 - . . C#5+E5 . . A5+E5 . .",
         "D5+F#5 . . D5+F#5 . . A4+D5 . . . F#5 . . D5+A5 . .", ". . . . G#5+B5 - . F#5+A5 - . E5+G#5 - . D5+F#5 E5 .",
         "B4+D5 . . B4+D5 . . D5+F#5 . . . B4 . . D5+A5 . .", ". . . . D5+G5 - . E5+A5 - . G5+B5 - - . . ."]
for i, c in enumerate(NATSU):
    x = b + i; lick(x, c, 90, g=1.0)
    if i == 1:                                                                         # 「ぶつかる」: となりの半音を、つぶすように一瞬だけ先に弾く（ぶつけたままにはしない）
        for q in (0, 1, 2): kR(x * 4 + q - 0.07, 0.07, [N("D5") + U2], 84, g=1.0)
    bs(x, ("R..r..8..r5-..a.", "R..r..R...r...a.", "R..r..8..r5-..a.", "R--r--5...r-8-a.", "R..r..8..r5-..a.", "R--r--8..r5-..a.", "R..r..8..r5-..a.", "R--r--5---......")[i], 94)
    left(x, ("R.....5...8.....", "R...R...R.......", "R.....5...8.....", "R-----5-....8...")[i % 4], 74)
    dr(x, k=("X..x......X..x..", "X..x......X.....", "X..x......X..x..", "X..x..x...X.....")[i % 4] if i < 7 else "X..x..X.........", s="....X..o....X..." if i % 4 != 3 else "....X..o..o.X.o." if i < 7 else "....X...........", h="xox.x.x.xox.x.x." if i % 2 == 0 else "x.x.xox.x.x.x.x.")
    if i >= 4 and i != 7: s1(x, "L", "left", (9, 10, 11)[i - 4], 0.84, lo=38, hi=62)
jump(b + 3, ". . . . . . . . . . E5 E6 . C#5 C#6 .", v=-18); jump(b + 5, ". . . . . . . . . . . . . . B4 B5", v=-20)
# ---------- 階段2（2階→3階）: 落ち葉（上から3度ずつ落ちる右手）。ベースは1段ずつ下りてから、次の階へ上がる。5〜6小節めは、つま先で歩く ----------
b = B0["階段2"]
LEAF = ["A5 - - F#5 - - D5 - - B4 - - . . . .", ". . A5 - - E5 - - C#5 - - A4 - - . .", "A5 - - G5 - - E5 - - D5 - - B4 - . .", ". . A5 - - F#5 - - D5 - - B4 - - A4 -"]
for i in range(8):
    x = b + i; t0 = x * 4
    if i < 4:
        lick(x, LEAF[i], 80, g=1.05); left(x, "R-------5---8---", 74, lo=40); bs(x, "R-------r-----5-" if i < 3 else "R-------5-----a-", 88); pad(x, 50, 4.0, mk="<" if i % 2 == 0 else ">")
        dr(x, k="X.....x...X.....", s="....x.......x...", h="x.x.x.x.x.x.x.x." if i % 2 == 0 else "x.x.xox.x.x.x.x.")
        if i in (1, 3): kR(t0 + 3.0, 0.9, [N("F#4") + U2, N("A4") + U2], 58)
    elif i < 6:                                                                        # つま先: 短い音だけ
        for q in (0, 1, 2, 3): kR(t0 + q, 0.2, [N("A5") + U2] if q % 2 else [N("F5") + U2, N("A5") + U2], 62 + (i - 4) * 4 - (q % 2) * 8, "'")
        for q in (0, 2): kL(t0 + q, 0.25, [43 + ((PC[x][2] - 43) % 12)], 70, "'")
        bs(x, "R.......r......." if i == 4 else "R.......r.....a.", 84); dr(x, h="o...x...o...x...", k="x...............")
        pad(x, 46 + (i - 4) * 6, 4.0, mk="<" if i == 4 else "")
    else:
        for k, w in ((0, 0), (3, -8), (6, 2), (8, 4), (11, -4), (14, 6)):
            if i == 7 and k > 6: break
            kR(t0 + k * 0.25, 0.44 if k != 6 or i == 6 else 1.6, [N("E5") + U2, N("G5") + U2, N("A5") + U2], 74 + (i - 6) * 8 + w, "" if i == 6 or k != 6 else ">")
        left(x, "R-----r-R-----r-" if i == 6 else "R-----R---......", 80, lo=40); bs(x, "R-----r-R-----r-" if i == 6 else "R-----R---......", 92); pad(x, 60 + (i - 6) * 6, 4.0 if i == 6 else 2.5, mk=">" if i == 7 else "")
        dr(x, k="X.....x.X.....x." if i == 6 else "X.....X.........", s="....x.......x..." if i == 6 else "....x...........", h="x.x.x.x.x.x.x.x." if i == 6 else "x.x.x.x.........")
# ---------- サビ3（3階・半分の速さ）: 夜。「ひとり・ふたり・さんにん」を小声で。左右にゆれるガラスの電子ピアノの、くずした3音の和音 ----------
b = B0["サビ3"]
for i in range(8):
    x = b + i; t0 = x * 4
    if i % 4 == 0:
        call(x, 3, U3 - 12, 78, g=0.9, bass=False, v2=2); echo(x, 3, U3, 62); bs(x, "R-----------....", 88); dr(x, k="X...............", s="........x.......", h="x...x...x.......")
    else:
        ps = kv(x, 3, 56, 76, mem="tri")
        for j, p in enumerate(ps): ev("gT", t0 + j * 0.06, 2.4 - j * 0.06, p, 72 + j * 3, ">")
        for j, p in enumerate(ps): ev("gT", t0 + 2.5 + j * 0.05, 1.4 - j * 0.05, p, 60 + j * 3, ">")
        left(x, "R---5---t-------", 68, lo=40); bs(x, ("", "R-------r---5---", "R-----r-5-----a-", "R-----------a---")[i % 4], 86)
        dr(x, k=("", "X.........x.....", "X......x..x.....", "X.........x.....")[i % 4], s="........X.......", h=("", "x...x...x...x.x.", "x.o.x...x.o.x...", "x...x...x...x.o.")[i % 4])
    pad(x, 50 if i % 4 else 40, 4.0 if i % 4 else 3.0, mk=("", "<", "", ">")[i % 4], role="wide", up=12, lo=54, hi=72)
lick(b + 3, ". . . . A4 - - C#5 - - D5 - - - F#5 -", 70, tr=U3, g=0.5); lick(b + 7, ". . . . . . . . D5 - E5 - G5 - - -", 74, tr=U3, g=0.5)
# ---------- 連弾（3階）: キーボードと跳ぶシンセのかけ合い。2小節 → 1小節 → 2拍 → 1拍とだんだん短くなり、最後は2人でかけ上がる ----------
b = B0["連弾"]; GL[0] = 1.0
K_ = {0: "B4+D5 . . A4+F#5 . . B4+G5 - . F#5 D5 . B4+D5 . A4 .", 1: "C#5+E5 . . C#5+F#5 . . E5+A5 - . B5 A5 F#5 E5 . C#5 .",
      4: "E5+G5 . E5+G5 . F#5 G5 B5 . D6+G5 - . B5 A5 G5 F#5 D5", 6: "D5+B5 . . D5+A5 . . D5+F#5 . B4 D5 F#5 A5 B5 D6 - .",
      8: "D5+B5 . A5 G5 . F#5 D5+G5 . . . . . . . . .", 9: "C#6+E5 . A5 E5 . . . . F#5+C#6 . E5 A5 . . . ."}
J_ = {2: "F#4 F#5 . A4 A5 . C#5 C#6 . . B4 B5 . A5 E5 C#5", 3: "B4 B5 . A4 A5 . F#4 F#5 . . E5 A5 B5 F#5 . D5",
      5: "F#5 . C#6 . E5 C#6 A5 . C#6 C#5 . B5 B4 A5 A4 C#5", 7: "B5 B4 A5 A4 . G5 G4 . E5 E4 D5 D4 . E5 . A5",
      8: ". . . . . . . . G4 G5 . B5 B4 . D5 G4", 9: ". . . . A5 C#6 . A4 . . . . C#6 C#5 A5 E5"}
for i in range(12):
    x = b + i; t0 = x * 4; K = i in (0, 1, 4, 6)
    if i in K_: lick(x, K_[i], 96, tr=U3 - 12)
    if i in J_: jump(x, J_[i], tr=U3, v=4)
    if i < 8:
        if K: bs(x, "R-....r-R-....a-", 94); left(x, "R-..5-..8-..5-..", 76); dr(x, k="X.....x...X.....", s="....X.......X..." if i != 6 else "....X.......X.oo", h="x...x...x...x...", c="X..............." if i == 0 else "")
        else: bs(x, "R.r.8.r.R.r.8.a.", 96); comp(x, "..x..ox...x..ox.", 3, 64, 56, 74, g=0.5, line=(0, 1, 0, -1)); dr(x, k="X...X...X...X...", s="....X..o....X..o" if i != 7 else "....X..o..X.X.xx", h="x.X.xoX.x.X.xoX.")
        pad(x, 48 if K else 54, 4.0, mk=("<", "", "", ">")[i % 4])
    elif i < 10:
        bs(x, "R.r.....8.r.....", 98); dr(x, k="X...X...X...X..." if i == 9 else "X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."); pad(x, 56, 4.0)
    elif i == 10:                                                                      # 2人いっしょに、4オクターブをかけ上がる
        run = ["B2", "D3", "F#3", "A3", "B3", "D4", "F#4", "A4", "B4", "D5", "F#5", "A5", "B5", "D6", "-", "-"]
        for q, s_ in enumerate(run):
            if s_ == "-": continue
            L = 0.25 if q < 13 else 0.7; p = N(s_) + U3 - 12
            (kL(t0 + q * 0.25, L, [p], 84 + q * 2) if p < 60 else kR(t0 + q * 0.25, L, [p], 84 + q * 2)); ev("jump", t0 + q * 0.25, L, p + 12, 74 + q * 3)
        bs(x, "R-------R---R-R-", 98); pad(x, 58, 4.0, mk="<"); dr(x, k="X.......X...X.X.", s="....x...x.x.xXXX", h="x...x...x...x...")
    else:                                                                              # 頭の1打で止まって、余韻
        kR(t0, 2.5, kv(x, 4, 56, 78), 104, ">"); left(x, "R---------......", 92, oct_=True); bs(x, "R---------------", 98); pad(x, 60, 4.0, mk=">")
        jump(x, "F#5+D5 - - - - - . . . . . . . . . .", tr=U3, v=0); dr(x, k="X...............", s="X...............", c="X...............")
# ---------- 冬（3階→4階）: 鍵の束が軽くなる。3音の和音を分けて弾き、音の種類をだんだん減らす。最後の2小節は、次の階の和音 ----------
b = B0["冬"]; GL[0] = 0.7
for i in range(8):
    x = b + i; t0 = x * 4; ps = kv(x, 3, 57, 77, mem="tri"); lo_, mid, hi_ = ps
    if i < 6:
        for q, p in enumerate((hi_, mid, lo_, mid, hi_, mid, lo_, mid) if i % 2 == 0 else (lo_, mid, hi_, mid, lo_, mid, hi_, mid)):
            if i >= 4 and q % 2: continue                                                # 5小節めからは、音を半分に
            kR(t0 + q * 0.5, 0.6 if i < 4 else 1.0, [p], 74 + (10 if q % 4 == 0 else 0) - i)
        left(x, "R-------5---8---" if i < 4 else "R---------------", 72, lo=40)
    else: kR(t0, 3.6, ps, 74 + (i - 6) * 4, ">", roll=0.08); kR(t0 + 2, 1.5, [N("A5") + U3 - 12], 70); left(x, "R---------------", 74, lo=40)
    bs(x, "R-------r---5---" if i < 4 else "R---------------", 88 - i); pad(x, 54 + (i if i >= 6 else 0), 4.0, mk=("<", "", ">", "")[i % 4])
    dr(x, k="X.......x......." if i < 4 else "x..............." if i < 6 else "", s="............o..." if i < 4 else "", h="..x...x...x...x." if i < 2 else "..o...o...o...o." if i < 6 else "")
# ---------- 空き部屋（4階）: ピアノだけ。すきまのある左手（根音 → 5度 → 9度）と、頭に1つだけの右手。
#   2・4・6小節めの終わりに、合図の「ひとり」「ふたり」「さんにん」が、とても小さく1つずつ聞こえる。8小節めは、何も鳴らない（空き）。9小節めは、ノックが3つ → 「どうぞ」 ----------
b = B0["空き部屋"]
EMP_L = [("D2", "A2", "E3"), ("D2", "A2", "D3"), ("B1", "F#2", "D3"), ("G1", "D2", "A2"), ("F#1", "D2", "A2"), ("E2", "B2", "G3"), ("G1", "D2", "B2"), ("A1", "E2", "D3")]
EMP_R = [(3.6, "A4 E5"), (0, ""), (0.95, "A4 D5"), (0, ""), (0.95, "A4 D5"), (0, ""), (0.95, "D5 F#5"), (3.7, "D5 G5")]
for i in range(8):
    x = b + i; t0 = x * 4
    for j, (t, s_) in enumerate(zip((0, 1, 2), EMP_L[i])): ev("pL", t0 + t, 3.95 - t, N(s_) + F4, (76, 62, 58)[j] + (4 if i % 2 == 0 else 0) + jit(t0 + t, j, 2), ">")
    L_, s_ = EMP_R[i]
    for j, q in enumerate(s_.split()): ev("pR", t0 + j * 0.05, L_, N(q) + U4, 68 + j * 5, ">" if L_ > 1 else "")
    if i in (1, 3, 5):
        for t, L, dv in (WORD4 if i == 5 else WORD):
            for j, q in enumerate(STEP[:(i + 1) // 2]): ev("pR", t0 + 3 + t, L if L < 0.3 else 0.8, N(q) + U4, 58 + dv * 0.6 + j * 5, "'" if L < 0.3 else "")
x = b + 8
for k, w in ((0, 0), (3, -6), (6, 4)): ev("pR", x * 4 + k * 0.25, 0.3, N("A4") + U4, 88 + w, "'"); ev("pL", x * 4 + k * 0.25, 0.3, N("A3") + U4, 76 + w, "'")
ev("fx", x * 4 + 2.5, 1.0, N("C4"), 96)                                               # 鍵が開く「カチャリ」（「どうぞ」の所だけ）
# ---------- ラスサビ（4階）: 「ひとり・ふたり・さんにん・あなた」。空きが、うまる。両手の厚い和音・オクターブで跳ぶベース ----------
b = B0["ラスサビ"]; GL[0] = 1.0; _kv.pop(4, None)
C4 = {1: ("X.oX.oX.oX.oX-X-", (0, 1, 0, 2, 1, 0)), 2: ("X.oX.oX-X.oX.oX-", (1, 0, -1, 0, 1, 2)), 5: ("X.oX.oX.oX.oX-N-", (0, 1, 2, 1, 0)), 6: ("X.oX.oX-X.oX.oX-", (2, 1, 0, 1, 0, 1)),
      9: ("X--X.oX--X.oX-X-", (0, 0, 1, 2, 1, 2)), 10: ("X-X-X-X-X---N---", (-1, 0, 1, 2, 1)), 13: ("X-----X--X--X---", (1, 0, -1, 0)), 14: ("X.oX.oX-X.oX.oX-", (0, 1, 2, 1, 0, -1)),
      16: ("X.oX.oX.oX.oX-X-", (0, 1, 0, 2, 1, 2)), 17: ("X.oX.oX-X.oX.oX-", (1, 0, 1, 2, 1, 0)), 18: ("X.oX.oX.oX.oX-X-", (0, -1, 0, 1, 0, 1)), 19: ("X.oX.oX-X.oX-N--", (1, 2, 1, 0, 1, 0))}
L4 = {3: "B4 C#5 D5 F#5 A5 B5 C#6 D6 . A5 F#5 . D6+A5 - F#5 A5", 7: "E6+B5 . D6 B5 A5 G5 . E5 G5 A5 . B5 D6 B5 A5 G5",
      11: "A5 F#5 E5 D5 F#5 E5 D5 A4 D5 E5 F#5 A5 C#6 D6 E6 F#6", 15: "E6+A5 . . D6+G5 . . B5+E5 . A5 G5 E5 D5 . . . ."}
BD = "R-8-R-8-R-8-R-8-"
for i in range(24):
    x = b + i; sr = SRC[i % 8]; t0 = x * 4
    if i in (0, 4, 8, 12):
        call(x, 4, U4, 96, low=True); full(x, U4, 98); left(x, "R---R---R---R---", 90, lo=38, oct_=True)
        dr(x, k="X...X...X...X...", s="....X.......X...", h="xxX.xxX.xxX.xxX.", c="X..............." if i in (0, 8) else "")
        for q in range(4): ev("hkick", t0 + q, 0.8, root(x, 28), 108)
        continue
    chorus_bar(x, sr, riff=0.74 if i < 16 else 0.8, left_v=0.9, bass=False, hats="x.X.xoX.x.X.xoX.", pk=("kick", "snare"))
    for q in range(4): ev("hkick", t0 + q, 0.8, root(x, 28), 106 if q == 0 else 100)
    bs(x, BD if i % 4 != 3 else "R-8-R-8-R-8-5-a-", 94)
    if i in C4: comp(x, C4[i][0], 4, 92, 55, 78, line=C4[i][1])
    elif i in L4: lick(x, L4[i], 98, tr=U4)
    else:                                                                              # 最後の4小節: 和音を分けて、16分で流れ続ける（その前の4小節は、跳ぶシンセが後ろで跳ねる）
        ps = kv(x, 4, 57, 81); a_, b_, c_, d_ = ps
        fig = (d_, b_, c_, a_, d_, c_, b_, c_) if i % 2 == 0 else (a_, b_, c_, d_, b_, c_, d_, c_)
        if i < 22:
            for q in range(16): kR(t0 + q * 0.25, 0.3, [fig[q % 8]] + ([d_ - 12] if q % 8 == 0 else []), 80 + (14 if q % 4 == 0 else 2 if q % 2 == 0 else -6))
        else:
            for q in range(8 if i == 22 else 6): kR(t0 + q * 0.5, 0.45, ps, 96 + q * 2)
    left(x, ("R-----8-R---8---", "R--R--R-R--R--R-", "R---8---R---8---", "R---5---8---5-a-")[i % 4] if i < 23 else "R---R---R---....", 86, lo=38, oct_=True)
    pad(x, 58, 4.0 if i != 23 else 3.0, mk=("", "<", "", ">")[i % 4]); pad(x, 54 + i // 6, 4.0 if i != 23 else 3.0, mk="<" if i % 2 else ">", role="wide", up=12, lo=54, hi=72)
dr(b + 7, s=".........oo.....", t="............1.2."); dr(b + 15, s="......X...XXXXXX", t="........"+"........"); dr(b + 16, c="X..............."); dr(b + 11, t="..........2.3.4.")
for i, c in ((1, "D6 D5 . B5 B6 . . . . . . . . . . ."), (5, "D6 D5 . G5 G6 . . . . . . . . . . ."), (9, "B5 B4 E6 . . . . . . . . . . . . ."), (13, "D6 D5 . A#5 G6 . . . . . . . . . . .")): jump(b + i, c, tr=U4, v=6, head=(0, 1, 3))
for i, c in ((16, "B5 B4 . D6 D5 . G5 G4 . . B5 B4 . F#5 A5 ."), (17, "C#6 C#5 . E6 E5 . A5 A4 . . C#6 C#5 . F#5 E5 ."), (18, "A5 A4 . C#6 C#5 . E6 E5 . . C#6 C#5 . A5 F#5 ."), (19, "B5 B4 . D6 D5 . F#6 F#5 . . D6 D5 . C#6 A5 .")): jump(b + i, c, tr=U4, v=-8)
x = b + 23                                                                             # 最後の小節: 3拍で止まり、「に」の音（次の調の3度）だけが残る
for inst in ("kick", "snare", "hihat"): GRID[inst] = {k: c for k, c in GRID[inst].items() if not (x * 16 + 12 <= k < x * 16 + 16)}
for role in ("bass", "left", "riff_bg", "hkick"): ROLES[role] = [e for e in ROLES[role] if not (x * 4 + 3 <= e[0] < x * 4 + 4)]
dr(b + 22, s="..............x."); dr(x, s="..x...x.xXX.....")
# ---------- 朝（次の朝・1階）: 春と同じ旋律と和音。片手で1音ずつだった所が、4人ぶんの和音になる ----------
b = B0["朝"]; GL[0] = 0.95
ASA = [("X-----x-o-X---x-", (0, 1, 0, 2)), ("X-----x-X-o-x-x-", (1, 0, 2, 1, 0)), ("X-----x-o-X---x-", (0, 1, 2, 1)), ("X---X---X---X-x-", (0, 1, 2, 3, 2)),
       ("X-----x-o-X---x-", (1, 0, 1, 2)), ("X-----x-X-o-x-x-", (0, -1, 0, 1, 2)), ("X--x--X--x--X-x-", (0, 1, 2, 1, 0, 1)), ("X--X--X---......", (0, 1, 2))]
for i in range(8):
    x = b + i; comp(x, ASA[i][0], 4, 86, 57, 79, line=ASA[i][1]); left(x, "R-----5---8---5-" if i % 2 == 0 else "R---8---5---a---", 80, lo=40) if i < 7 else left(x, "R--R--R---......", 86, lo=40, oct_=True)
    if i < 7: s1(x, "B", "bass", 5 + i, 1.0, lo=28, hi=47); s1(x, "L", "left", 5 + i, 0.92, lo=38, hi=62)
    else: bs(x, "R--R--R---......", 98)
    pad(x, 54 + i, 4.0 if i < 7 else 2.5, mk=("<", "", "", ">")[i % 4])
    dr(x, k="X...X...X...X..." if i < 7 else "X..X..X.........", s=("....X.......X...", "....X..o....X...", "....X.......X..o", "....X.......X...", "....X..o....X...", "....X.......X.o.", "....X..o..X.X.xX", "X..X..X.........")[i], h="x.X.x.X.x.X.x.X." if i < 7 else "x.......", c="X..............." if i == 0 else "") if i < 7 else dr(x, k="X..X..X.........", s="X..X..X.........")
dr(b + 3, t="1...2...3...4...")                                                       # 「靴の音が 四人分」: 4つのちがう足音
jump(b + 1, ". . . . . . . . . . D5 D6 . A4 A5 .", v=-14); jump(b + 5, ". . . . . . . . . . D5 D6 . F#5 F#6 .", v=-12)
# ---------- おわり: もう1度だけ「ひとり・ふたり・さんにん」。4つめを長く待って、「あなた」で全員の1打 ----------
b = B0["おわり"]
call(b, 3, U1, 92, low=True); left(b, "R---R---R---....", 84)
dr(b, k="X...X...X.......", s="....X...........", h="xxX.xxX.xxX.....")
x = b + 1
for t in (3.5, 3.75): kR(x * 4 + t, 0.22, [N("A4") + U1, N("A5") + U1], 92 + (t - 3.5) * 20)                   # 「あ・な」
x = b + 2                                                                              # 「た」: 足りなかった4つめの音と、全員の和音
kR(x * 4, 7.0, [N(q) + U1 for q in ("D4", "F#4", "A4", "D5", "F#5", "A5")], 106, ">", roll=0.012); kL(x * 4, 7.0, [N(q) + U1 for q in ("D2", "A2", "D3")], 100, ">")
ev("bass", x * 4, 6.0, root(x), 108, ">"); ev("hkick", x * 4, 1.0, root(x), 112); pad(x, 66, 7.0, mk=">"); pad(x, 60, 7.0, mk=">", role="wide", up=12, lo=54, hi=72)
jump(x, "A5+F#5 - - - - - - - - - - - - - - -", tr=U1, v=2); dr(x, k="X...............", s="X...............", c="X...............")

# ================= 歌 =================（か/音/拍・R拍。高さは全部ニ長調で書き、階の数だけ上げる）
def L(text, beats=8):
    out = []
    for x in text.split():
        if x[0] == "R": out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (text, sum(d for *_, d in out)); return out
H1 = "ひ/A3/.25 と/A3/.25 り/A3/.5 "; H2 = "ふ/D4/.25 た/D4/.25 り/D4/.5 "; H3 = "さ/F#4/.25 ん/F#4/.25 に/F#4/.25 ん/F#4/.25 "; H4 = "あ/A4/.25 な/A4/.25 た/A4/.5"
SPRING = [L("R1.5 あ/D4/.25 さ/F#4/.25 い/F#4/.25 ち/E4/.25 ば/E4/.25 ん/D4/.25 の/E4/.5 ろ/D4/.25 う/E4/.25 | か/F#4/.5 に/E4/.25 は/E4/1.25 R2".replace("| ", "")),
          L("R1 わ/D4/.25 た/E4/.25 し/G4/.25 の/G4/.25 く/E4/.5 つ/G4/.25 の/E4/.25 お/D4/.25 と/E4/.75 ひ/D4/.5 と/G4/.5 つ/D4/1.5 R1.5"),
          L("か/F#4/.25 ぎ/A4/.25 の/F#4/.5 た/A4/.25 ば/F#4/.25 だ/E4/.25 け/F#4/.25 に/D4/.5 ぎ/B4/.5 や/A4/.25 か/F#4/.25 で/A4/.5 R1.5 ち/B4/.25 り/B4/.25 ん/B4/.25 R.25 ち/B4/.25 り/B4/.25 ん/A4/.25 と/A4/.25 R.5"),
          L("わ/F#4/.5 ら/A4/.5 う/F#4/.25 か/E4/.25 ら/E4/1.5 R5"),
          L("R.5 な/D4/.25 ま/E4/.25 え/F#4/.25 の/F#4/.25 な/A4/.25 い/F#4/.25 ふ/E4/.5 だ/F#4/.25 に/E4/.25 ひ/D4/.25 と/E4/.25 こ/E4/.5 と/D4/1.5 R2.5"),
          L("R.5 お/D4/.25 は/F#4/.25 よ/A4/.25 う/A4/.25 と/B4/.5 い/A4/.25 う/F#4/.25 の/E4/.25 が/F#4/.25 し/E4/.5 ご/F#4/.5 と/E4/2 R2")]
# サビの節は4つだけ（あ・い・う・え）。どの階のサビも同じ節で、言葉と人数と和音の高さが変わる（耳に残るように）。あ＝落ちついて終わる・い＝上へ開く・う＝のぼる・え＝切ない和音から帰る
SABI1 = [L(H1 + "R3", 4), L("R1.5 ま/D4/.25 ど/F#4/.25 を/E4/.5 あ/D4/.25 け/F#4/.25 れ/B4/.5 ば/A4/.5 は/B4/.75 る/A4/.75 が/E4/.5 く/A4/.75 る/F#4/1.25 R4", 12),
         L(H1 + "R3", 4), L("R1.5 ひ/D4/.25 と/F#4/.25 つ/F#4/.25 の/E4/.25 お/F#4/.25 と/B4/.25 で/A4/.5 も/F#4/.5 う/B4/.75 た/A4/.75 は/F#4/.5 う/E4/.75 た/A4/1.25 R4", 12)]
KAIDAN1 = [L("R.5 と/A4/.25 な/A4/.25 り/A4/.25 の/A4/.25 は/G4/.25 ち/A4/.25 に/A4/.5 め/B4/.25 が/A4/.25 で/A4/.5 た/G4/.5 こ/A4/.5 ろ/A4/1.5 R2"),
           L("お/A4/.25 お/A4/.25 き/A4/.25 な/A4/.25 に/B4/.25 も/A4/.25 つ/G4/.25 が/A4/.25 か/B4/.5 ど/A4/.25 を/G4/.25 ま/A4/.5 が/A4/.5 る/A4/1.5 R2.5"),
           L("し/A4/.5 ろ/A4/.5 い/A4/.5 ふ/A#4/.25 だ/A4/.25 に/F4/1 R1 な/F4/.25 ま/G4/.25 え/A4/.5 ひ/A4/.25 と/A#4/.25 つ/A4/1.5 R1"),
           L("こ/A4/.25 と/A4/.25 ん/A4/.25 R.25 と/A4/.5 R.5 あ/C4/.25 か/E4/.25 り/G4/.25 が/A4/.25 と/A4/.5 も/A4/.5 る/A4/2.5 R1.5")]
SABI2 = [L(H1 + H2 + "R2", 4), L("R1.5 な/D4/.25 ら/F#4/.25 ん/E4/.25 で/D4/.25 な/F#4/.5 れ/B4/.5 ば/A4/.5 ま/B4/.75 ど/A4/.75 が/E4/.5 あ/A4/.75 く/F#4/1.25 R4", 12),
         L(H1 + H2 + "R2", 4), L("R1.5 ち/D4/.25 が/F#4/.25 う/F#4/.5 ね/E4/.25 い/F#4/.25 ろ/B4/.5 で/A4/.5 お/B4/.75 は/A4/.75 よ/F#4/.5 う/E4/.75 と/A4/1.25 R4", 12),
         L(H1 + H2 + "R2", 4), L("R1 お/F#4/.25 な/A4/.25 べ/G4/.5 ひ/E4/.25 と/B4/.25 つ/A4/.5 を/G4/1 わ/E4/.5 け/F#4/.5 あ/A4/.5 え/B4/.5 ば/A4/2 R4", 12),
         L(H1 + H2 + "R2", 4), L("R1.5 よ/G4/.25 る/E4/.25 の/D4/.5 な/G4/.25 が/A#4/.25 さ/A4/.5 が/G4/.5 た/F#4/.75 り/A4/.75 な/B4/.5 い/E4/.75 ね/D4/1.25 R4", 12)]
NATSU_V = [L("R.5 と/F#4/.25 な/A4/.25 り/A4/.25 ど/A4/.25 う/F#4/.25 し/E4/.25 は/F#4/.5 R.5 す/B4/.25 ぐ/A4/.25 R.5 ぶ/D4/.5 つ/D#4/.5 か/D4/.5 る/D#4/1 R1.5"),
           L("R.5 ひ/C#4/.25 と/F#4/.25 つ/E4/.5 と/E4/.25 ば/A4/.25 せ/F#4/.25 ば/E4/.25 R.5 な/E4/.25 か/A4/.25 が/F#4/.5 い/B4/.75 い/A4/1.25 R2"),
           L("R.5 け/D4/.25 ん/F#4/.25 か/F#4/.25 の/F#4/.25 あ/A4/.25 と/F#4/.25 は/E4/.5 R.5 か/D4/.25 べ/E4/.25 ご/F#4/.25 し/G#4/.25 に/F#4/1.5 R2.5"),
           L("R.5 ご/D4/.25 め/G4/.25 ん/F#4/.25 が/E4/.25 R.5 う/F#4/.25 た/B4/.25 に/A4/.5 ば/A4/.25 け/B4/.25 て/A4/.25 い/F#4/.25 た/E4/1.5 R2.5")]
KAIDAN2 = [L("R1 お/A4/.25 ち/A4/.25 ば/A4/.25 の/A4/.25 ふ/G4/.25 る/A4/.25 こ/B4/.25 ろ/A4/.25 も/A4/.5 う/A4/.5 ひ/F#4/.5 と/A4/.5 り/F#4/1.5 R1.5"),
           L("R.5 よ/A4/.25 ふ/A4/.25 け/A4/.25 に/G4/.25 か/A4/.25 え/B4/.25 る/A4/.5 く/G4/.25 つ/A4/.25 の/F#4/.5 お/F#4/.5 と/A4/1.5 R2.5"),
           L("お/A4/.25 こ/A4/.25 さ/A4/.25 な/A4/.25 い/A#4/.5 よ/A4/.25 う/G4/.25 に/F4/1 R1 あ/F4/.25 る/G4/.25 く/A4/.5 そ/A4/.5 の/A4/1.5 R1"),
           L("つ/E4/.25 ま/G4/.25 さ/A4/.25 き/G4/.25 の/E4/.5 ほ/G4/.25 う/A4/.25 が/A4/.5 R.5 や/A4/.5 さ/A4/.5 し/G4/.5 く/A4/.5 て/A4/2 R1")]
SABI3 = [L(H1 + H2 + H3 + "R1", 4), L("R.5 ね/D4/.5 む/F#4/.5 る/E4/.5 り/D4/.5 ず/F#4/.5 む/B4/.5 は/A4/.5 ち/B4/.75 が/A4/.75 う/E4/.5 の/A4/.75 に/F#4/1.25 R4", 12),
         L(H1 + H2 + H3 + "R1", 4), L("R.5 お/G4/.5 な/E4/.5 じ/D4/.5 つ/G4/.5 き/A#4/.5 よ/A4/.5 を/G4/.5 か/F#4/.75 け/A4/.75 て/B4/.5 い/E4/.75 る/D4/1.25 R4", 12)]
WINTER = [L("い/D4/.5 つ/E4/.5 か/F#4/.5 ら/B4/.5 だ/A4/.5 ろ/F#4/.5 う/E4/1 R.5 こ/D4/.25 の/E4/.25 て/F#4/.5 の/E4/.5 な/D4/.5 か/D4/1 R.5"),
          L("か/E4/.5 ぎ/G4/.5 の/F#4/.5 た/B4/.5 ば/A4/.5 が/G4/.5 R1 か/F#4/.5 る/A4/.5 く/F#4/.5 な/E4/.5 る/F#4/1.5 R.5"),
          L("わ/D4/.25 た/E4/.25 し/F#4/.25 た/A4/.25 ぶ/B4/.5 ん/A4/.5 だ/F#4/.5 け/A4/.5 R1 ま/B4/.5 ど/A4/.5 の/G4/.5 ひ/A4/.5 が/E4/1.5 R.5"),
          L("ひ/F4/.5 と/A4/.5 つ/A4/.5 ず/A#4/.5 つ/A4/1 R1 ふ/G4/.5 え/A4/.5 て/A4/.5 い/G4/.5 た/A4/1.5 R.5")]
EMPTY = [L("R1 い/D3/.25 ち/E3/.25 ば/E3/.25 ん/D3/.25 う/A3/.5 え/A3/.5 の/E3/1 か/D3/.5 ど/E3/.5 の/G3/.5 へ/E3/.5 や/D3/1.5 R.5"),
         L("R1 ふ/D3/.25 ゆ/F#3/.25 の/E3/.5 ひ/D3/.25 が/F#3/.25 さ/A3/.5 す/F#3/1 ゆ/E3/.5 か/F#3/.5 の/E3/.5 う/D3/.5 え/D3/1.5 R.5"),
         L("R1 の/A3/.5 こ/A3/.5 る/B3/.5 か/A3/.5 ぎ/F#3/.5 は/E3/.5 あ/G3/.5 と/A3/.5 ひ/B3/.5 と/A3/.5 つ/G3/1.5 R.5"),
         L("R1 ま/B3/.5 だ/A3/.5 だ/F#3/.25 れ/A3/.25 の/B3/.5 も/D4/.5 の/B3/.5 で/A3/.5 も/G3/.5 な/A3/1 い/A3/2"),
         L("R3 ど/A3/.25 う/A3/.25 ぞ/D4/.5", 4)]
HF = H1 + H2 + H3 + H4
LAST = [L(HF, 4), L("R1.5 た/D4/.25 り/F#4/.25 な/E4/.25 い/D4/.25 い/F#4/.5 ろ/B4/.5 が/A4/.5 い/B4/.75 ま/A4/.75 そ/E4/.5 ろ/A4/.75 う/F#4/1.25 R4", 12),
        L(HF, 4), L("R1.5 な/D4/.25 ま/F#4/.25 え/F#4/.25 を/E4/.25 よ/F#4/.5 ぶ/B4/.5 よ/A4/.5 な/B4/.75 ん/A4/.75 ど/F#4/.5 で/E4/.75 も/A4/1.25 R4", 12),
        L(HF, 4), L("R1 と/F#4/.25 な/A4/.25 り/G4/.5 ど/E4/.25 う/B4/.25 し/A4/.5 で/G4/1 は/E4/.5 も/F#4/.5 ろ/A4/.5 う/B4/.5 か/A4/2 R4", 12),
        L(HF, 4), L("R1.5 し/G4/.25 ろ/E4/.25 い/D4/.5 ふ/G4/.25 だ/A#4/.25 に/A4/.5 も/G4/.5 は/F#4/.75 な/A4/.75 が/B4/.5 さ/E4/.75 く/A4/1.25 R4", 12),
        L("い/D4/.25 ち/F#4/.25 ば/F#4/.25 ん/E4/.25 た/F#4/.5 か/B4/.5 い/A4/1.5 R.5 ま/B4/.75 ど/A4/.75 に/E4/.5 い/A4/.75 ま/F#4/.75 R.5"),
        L("ひ/C#4/.25 が/E4/.25 と/F#4/.25 も/A4/.25 る/A4/.5 の/B4/.5 を/A4/1.5 R.5 み/B4/.5 ん/B4/.25 な/A4/.25 で/F#4/.5 み/E4/.75 た/F#4/1.25 R.5"),
        L("ば/D4/.25 ら/E4/.25 ば/F#4/.25 ら/G4/.25 の/B4/.5 こ/A4/.5 え/G4/1.5 R.5 か/G4/.75 さ/A4/.75 ね/B4/.5 て/A4/1.5 R.5"),
        L("お/A4/.75 か/A4/.75 え/A4/.5 り/A#4/.5 と/A4/1 R.5 い/G4/.5 う/A4/.5 た/A4/.5 め/G4/.5 に/A4/2")]
MORNING = [SPRING[0],
           L("R1 く/D4/.25 つ/G4/.25 の/E4/.5 お/D4/.25 と/G4/.25 が/E4/.5 R.5 よ/D4/.5 に/D4/.5 ん/G4/.5 ぶ/E4/.5 ん/D4/1 R1.5"),
           L("か/F#4/.25 ぎ/A4/.25 の/F#4/.5 た/A4/.25 ば/F#4/.25 は/E4/.5 R.5 も/D4/.25 う/B4/.25 か/A4/.5 ら/F#4/.25 で/A4/1.25 R3"),
           L("ち/B4/.25 り/B4/.25 ん/B4/.25 の/A4/.25 か/F#4/.25 わ/A4/.25 り/F#4/.25 に/E4/.25 R.5 わ/D4/.25 ら/E4/.25 い/F#4/.5 ご/A4/.5 え/B4/2 R2")]
OWARI = [L(H1 + H2 + H3 + "R1", 4), L("R3.5 あ/A4/.25 な/A4/.25", 4), L("た/A4/4 R4", 8)]
VOC = []                                                                             # (はじめの拍, かな, 音MIDI, 拍)
def place(name, lines, off=0):
    t = (B0[name] + off) * BEATS; tr = TRB[B0[name]]
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((t, k, N(p) + tr, d))
            t += d
    assert abs(t - (B0[name] + LEN[name]) * BEATS) < 1e-6, (name, t / 4 - B0[name], LEN[name])
for n_, l_ in (("春", SPRING), ("サビ1", SABI1), ("階段1", KAIDAN1), ("サビ2", SABI2), ("夏", NATSU_V), ("階段2", KAIDAN2), ("サビ3", SABI3), ("冬", WINTER), ("空き部屋", EMPTY), ("ラスサビ", LAST), ("朝", MORNING), ("おわり", OWARI)): place(n_, l_)
VOC.sort()
def notes_of(vs):
    out = []; t = 0.0
    def rest(g):
        while g > 1e-6: out.append(f"R:{fmt(min(g, 16))}"); g -= min(g, 16)
    for s, k, q, d in sorted(vs): rest(s - t); out.append(f"{nm(q)}:{fmt(d)}:{k}"); t = s + d
    rest(TOTAL * BEATS - t); return " ".join(out)
def is_call(s):
    """その歌の音が「合図」（ひとり・ふたり・さんにん・あなた）か"""
    n_, i, *_ = where(min(int(s // 4), TOTAL - 1))
    return (n_ in ("サビ1", "サビ2", "サビ3") and i % 4 == 0) or (n_ == "ラスサビ" and i in (0, 4, 8, 12)) or (n_ == "おわり")

# ---- 重ねる声: 階の数だけ人がふえる（2階＝もう1人、3階＝もう2人、4階から＝もう3人） ----
CALLV = [N(x) for x in ("A3", "D4", "F#4", "A4")]
VT = {"maj9": (0, 4, 7), "maj7": (0, 4, 7), "maj7#11": (4, 7, 11, 2), "m9": (0, 3, 7), "m11": (0, 3, 7, 5), "m7": (0, 3, 7), "9": (0, 4, 7), "add9": (0, 4, 7), "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9), "7sus4": (0, 5, 7), "sus2": (0, 2, 7), "": (0, 4, 7)}
COST = {3: 0, 4: 0, 5: 1.2, 6: 5, 7: 2.4, 8: 0.6, 9: 0.6}
def harm(p, b, side, prev, main=None, short=False):
    """p の下（side=-1）か上（+1）に重ねる音を1つ選ぶ。和音の3つの音から、3度・6度を先に。main: 本線（p がもう重ねた声のとき）。本線と2度・7度・半音にならない音だけ"""
    if short and main is None:                                                       # 細かい音は、調の音の3度
        return next(q for q in (p + side * 3, p + side * 4, p + side * 2) if q % 12 in KEYB[b])
    pcs = allow(b, VT); best = None
    for d in range(3, 10):
        q = p + side * d
        if q > N("G#5") or q % 12 not in pcs or (main is not None and abs(main - q) % 12 in (0, 1, 2, 6, 10, 11)): continue
        c = COST[d] + (0.18 * abs(q - prev) if prev is not None else 0)
        if best is None or c < best[0]: best = (c, q)
    if best: return best[1]
    if main is not None: return main - 12 if side < 0 or main + 12 > N("G#5") else main + 12      # 合う音がないとき: 本線の1オクターブ下（上）
    return next(q for q in (p + side * 3, p + side * 4, p + side * 5) if q % 12 in KEYB[b])
HV = {"duet": [], "v2": [], "v3": [], "v4": []}; PV = dict.fromkeys(HV); _last = -9
def add(h, s, k, q, d): HV[h].append((s, k, q, d)); PV[h] = q
for s, k, p, d in VOC:
    b_ = min(int(s // 4), TOTAL - 1); n_, i, *_ = where(b_); tr = TRB[b_]
    if s - _last > 1.0: PV.update(dict.fromkeys(HV))                           # 句が切れたら、つながりを考えない
    _last = s + d
    if is_call(s):
        beat = int(s % 4) if n_ != "おわり" or i == 0 else 3                             # 何人めの言葉か
        for h, who in (("v2", 1), ("v3", 2), ("v4", 3)):
            if beat >= who: HV["duet" if n_ == "サビ2" else h].append((s, k, CALLV[beat - who] + tr, d))
        continue
    short = d < 0.5 and abs(s % 1) > 1e-6
    if n_ == "サビ2": add("duet", s, k, harm(p, b_, 1, PV["duet"], short=short), d)      # 2階のもう1人は、上で歌う。本線に近い大きさの2人の歌（明るく聞こえるように）
    elif n_ == "サビ3":
        q = harm(p, b_, -1, PV["v2"], short=short); add("v2", s, k, q, d); add("v3", s, k, harm(q, b_, -1, PV["v3"], main=p), d)
    elif n_ == "ラスサビ":
        q = harm(p, b_, -1, PV["v2"], short=short); add("v2", s, k, q, d)
        if i >= 8: add("v3", s, k, harm(q, b_, -1, PV["v3"], main=p), d)
    elif n_ == "朝":                                                                   # 春の旋律はそのまま、上に2人・下に1人（4人ぶん）
        q = harm(p, b_, 1, PV["v2"], short=short); add("v2", s, k, q, d); add("v3", s, k, harm(q, b_, 1, PV["v3"], main=p), d)
        if i in (2, 3, 6, 7): add("v4", s, k, harm(p, b_, -1, PV["v4"]), d)

if not VOCAL:                                                                        # 伴奏だけの版: 歌だけになる所が空かないよう、空き部屋の歌と、ラスサビの最後にのこる1音を、ガラスの電子ピアノが弾く
    for s, k, p, d in VOC:
        n_, i, L_, _ = where(int(s // 4))
        if n_ == "空き部屋" or (n_ == "ラスサビ" and i == 23 and k == "に"): ev("neon", s, d, p, 84 if d >= 1 else 76, ">" if d >= 1 else "")

# ================= パートにする =================
SP = [{"type": "plate", "mix": 0.2, "size": 2.6, "tone": -0.1, "predelay": 15, "lowcut": 350}]
FAR = [{"type": "plate", "mix": 0.3, "size": 3.0, "tone": -0.15, "predelay": 25, "lowcut": 400}]
KEYFX = [{"type": "plate", "mix": 0.14, "size": 2.2, "tone": 0.0, "predelay": 12, "lowcut": 350}]
#   役: (名前, 音色, 楽器, volume, gainDb, fx, ステムを分ける名前, 左右の並び)。ステムの名前に keys・bass を入れると、ミックスで和音・ベースの役になる
SPEC = {"pR": ("ピアノの右手", None, "piano", 0.2, 0, KEYFX, "piano-keys", (0.14, 0.24, 0.02, 0.18, 0.08, 0.28)),
        "pL": ("ピアノの左手", None, "piano", 0.2, 0, KEYFX, "piano-keys", (-0.18, -0.26, -0.1)),
        "gR": ("ガラスの電子ピアノ", "kfbDxGlassEp", "lead", 0.1, -2, KEYFX, "glass-keys", (-0.22, 0.12, -0.34, 0.0, -0.1, 0.2)),
        "gT": ("ゆれるガラスの電子ピアノ", "kfbDxGlassEp", "lead", 0.1, 2, SP, "trem-keys", (-0.25, 0.25, 0.0)),
        "neon": ("歌のかわりのガラスの電子ピアノ", "kfbDxGlassEp", "lead", 0.1, 4, FAR, "neon-lead", (0.0,)),
        "jump": ("跳ぶシンセ", "kfbPulseGlide", "lead", 0.11, 2, SP, "jump", (0.06,)),
        "jump2": ("跳ぶシンセの重ね", "kfbPulseGlide", "lead", 0.11, -1, SP, "jump", (-0.16, 0.26)),
        "riff_bg": ("曲1の右手（歌の下）", "kfbPulseGlide", "lead", 0.07, 0, SP, "riff", (-0.12, 0.12, -0.28, 0.28, 0.0)),
        "left": ("左手の刻み", "kfbPulseGlide", "lead", 0.09, 2, SP, "left-keys", (-0.14, 0.1, -0.26)),
        "keys": ("ソウの鍵盤（のばす）", "kfbSawKeys", "lead", 0.085, 5, SP, "", (-0.3, 0.3, -0.1, 0.1)),
        "wide": ("広がる和音", "kfbSawKeys", "lead", 0.075, 4, FAR, "wide-pad", (-0.75, 0.75, 0.0)),
        "bass": ("ベース", "kfbTailBass", "bass", 0.26, 0, [], "", (0.0,)),
        "hkick": ("音程のあるキック", "kfbSharpKick", "lead", 0.27, 0, [], "bass", (0.0,)),
        "fx": ("鍵の音", "kfbKeyFx", "lead", 0.12, 0, KEYFX, "keyfx", (0.12,))}
GAIN = json.loads(os.environ.get("GAIN", "{}"))                                      # ためし用: 役ごとの上げ下げ
def track_notes(evs):
    out = []; t = 0.0
    for s, d, p, v, mk in evs:
        gap = s - t
        while gap > 1e-6: out.append(f"R:{fmt(min(gap, 32))}"); gap -= min(gap, 32)
        out.append(f"{nm(p)}:{fmt(d)}{mk}%{v}"); t = s + d
    gap = TOTAL * BEATS - t
    while gap > 1e-6: out.append(f"R:{fmt(min(gap, 32))}"); gap -= min(gap, 32)
    return " ".join(out)
parts = []
for role in SPEC:
    if role not in ROLES: continue
    name, patch, inst, vol, gain, fx, stem, pans = SPEC[role]; seen = {}; mono = inst == "bass" or role in ("jump", "hkick", "fx", "neon"); cap = 1 if mono else 3 if role == "pL" else 6
    for e in ROLES[role]:                                                            # 同じ時・同じ高さは1つに（長い方・強い方）
        k = (e[0], e[2]); seen[k] = e if k not in seen or (e[1], e[3]) > (seen[k][1], seen[k][3]) else seen[k]
    voices = []
    for e in sorted(seen.values(), key=lambda e: (e[0], -e[2])):
        for vo in voices:                                                             # 同じ高さの音がまだ鳴っていたら、弾き直す（前の音をそこで止める）
            s, d, p, v, mk = vo[1][-1]
            if p == e[2] and s < e[0] - 1e-6 < s + d - 1e-6: vo[1][-1] = (s, round(e[0] - s, 4), p, v, mk); vo[0] = e[0]
        free = [i for i, vo in enumerate(voices) if vo[0] <= e[0] + 1e-6]
        if free: i = min(free, key=lambda i: abs(voices[i][1][-1][2] - e[2])); voices[i][0] = e[0] + e[1]; voices[i][1].append(e)
        elif len(voices) >= cap:                                                      # 手（声）が足りない: いちばん近い音を、次の音の頭までで止める
            i = max(range(len(voices)), key=lambda i: -abs(voices[i][1][-1][2] - e[2])); s, d, p, v, mk = voices[i][1][-1]
            if e[0] - s < 0.05: continue
            voices[i][1][-1] = (s, round(e[0] - s, 4), p, v, mk); voices[i][0] = e[0] + e[1]; voices[i][1].append(e)
        else: voices.append([e[0] + e[1], [e]])
    for vi, (_, notes) in enumerate(voices):
        P = dict(role=name + (str(vi + 1) if len(voices) > 1 else ""), instrument=inst, notes=track_notes(notes), volume=vol, pan=pans[vi % len(pans)], reverb=0,
                 noRestrike=True, humanTiming=0.0 if role == "fx" else 0.1 if inst == "bass" or role == "hkick" else 0.16 if role in ("pR", "pL", "gR") else 0.2)
        if patch: P["patch"] = patch
        if role == "gT": P["amp"] = "tremKeys"
        g = gain + GAIN.get(role, 0)
        if g: P["gainDb"] = round(g, 2)
        if stem: P["stem"] = stem
        if fx: P["fx"] = fx
        parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst in ("kick", "snare", "hihat", "crash"):
    g = GRID.get(inst, {}); parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst, notes="g:" + "".join(g.get(k, ".") for k in range(steps)), volume=VOL[inst], pan=0))
def drum_notes(g, table, ring):                                                      # タムは音の名前で書く
    ks = sorted(g); out = []; t = 0
    for i, k in enumerate(ks):
        nx = ks[i + 1] if i + 1 < len(ks) else steps
        while k > t: r_ = min(k - t, 128); out.append(f"R:{fmt(r_ * 0.25)}"); t += r_
        L_ = max(1, min(nx - k, ring)); n_, v_ = table(g[k], k); out.append(f"{n_}:{fmt(L_ * 0.25)}%{v_}"); t = k + L_
    while t < steps: r_ = min(steps - t, 128); out.append(f"R:{fmt(r_ * 0.25)}"); t += r_
    return " ".join(out)
if "tom" in GRID: parts.append(dict(role="タム", instrument="tom", notes=drum_notes(GRID["tom"], lambda c, k: ({"1": "C4", "2": "A3", "3": "F3", "4": "D3"}[c], 96 + (k % 4 == 0) * 8), 2), volume=0.16, pan=0))
js = dict(title="鍵盤荘、空室あり（歌：重音テト・仮）" if VOCAL else "鍵盤荘、空室あり（伴奏・仮）",
          description="仮: 「夜明けの窓口」のような曲調で、明るく、キーボードも主役の新しい曲。空き部屋ばかりのアパートに、春・夏・秋と1人ずつ人がふえ、冬、最後の部屋に「あなた」が来る。階が上がるたびに調も上がる（変ホ → 嬰ヘ → イ → ハ → 変ホ長調。135・約4分11秒）。",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False, mixRules=2,
          chords=" ".join(c.replace("maj7#11", "maj7").replace("m11", "m7") for c in CN), parts=parts, sections=[{"kind": k, "bars": l} for _, l, k in SC])
# 場面ごとの歌の大きさ（歌と伴奏の大きさをそろえた後に足す dB）。仕上がった曲で「歌 − 伴奏」を場面ごとに測り、どの場面でも −2〜−3dB くらいになるようにそろえた
#   （測る前は、サビ3 −5.4dB・階段1 −4.4dB で、言葉がうもれていた。音声認識で聞き取れる字も、この2つの場面がいちばん少なかった）
RIDE = (("春", 0.8), ("サビ1", 0.2), ("階段1", 1.2), ("サビ2", 0.2), ("夏", 0.2), ("階段2", 0.8), ("サビ3", 1.0), ("冬", 0.2), ("空き部屋", 1.0), ("ラスサビ", 0.6), ("朝", 0.7), ("おわり", 0.3))
if VOCAL: js.update(vocals=[{"voice": "teto", "notes": notes_of(VOC), "volume": 0.74, "pan": 0, "reverb": 0.18, "vibrato": 30, "vibratoRate": 5.3}], vocalLevel=0.85,
                    vocalRide=[[B0[n_] * BEATS, (B0[n_] + LEN[n_]) * BEATS, d_] for n_, d_ in RIDE])


class _S:                                                                            # vt3x_lib が使う最小限の「曲」
    bpm = BPM; beats = BEATS; nb = TOTAL; scenes = [(n_, B0[n_], l_, k_) for n_, l_, k_ in SC]
    def sc(self, name): return list(range(B0[name], B0[name] + LEN[name]))
    def scene_of(self, b): n_, i, l_, k_ = where(min(b, TOTAL - 1)); return n_, i, l_, k_


def build(path):
    json.dump(js, open(path, "w"), ensure_ascii=False, indent=1)
    print(f"○ パート {len(parts)}・{TOTAL} 小節（{TOTAL * 4 * 60 / BPM:.1f} 秒）・歌 {len(VOC)} 音（重ねる声 {' ・ '.join(str(len(v)) for v in HV.values())}）")
    if not VOCAL: return
    # ================= 調声（この曲用） =================
    from vt3x_lib import teto_voice, vocal_polish, remark, sing_ends, backing, rests
    S = _S(); backing(path, 0.9); teto_voice(path, "cute")
    SOFT = ("春", "サビ3", "空き部屋"); starts = {round(s, 4) for s, *_ in VOC if is_call(s)}
    def tune(x):
        mk = ""; sc = x["scene"]; up = x["prev"] is not None and x["midi"] > x["prev"]; t = round(x["bar"] * 4 + x["pos"], 4)
        if t in starts:                                                              # 合図: 言葉の頭を強く、まっすぐ
            return ("!" if x["pos"] % 1 == 0 and sc != "サビ3" else "?" if sc == "サビ3" else "") + ("~" if x["len"] >= 1.0 else "")
        if sc in SOFT: mk += "?"
        elif x["kind"] == "chorus" and x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 5 and sc in ("サビ2", "ラスサビ", "冬"): mk += "/"      # 4度以上跳ぶ所でしゃくる
        if x["len"] >= 1.0 and sc not in ("春", "夏", "朝"): mk += "~"                    # のばす音にビブラート（話すような Aメロはまっすぐ）
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"春": 6, "夏": 6, "朝": 8, "冬": 14, "pre": 14, "chorus": 22, "サビ3": 12, "空き部屋": 8, "intro": 0, "solo": 0, "outro": 20},
                 scoop=0.3, slash=0.65, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
    base = {"春": -0.08, "サビ1": 0.0, "階段1": 0.0, "サビ2": 0.1, "夏": -0.02, "階段2": 0.0, "サビ3": -0.1, "冬": -0.03, "空き部屋": -0.16, "ラスサビ": 0.17, "朝": 0.05, "おわり": 0.1}
    dyn = []
    for n_, b0, l_, k_ in S.scenes:
        if n_ not in base: continue
        for q in range(0, l_, 2):
            st = (b0 + q) * BEATS; bs_ = base[n_] + (0.025 * q / 2 if k_ == "pre" else 0)       # 階段は、上るほど強く
            dyn += [[st, bs_ - 0.04], [st + 3, bs_ + 0.04], [st + 7.5, bs_]]
    j = json.load(open(path)); m = j["vocals"][0]; m["dynamics"] = dyn; m["debreath"] = 0.5
    for h, (vol, pan) in {"duet": (0.36, 0.16), "v2": (0.17, 0.22), "v3": (0.15, -0.26), "v4": (0.14, 0.4)}.items():        # 重ねる声: やわらかい声を多めに、左右へ
        if not HV[h]: continue
        c = json.loads(json.dumps(m)); c.update(notes=notes_of(HV[h]), volume=vol, pan=pan, vibrato=20, vibratoRate=5.9, vibratoMap=[], blend={"voice": "teto-soft", "amount": 0.45}, reverb=0.26, dynamics=[], consonant=1.1, breaths=0.0)
        j["vocals"].append(c)
    json.dump(j, open(path, "w"), ensure_ascii=False)
    # 句の終わりをのばす（sing_ends）。合図の言葉は短く切るので、のばさない → 合図の音は、かけた後で元の長さへ戻す
    sing_ends(path, S, human=0.5); j = json.load(open(path)); fixed = 0
    for v in j["vocals"]:
        t = 0.0; toks = v["notes"].split(); out = []; i = 0
        while i < len(toks):
            q = toks[i].split(":"); L_ = float(q[1]); nt = q[0] != "R"
            if nt and is_call(t) and L_ > 0.5 and not (where(int(t // 4))[0] == "おわり" and where(int(t // 4))[1] >= 2):
                q[1] = "0.5" if t % 1 >= 0.5 and t % 1 < 0.74 else "0.25"; out.append(":".join(q)); out += rests(L_ - float(q[1])); fixed += 1
            else: out.append(toks[i])
            t += L_; i += 1
        v["notes"] = " ".join(out)
    json.dump(j, open(path, "w"), ensure_ascii=False); print(f"  合図の言葉を短いままに戻した: {fixed} 音")


# ================= 書き出したステムの仕上げ（ミックスダウンの前に1回だけ） =================
# 場面ごとの音量（dB）。書き出したステムを場面ごとに測って決める。"*" は歌以外の全部、"全部" は全部の場面。静かな場面は、音量ではなく音の種類を減らして作る
MIX = {"*": {"サビ2": 1.6, "階段2": 0.5, "冬": 0.5, "空き部屋": 4.0, "ラスサビ": 1.2, "朝": 0.5, "連弾": 1.0, "おわり": 2.0},
       "piano-keys": {"全部": -4.0, "春": 6.5, "サビ1": 3.5, "階段1": 0.5, "夏": 1.0, "階段2": 1.5, "サビ3": 1.5, "連弾": 3.5, "冬": 2.5, "空き部屋": 3.5, "ラスサビ": -0.8},
       "glass-keys": {"全部": -1.0, "サビ1": 1.5, "連弾": 1.5, "冬": 2.0}, "trem-keys": {"サビ3": -2.0},
       "jump": {"全部": 2.5, "合図": 0.5, "サビ1": 1.5, "連弾": 1.5},
       "riff": {"全部": 1.5}, "left-keys": {"全部": 1.5}, "kfbSawKeys": {"全部": 1.5}, "wide-pad": {"全部": 3.0},
       "drums": {"サビ2": 0.5, "ラスサビ": 0.5, "春": -0.5}}
# 場面の中の一部の小節だけ（はじめ, おわりの次, dB）。歌以外の全部にかける。冬の終わりと階段2の「つま先」は、音の種類が減って小さくなりすぎるので、少し持ち上げる
BARS = {"冬": [(6, 8, 2.5)], "階段2": [(4, 6, 1.5)]}
# 音色（EQ）: ("hs", 高さHz, dB) 高い所の棚・("pk", 高さHz, dB, Q) 山・("hp", 高さHz) いらない低音を切る
EQ = {"piano-keys": [("hp", 85), ("pk", 360, -2.0, 1.0), ("hs", 3200, 5.0)],            # 録音のピアノは暗めなので、明るく（350Hz のこもりを引き、上を持ち上げる）
      "glass-keys": [("hp", 160)], "trem-keys": [("hp", 150)]}
def biquad(kind, sr, f, g=0.0, q=0.707):
    A = 10 ** (g / 40); w = 2 * np.pi * f / sr; c, sn = np.cos(w), np.sin(w); al = sn / (2 * q)
    if kind == "pk": b = [1 + al * A, -2 * c, 1 - al * A]; a = [1 + al / A, -2 * c, 1 - al / A]
    else:
        k = 2 * np.sqrt(A) * al
        b = [A * ((A + 1) + (A - 1) * c + k), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - k)]; a = [(A + 1) - (A - 1) * c + k, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - k]
    return np.array([[b[0] / a[0], b[1] / a[0], b[2] / a[0], 1.0, a[1] / a[0], a[2] / a[0]]])
def tone(x, sr, chain):
    from scipy.signal import butter, sosfilt
    for e in chain: x = sosfilt(butter(2, e[1], "hp", fs=sr, output="sos") if e[0] == "hp" else biquad(e[0], sr, e[1], e[2], e[3] if len(e) > 3 else 0.707), x, axis=0)
    return x
def scene_mix(key, n, sr):
    """そのステムの、時間ごとの dB の線（場面の変わり目は 40 ミリ秒でつなぐ）"""
    bar = BEATS * 60 / BPM; g = np.zeros(n); fade = int(0.04 * sr)
    for name, L_, _ in SC:
        d = sum(v.get(name, 0) + v.get("全部", 0) for k, v in MIX.items() if (k == "*" and key != "vocal") or (k != "*" and (key == k or key.endswith(k))))
        g[int(B0[name] * bar * sr):int((B0[name] + L_) * bar * sr) if name != SC[-1][0] else n] = d
        for a, z, e in BARS.get(name, []) if key != "vocal" else []: g[int((B0[name] + a) * bar * sr):int((B0[name] + z) * bar * sr)] += e
    c = np.cumsum(np.concatenate([np.full(fade, g[0]), g, np.full(fade, g[-1])])); return ((c[2 * fade:] - c[:-2 * fade]) / (2 * fade))[:n]
def after(sj):
    import soundfile as sf
    j = json.load(open(sj)); mark = sj + ".after"
    assert not os.path.exists(mark), "もうかけてあります: " + mark
    for s in j["stems"] + ([dict(key="vocal", wav=j["vocal"]["wav"])] if j.get("vocal") else []):
        x, sr = sf.read(s["wav"], always_2d=True); g = scene_mix(s["key"], len(x), sr); ch = next((v for k, v in EQ.items() if s["key"].endswith(k)), None); y = x
        if ch: y = tone(y, sr, ch)
        if np.abs(g).max() > 0.01: y = y * (10 ** (g / 20))[:, None]
        if y is not x:
            pk = np.abs(y).max()
            if pk >= 0.99: print(f"  × 音が割れます: {s['key']} {pk:.2f}"); sys.exit(1)
            sf.write(s["wav"], y, sr, subtype="PCM_24"); print(f"  {s['key']}: 音量 {g.min():+.1f}〜{g.max():+.1f}dB{'・音色' if ch else ''}")
    open(mark, "w").write(json.dumps([MIX, BARS, EQ], ensure_ascii=False))


if __name__ == "__main__":
    if sys.argv[1] == "--after": after(sys.argv[2])
    else: build(sys.argv[1])
