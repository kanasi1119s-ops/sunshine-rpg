#!/usr/bin/env python3
# U17-42「夜明けの窓口（別バージョン）」（仮）— える姉さんの曲 3 の別バージョン（ボカロ・重音テト）。名前は歌詞に入れない（2026-12-24）
# 人間「夜明けの窓口を別バージョンで曲調を変えずに作ってみて」→ 曲を決める表を見せて、そのまま作った
#
# 変えない所（曲調）: テンポ132・シンセ／ベース／ドラムの音・曲1の細かい弾き方（song1_expr）・サビの旋律・テトのクリアの声・歌詞の言葉
# 変えた所:
#   物語 … 元は「朝 → 夜」。これは「夜 → 夜明け」（元の曲の、前の夜の話。最後に、元の曲の朝が来る）。言葉は元の歌詞を並べかえた
#          新しい行は1つだけ: 「閉める時間の 鐘が鳴るまで」→「東の空が 白むときまで」（夜中の場面なので）
#   調   … 夜は1音低いロ短調。夜明けで元の高さ（嬰ハ短調）へ。つなぎは F#: 夜の最後に残る音（ロ短調の5度）が、そのまま元の曲の出だしの最初の音（F#5）になる
#   和音 … 夜の Aメロはベースが下りていく（C# B A G# F#）。サビは同じ旋律の下で、ベースが上がっていく（F# G# A B C#）。夜明けと最後のサビで、元の曲の和音に帰る
#          B1（お返しが届く）は、和音の中の1本が8小節かけて上がる（G# A A# B C# D# E F#）。B2（胸の奥の雨）は、8小節かけて下りる（C# B# B A# A G# F# E）
#   旋律 … Aメロ・Bメロは新しく書いた。サビは元のまま
#   芯   … 「ねえ」の2音（高い→低い。短3度）。はじめに歌が言い、フックでは、いろいろな高さから聞こえる（2オクターブ近く跳ぶ2音の組）。
#          Aメロのすき間で答え、最後は、歌が「話を 聞かせて」と言いおわった所へ、シンセの「ねえ」が返ってくる（朝いちばんの、だれかの声）
#   形   … ひとこと4 フック8 A1 16 B1 8 サビ1 16 ソロ12 A2 8 B2 8 落ちサビ8 静けさ5 夜明け12 ラスサビ24 終わり8 ＝137小節（約4分9秒）
# この曲だけのもの: 夜明けの4小節、元の曲の出だしが「閉まった窓のむこう」から聞こえてきて、窓が開くように、こもった音が明るくなる（--after。ステムにかける）
# 使わないもの: 上がる音（キュイーン）・クラップ・歌の旋律をなぞるリード・オーケストラの楽器
# 音量の決まり: 新しい曲なので "mixRules": 2（gainDb が残響にも効く。docs/sound/composer-knobs.md の8）
# 結果（2026-12-24）: 音質の点数 歌入り 8.12・伴奏 8.05（元の曲は 8.11・8.09）。ミックスで動かした量は、下の MIX と、歌 -3.2dB（vocalLevel 0.8 に対して）
#   歌の音程は、新しく書いた場面とほかの静かな場面の 391 音を測って、60 セントをこえるずれは 0
# 元の曲で見つけたこと: 後ろの鍵盤（ソウの鍵盤）が、Bメロ・サビ2・ソロ・ラスサビで和音からずれた音になっていた（u17_19 の「52 + r」の書きまちがい）。
#   とても小さい音なので気づきにくい。この版では正しい和音で弾いている。元の曲は、人間が「直して」と言うまで変えない
# 使い方:
#   python3 assets-src/ai-songs/_gen/u17_42_eru_madoguchi_b.py 出力.json            … 歌入り（VB_VOCAL=0 で伴奏だけ。歌のかわりに「ねえ」のシンセが入る）
#   python3 assets-src/ai-songs/_gen/u17_42_eru_madoguchi_b.py --after 曲.stems.json … 書き出したステムに、場面ごとの音量（MIX）と「窓が開く」音をかける（ミックスダウンの前に1回だけ）
#   python3 assets-src/ai-songs/_gen/u17_42_eru_madoguchi_b.py --bgm 曲-bgm.stems.json 歌のかわりのシンセ.flac … 伴奏だけの版の表を直す
import sys, os, json, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "../../../tools/composer"))
import song1_expr as SX
SX.QUAL.insert(0, ("mM7", [0, 3, 7, 11]))                                         # 短3和音＋長7度（B2 の雨の2小節め）
from song1_expr import Song1, chord as pc_chord

BPM = 132; BEATS = 4; VOCAL = os.environ.get("VB_VOCAL", "1") == "1"
random.seed(1224)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
nm = lambda p: f"{NAMES[p % 12]}{p // 12 - 1}"
fmt = lambda b: f"{round(b, 4):g}"
def N(s): return NAMES.index(s[:-1]) + 12 * (int(s[-1]) + 1)
def TR(name, tr):
    """和音の名前を tr 半音動かす（# で書く）"""
    if not tr: return name
    def f(x):
        r = x[:2] if len(x) > 1 and x[1] == "#" else x[:1]; return NAMES[(NAMES.index(r) + tr) % 12] + x[len(r):]
    a = name.split("/"); return f(a[0]) + ("/" + f(a[1]) if len(a) > 1 else "")

# ================= 場面と和音 =================（高さは全部、元の曲の嬰ハ短調で書き、夜は1音下げる）
NIGHT = -2
CHS = [("ひとこと", "intro", NIGHT, ["C#m7", "C#m7", "Aadd9", "Bsus4"]),
       ("フック", "drop", NIGHT, ["C#m7", "Amaj9", "Bsus4", "B", "G#m7", "C#m7", "Amaj7", "B6"]),
       ("A1", "verse", NIGHT, ["C#m9", "Bsus4", "Amaj9", "E/G#", "F#m9", "E/G#", "Amaj9", "Bsus4",
                                "C#m9", "C#m7/B", "Amaj9", "E/G#", "F#m9", "G#m7", "Amaj9", "Bsus4"]),
       ("B1", "pre", NIGHT, ["C#m", "A/C#", "C#m6", "C#m7", "F#m9", "G#m7", "Amaj9", "Bsus4"]),
       ("サビ1", "chorus", NIGHT, ["F#m9", "E/G#", "Amaj9", "Bsus4", "C#m9", "Eadd9", "Amaj9", "B6",
                                   "F#m9", "E/G#", "Amaj9", "C#m7/G#", "C#m9", "Eadd9", "B6", "C#m7"]),
       ("ソロ", "solo", NIGHT, ["C#m7", "Amaj9", "Bsus4", "B", "Amaj9", "E/G#", "F#m9", "G#m7", "Amaj9", "Bsus4", "G#m7", "C#m9"]),
       ("A2", "verse", NIGHT, ["Amaj9", "G#m7", "Amaj9", "G#m7", "F#m9", "G#m7", "Amaj9", "Bsus4"]),
       ("B2", "pre", NIGHT, ["C#m", "C#mM7", "C#m7", "C#m6", "Amaj9", "E/G#", "F#m9", "Bsus4"]),
       ("落ちサビ", "bridge", NIGHT, ["Amaj9", "E/G#", "F#m9", "G#m7", "Amaj9", "E/G#", "B6", "C#m7"]),
       ("静けさ", "bridge", NIGHT, ["C#m7", "E/G#", "Aadd9", "Bsus4", "C#m7"]),
       ("夜明け", "verse", 0, ["Esus2", "C#m7", "Esus2", "C#m7", "Asus2", "Bsus4", "C#m7", "E/G#", "Asus2", "Bsus4", "C#m7", "E/G#"]),
       ("ラスサビ", "chorus", 0, ["Aadd9", "C#m7", "Aadd9", "C#m7", "Aadd9", "C#m7", "Aadd9", "C#m7",
                                  "F#m9", "E/G#", "Amaj9", "C#m7/G#", "C#m9", "Eadd9", "B6", "C#m7",
                                  "Amaj9", "E/G#", "F#m9", "C#m7", "Amaj9", "E/G#", "F#m9", "Bsus4"]),
       ("終わり", "outro", 0, ["Aadd9", "C#m7", "Aadd9", "C#m7", "C#m7", "Aadd9/C#", "Esus2", "Esus2"])]
SC = [(n_, len(c_), k_) for n_, k_, _, c_ in CHS]
B0 = {}; TOTAL = 0; CN = []; TRB = []
for n_, k_, tr_, c_ in CHS:
    B0[n_] = TOTAL; TOTAL += len(c_); CN += [TR(x, tr_) for x in c_]; TRB += [tr_] * len(c_)
assert TOTAL == 137, TOTAL
LEN = {n_: L_ for n_, L_, _ in SC}
KEY = {NIGHT: [(p + NIGHT) % 12 for p in SX.SONG1_KEY], 0: SX.SONG1_KEY}            # ロ短調（ニ長調）／嬰ハ短調（ホ長調）の音
PC = [pc_chord(c) for c in CN]                                                       # (根音, 和音の音, ベース)
def where(b):
    for n_, L_, k_ in SC:
        if B0[n_] <= b < B0[n_] + L_: return n_, b - B0[n_], L_, k_

# ================= 音を置く道具 =================
ROLES = {}
def ev(role, t, L, p, v, mk=""): ROLES.setdefault(role, []).append((round(t, 4), L, int(p), int(max(30, min(120, v))), mk))
def acc(t):
    pos = round((t % 1) * 4) % 4; return (100, 74, 86, 70)[pos] + (6 if abs(t % BEATS) < 1e-6 else 0) + random.gauss(0, 4)
def H(b, s): return N(s) + TRB[b]                                                     # 嬰ハ短調で書いた音の名前 → その場面の高さ
S1 = Song1()
def s1(b, hand, role, src, vs=1.0, lo=None, hi=None, chord=None, pick=None):
    """曲1の src 小節の弾き方（リズム・強さ・和音の中の役わり）を、その小節の和音に当てはめて置く。pick: 使う拍の条件"""
    for t, L, p, v in S1.part(hand, src, chord or CN[b], KEY[TRB[b]], b * BEATS, vel_scale=vs, lo=lo, hi=hi):
        if pick is None or pick(t - b * BEATS): ev(role, t, L, p, v)
GRID = {}
def lane(inst, b, pat):
    assert len(pat) == 16, (inst, b, pat, len(pat))
    g = GRID.setdefault(inst, {})
    for k, ch in enumerate(pat):
        if ch != ".": g[b * 16 + k] = ch
def dr(b, k="", s="", h="", c="", r="", t=""):
    """ドラムの1小節（16マス）。k キック・s スネア・h ハット・c クラッシュ・r ライド・t タム（1 高い 〜 4 低い）"""
    for inst, pat in (("kick", k), ("snare", s), ("hihat", h), ("crash", c), ("ride", r), ("tom", t)):
        if pat: lane(inst, b, pat)
def dr1(b, src, keep=("kick", "snare", "hihat")):
    """曲1の src 小節のドラム"""
    for t, inst, v in S1.drums(src, 0):
        if inst in keep:
            k = int(round(t * 4)); a = (k % 4 == 0) if inst != "hihat" else (k % 2 == 0); GRID.setdefault(inst, {})[b * 16 + k] = "X" if a else "x"

# ---- 和音の鍵盤（ソウの鍵盤）: 前の和音から近い所へ動く4声。top を書くと、いちばん上の音を決められる ----
_pv = [None]
def voic(b, n=4, lo=54, hi=77, top=None):
    pcs = PC[b][1]; ps = [p for p in range(lo, hi + 1) if p % 12 in pcs]; best = None
    import itertools
    for c in itertools.combinations(ps, n):
        if top is not None and c[-1] != top: continue
        if len({p % 12 for p in c}) < min(n, len(pcs)): continue
        gaps = [y - x for x, y in zip(c, c[1:])]
        if min(gaps) < 2 or max(gaps) > 9: continue
        cost = sum(abs(x - y) for x, y in zip(c, _pv[0])) if _pv[0] and len(_pv[0]) == n else abs(sum(c) / n - 65) * 2
        cost += 3 * sum(1 for g in gaps if g == 2) + 0.4 * abs(sum(c) / n - 65)
        if best is None or cost < best[0]: best = (cost, c)
    assert best, (b, CN[b], top); _pv[0] = best[1]; return list(best[1])
def keys(b, v=58, L=4.0, t=0.0, mk="<", top=None, n=4, vs=None, role="keys"):
    for p in (vs or voic(b, n, top=top)): ev(role, b * 4 + t, L, p, v + (5 if vs is None and p == max(_pv[0]) else 0), mk)
def stab(b, hits, v=78, L=0.4):
    """刻む和音。hits: [(拍, 強さの足し引き)]"""
    ps = voic(b, 3, 59, 79)
    for t, dv in hits:
        for p in ps: ev("stab", b * 4 + t, L, p, v + dv, "'")
def root(b, lo=26): return lo + ((PC[b][2] - lo) % 12)
def fifth5(b, v=56, L=4.0, mk="<", role="lh5", t=0.0):
    """左手の5度（元の曲の夜の場面と同じ形）"""
    r = 47 + ((PC[b][2] - 47) % 12); ev(role, b * 4 + t, L, r, v, mk); ev(role, b * 4 + t, L, r + 7, v, mk)

# ---- 跳ぶシンセ: 1小節を16マスで書く。音の名前（元の高さ）・「.」＝休み・「-」＝のばす。2音目は「+」で重ねる ----
def jump(b, cells, v=0, head=None, gain=1.0, role="jump", mk_long=">"):
    """head: 強く打つマス（なければ拍の位置の強さ）。大きく跳び上がる所は少し強く"""
    cs = cells.split(); assert len(cs) == 16, (b, len(cs), cells); i = 0; prev = None
    while i < 16:
        c = cs[i]
        if c in ".-": i += 1; continue
        L = 1
        while i + L < 16 and cs[i + L] == "-": L += 1
        ps = [N(x) + TRB[b] for x in c.split("+")]; p = ps[0]; t = b * 4 + i * 0.25
        a = (108 if i in head else 78) if head is not None else (104, 72, 86, 70)[i % 4]
        a += (6 if i == 0 else 0) + (6 if prev is not None and p - prev >= 8 else 0) + random.randint(-5, 5) + v
        ev(role, t, L * 0.25, p, a * gain, mk_long if L >= 3 else "")
        for q in ps[1:]: ev(role + "2", t, L * 0.25, q, (a - 14) * gain, mk_long if L >= 3 else "")
        prev = p; i += L
TRE = (0, 3, 6, 8, 11, 14)                                                           # 3・3・2・3・3・2 の頭（「ねえ」の組の頭）
def pulse(b, v=0, ups=(6, 14), role="left"):
    """左手の16分の刻み（根音。ups のマスは5度かオクターブ）＝ためしの跳ぶシンセと同じ形"""
    r = 38 + ((PC[b][2] - 38) % 12)
    for k in range(16): ev(role, b * 4 + k * 0.25, 0.25, r + ((12 if b % 2 else 7) if k in ups else 0), acc(k * 0.25) + v)

# ================= 伴奏 =================
SRC = (13, 14, 15, 16, 17, 18, 19, 20)
# ---------- ひとこと: 歌とシンセ1つ。歌の「ねえ」に、1オクターブ上のシンセが小さく返る。4小節めで跳びはじめる ----------
b = B0["ひとこと"]
fifth5(b, 72, 8.0, ""); fifth5(b + 2, 72, 4.0, ""); fifth5(b + 3, 74, 4.0, "")
jump(b + 1, "E5 - - - C#5 - - - . . . . E6 - C#6 .", -16)
jump(b + 3, ". . . . . . . . E5 C#5 . E6 C#5 . G#6 E5", 0, head=(8, 11, 14))
dr(b + 3, k="..............x.", s="............o.xX", h="........o.o.x.x.")
# ---------- フック: 灯りがひとつ。「ねえ」の2音が、いろいろな高さから聞こえる（跳ぶ組）。左手は16分の刻み ----------
HOOK = ["E6+G#5 C#5 . E6 C#5 . G#6+C#6 E5 F#6 C#5 . E6 B4 . C#6+G#5 G#4",
        "E6+B5 A4 . C#6 A4 . B5+E5 - - . E5 E5 C#6 . B5 E5",
        "F#6+B5 B4 . F#6 B4 . B6+E6 F#5 G#6 E5 . F#6 B4 . E6+B5 F#4",
        "D#6+B5 F#4 . B5 B5 . F#5+B4 - - . B5 D#6 F#6 F#6 D#6 F#5",
        "D#6+G#5 B4 . D#6 B4 . F#6+B5 D#5 G#6 B4 . B6 D#5 . G#6+D#6 B4",
        "G#6+E6 C#5 . E6 C#5 . C#6+G#5 - - . E5 B5 E6 . C#6 E5",
        "E6+C#6 E5 C#6 C#6 A5 A4 E6 . G#6+C#6 G#5 E6 E6 C#6 C#5 A5 B5",
        "F#6+B5 F#5 . D#6 D#5 . B5 B4 G#6+D#6 - - - . . . ."]
b = B0["フック"]
for i, c in enumerate(HOOK):
    x = b + i; last = i == 7
    jump(x, c, 0, head=TRE if i not in (6,) else (0, 4, 8, 12, 14))
    if not last: pulse(x)
    else:
        r = 38 + ((PC[x][2] - 38) % 12)
        for k in range(8): ev("left", x * 4 + k * 0.25, 0.25, r, acc(k * 0.25))
        ev("left", x * 4 + 2, 1.0, r, 104, ">")
    s1(x, "B", "bass", SRC[i], 1.0, lo=28, hi=47, pick=(lambda t: t < 2.2) if last else None)
    keys(x, 52, 3.5 if not last else 2.5, mk=">" if i % 4 == 3 else "")
    dr(x, k="X...x...X...x..." if not last else "X...x...X.......", s=("....X.......X...", "....X.......X..o", "....X.......X...", "....X..o..o.X.xX")[i % 4] if not last else "....X...X.......",
       h="x.X.x.X.x.X.x.X." if i % 4 != 3 else "x.X.x.X.x.X.....", c="X..............." if i == 0 else "")
# ---------- A1: 夜が更ける。歌は長い音。4小節ごとに1つずつ増える（左手とベース → ハットとスネア → 泡 → 鍵盤） ----------
b = B0["A1"]
KH = ("x.........o.....", "x......o..o.....", "x.........o.....", "x.......o.x.....")
for i in range(16):
    x = b + i; part = i // 4
    s1(x, "L", "left", (5, 6, 7, 8, 5, 6, 7, 8, 9, 10, 11, 14, 9, 10, 15, 16)[i], (0.84, 0.86, 0.9, 0.94)[part], lo=38, hi=62)
    r = root(x, 28); nx = root(x + 1, 28) if i < 15 else r
    ev("bass", x * 4, 2.5, r, 86 + part * 3, ">" if i % 2 else ""); ev("bass", x * 4 + 2.5, 1.0, r, 68, "")
    if i % 2: ev("bass", x * 4 + 3.5, 0.5, r + (7 if r + 7 <= 45 else -5) if abs(nx - r) > 4 else (r + nx) // 2 if (r + nx) // 2 % 12 in KEY[NIGHT] else r, 74)
    dr(x, k=KH[i % 4], h=("..o...o...o...o.", "..x...x...x...x.", "x.o.x.o.x.o.x.o.", "x.x.x.x.x.x.x.x.")[part], s="" if part == 0 else "........x......." if part < 3 else "........X.....o.")
    if part == 3: keys(x, 46 + (i - 12) * 4, mk="<" if i == 12 else "")
    elif part == 1 and i % 2 == 0: keys(x, 40, 8.0 if i == 4 else 8.0, mk="<", vs=voic(x, 3))
jump(b + 3, ". . . . . . . . . . B5 - G#5 - - -", -14)                                         # 「ねえ」の形の答え（短3度下がる2音）
jump(b + 7, ". . . . . . . . . . E6 - C#6 - - -", -14)
# みどりの泡: 小さく上へのぼる。だんだん多く
BUB = ["G#4 B4 . . . . . . . . . . C#5 G#5 . .", ". . . . E5 B5 . . . . . . . . G#5 E6", ". . A4 E5 . . C#5 B5 . . . . . . E5 C#6", "E4 B4 E5 . G#4 E5 B5 . B4 G#5 E6 . E5 B5 G#6 -"]
for i, c in enumerate(BUB): jump(b + 8 + i, c, (-30, -28, -26, -14)[i])
jump(b + 15, ". . . . . . . . . . B4 F#5 . B5 E6 F#6", -12, head=(10, 13, 15))
dr(b + 15, s="............o.x.")
# ---------- B1: お返しのグラス。和音の中の1本が8小節かけて上がる ----------
b = B0["B1"]
UP = [[52, 61, 64, 68], [52, 61, 64, 69], [52, 61, 64, 70], [52, 61, 64, 71], [57, 64, 68, 73], [59, 66, 68, 75], [61, 68, 71, 76]]
for i in range(8):
    x = b + i; t0 = x * 4
    if i < 7:
        for k, p in enumerate(UP[i]): ev("keys", t0, 4.0, p + NIGHT, (62 if k < 3 else 84) + i * 3, "<" if i % 2 == 0 else "")
    else:                                                                              # F#→E#（ロ短調では E→D#）: サビの前に、調の外の音が1つだけ光る
        for p, L, t in ((64, 2, 0), (71, 2, 0), (78, 2, 0), (65, 0.9, 2), (71, 0.9, 2), (77, 0.9, 2)): ev("keys", t0 + t, L, p + NIGHT, 88 if p > 74 else 78, "" if t == 0 else "'")
    s1(x, "L", "left", (9, 10, 11, 14, 13, 16, 17, 18)[i], 0.94 + i * 0.015, lo=38, hi=62, pick=(lambda t: t < 2.9) if i == 7 else None)
    r = root(x, 26)
    if i < 7:
        for q in range(8): ev("bass", t0 + q * 0.5, 0.46, r + (12 if i >= 4 and q in (3, 7) else 0), (98, 70, 84, 74)[q % 4] + i * 2, "'" if q % 2 else "")
    else:
        for q in range(4): ev("bass", t0 + q * 0.5, 0.46, r, 108 - (q % 2) * 20)
        ev("bass", t0 + 2, 0.9, 25 + 12 + NIGHT, 112)
    dr(x, k="X...x...x...x..." if i < 7 else "X...X...X.......", h=("x...x...x...x...", "x.o.x.o.x.o.x.o.", "x.x.x.x.x.x.x.x.", "x.X.x.X.x.X.x.X.")[i // 2] if i < 7 else "x.X.x.X.........",
       s=("", "", "............o...", "............o.o.", "....x.......x...", "....x.......x.o.", "....X.......X.xx", "....X.x.X.......")[i], c="X..............." if i == 0 else "")
# すき間で「はい」（低い→高い。上がる3度。「ねえ」の逆）
for i, c in ((1, ". . . . . . . . . . . . C#5 E6 - -"), (3, ". . . . . . . . . . . . E5 G#6 - -"), (5, ". . . . . . . . . . . B4 D#6 . B5 D#6")): jump(b + i, c, -16 + i, head=(12, 13))
# ---------- サビ1: 元の旋律。和音は新しく、ベースが階段を上がる ----------
def chorus(name, i0, n, riff=0.86, heavy=False, fine=False, key_v=56, src=SRC, orig=False):
    """曲1の本編の弾き方（右手は歌の下で小さく・左手・ベース・ドラム）を、その場面の和音で。orig: 元の曲の和音の所（曲1の音のまま）
    fine: ハットを16分まじりに（ライドは使わない。この電子ドラムのライドは、鳴らした場面だけ音質の点数が 0.6 下がった）"""
    for i in range(i0, i0 + n):
        x = B0[name] + i; sr = src[i % 8]
        s1(x, "R", "riff_bg", sr, riff); s1(x, "L", "left", sr, 0.95, lo=None if orig else 38, hi=None if orig else 62)
        if not heavy: s1(x, "B", "bass", sr, 1.0, lo=28, hi=47)
        dr1(x, sr, keep=("kick", "snare") if fine else ("kick", "snare", "hihat"))
        if fine: dr(x, h=("xoX.xoX.xoX.xoX.", "xoX.xoX.xoX.x.X.")[i % 2])
        if key_v: keys(x, key_v, mk=("<", "", "", ">")[i % 4])
        if heavy:
            t0 = x * 4; r = root(x, 26)
            for q in range(4):
                ev("hkick", t0 + q, 0.9, r + (12 if r < 28 else 0), 112 if q == 0 else 102)
                ev("tail", t0 + q + 0.5, 0.45, r + (12 if r < 28 else 0), 100, "")
            if i < 16: stab(x, [(0, 14), (0.75, 0), (1.5, 0), (2, 14), (2.75, 0), (3.5, -4)], 76, 0.5)      # 終わりの8小節は、広がる和音ときらめきに席をゆずる
def stairs(name, bars):
    """曲1のベースは、2小節めの後ろ半分で5度下へ下りる。階段を上がっていくように聞かせたいので、その所だけ同じ段（ベースの音）にとどまり、次の段へ1歩だけ進む"""
    for i in bars:
        x = B0[name] + i; r = root(x, 28); nx = root(x + 1, 28); nx += 12 if nx < r - 2 else 0; k = KEY[TRB[x]]
        ROLES["bass"] = [e for e in ROLES["bass"] if not (x * 4 <= e[0] < x * 4 + 4)]
        step = next((p for p in range(nx - 1, r, -1) if p % 12 in k), r)
        for t, L_, p, v in ((0, 0.75, r, 106), (0.75, 0.75, r, 70), (1.5, 0.5, r, 86), (2, 1.0, r, 102), (3, 0.5, r, 92), (3.5, 0.5, step, 84)): ev("bass", x * 4 + t, L_, p, v + random.randint(-3, 3))
b = B0["サビ1"]
chorus("サビ1", 0, 8, key_v=60); chorus("サビ1", 8, 8, fine=True, key_v=64); stairs("サビ1", (1, 3, 5, 9, 13))
dr(b, c="X..............."); dr(b + 8, c="X...............")
for i, c in ((1, ". . . . . . . . . . . . . . E6 C#5"), (3, ". . . . . . . . . . . C#6 E5 . E6 C#5"), (5, ". . . . . . . . . . . . . . B5 G#4"), (7, ". . . . . . . . . . . D#6 B4 . G#6 D#5"),
             (9, ". . . . . . . . . . . . E5 B5 E6 -"), (11, ". . . . . . . . . . . E6 C#5 . C#6 E5"), (13, ". . . . . . . . . . . . . . E6 B4"), (15, ". . . . . . . . E5 C#5 . E6 C#5 . G#6+E6 E5")):
    jump(b + i, c, -20 if i < 8 else -14, head=TRE)
dr(b + 7, s=".............ox."); dr(b + 15, s="....X...o.X.XoXX", t="........1.2.3.4.")
# ---------- ソロ: 泡がはねる。跳ぶシンセが前へ（フックの形 → 泡とプラックのかけ合い → キメ） ----------
b = B0["ソロ"]
SOLO = ["E6+G#5 C#5 C#6 C#6 E4 G#5 G#6+C#6 E5 F#6 C#5 E6 E6 B4 B5 C#6+G#5 G#4",
        "E6+B5 A4 A5 C#6 A4 E5 B6+G#6 E5 G#6 A4 E5 G#5 C#6 E6 B5+E5 E4",
        "F#6+B5 B4 B5 B5 F#4 B5 B6+E6 F#5 G#6 E5 F#6 F#6 B4 F#5 E6+B5 F#4",
        "D#6+B5 F#4 F#5 B5 D#5 F#6 B6+F#6 - - . B5 D#6 F#6 B5 D#6 F#5",
        "A4 E5 C#6 - . . . . . . E5 B5 E6 . G#6 -", "G#4 E5 B5 - . . . . . . B4 G#5 E6 . B6 -",
        "F#4 C#5 A5 - E5 C#6 . . F#5 E6 . . A5 G#6 . .", "G#4 D#5 B5 D#6 F#5 F#6 B4 B5 D#5 D#6 F#5 F#6 G#5 G#6 B5 B6",
        "E6+C#6 A4 . C#6+A5 A4 . B6+E6 - - . E6+C#6 A4 . . B5+E5 -", "F#6+B5 B4 . E6+B5 B4 . B6+F#6 - - . F#6+B5 B4 . . E6+B5 -",
        "G#6+D#6 G#4 . F#6+B5 G#4 . B6+D#6 - - . G#6+D#6 G#4 F#6 D#6 B5 G#5", "G#6+E6 E5 C#5 G#4 E6 C#5 G#4 E4 C#6+G#5 - - - . . . ."]
PLK = {4: ". . . . B5 . G#5 E5 G#5 - . . . . . .", 5: ". . . . G#5 . E5 B4 E5 - . . . . . .", 6: ". . . . . . . . . . . . . . . ."}
for i, c in enumerate(SOLO):
    x = b + i; part = i // 4
    jump(x, c, 2, head=TRE if part != 1 else None)
    if i in PLK: jump(x, PLK[i], -8, role="pluck")
    if part == 0: pulse(x)
    elif part == 1: s1(x, "L", "left", SRC[i % 8], 1.0, lo=38, hi=62)
    if part < 2: s1(x, "B", "bass", SRC[(i + 2) % 8], 1.02, lo=28, hi=47); keys(x, 54, mk=("<", "", "", ">")[i % 4])
    if part == 0:
        dr(x, k=("X.....x.x.X.....", "X..x....x.X...x.")[i % 2], s=("....X..o.o..X..o", "....X.......X.o.")[i % 2], h="x.X.x.X.x.X.x.X.", c="X..............." if i == 0 else "")
    elif part == 1:
        dr(x, k="X...x...X...x...", s="....X.......X..." if i < 7 else "....X...X.X.XxXX", h=("x.X.xoX.x.X.xoX.", "xoX.x.X.xoX.x.X.")[i % 2])
    elif i < 11:                                                                       # キメ: 跳ぶシンセ・ベース・ドラムが同じ所で（0・3・6マス。後ろ半分は刻む）
        r = root(x, 28)
        for t, L in ((0, 0.7), (0.75, 0.7), (1.5, 0.9), (2.5, 0.45), (3.0, 0.45), (3.5, 0.45)): ev("bass", x * 4 + t, L, r + (12 if t == 3.5 else 0), 112 if t < 2 else 92)
        stab(x, [(0, 20), (0.75, 12), (1.5, 20)], 80, 0.6)
        for k in range(10, 16): ev("left", x * 4 + k * 0.25, 0.25, 38 + ((PC[x][2] - 38) % 12), acc(k * 0.25))
        dr(x, k="X..X..X...x...x.", s="X..X..X.....X..." if i == 10 else "...X..X.....X...", c="X..............." if i == 8 else "......X........." if i == 10 else "", h="..........x.x.x.")
    else:                                                                              # グラスが空になる: 3オクターブ下りて、のばして消える
        ev("bass", x * 4, 2.0, root(x, 28), 104, ">"); stab(x, [(0, 16), (2, 6)], 78, 0.9)
        for k in range(8): ev("left", x * 4 + k * 0.25, 0.25, 38 + ((PC[x][2] - 38) % 12), acc(k * 0.25) - k * 2)
        dr(x, k="X.......X.......", s="....X...........", h="x.x.x.x.........", t="....1.2.3.4.....")
# ---------- A2: 夜中の判子。半分のノリ。歌の1小節ごとに「ぽん」（4拍め） ----------
b = B0["A2"]
for i in range(8):
    x = b + i; t0 = x * 4; r = root(x, 26); r = r + 12 if r < 28 else r; last = i == 7
    ev("bass", t0, 1.25, r, 106); ev("bass", t0 + 1.5, 0.45, r, 78, "'"); ev("bass", t0 + 2.25, 0.7, r + (7 if r < 34 else -5), 84); ev("bass", t0 + 3, 0.45, r + 12, 96, "'")
    if i % 2: ev("bass", t0 + 3.75, 0.25, root(x + 1, 28) + (-1 if (root(x + 1, 28) - 1) % 12 in KEY[NIGHT] else 2) if not last else r, 72)
    stab(x, [(0.75, 0), (1.5, 6), (2.75, -2)] if i % 2 == 0 else [(0.75, 0), (1.25, -4), (2.25, 4)], 62 + (i // 4) * 4, 0.35)
    s1(x, "L", "left", (6, 8, 6, 8, 10, 12, 14, 16)[i], 0.86, lo=38, hi=62)
    dr(x, k="X.....x.....X..." if i % 2 == 0 else "X..x..x.....X...", s="........X......." if i % 4 != 3 else "........X.....oo", h=("x.o.xox.o.x.o.o.", "x.ox.xo.x.o.oxo.")[i % 2].replace("ox.xo", "o.xo.") if i % 2 == 0 else "x.o.x.o.xox.o.o.",
       t="............4..." if not last else "..............4.")
    ev("stab", t0 + 3 if not last else t0 + 3.5, 0.3, r + 24, 88, "'"); ev("stab", t0 + 3 if not last else t0 + 3.5, 0.3, r + 31, 82, "'")   # 判子の「ぽん」
for i, c in ((3, ". . . . . . . . . . . . . . D#6 B4"), (5, ". . . . . . . . . . . . . B4 F#5 D#6"), (6, ". . . . . . . . . . . . A4 E5 C#6 .")): jump(b + i, c, -18)
# ---------- B2: 胸の奥の雨。和音の中の1本が8小節かけて下りる。しずく（オクターブずつ落ちる3音）が、だんだん増える ----------
b = B0["B2"]
DN = [[52, 64, 68, 73], [52, 64, 68, 72], [52, 64, 68, 71], [52, 64, 68, 70], [59, 61, 64, 69], [59, 64, 68], [57, 61, 64, 66], [54, 59, 64]]
RAIN = [[(11, "G#6")], [(12, "E6")], [(7, "C#6"), (12, "G#6")], [(6, "G#6"), (13, "E6")], [(3, "E6"), (8, "B6"), (13, "C#6")], [(2, "B6"), (6, "G#6"), (12, "E6")],
        [(1, "A6"), (5, "E6"), (9, "C#6"), (13, "G#6")], [(0, "F#6"), (3, "B6"), (6, "E6"), (9, "F#6"), (12, "B5")]]
for i in range(8):
    x = b + i; t0 = x * 4
    for k, p in enumerate(DN[i]): ev("keys", t0, 4.0, p + NIGHT, (60 if p != max(DN[i]) else 84) + (i % 4) * 2, "<" if i % 2 == 0 else "")
    for k, s in RAIN[i]:
        for j in range(3):
            if k + j < 16: ev("jump", t0 + (k + j) * 0.25, 0.25, N(s) + NIGHT - 12 * j, (84, 68, 54)[j] + i * 1.5)
    if i < 4: fifth5(x, 58, 4.0, "" if i else "<")
    else: s1(x, "L", "left", (9, 10, 13, 16)[i - 4], 0.9, lo=38, hi=62)
    r = root(x, 26); r = r + 12 if r < 28 else r
    ev("bass", t0, 1.75, r, 90 + i, "" if i % 2 else ">"); ev("bass", t0 + 2, 1.5 if i % 2 else 1.75, r, 76 + i, "")
    if i % 2: ev("bass", t0 + 3.5, 0.5, r + (7 if r < 34 else -5), 74)
    dr(x, k=("X.......x.......", "X.......x.x.....")[i % 2], s="" if i < 2 else "............o..." if i < 4 else "....x.......x..." if i < 7 else "....x.......o...",
       h=("..o...o...o...o.", "o.x.o.x.o.x.o.x.")[i // 4])
# ---------- 落ちサビ: 楽器を減らして、歌を近く。鍵盤の和音・長いベース・遠い「ねえ」だけ ----------
b = B0["落ちサビ"]
for i in range(8):
    x = b + i; t0 = x * 4; r = root(x, 28)
    keys(x, 58 + (i // 4) * 5, mk=("<", "", "", ">")[i % 4])
    ev("bass", t0, 3.5 if i % 2 else 4.0, r, 84 + (i // 4) * 4, "")
    s1(x, "L", "left", (5, 6, 7, 8, 9, 10, 11, 14)[i], 0.74 + (i // 4) * 0.08, lo=38, hi=62, pick=(lambda t: t >= 2) if i < 4 else None)
    dr(x, k="x..............." if i < 4 else "x.......o.......", h="" if i < 4 else "..o...o...o...o.")
for i, c in ((1, ". . . . . . . . . . . . B5 - G#5 -"), (3, ". . . . . . . . . . . . B5 - G#5 -"), (7, ". . . . . . . . . . E6 - C#6 - - -")): jump(b + i, c, -20)
# ---------- 静けさ: 左手だけ。歌が終わると F# が1つだけ残り、夜明けの1小節めへのびて、元の曲の最初の音（F#5）につながる ----------
b = B0["静けさ"]
for i in range(5): fifth5(b + i, 68 - i, 4.0, "")
ev("lh5", (b + 4) * 4 + 2, 2.0, N("G#4") + NIGHT, 70, ""); ev("lh5", (b + 5) * 4, 3.25, N("G#4") + NIGHT, 78, "")      # F#4（ロ短調の5度。左手の F#3 の1オクターブ上）。夜明けの頭で、もう1度だけ
# ---------- 夜明け: 元の曲の出だし（曲1の1〜4小節）が、閉まった窓のむこうから。4小節で窓が開く → 元の Aメロ ----------
b = B0["夜明け"]
for i in range(4):
    x = b + i; s1(x, "R", "riff", i + 1, 1.0, chord=SX.SONG1_CH[i]); s1(x, "L", "riff", i + 1, 1.0, chord=SX.SONG1_CH[i]); dr1(x, i + 1, keep=("hihat",))
    if i >= 1: dr(x, k="X...x...x...x..." if i < 3 else "X...x...X...x.x.")                    # 外のキックが、こもって聞こえはじめる
    if i == 3: dr(x, s="............o.x.")
for i in range(8):
    x = b + 4 + i; src = 5 + i
    s1(x, "L", "left", src, 1.0); dr1(x, src, keep=("kick", "hihat") if i < 4 else ("kick", "snare", "hihat")); s1(x, "B", "bass", src, 0.96 if i < 4 else 1.02, lo=28, hi=47)
    if i >= 4: s1(x, "R", "riff_bg", src, 0.82 + (i - 4) * 0.02); keys(x, 48 + (i - 4) * 4, 4.0 if i < 7 else 3.0, mk="<" if i == 4 else "")
    if i == 0: dr(x, c="X...............")
x = b + 11; GRID["kick"] = {k: c for k, c in GRID["kick"].items() if not (x * 16 + 12 <= k < x * 16 + 16)}
dr(x, s="....X..o..x.....", t="............1.2.")
# ---------- ラスサビ: 元の高さ・元の和音・曲1の音のまま（8）→ 夜の和音を朝の高さで（8）→ 新しい終わり方（8） ----------
b = B0["ラスサビ"]
def wide(b, v):
    ps = [p + 12 for p in _pv[0][1:]]                                                    # 鍵盤の和音の1オクターブ上を、左右に大きく開いて
    for p in ps: ev("wide", b * 4, 4.0, p, v, "<" if b % 2 == 0 else ">")
def sparkle(b, src, v=0.7):
    top = {}
    for t, L_, p, vv in S1.part("R", src, CN[b], KEY[TRB[b]], b * BEATS, vel_scale=v): top[t] = max(top.get(t, (0, 0, 0)), (p, L_, vv))
    for t, (p, L_, vv) in top.items(): ev("sparkle", t, L_, p + 12 if p + 12 <= 95 else p, vv)
chorus("ラスサビ", 0, 8, riff=0.9, heavy=True, key_v=56, orig=True)
chorus("ラスサビ", 8, 8, riff=0.86, heavy=True, fine=True, key_v=58)
chorus("ラスサビ", 16, 7, riff=0.84, heavy=True, fine=True, key_v=62)
_pv[0] = None
for i in range(8, 23): voic(b + i); wide(b + i, 58 + (i - 8) // 2)
for i in range(16, 23): sparkle(b + i, SRC[i % 8])
for i in (0, 8, 16): dr(b + i, c="X...............")
dr(b + 4, c="X..............."); dr(b + 20, c="X...............")
dr(b + 7, s="....X.....x.XoXX"); dr(b + 15, s="....X...o.X.XoXX", t="........1.2.3.4.")
for i, c in ((1, ". . . . . . . . . . . . . . E6 C#5"), (3, ". . . . . . . . . . . E6 C#5 . G#6 E5"), (5, ". . . . . . . . . . . . . . E6 C#5"), (7, ". . . . . . . . . . . E6 C#5 . C#6 E5"),
             (9, ". . . . . . . . . . . . C#5 E6 G#6 -"), (11, ". . . . . . . . . . . E6 C#5 . G#6 E5"), (13, ". . . . . . . . . . . . . . E6 B4"), (15, ". . . . . . . . . . . E6 C#5 . G#6 E5"),
             (17, ". . . . . . . . . . . . . . B5 E6"), (19, ". . . . . . . . . . . C#5 E6 . E5 G#6"), (21, ". . . . . . . . . . . . . . B4 E6")):
    jump(b + i, c, -12, head=TRE)
x = b + 23                                                                             # 最後の小節: 頭の1つで全部止まり、歌だけ「きかせて」
s1(x, "R", "riff_bg", 13, 0.86, pick=lambda t: t < 0.3); ev("hkick", x * 4, 0.9, 35, 114); ev("bass", x * 4, 1.0, 35, 104, ">"); stab(x, [(0, 18)], 78, 0.6); dr(x, k="X...............", s="X...............", c="X...............")
# ---------- 終わり: 「話を 聞かせて」に、シンセの「ねえ」が返ってくる。最後の2音は、元の曲のいちばん最初の2音（F#5・E4） ----------
b = B0["終わり"]
keys(b, 62, 8.0, mk=">"); ev("bass", b * 4, 6.0, root(b, 28), 92, ">"); dr(b, k="X...............", c="X...............")
jump(b, ". . . . E5 - - - C#5 - - - - - . .", -8, mk_long=">")                              # 「ねえ」（はじめの歌と同じ形。1オクターブ上）
s1(b + 1, "L", "left", 2, 0.8)
jump(b + 2, ". . . . E6 - C#6 - - - . . . . . .", -20, mk_long=">"); s1(b + 2, "L", "left", 3, 0.78)
s1(b + 3, "L", "left", 4, 0.82); s1(b + 3, "R", "riff_bg", 4, 0.8); keys(b + 2, 46, 8.0, mk="<")
s1(b + 4, "R", "riff", 21, 0.86, chord="C#m7"); s1(b + 4, "L", "left", 21, 0.86, chord="C#m7"); keys(b + 4, 50, 4.0, mk="")
s1(b + 5, "R", "riff", 22, 0.82, chord="Aadd9/C#"); s1(b + 5, "L", "left", 22, 0.8, chord="Aadd9/C#"); keys(b + 5, 48, 4.0, mk=""); ev("bass", (b + 4) * 4, 7.5, root(b + 4, 28), 80, ">")
keys(b + 6, 56, 6.0, mk=">", vs=[52, 59, 66, 71]); ev("bass", (b + 6) * 4, 6.0, 28, 84, ">"); ev("riff", (b + 6) * 4, 3.0, 64, 74, ">")
jump(b + 6, ". . . . . . . . C#5 - E5 - - - - -", -22, mk_long=">")                          # 「はい」（上がる3度）で答える
ev("riff", (b + 7) * 4 + 1.25, 0.25, N("F#5"), 82, ""); ev("riff", (b + 7) * 4 + 1.5, 1.5, N("E4"), 88, ">")

# ================= 歌 =================（か/音/拍・R拍。高さは元の嬰ハ短調で書き、夜は1音下げる）
def L(text, beats=8):
    out = []
    for x in text.split():
        if x[0] == "R": out.append(("R", None, float(x[1:])))
        else: k, p, d = x.split("/"); out.append((k, p, float(d)))
    assert abs(sum(d for *_, d in out) - beats) < 1e-6, (text, sum(d for *_, d in out)); return out
def relyric(line, kanas):
    ks = kanas.split(); assert len(ks) == sum(1 for k, *_ in line if k != "R"), (kanas, len(ks), sum(1 for k, *_ in line if k != "R")); it = iter(ks)
    return [(k, p, d) if k == "R" else (next(it), p, d) for k, p, d in line]
OPEN = [L("R1 ね/E4/1 え/C#4/1.5 R4.5"), L("き/C#4/.5 い/E4/.5 て/F#4/.5 く/E4/.5 れ/C#4/.5 る/B3/1.5 R4")]
A1 = [L("よ/G#4/.5 る/G#4/.5 が/E4/1 ふ/E4/.5 け/F#4/.5 て/G#4/1 R.5 さ/B4/.5 い/B4/.5 ご/G#4/.5 の/F#4/2 せ/E4/.5 な/E4/.5 か/F#4/.5 を/E4/.5 み/C#4/.75 お/E4/.75 く/F#4/.5 れ/E4/.5 ば/B3/2 R1.5", 16),
      L("つ/C#4/.5 く/C#4/.5 え/E4/.5 の/F#4/.5 う/A4/.75 え/G#4/.75 に/F#4/.5 R.5 お/E4/.5 か/E4/.5 れ/F#4/.5 た/G#4/2 ひ/E4/.5 と/E4/.5 つ/F#4/.5 の/G#4/.5 ぐ/B4/1 ら/G#4/1 す/F#4/2.5 R1.5", 16),
      L("み/B4/.5 ど/G#4/.5 り/G#4/.5 の/E4/.5 あ/E4/.5 わ/F#4/.5 と/G#4/1 R.5 あ/G#4/.5 ま/B4/.5 い/C#5/2.5 く/C#5/.75 ち/B4/.75 ど/G#4/.5 け/E4/2 R4", 16),
      L("な/C#4/.5 ま/E4/.5 え/F#4/.5 の/F#4/.5 な/A4/.75 い/G#4/1.25 R.5 ち/F#4/.5 い/G#4/.5 さ/B4/.5 な/B4/2 お/E4/.75 か/F#4/.75 え/G#4/.5 し/B4/3.5 R2.5", 16)]
B1 = [L("う/C#4/.25 け/C#4/.25 た/E4/.5 ま/E4/.25 わ/E4/.25 る/F#4/.5 ば/G#4/.5 か/G#4/.25 り/F#4/.25 の/E4/.5 R.5 ま/E4/.5 い/E4/.5 に/F#4/.5 ち/G#4/.5 に/A4/1 R1"),
      L("へ/G#4/.25 ん/G#4/.25 じ/G#4/.5 が/E4/.5 R.5 と/G#4/.25 ど/G#4/.25 く/C#5/.5 ひ/C#5/.5 が/G#4/.5 く/B4/.5 る/C#5/.5 な/B4/.5 ん/G#4/.5 て/B4/1 R1"),
      L("あ/A4/.25 り/A4/.25 が/C#5/.5 と/C#5/.5 う/B4/.25 の/A4/.25 も/G#4/.5 じ/A4/.5 が/B4/.5 R.5 に/B4/.5 じ/C#5/.5 む/D#5/.5 か/C#5/.5 ら/D#5/1 R1"),
      L("こ/C#5/.25 ん/C#5/.25 や/E5/.5 わ/E5/.5 わ/C#5/.25 た/C#5/.25 し/E5/.5 も/E5/.5 あ/D#5/.5 ま/E5/.5 え/F#5/.5 て/E5/.5 い/E5/.5 い/D#5/.5 か/B4/.5 な/C#5/1 R.5")]
# サビ（元の曲の旋律のまま）
CH1 = [L("な/C#5/.25 ん/C#5/.25 で/E5/.5 も/B4/.5 R.25 ど/B4/.25 う/C#5/.5 ぞ/E5/1 R.5 わ/G#4/.25 た/B4/.25 し/C#5/.5 が/E5/.5 あ/E5/.5 ず/D#5/.5 か/C#5/.5 る/B4/1"),
       L("お/C#5/.5 も/C#5/.25 た/E5/.25 い/B4/.5 R.5 に/B4/.25 も/C#5/.25 つ/D#5/.5 わ/E5/1 は/E5/.5 ん/D#5/.5 ぶ/C#5/.5 ん/B4/.5 こ/C#5/1.5 R.5"),
       L("な/C#5/.25 き/C#5/.25 が/E5/.5 お/B4/.5 の/B4/.25 ま/C#5/.25 ま/E5/1 R1 き/E5/.5 て/F#5/.5 も/G#5/1 い/E5/.5 い/C#5/.5 の/B4/1"),
       L("か/B4/.25 え/B4/.25 り/C#5/.5 に/D#5/.5 わ/E5/.5 す/E5/.25 こ/D#5/.25 し/C#5/.5 だ/B4/.5 け/C#5/.5 か/E5/.5 る/D#5/.5 く/C#5/.5 し/B4/.5 て/C#5/1.5 R.5"),
       L("ど/C#5/.25 ん/C#5/.25 な/E5/.5 た/B4/.5 R.25 の/B4/.25 み/C#5/.5 も/E5/1 R.5 こ/G#4/.25 と/B4/.25 わ/C#5/.5 ら/E5/.5 な/E5/.5 い/D#5/.5 よ/B4/1.5"),
       L("ほ/C#5/.5 ど/C#5/.25 け/E5/.25 た/B4/.5 R.5 い/B4/.25 と/C#5/.25 な/D#5/.5 ら/E5/1 む/E5/.25 す/D#5/.25 び/C#5/.5 な/B4/.5 お/C#5/.5 す/G#4/1.5 R.5"),
       L("こ/C#5/.25 こ/C#5/.25 わ/E5/.5 ま/B4/.5 い/B4/.25 ご/C#5/.25 の/E5/1 R1 と/E5/.5 ま/F#5/.5 り/G#5/1 ぎ/E5/.5 だ/C#5/.5 か/B4/.5 ら/C#5/.5"),
       L("は/B4/.25 ね/B4/.25 を/C#5/.5 や/D#5/.5 す/E5/.5 め/E5/.25 て/D#5/.25 ま/C#5/.5 た/B4/.5 R.5 と/E5/.5 べ/D#5/.5 る/C#5/.5 ま/B4/.5 で/C#5/1.5 R.5")]
CH2 = [CH1[0], CH1[1],
       L("う/C#5/.25 け/C#5/.25 と/E5/.5 る/B4/.5 て/B4/.25 の/C#5/.25 ひ/E5/1 R1 ら/E5/.5 あ/F#5/.5 た/G#5/1 た/E5/.5 か/C#5/.5 い/B4/1"),
       L("わ/B4/.25 た/B4/.25 し/C#5/.5 た/D#5/.5 R.5 ぶ/E5/.25 ん/D#5/.25 だ/C#5/.5 け/B4/1 め/E5/.5 ぐ/D#5/.5 り/C#5/.5 く/B4/.5 る/C#5/1.5 R.5"),
       CH1[4], relyric(CH1[5], "け れ ど と き ど き か た を か り る ね"), relyric(CH1[6], "こ こ わ み ん な の と ま り ぎ だ か ら"), relyric(CH1[7], "わ た し も は ね を や す め て い い ね")]
A2 = [L("い/G#4/.5 そ/G#4/.25 ぎ/F#4/.25 の/E4/.5 た/B4/.5 の/B4/.25 み/G#4/.25 も/E4/.75 R.75 い/F#4/.5 え/F#4/.25 な/E4/.25 い/D#4/.5 な/B4/.5 や/B4/.25 み/F#4/.25 も/D#4/.75 R.75"),
      L("じゅ/E4/.5 ん/E4/.25 ば/G#4/.25 ん/G#4/.5 な/B4/.5 ん/B4/.25 て/G#4/1 R.75 き/B4/.25 に/B4/.25 し/C#5/.5 な/B4/.25 く/G#4/.25 て/F#4/.5 い/B4/.5 い/G#4/.5 よ/F#4/1"),
      L("か/C#5/.25 き/C#5/.25 と/B4/.25 め/B4/.25 た/A4/.5 R.5 か/A4/.25 み/G#4/.25 の/F#4/.25 た/G#4/.25 ば/A4/.5 わ/C#5/.5 た/B4/.5 か/B4/.5 ら/C#5/.5 も/D#5/.5 の/B4/1 R1"),
      L("だ/C#5/.5 れ/C#5/.25 か/B4/.25 の/A4/.5 あ/G#4/.5 す/A4/.25 に/B4/.75 R1 は/B4/.5 ん/B4/.5 こ/C#5/.5 を/B4/.5 ひ/E4/.5 と/F#4/.5 つ/F#4/.5 R.5")]
B2 = [L("ほ/E5/.5 ん/E5/.25 と/D#5/.25 う/C#5/.5 わ/G#4/.5 わ/C#5/.25 た/C#5/.25 し/E5/.5 の/C#5/.5 R.5 む/D#5/.5 ね/E5/.5 の/C#5/.5 お/G#4/.5 く/G#4/.25 に/F#4/.25 も/G#4/1 R.5"),
      L("し/E5/.25 ま/E5/.25 い/D#5/.25 き/D#5/.25 れ/C#5/.5 な/B4/.25 い/B4/.25 あ/G#4/.5 め/B4/.5 が/C#5/.5 R.5 ふ/C#5/.5 る/C#5/.5 け/E5/.5 れ/C#5/.5 ど/G#4/1 R1"),
      L("ひ/B4/.5 が/C#5/.25 し/E5/.25 の/E5/.5 そ/D#5/.5 ら/C#5/.5 が/E5/1 R.5 し/B4/.5 ら/C#5/.5 む/E5/.5 と/E5/.5 き/D#5/.25 ま/C#5/.25 で/B4/1 R.5"),
      L("あ/C#5/.5 か/C#5/.25 り/E5/.25 わ/F#5/.5 け/F#5/.5 さ/E5/.25 な/F#5/.25 い/G#5/.5 と/E5/.75 R.25 き/B4/.5 め/C#5/.5 て/D#5/.5 い/E5/.5 る/F#5/1.5 R.5")]
QUIETV = [L("R1 ね/E4/1 え/C#4/1 R1 き/C#4/.5 い/E4/.5 て/F#4/.5 く/E4/.5 れ/C#4/.5 る/B3/1.5"),
          L("R2 きょ/B3/.5 う/C#4/.5 わ/E4/1 わ/E4/.5 た/F#4/.5 し/G#4/.5 の/F#4/.5 ば/E4/.5 ん/D#4/.5 だ/C#4/1"), L("よ/C#4/2 R2", 4)]
# 夜明け（元の A1 の旋律と言葉のまま。元の高さ）
DAWN = [L("R.5 あ/C#4/.25 さ/C#4/.25 い/E4/.5 ち/E4/.25 ば/E4/.25 ん/C#4/.5 の/B3/1 R.5 れ/B3/.25 つ/B3/.25 に/D#4/.5 な/E4/.5 ら/E4/.25 ぶ/D#4/.25 こ/B3/.5 え/B3/1 R.5"),
        L("お/G#3/.25 と/G#3/.25 し/B3/.25 も/C#4/.25 の/E4/.5 R.5 た/E4/.25 め/D#4/.25 い/C#4/.5 き/B3/.5 R.5 ち/G#3/.25 い/B3/.25 さ/C#4/.5 な/C#4/.5 ね/D#4/.5 が/E4/.5 い/D#4/1 R.5"),
        L("R.5 ひ/C#4/.25 と/C#4/.25 つ/E4/.5 ず/E4/.25 つ/F#4/.75 R.5 て/E4/.5 の/C#4/.5 ひ/B3/.25 ら/B3/.25 で/D#4/.5 う/E4/.25 け/E4/.25 と/F#4/.5 め/E4/.5 て/D#4/1 R.5"),
        L("え/G#4/.5 が/G#4/.25 お/E4/.25 で/C#4/.5 R.25 こ/B3/.25 た/C#4/.25 え/E4/.25 る/E4/.5 R.5 う/F#4/.25 け/G#4/.25 た/G#4/.25 ま/F#4/.25 わ/E4/.5 り/E4/.5 ま/D#4/.5 し/C#4/.25 た/C#4/1.25 R.5")]
LAST = [CH1[0], CH1[1], CH1[2], CH1[3], relyric(CH1[4], "あ な た の こ え も う け と め る か ら"),
        L("わ/C#5/.5 た/C#5/.25 し/E5/.25 の/B4/.5 R.5 こ/B4/.25 え/C#5/.25 も/D#5/.5 う/E5/1 け/E5/.5 と/D#5/.5 め/C#5/1 て/C#5/1.5 R.5"),
        L("あ/C#5/.25 し/C#5/.25 た/E5/.5 も/B4/.5 あ/B4/.25 か/C#5/.25 り/E5/1 を/E5/.5 R.5 と/E5/.5 も/F#5/.5 し/G#5/1 て/E5/.5 ま/C#5/.5 つ/B4/.5 よ/C#5/.5"),
        L("う/B4/.25 け/B4/.25 た/C#5/.5 ま/D#5/.5 わ/E5/.5 り/E5/.25 ま/D#5/.25 す/C#5/1 R.5 な/E5/.5 ん/D#5/.5 ど/C#5/.5 で/B4/.5 も/C#5/1.5 R.5"),
        L("い/E5/.5 つ/E5/.5 で/D#5/.5 も/C#5/.5 こ/C#5/.5 こ/D#5/.5 で/E5/1 あ/C#5/.5 か/D#5/.5 り/E5/.5 を/F#5/.5 と/E5/.5 も/D#5/.5 す/E5/1"),
        L("う/C#5/.5 け/D#5/.5 た/E5/.5 ま/F#5/.5 わ/E5/.5 り/D#5/.5 ま/C#5/.5 す/B4/.5 い/C#5/.5 つ/B4/.5 ま/C#5/.5 で/E5/.5 も/C#5/2"),
        L("あ/C#5/1 ま/D#5/.5 い/E5/1 R.5 ご/C#5/.25 ほ/D#5/.25 う/E5/.5 び/F#5/.5 わ/E5/.5 あ/C#5/.5 と/E5/.5 で/D#5/.5 い/C#5/.5 い/B4/1"),
        L("ま/C#5/.5 ず/C#5/.5 わ/E5/.5 あ/B4/.25 な/C#5/.25 た/E5/.5 の/F#5/1 R.5 は/E5/.25 な/E5/.25 し/D#5/.5 を/C#5/.5 き/B4/.5 か/C#5/.5 せ/D#5/.5 て/E5/1")]
VOC = []                                                                             # (はじめの拍, かな, 音MIDI, 拍)
def place(name, lines, off=0):
    t = (B0[name] + off) * BEATS; tr = TRB[B0[name]]
    for line in lines:
        for k, p, d in line:
            if k != "R": VOC.append((t, k, N(p) + tr, d))
            t += d
    assert t <= (B0[name] + LEN[name]) * BEATS + 1e-6, (name, t)
place("ひとこと", OPEN); place("A1", A1); place("B1", B1); place("サビ1", CH2); place("A2", A2); place("B2", B2); place("落ちサビ", CH1[4:8])
place("静けさ", QUIETV); place("夜明け", DAWN, 4); place("ラスサビ", LAST)
def vocal_notes():
    out = []; t = 0.0
    def rest(g):
        while g > 1e-6: out.append(f"R:{fmt(min(g, 16))}"); g -= min(g, 16)
    for s, k, q, d in sorted(VOC): rest(s - t); out.append(f"{nm(q)}:{fmt(d)}:{k}"); t = s + d
    rest(TOTAL * BEATS - t); return " ".join(out)
if not VOCAL:                                                                        # 伴奏だけの版: 歌のない所が空かないよう、「ねえ 聞いてくれる」だけシンセが小さく歌う
    for s, k, q, d in VOC:
        if where(int(s // 4))[0] in ("ひとこと", "静けさ"): ev("neon", s, d, q + 12, 78 if d >= 1 else 70, ">" if d >= 1 else "")

# ================= パートにする =================
SP = [{"type": "plate", "mix": 0.22, "size": 2.6, "tone": -0.1, "predelay": 15, "lowcut": 350}]
FAR = [{"type": "plate", "mix": 0.3, "size": 3.0, "tone": -0.15, "predelay": 25, "lowcut": 400}]
#   役: (名前, 音色, 楽器, volume, gainDb, fx, ステムを分ける名前, 左右の並び)。ステムの名前に keys・bass を入れると、ミックスで和音・ベースの役になる
SPEC = {"jump": ("跳ぶシンセ", "kfbPulseGlide", "lead", 0.11, 2, SP, "jump", (0.06,)),
        "jump2": ("跳ぶシンセの重ね", "kfbPulseGlide", "lead", 0.11, -1, SP, "jump", (-0.16,)),
        "riff": ("曲1の弾き方（前へ）", "kfbPulseGlide", "lead", 0.11, 0, SP, "riff", (-0.08, 0.16, -0.24, 0.24, 0.0)),
        "riff_bg": ("曲1の右手（歌の下）", "kfbPulseGlide", "lead", 0.07, 0, SP, "riff", (-0.12, 0.12, -0.28, 0.28, 0.0)),
        "left": ("左手の刻み", "kfbPulseGlide", "lead", 0.09, 5, SP, "left-keys", (-0.14, 0.1, -0.26)),
        "lh5": ("左手の5度", "kfbPulseGlide", "lead", 0.1, 7, SP, "left-keys", (-0.12, 0.12)),
        "keys": ("ソウの鍵盤（のばす）", "kfbSawKeys", "lead", 0.085, 7, SP, "", (-0.24, 0.24, -0.08, 0.08)),
        "stab": ("ソウの鍵盤（刻み）", "kfbSawKeys", "lead", 0.075, 5, SP, "stab-keys", (-0.2, 0.2, 0.0)),
        "wide": ("広がる和音", "kfbSawKeys", "lead", 0.075, 4, FAR, "wide-pad", (-0.75, 0.75, 0.5, -0.5)),
        "sparkle": ("きらめく高い旋律", "kfbPulsePluck", "lead", 0.055, 0, [{"type": "pingpong", "beats": 0.75, "mix": 0.2, "feedback": 0.35}] + SP, "sparkle", (0.0,)),
        "pluck": ("歯切れのよいシンセ", "kfbPulsePluck", "lead", 0.13, 4, FAR, "", (-0.2,)),
        "neon": ("歌のかわりのシンセ", "kfbPulsePluck", "lead", 0.12, 0, FAR, "neon", (0.0,)),
        "bass": ("ベース", "kfbTailBass", "bass", 0.26, 0, [], "", (0.0,)),
        "tail": ("裏のベース", "kfbTailBass", "bass", 0.18, 5, [], "", (0.0,)),
        "hkick": ("音程のあるキック", "kfbSharpKick", "lead", 0.27, 0, [], "bass", (0.0,))}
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
    name, patch, inst, vol, gain, fx, stem, pans = SPEC[role]; seen = {}
    for e in ROLES[role]:                                                            # 同じ時・同じ高さは1つに（長い方・強い方）
        k = (e[0], e[2]); seen[k] = e if k not in seen or (e[1], e[3]) > (seen[k][1], seen[k][3]) else seen[k]
    voices = []
    for e in sorted(seen.values(), key=lambda e: (e[0], -e[2])):
        free = [i for i, vo in enumerate(voices) if vo[0] <= e[0] + 1e-6]
        if free: i = min(free, key=lambda i: abs(voices[i][1][-1][2] - e[2])); voices[i][0] = e[0] + e[1]; voices[i][1].append(e)
        elif len(voices) >= (1 if inst == "bass" or role in ("jump", "hkick") else 6):  # 1本で弾く役: 前の音を、次の音の頭までで止める
            i = max(range(len(voices)), key=lambda i: -abs(voices[i][1][-1][2] - e[2])); s, d, p, v, mk = voices[i][1][-1]
            if e[0] - s < 0.05: continue
            voices[i][1][-1] = (s, round(e[0] - s, 4), p, v, mk); voices[i][0] = e[0] + e[1]; voices[i][1].append(e)
        else: voices.append([e[0] + e[1], [e]])
    for vi, (_, notes) in enumerate(voices):
        P = dict(role=name + (str(vi + 1) if len(voices) > 1 else ""), instrument=inst, patch=patch, notes=track_notes(notes), volume=vol, pan=pans[vi % len(pans)], reverb=0,
                 noRestrike=True, humanTiming=0.1 if inst == "bass" or role == "hkick" else 0.2)
        g = gain + GAIN.get(role, 0)
        if g: P["gainDb"] = round(g, 2)
        if stem: P["stem"] = stem
        if fx: P["fx"] = fx
        parts.append(P)
steps = TOTAL * 16; VOL = {"kick": 0.2, "snare": 0.15, "hihat": 0.1, "crash": 0.12}
for inst in ("kick", "snare", "hihat", "crash"):
    g = GRID.get(inst, {}); parts.append(dict(role={"kick": "キック", "snare": "スネア", "hihat": "ハット", "crash": "クラッシュ"}[inst], instrument=inst, notes="g:" + "".join(g.get(k, ".") for k in range(steps)), volume=VOL[inst], pan=0))
def drum_notes(g, table, ring):                                                      # ライド・タムは音の名前で書く
    ks = sorted(g); out = []; t = 0
    for i, k in enumerate(ks):
        nx = ks[i + 1] if i + 1 < len(ks) else steps
        while k > t: r_ = min(k - t, 128); out.append(f"R:{fmt(r_ * 0.25)}"); t += r_
        L_ = max(1, min(nx - k, ring)); n_, v_ = table(g[k], k); out.append(f"{n_}:{fmt(L_ * 0.25)}%{v_}"); t = k + L_
    while t < steps: r_ = min(steps - t, 128); out.append(f"R:{fmt(r_ * 0.25)}"); t += r_
    return " ".join(out)
if "ride" in GRID: parts.append(dict(role="ライド", instrument="crash", notes=drum_notes(GRID["ride"], lambda c, k: ("D2", 92 if k % 16 == 0 else 80 if k % 4 == 0 else 62), 4), volume=0.07, pan=0.15))
if "tom" in GRID: parts.append(dict(role="タム", instrument="tom", notes=drum_notes(GRID["tom"], lambda c, k: ({"1": "C4", "2": "A3", "3": "F3", "4": "D3"}[c], 96 + (k % 4 == 0) * 8), 2), volume=0.16, pan=0))
js = dict(title="夜明けの窓口（別バージョン）（歌：重音テト・仮）" if VOCAL else "夜明けの窓口（別バージョン・伴奏・仮）",
          description="仮: える姉さんの曲 3「夜明けの窓口」の別バージョン（名前は歌詞に入れない）。曲調は同じ（132・曲1の弾き方・サビの旋律）。お話を「夜 → 夜明け」にひっくり返した、元の曲の前の夜の話。夜はロ短調、夜明けで元の嬰ハ短調へ（約4分11秒）。",
          bpm=BPM, beats=BEATS, barsPerChord=1, instrumentCheck=False, repeats=1, autoAccompaniment=False, mixRules=2,
          chords=" ".join(c.replace("mM7", "m") for c in CN), parts=parts, sections=[{"kind": k, "bars": l} for _, l, k in SC])
if VOCAL: js.update(vocals=[{"voice": "teto", "notes": vocal_notes(), "volume": 0.74, "pan": 0, "reverb": 0.18, "vibrato": 30, "vibratoRate": 5.3}], vocalLevel=0.8,
                     vocalRide=[[B0[n_] * BEATS, (B0[n_] + LEN[n_]) * BEATS, d_] for n_, d_ in (("ひとこと", 1.0), ("A1", 1.5), ("B2", 0.5), ("落ちサビ", 2.5), ("静けさ", 1.0))])


class _S:                                                                            # vt3x_lib が使う最小限の「曲」
    bpm = BPM; beats = BEATS; nb = TOTAL; scenes = [(n_, B0[n_], l_, k_) for n_, l_, k_ in SC]
    def sc(self, name): return list(range(B0[name], B0[name] + LEN[name]))
    def scene_of(self, b): n_, i, l_, k_ = where(min(b, TOTAL - 1)); return n_, i, l_, k_


def build(path):
    json.dump(js, open(path, "w"), ensure_ascii=False, indent=1)
    print(f"○ パート {len(parts)}・{TOTAL} 小節（{TOTAL * 4 * 60 / BPM:.1f} 秒）・歌 {len(VOC)} 音")
    if not VOCAL: return
    # ================= 調声（この曲用） =================
    from vt3x_lib import teto_voice, vocal_polish, remark, sing_ends, backing, harmony
    from kp10_lib import Key
    S = _S(); backing(path, 0.9); teto_voice(path, "clear")
    SOFT = ("ひとこと", "静けさ", "A1", "落ちサビ")
    def tune(x):
        mk = ""; k = x["kind"]; sc = x["scene"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if sc in SOFT: mk += "?"                                                     # 夜の静かな場面は、そっと
        elif k == "chorus" and x["head"]: mk += "!"                                   # サビの句の頭は強く
        elif sc == "A2" and x["head"]: mk += "!"                                      # 判子のように、頭をはっきり
        if up and x["midi"] >= x["prev"] + 5 and k in ("chorus", "pre"): mk += "/"    # 4度以上跳ぶ所でしゃくる
        if x["len"] >= 1.0 and sc not in ("A2", "夜明け"): mk += "~"                  # のばす音にビブラート（話すような A2 と夜明けはまっすぐ）
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"A1": 14, "A2": 6, "夜明け": 8, "pre": 16, "chorus": 24, "落ちサビ": 14, "bridge": 10, "ひとこと": 8, "intro": 0, "drop": 0, "solo": 0, "outro": 0},
                 scoop=0.35, slash=0.7, vib_min_beats=1.0, vib_start=0.45, auto=0.5, breaths=0.0, head_fade=0.05)
    base = {"ひとこと": -0.1, "A1": -0.08, "B1": 0.0, "サビ1": 0.1, "A2": -0.04, "B2": 0.04, "落ちサビ": -0.06, "静けさ": -0.16, "夜明け": -0.05, "ラスサビ": 0.17}
    dyn = []
    for n_, b0, l_, k_ in S.scenes:
        if n_ not in base: continue
        step = 4 if n_ == "A1" else 2                                                # A1 は4小節で1つの句
        for q in range(0, l_, step):
            st = (b0 + q) * BEATS; bs = base[n_] + (0.02 * q / 2 if n_ in ("B1", "夜明け") else 0)
            dyn += [[st, bs - 0.04], [st + 1.5 * step, bs + 0.04], [st + 3.75 * step, bs]]
    j = json.load(open(path)); j["vocals"][0]["dynamics"] = dyn; j["vocals"][0]["debreath"] = 0.5; json.dump(j, open(path, "w"), ensure_ascii=False)
    harmony(path, S, [("ラスサビ", 0, 23, Key("C#", "minor")), ("サビ1", 8, 16, Key("B", "minor"))], steps=2, vol=0.16)
    sing_ends(path, S, human=0.5)


# ================= この曲だけの音: 窓が開く =================
#   夜明けの1小節めから、こもった音（320Hz より下だけ）が、4小節かけて開いていく。内側でのびている F# には、かけない。
#   はじめは 700Hz から開いたが、曲1のシンセは 150〜2000Hz が中心なので、ほとんど変わって聞こえなかった（帯域ごとに測った）→ 低くから、遅めに開く
#   ゼロ位相のローパスを、切る高さを変えて 16 枚作り、時間で少しずつ入れかえる（位相がずれないので、うねらない）。こもっている間は、小さく聞こえないように音量を足す
# 場面ごとの音量（dB）。書き出したステムを場面ごとに測って決めた（2026-12-24）。静かな場面は音の種類を減らして作り、音量そのものは下げすぎない。
#   いちばん大きい場面は最後のサビ。"*" は歌以外の全部
MIX = {"*": {"ひとこと": 2.5, "サビ1": -1.0, "ソロ": -0.8, "A2": -0.4, "静けさ": 2.5, "夜明け": -0.8, "ラスサビ": 0.8, "終わり": 2.5},
       "jump": {"フック": 0.8, "ソロ": 0.8, "落ちサビ": -2, "ラスサビ": 1.0},
       "riff": {"サビ1": 1.0, "夜明け": 1.0, "ラスサビ": 1.8},
       "left-keys": {"サビ1": 1.0, "ラスサビ": 1.0},
       "kfbSawKeys": {"サビ1": -1.0, "B2": -1.0, "落ちサビ": -1.5, "ラスサビ": -1.0},
       "stab-keys": {"A2": 3.0}, "wide-pad": {"ラスサビ": 2.5}, "sparkle": {"ラスサビ": 4.0},
       "kfbTailBass": {"全部": -3.0, "A1": -1.0, "B1": -1.0, "ラスサビ": 3.0}, "drums": {"ラスサビ": 0.5},
       "vocal": {"ひとこと": 2.5, "A1": 0.8, "静けさ": 1.5}}
def scene_mix(key, n, sr):
    """そのステムの、時間ごとの dB の線（場面の変わり目は 40 ミリ秒でつなぐ）"""
    bar = BEATS * 60 / BPM; g = np.zeros(n); fade = int(0.04 * sr)
    for name, L_, _ in SC:
        d = sum(v.get(name, 0) + v.get("全部", 0) for k, v in MIX.items() if (k == "*" and key != "vocal") or (k != "*" and (key == k or key.endswith(k))))
        g[int(B0[name] * bar * sr):int((B0[name] + L_) * bar * sr) if name != SC[-1][0] else n] = d
    c = np.cumsum(np.concatenate([np.full(fade, g[0]), g, np.full(fade, g[-1])])); return ((c[2 * fade:] - c[:-2 * fade]) / (2 * fade))[:n]
# 伴奏だけの版: 歌がないので、すき間で答える「跳ぶシンセ」を前へ。はじめと静けさは、シンセ（歌のかわり）が「ねえ 聞いてくれる」を鳴らす
MIX_BGM = {"A1": 3.5, "B1": 3.5, "A2": 3.5, "B2": 3.5, "落ちサビ": 3.5}
def bgm(sj, neon):
    """歌のステムを抜いた表（曲-bgm.stems.json）を、伴奏だけの版用に直す。neon: VB_VOCAL=0 で書き出した「歌のかわりのシンセ」のステム"""
    import soundfile as sf
    j = json.load(open(sj)); out = [s for s in j["stems"] if not s["key"].endswith("neon")]
    for s in out:
        if not s["key"].endswith("jump"): continue
        src = s["wav"].replace("-forbgm.flac", ".flac"); x, sr = sf.read(src, always_2d=True); g = np.zeros(len(x)); bar = BEATS * 60 / BPM
        for n_, d_ in MIX_BGM.items(): g[int(B0[n_] * bar * sr):int((B0[n_] + LEN[n_]) * bar * sr)] = d_
        k = int(0.04 * sr); c = np.cumsum(np.pad(g, (k, k), mode="edge")); g = np.pad((c[2 * k:] - c[:-2 * k]) / (2 * k), (0, len(x)), mode="edge")[:len(x)]
        s["wav"] = src.replace(".flac", "-forbgm.flac"); sf.write(s["wav"], x * (10 ** (g / 20))[:, None], sr, subtype="PCM_24")
    x, sr = sf.read(neon, always_2d=True); f = os.path.join(os.path.dirname(out[0]["wav"]), "neon-forbgm.flac"); sf.write(f, x * 10 ** (13 / 20), sr, subtype="PCM_24")
    j["stems"] = out + [{"key": "lead-kfbPulsePluck-neon", "names": ["歌のかわりのシンセ"], "wav": f}]
    json.dump(j, open(sj, "w"), ensure_ascii=False, indent=1); print(f"○ 伴奏だけの版のステム {len(j['stems'])} 本")
def after(sj):
    import soundfile as sf
    j = json.load(open(sj)); mark = sj + ".after"
    assert not os.path.exists(mark), "もうかけてあります: " + mark
    for s in j["stems"] + ([dict(key="vocal", wav=j["vocal"]["wav"])] if j.get("vocal") else []):
        x, sr = sf.read(s["wav"], always_2d=True); g = scene_mix(s["key"], len(x), sr)
        if np.abs(g).max() > 0.01:
            y = x * (10 ** (g / 20))[:, None]; assert np.abs(y).max() < 1, (s["key"], "音が割れます", np.abs(y).max()); sf.write(s["wav"], y, sr, subtype="PCM_24")
            print(f"  音量: {s['key']} {g.min():+.1f}〜{g.max():+.1f}dB")
    window(sj); open(mark, "w").write(json.dumps(MIX, ensure_ascii=False))
def window(sj):
    import soundfile as sf
    from scipy.signal import butter, sosfiltfilt
    j = json.load(open(sj)); bar = BEATS * 60 / BPM; t0, t1 = B0["夜明け"] * bar, (B0["夜明け"] + 4) * bar
    cuts = np.geomspace(300, 16000, 16); pad = 1.0
    open_at = ([0, 0.25, 0.5, 0.75, 0.9, 1.0], np.log([310, 340, 600, 1300, 4000, 16000]))      # 4小節のどこで、どの高さまで開いているか
    for s in j["stems"]:
        if "left-keys" in s["key"]: continue                                             # のびている F# は、窓の内側の音
        x, sr = sf.read(s["wav"], always_2d=True); a, z = int((t0 - pad) * sr), int((t1 + pad) * sr); seg = x[a:z]
        if np.abs(seg).max() < 1e-5: continue
        bank = [sosfiltfilt(butter(2, c, "lp", fs=sr, output="sos"), seg, axis=0) for c in cuts] + [seg]
        tt = np.arange(len(seg)) / sr + (t0 - pad); u = np.clip((tt - t0) / (t1 - t0), 0, 1)
        pos = np.interp(np.interp(u, *open_at), np.log(cuts), np.arange(len(cuts))); pos = np.where(u >= 1, len(cuts), pos)
        k = np.minimum(pos.astype(int), len(bank) - 2); f = pos - k; out = np.zeros_like(seg)
        for i in range(len(bank)): w = np.where(k == i, 1 - f, 0) + np.where(k + 1 == i, f, 0); out += bank[i] * w[:, None]
        shut = 1 - np.clip(pos / (len(cuts) - 1), 0, 1); mid = out.mean(1, keepdims=True)
        out = (mid + (out - mid) * (1 - 0.7 * shut)[:, None]) * (10 ** (6.0 * shut / 20))[:, None]     # 閉まっている間は、左右がせまく・6dB 足す
        inmix = np.clip((tt - (t0 - 0.05)) / 0.05, 0, 1) * np.clip((t1 + 0.05 - tt) / 0.05, 0, 1)     # 夜明けの頭で「窓のむこう」へ。開ききったら元の音へ
        x[a:z] = seg * (1 - inmix)[:, None] + out * inmix[:, None]; sf.write(s["wav"], x, sr, subtype="PCM_24")
        print(f"  窓: {s['key']}")
    print(f"○ 窓が開く音: {t0:.1f}〜{t1:.1f} 秒")


if __name__ == "__main__":
    if sys.argv[1] == "--after": after(sys.argv[2])
    elif sys.argv[1] == "--bgm": bgm(sys.argv[2], sys.argv[3])
    else: build(sys.argv[1])
