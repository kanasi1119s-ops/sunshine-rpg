# BS-02「光の川をさかのぼる（仮）歌入り・作り直し」— 2026-12-07
#   人間「プランク（プラック）いらない。あとシンセもう少しダイナミック。歌も入れて」「似たような曲にしたけど、手抜きすぎじゃない？」
#   「今後手抜きは絶対しないで」「限界と手抜きは違う」「とりあえず、曲を手を抜かず作って」
# v1（bs_01_yoru.py）の反省: 4小節の型の使い回し（ドラム・ギター・ピアノ）、楽器を入れただけで役割がない、旋律の流用、転調なし、ミックスダウンなし。
# この版のきまり:
#   - 楽譜（既存の曲）から写さない（CLAUDE.md 1-1）。借りたのは「編成」と、編曲の一般的な道具（鍵盤だけで始める・全員そろえるキメ・和音を消したユニゾン・
#     1つの和音で盛り上げる・最後のサビで転調）だけ。旋律・和音・歌詞・場面の順番はこの曲のために書いた。
#   - プラック（矩形波・DropPluck の自動アルペジオ）は使わない。
#   - 場面ごとに、楽器ごとの弾き方を書き分ける（同じ型を場面をまたいで使い回さない）。
#   - 歌：重音テト（クリア）1種類で通す。音域 A3〜E5、いちばん高い F#5 は転調したサビの「わらう」で1回だけ。8分が基本（176 で歌える速さ）。
#   - 歌をなぞるリードは入れない（リードのシンセは歌のない場面だけ）。
# 物語: 終電のあとのタクシー。窓の外を流れる街の灯を魚の群れに、言えなかった言葉をかばんの底の小石にたとえる。
#   眠りかけた運転手のラジオ、くもる窓に指で書いた名前 → 和音が消えて心臓の音だけ（ユニゾン）→ 1つの和音で息をためる →
#   落ちサビで夜明けの色 → 一段上の調（ロ短調）で、初めて言葉を口に出す → 静かに朝が来る。
from cc3_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = True

S = Song("302", "bs-02-yoru", "光の川をさかのぼる（仮）", "Upstream on a river of lights", 176, 4, "A", "minor", "バンド × シンセ（鍵盤・ギター4本・5弦ベース・歌：重音テト）")
S.kit = "crocell-punch"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.keep_vocal_notes = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32
KA, KB = Key("A", "minor"), Key("B", "minor")

HOOKC = ["Am9", "G6", "Fmaj7#11", "E7sus4"]                                  # 前奏: 上の声が A→G→F→E と下りていく（街の灯が流れていく）
VAC = ["Am9", "Em7", "Fmaj9", "E7sus4|E7", "Am9", "C6", "Dm9", "Fmaj7|G6"]
BC = ["Dm9", "Em7", "Fmaj7", "G6", "Dm9", "Em7", "Bbmaj7#11", "E7sus4|E7"]  # ♭II（Bbmaj7#11）でくもった窓の色
CC = ["Dm9", "G13", "Cmaj7", "Am9", "Bbmaj7#11", "E7sus4", "Am9", "Cmaj7",
      "Fmaj9", "G6", "Am9", "Dm9", "Bbmaj7#11", "C6", "E7sus4|E7", "Am9"]     # v23: 旋律を先に決めて、和音のほうを旋律に合わせた（6・11〜14小節め）
CCB = ["Em9", "A13", "Dmaj7", "Bm9", "Cmaj7#11", "F#7sus4", "Bm9", "Dmaj7",
       "Gmaj9", "A6", "Bm9", "Em9", "Cmaj7#11", "D6", "F#7sus4|F#7", "Bm9",
       "Em9", "A13", "Dmaj7", "Gmaj9", "Em9", "F#7sus4", "Bm9", "Bm9"]
ENDC = ["Gmaj9", "A6", "F#m7", "Bm9", "Gmaj9", "A6", "Em9", "Bm9", "Bm9", "Bm9", "Bm9", "Bm9"]
SCN = [("はじまりのサビ", "bridge", CC), ("キメ", "intro", ["Am"]), ("前奏・バンド", "intro", HOOKC * 2), ("A1", "verse", VAC * 2), ("B1", "pre", BC),
       ("サビ1", "chorus", CC), ("ドロップ", "drop", HOOKC * 3), ("A2", "verse", VAC * 2), ("B2", "pre", BC), ("サビ2", "chorus", CC),
       ("間奏ソロ", "solo", HOOKC * 2), ("ユニゾン", "break", ["Am"] * 8), ("ひとつの和音", "build", ["Fmaj7#11"] * 7 + ["E7sus4|E7"]),
       ("落ちサビ", "bridge", CC[:7] + ["F#7sus4"]), ("転調サビ", "chorus", CCB), ("終わり", "outro", ENDC)]
for n, k, chs in SCN: S.scene(n, len(chs), k, chs)
S.plain_scenes = tuple(n for n, _, _ in SCN)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
c0 = lambda b: S.chords[b].split("|")[0]
c1 = lambda b: S.chords[b].split("|")[-1]
def third(ch):
    q = _re.match(r"[A-G][#b]?(.*)", ch)[1]
    return 5 if "sus4" in q else 3 if (q.startswith("m") and not q.startswith("maj")) else 4

# ================= 歌（ロ短調の場面は KB。1＝A3（イ短調）／B3（ロ短調））=================
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
class Phr(Singer):
    """2小節で1つの句にして歌う（歌詞の頭の ~ は、前の行と同じ句＝息つぎなしでつなぐ）。句の終わりには息つぎの休みを置く"""
    def sing(self, name, rows, start=0):
        bars = self.S.sc(name)[start:start + len(rows)]; assert len(bars) == len(rows), (name, len(rows), len(bars))
        ml, ph = [], []
        for (g, ds, ly) in rows:
            if g == "R": ml.append("R:4"); continue
            j = ly.startswith("~"); ly = ly.lstrip("~"); dl = ds.split(); nx = g.count("x")
            if nx != len(dl) or nx != mora(ly): self.BAD.append((name, g, ds, ly, nx, len(dl), mora(ly)))
            out = []; i = 0; k = 0
            while i < 16:
                L = 1
                if g[i] == "x":
                    while i + L < 16 and g[i + L] == "-": L += 1
                    out.append(f"{dl[k] if k < len(dl) else '1'}:{L * 0.25:g}"); k += 1; i += L
                else:
                    while i + L < 16 and g[i + L] != "x": L += 1
                    out.append(f"R:{L * 0.25:g}"); i += L
            ml.append(self.KA.mel(" ".join(out), oct=self.oct))
            if j and ph: ph[-1] += ly
            else: ph.append(ly)
        for b, m in zip(bars, ml):
            if m != "R:4": self.V.bar(b, m)
        self.LY.flow(bars, ml, "/".join(ph), name)
SG, SGB = Phr(S, KA, V, LY, oct=3), Phr(S, KB, V, LY, oct=3); R_ = ("R", "", "")
VA = [("..x-x-x-x-x-x---", "5 5 1' 7 5 3"), ("x-x-x-x---x---..", "4 5 7 5 2"), ("x-x-x---x-x-x---", "6 6 1' 7 6 5"), ("x---x-x-x-x-x-..", "5 4 2 2 #7 5"),
      ("..x-x-x-x-x-x---", "3 3 5 1' 7 5"), ("x-x-x---x-x-x-..", "5 5 7 5 3 1"), ("..x-x-x-x---x-x-", "4 6 1' 6 5 4"), ("x-x-x-x---x---..", "3 5 6 5 2"),
      ("..x-x-x-x-x-x---", "5 5 1' 2' 1' 5"), ("x-x-x---x-x-x-..", "5 4 5 7 5 2"), ("x-x-x---x-x-x---", "6 6 1' 3' 1' 6"), ("x---x-x-x-x-x-..", "1' 2' 1' 2' #7 5"),
      ("..x-x-x-x---x-x-", "3 5 1' 2' 1' 5"), ("x-x-x-x---x---..", "5 5 3 1 3"), ("..x-x-x-x-x-x---", "4 6 1' 3' 1' 6"), ("x-x-x---x---x-..", "3 5 6 7 2'")]
VA2 = VA[:12] + [("..x-x-x-x---x-x-", "3 5 1' 3' 2' 1'"), VA[13], ("..x-x-x-x-x-x---", "4 6 1' 4' 3' 1'"), ("x-x-x---x---x-..", "3 5 6 2' 4'")]   # 2番の後半は少し高く
LA1 = ["まどのそとを", "ながれてく", "まちのあかり", "さかなのむれ", "しんごうきは", "あかいほしで", "わたしだけが", "とまれない",
       "かばんのそこ", "こいしがある", "いえずにいた", "ことばのかず", "にぎりしめて", "あたたかい", "すてられずに", "ねむるまち"]
LA2 = ["かぞえるのは", "きょりじゃない", "きみのまえで", "のみこんだの", "みずのような", "ことばたちが", "まどにうつる", "かおのうえ",
       "ねむりかけた", "うんてんしゅの", "らじおからは", "ふるいうたが", "しずかなよる", "ゆびさきが", "ほどけそうで", "ゆれている"]
VB = [("x---x---x---x-x-", "4 4 6 1' 6"), ("x-x-x-x-x---x-..", "5 7 2' 1' 7 5"), ("x-x-x---x---x-x-", "6 1' 3' 5' 3' 1'"), ("x---x---x-----..", "2' 1' 7"),
      ("x-x-x---x---x-x-", "4' 4' 3' 1' 6 1'"), ("x-x-x-x-x---x-..", "5' 4' 2' 1' 7 2'"), ("x-x-x---x---x-x-", "4' 3' 1' 6 5 6")]
LB1 = ["もしもいま", "ひきかえせば", "まにあうかな", "なんて", "ゆびでかいた", "くもるまどに", "にじむなまえ"]
LB2 = ["まちのはし", "とおざかれば", "こころだけが", "ほらね", "ぎゃくにはしる", "もどるみちを", "さがしている"]
# サビ: 同じ音を言いよどむようにくり返してから跳ぶ（4小節ごとに、くり返す音が F → E → D と下がる）
VC = [("..x-x-x-x-x-x-x-", "6 6 6 6 1' 3' 4'"), ("x---x-x-x---x-..", "4' 2' 3' 2' 7"), ("x-x-x-x-x-x-x-x-", "5 5 5 5 1' 3' 5' 4'"), ("x---x-x-x---x-..", "3' 2' 1' 5 1'"),
      ("..x-x-x-x-x-x-x-", "4 4 4 4 6 1' 5'"), ("x---x-x-x-x-x-..", "4' 2' 1' #7 2' 5"), ("x---x---x-x-x-x-", "1' 7 1' 2' 3' 2'"), ("x-------x-----..", "3' 1'"),
      ("..x-x-x-x-x-x-x-", "1' 1' 1' 1' 3' 5' 4'"), ("x---x-x-x---x-..", "4' 2' 3' 2' 7"), ("x-x-x-x-x-x-x-x-", "7 7 7 7 2' 5' 4' 2'"), ("x---x---x---x-..", "1' 4' #3' 1'"),
      ("..x-x-x-x-x-x---", "4' 4' 4' 3' 1' 3'"), ("x---x---x-x-x-..", "4' 5' 4' 3' 1'"), ("x-x-x-x-x-x-x---", "1' 2' 1' 5 #7 2' 4'"), ("x---x---x-----..", "3' 2' 1'")]
LC1 = ['ことばはこいしで', 'しずんできえてく', 'なげてもなげても', 'とどかずにいたの', 'まちのひやさしく', 'わたしをおいこす', 'だけどねいまなら', 'なげるよいし']
LC2 = ['あしたがくるなら', 'わすれてしまうの', 'ゆれてるくるまは', 'ゆりかごのように', 'それでもいまだけ', 'まどからてをふる', 'ちいさなひかりへ', 'ともるよほら']
LCO = ['ほんとはこわいの', 'ふるえるてのひら', 'にぎるのこいしを', 'それでもねゆく']
VCO = VC[:7] + [("x-------x-----..", "2' 2'")]                                 # 落ちサビの最後は F#7sus4（転調の入口）に合う B
VCB = [(p, d.replace("5'", "4'")) for p, d in VC]                            # ロ短調: いちばん高い F#5 は最後に1回だけにするため、5' は 4' に
LCB = ['いまならいえるよ', 'ひとことだけでも', 'なんどもなぞるの', 'ちいさなねうたを', 'しずかなみなもへ', 'なげたよこいしを', 'まあるいわになる', 'ひろがるよる']
VCX = [("x---x---x---x-x-", "4 6 1' 3' 4'", "ありがとう"), ("x---x---x---x-..", "2' 3' 2' 7", "~いえたよ"), ("x-x-x-x-x-x-x-x-", "3' 3' 3' 3' 7 1' 2' 3'", "ちいさなこえでも"),
       ("x-------x---x-..", "1' 7 1'", "~いいの"), ("..x-x-x-x-x-x---", "4 6 1' 3' 4' 3'", "まどをあけて"), ("x---x---x-x-x-..", "4' 2' 1' 2' 4'", "~かぜのなか"),
       ("x---x---x-------", "2' 4' 5'", "わらう"), R_]
VE = [("..x-x-x-x-x-----", "3' 2' 1' 7 6", "あさがくる"), ("x-x-x-x-x-x-x-..", "5 7 2' 1' 7 5 4", "~まちはしずかに"), ("x---x---x-------", "2' 1' 7", "ねむる"),
      ("x---x---x-x-----", "1 2 3 1", "~おやすみ")] + [R_] * 8
row = lambda P, L: [(p, d, ("~" if k % 2 else "") + l) for k, ((p, d), l) in enumerate(zip(P, L))]
# v10 大きさ: 山がサビに来るように、前奏・Aメロを下げてサビを上げる。はじまりのサビは小さすぎた（最初の4秒が -10.9dB）ので上げる
# v9（人間「あそこは静かなサビでスタートしてんだよ。そのサビがだんだん盛り上がって前奏につながり、盛り上がり弱めのAメロになる」
#   「始まりからはピアノをシンセの音にしなきゃだめ」「連打なんかしてない」）: 曲は静かなサビ（サビの旋律、言葉は別）で始める。
#   伴奏はシンセの鍵盤が和音をのばすだけ（刻まない）→ だんだん音の種類が増えて前奏へ
LC0 = ['まどべのあかりが', 'ゆれてはきえてく', 'なまえをよんでも', 'こたえはねないの', 'あおいろにじんで', 'とけてくまちかど', 'いつかはいえるの', 'ちいさなこえ']
# ===== v15（人間「これは歌というより、ラップに近いかなー」）: 旋律を全部書き直す =====
#   v14 までは 176 の速さで8分に1文字ずつのせていた（2小節に12文字前後）ので、言葉を早口で並べるラップに近かった。
#   2小節（1つの句）に5〜7文字だけにして、句の終わりは2拍以上のばす（歌う所）。同じ音の連打もやめて、上がり下がりで歌う。
#   のせ方は4分と2分が中心（176 の倍の流れ＝88 で歌う感じ）。言葉は前と同じ場面を、少ない文字で言い直した
SMALL = set("ゃゅょぁぃぅぇぉゎ")
def mtok(t):
    o = []
    for ch in t:
        if ch in SMALL and o: o[-1] += ch
        else: o.append(ch)
    return o
def phr(P, phrases, spans=None):
    """句の言葉を、小節ごとの音の数で分けて行にする（句の2小節めからは頭に ~ ＝ 息つぎなしでつなぐ）。spans: 句ごとの小節の数（ふつうは2）"""
    spans = spans or [2] * len(phrases); out = []; j = 0
    for ph_, sp_ in zip(phrases, spans):
        toks = mtok(ph_); ns = [P[j + q][0].count("x") for q in range(sp_)]
        assert len(toks) == sum(ns), (ph_, len(toks), sum(ns))
        k = 0
        for q in range(sp_):
            out.append((P[j + q][0], P[j + q][1], ("~" if q else "") + "".join(toks[k:k + ns[q]]))); k += ns[q]
        j += sp_
    return out
# v16（人間「もっと歌のメロディ歌っぽくして」）: 4分を並べただけの旋律（v15）は、言葉を置いただけで歌の形になっていなかった。
#   ・付点（3＋3＋2）と食い（拍の裏から入る）で、言葉に歌のリズムをつける
#   ・句ごとに山を1つ（上がって、いちばん高い音をのばして、下りる）。句の終わりは長くのばす
#   ・サビは同じリズムの句（呼びかけ）と、ちがうリズムの句（答え）を交互に。後半は呼びかけを一段高くして、山を F5 に
#   ・2小節に8文字（1文字は8分以上。16分には言葉をのせない）
# v17（人間「音程とかも歌にして」）: v16 の旋律は和音の音を跳びながら拾っていて（分散和音のような動き）、歌の音の流れになっていなかった。
#   音はとなりの音へ進むのを基本にして、跳ぶのは句の頭か山の手前だけ。拍の頭とのばす音は和音の音にする（自動の直しで半音ずれないように）。
#   Aメロは前半と後半の頭を同じ動き（覚えやすい形）にして、後半だけ高い所へ。リズムは v16 のまま
VA = [("..x-x-x-x---x---", "3 5 6 5 3"), ("x-----x-x-----..", "4 3 2"), ("..x-x-x---x-x---", "1 2 3 5 3"), ("x-------x-x---..", "4 5 2"),
      ("x---x-x---x-x---", "5 3 5 6 5"), ("x-----x-x-----..", "1' 7 5"), ("..x-x-x---x-x---", "6 5 4 6 1'"), ("x-------x-x---..", "1' 7 2'"),
      ("..x-x-x-x---x---", "3 5 6 5 3"), ("x-----x-x-----..", "4 5 7"), ("..x-x-x---x-x---", "1' 7 1' 3' 1'"), ("x-------x-x---..", "1' 2' #7"),
      ("x---x-x---x-x---", "1' 7 1' 2' 1'"), ("x-----x-x-----..", "3' 2' 1'"), ("..x-x-x---x-x---", "6 1' 2' 1' 6"), ("x-------x-x---..", "1' 7 2'")]
LA1 = ["まどのそとをゆく", "ぎんいろのさかな", "かばんのそこには", "いえないこいしが", "あかいしんごうで", "みんなとまるのに", "わたしのこころは", "とまれないままで"]
LA2 = ["かぞえているのは", "みちのりじゃなくて", "らじおのむこうで", "ふるいうたがなる", "くもるまどにゆび", "かいたなまえだけ", "にじんでとけてく", "しずかなよるにね"]
VB = [("x---x-x-x-------", "6 5 6 1'"), ("x-------x-----..", "7 5"), ("x---x-x-x-------", "1' 7 1' 3'"), ("x-------x-----..", "2' 7"),
      ("x-x-x---x-x-x---", "3' 4' 5' 4' 3' 4'"), ("x-------x-----..", "5' 4'"), ("x---------------", "4'")]
LB1 = ["ひきかえせば", "まにあうかな", "ゆびでかいたなまえ"]
LB2 = ["まちのはしが", "とおざかるの", "こころだけぎゃくへと"]
CA, CB, CC_, CD = "x-x-x-----x-x---", "x-----x-x-----..", "..x-x-x---x-x---", "x-------x-x---.."
# v23（人間「サビのメロディは曲に無理に合わせすぎてるから違和感感じる。合わせすぎて歌いにくく聴きにくく逆に違和感しかない」）:
#   これまでは小節ごとに和音の音を拾って旋律を作っていた（さらに自動の直しで半音ずらしていた）。順番を逆にする:
#   1. 和音を見ずに、口ずさめる旋律を先に書く（「ド・レ・ミー」と上がる動きを核にして、くり返しと答えで作る）
#   2. ぶつかる所は旋律ではなく和音のほうを変える（CC の 6・11〜14小節め）。歌の音の自動の直しも、この曲では止める（keep_vocal_notes）
#   ・のばす音が多く、1小節に3〜4文字。跳ぶのは3度まで
H1, H2, H3 = "x-----x-x-------", "x-x-x---x-----..", "x-------x-----.."
VC = [(H1, "3' 4' 5'"), (H2, "5' 4' 3' 2'"), (H1, "3' 4' 5'"), (H2, "6' 5' 4' 5'"),
      (H1, "5' 4' 3'"), (H2, "2' 3' 2' 1'"), (H1, "7 1' 2'"), (H3, "2' 3'"),
      ("x-----x---x-----", "3' 4' 5'"), (H2, "5' 4' 3' 2'"), ("x-----x---x-----", "3' 4' 5'"), (H2, "6' 5' 4' 5'"),   # 後半は「の」を少しためてから山へ
      (H1, "6' 5' 4'"), (H2, "5' 4' 3' 2'"), (H2, "4' 3' 2' #7"), (H3, "2' 1'")]
LC0 = ['まどべにゆれる', 'あおいひかりが', 'なまえをよんで', 'よるのそら', 'とどかないこえ', 'とけてきえてく', 'いつかいえるの', 'ちいさなこえ']
LC1 = ['ことばはいつも', 'しずんでいくの', 'とどかないまま', 'よるのそこ', 'まちのあかりが', 'ほほをなでてく', 'だけどいまなら', 'なげるよいし']
LC2 = ['あしたがくれば', 'わすれてしまう', 'ゆれるくるまは', 'こもりうた', 'まどべにともる', 'ちいさなあかり', 'だからてをふる', 'ともるよそら']
VCO = VC[:7] + [("x-------x-----..", "2' #3'")]                                 # 落ちサビの最後は F#7sus4（転調の入口）
LCO = ['ほんとはこわい', 'ふるえるゆびで', 'にぎるこのいし', 'まえへゆく']
VCB = [(p_, d_) for p_, d_ in VC]                                           # ロ短調（1＝B3）: 6' は G5 で高すぎるので、山の形を保って一段下げる
VCB[3] = (H2, "5' 4' 3' 4'"); VCB[11] = (H2, "5' 4' 3' 4'"); VCB[12] = (H1, "5' 4' 3'"); VCB[13] = (H2, "4' 3' 2' 1'")   # ロ短調では 6'（G5）は高すぎるので F#5 まで
LCB = ['いまはいえるよ', 'ことばひとつを', 'なんどもなぞる', 'このうたを', 'よるのみなもへ', 'なげたこいしが', 'わになりゆれる', 'あけてくそら']
VX = [("x---x---x-------", "4 6 1'"), ("x-------x-----..", "3' 2'"), ("..x-x---x-------", "3' 2' 1'"), ("x-------x-----..", "6 1'"),
      ("..x-x---x-------", "4 6 1'"), ("x-------x-----..", "2' 1'"), ("x---x---x-------", "2' 4' 5'")]
VEn = [("x---x---x-------", "3' 2' 1'"), ("x-------x-----..", "7 6"), ("x---x---x-------", "5 7 2'"), ("x---------------", "1'")]
SG.sing("はじまりのサビ", phr(VC, LC0))
SG.sing("A1", phr(VA, LA1)); SG.sing("B1", phr(VB, LB1, [2, 2, 3]) + [R_]); SG.sing("サビ1", phr(VC, LC1))
# v21（人間「ともるよそー⤵︎ らー⤴︎のが良いかも」）: サビ2の終わりは「ひがともるよ・そ（下りて）ら（上がって）」。最後の小節を2つの長い音にする
VC2 = VC[:15] + [("x-------x-----..", "5 1'")]
SG.sing("A2", phr(VA, LA2)); SG.sing("B2", phr(VB, LB2, [2, 2, 3]) + [R_]); SG.sing("サビ2", phr(VC2, LC2))
SG.sing("落ちサビ", phr(VCO, LCO)); SGB.sing("転調サビ", phr(VCB, LCB) + phr(VX, ["ありがとう", "いえたんだ", "まどあけて", "わらう"], [2, 2, 2, 1]) + [R_])
SGB.sing("終わり", phr(VEn, ["あさがくる", "おやすみ"]) + [R_] * 8)
for sg in (SG, SGB):
    if sg.BAD:
        for x in sg.BAD: print("  ×", x)
        raise SystemExit("歌詞の数が合わない")

# ================= 楽器 =================
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
# v4（人間「光の川使う音源が相性悪いんだと思う」→ バンド中心に寄せる）: リードのシンセをやめ、歌のない所の旋律はリードのギター（1オクターブ下げて弾く）
LEAD = S.track("リードのギター（歌のない所だけ）", "distGuitar", **{**{k: v_ for k, v_ in rock_gtr_spec(0.075, 0.08).items() if k not in ("guitarTone", "fx")},
               "amp": "delicate", "chorus": 0, "sustain": 2.2, "release": 0.8, "reverb": 0.3, "fx": [HP(160), LP(5500), DL(0.75, 0.15, 0.24)]})
# v6: リードのギターのアンプは delicate（前奏のバンドの8小節で比べた: loudrock 7.54 ／ delicate 7.63。鋭いけどやさしく）
STR = [S.track(f"シンセストリングス{i + 1}", "pad", patch="surgePadClassicStrings", volume=0.03, pan=(-0.5, 0.5, 0.0)[i], reverb=0.4, fx=[HP(180), LP(6500)]) for i in range(3)]
ORG = [S.track(f"オルガンのカッティング{i + 1}", "lead", patch="kfbCharmOrgan", volume=0.026, pan=(-0.3, 0.3, 0.0)[i], reverb=0.15, fx=[HP(250), LP(5000)]) for i in range(3)]
EP = [S.track(f"エレピ{i + 1}", "lead", patch="surgeKeysLightEp", volume=0.035, pan=(0.25, 0.35, 0.3)[i], reverb=0.3, fx=[HP(150), LP(6000), DL(0.75, 0.16, 0.25)]) for i in range(3)]
PAD = [S.track(f"きらめくパッド{i + 1}", "pad", patch="kfbShimmerPad", volume=0.02, pan=(-0.55, 0.55, 0.0)[i], reverb=0.55, duck=DUCK, fx=[HP(250), LP(5200)]) for i in range(3)]
SAW = [S.track(f"しゃくって入る大きな和音{i + 1}", "pad", patch="kfbSupersawWide", volume=0.02, pan=(-0.5, 0.5, 0.0, -0.25)[i], reverb=0.2, duck=DUCK, fx=rack_supersaw(200, 4600)) for i in range(4)]
SWL = [S.track(f"ふくらむシンセ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.02, pan=(-0.45, 0.45, 0.0)[i], reverb=0.35, fx=[HP(220), LP(4800)]) for i in range(3)]
STAB = [S.track(f"シンセのキメ{i + 1}", "lead", patch="kfbSawStab", volume=0.024, pan=(-0.4, 0.4, 0.0, 0.15)[i], reverb=0.18, fx=[HP(220), LP(5200)]) for i in range(4)]
PRS = [S.track(f"ピアノ（右手）{k + 1}", "piano", volume=0.2, pan=-0.12, reverb=0.35, sustain=1.2) for k in range(3)]
PBS = [S.track(f"ピアノ（左手）{k + 1}", "piano", volume=0.22, pan=-0.12, reverb=0.35, sustain=1.2) for k in range(2)]
# v5: 左右のギターは loudrock をやめて overdrive（サビだけを書き出して比べた: loudrock 7.06 ／ overdrive 7.17 ／ ギターなし 7.22。歪みが強いほど点が下がる）
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k not in ("guitarTone", "fx")}, "amp": "overdrive", "chorus": 0, "sustain": 3.0, "release": 0.9, "fx": [HP(150)]}
GL = [S.track(f"Lギター{i + 1}弦め", "distGuitar", **GSP(0.08, -0.65)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "distGuitar", **GSP(0.076, 0.65)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 30201), G2.Strummer(GR, S, 30202)
for _st in (SL, SR): _st.gap = 0.0
RIF = [S.track(f"リフのギター（{w}）", "distGuitar", **{**GSP(0.07, pn), "sustain": 1.2, "release": 0.3}) for w, pn in (("左", -0.5), ("右", 0.5), ("オクターブ上", 0.15))]
CSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.25, "humanPitch": 0, "sustain": 1.8, "release": 0.5, "fx": [HP(110)]}
GC = [S.track(f"クリーンギター{i + 1}弦め", "guitar", **CSP(0.075, 0.3)) for i in range(6)]
SCg = G2.Strummer(GC, S, 30203)
AGS = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.4, "bright": -0.4, "reverb": 0.16, "fx": [HP(90), LP(7000)]}
GA = [S.track(f"アコギ{i + 1}弦め", "guitar", **AGS(0.1, -0.3)) for i in range(6)]
SA = G2.Strummer(GA, S, 30204); SA.gap = 0.01
BASS = S.track("5弦の指弾きのベース", "bass", **{**rock_bass_spec(0.2), "amp": "bassSplit", "ampDrive": 0.3})
RIS = S.track("FX: 上がっていく音", "pad", patch="fxRiser", volume=0.022, pan=0, reverb=0.3)
REV = S.track("FX: 逆回しのふくらみ", "guitar", patch="kfbReverseSwell", volume=0.032, pan=0, reverb=0.3, modulate=False)
CYR = S.track("FX: シンバルの逆回し", "pad", patch="cymbalFx", volume=0.045, pan=0.0)
DIVE = S.track("FX: 下がっていく音", "pad", patch="kfbFilterDive", volume=0.028, pan=0.0, reverb=0.35)
IMP = S.track("インパクト", "impactHit", volume=0.04, pan=0.0, reverb=0.4)
# v32（人間「もっと完全にミュートしよう」→「半ミュートぐらいだな」→「3分の2ミュートにしよう」）: キメ専用のパート。離したあと響きはほんの少し（release 0.07 秒・残響ごく少し）
GKL = [S.track(f"ジャジャンのLギター{i + 1}弦め", "distGuitar", **{**GSP(0.08, -0.65), "sustain": 0.55, "release": 0.07, "reverb": 0.03}) for i in range(6)]
GKR = [S.track(f"ジャジャンのRギター{i + 1}弦め", "distGuitar", **{**GSP(0.076, 0.65), "sustain": 0.55, "release": 0.07, "reverb": 0.03}) for i in range(6)]
GKA = [S.track(f"ジャジャンのアコギ{i + 1}弦め", "guitar", **{**AGS(0.1, -0.3), "sustain": 0.55, "release": 0.07, "reverb": 0.03}) for i in range(6)]
STK = [S.track(f"ジャジャンのシンセのキメ{i + 1}", "lead", patch="kfbSawStab", volume=0.024, pan=(-0.4, 0.4, 0.0, 0.15)[i], reverb=0.03, release=0.07, fx=[HP(220), LP(5200)]) for i in range(4)]
# v36（人間「ジャン半分のにしようか」→ 半ミュートの響き）: 最初の「ジャン」だけは、半ミュートの響き（release 0.15 秒・残響少し）の別のパートで鳴らす
GJL = [S.track(f"最初のジャンのLギター{i + 1}弦め", "distGuitar", **{**GSP(0.08, -0.65), "sustain": 0.7, "release": 0.15, "reverb": 0.06}) for i in range(6)]
GJR = [S.track(f"最初のジャンのRギター{i + 1}弦め", "distGuitar", **{**GSP(0.076, 0.65), "sustain": 0.7, "release": 0.15, "reverb": 0.06}) for i in range(6)]
GJA = [S.track(f"最初のジャンのアコギ{i + 1}弦め", "guitar", **{**AGS(0.1, -0.3), "sustain": 0.7, "release": 0.15, "reverb": 0.06}) for i in range(6)]
STJ = [S.track(f"最初のジャンのシンセのキメ{i + 1}", "lead", patch="kfbSawStab", volume=0.024, pan=(-0.4, 0.4, 0.0, 0.15)[i], reverb=0.06, release=0.15, fx=[HP(220), LP(5200)]) for i in range(4)]
KTRG = S.track("キメのバスドラの胴（心臓に響く）", "kickTrigger", volume=0.55, pan=0.0)   # v31（人間「バスドラ心臓に響く感じで」）: 低い胴＋カチッの層
SUBK = S.track("キメの重いキック（808の低音）", "sub808", volume=0.16, pan=0.0)        # v28（人間「フロアの重さを出して、バスドラの重さも」）: キメの所だけ
# v13（人間「特徴あるキーボードのメロディがある。常にある訳じゃなくてサビが終わったあととかに」）: この曲の顔になる鍵盤の旋律（FM の明るい鍵盤）。
#   16分で跳ねて、高い音へ跳んでから下りる。サビのあと（ドロップ・間奏ソロの頭）にだけ出る。旋律はこの曲のために書いた
KEYM = S.track("特徴のある鍵盤の旋律", "lead", patch="surgeKeysDxTonez", volume=0.04, pan=0.1, reverb=0.25, fx=[HP(250), LP(6500), DL(0.75, 0.16, 0.25)])
KM = ["E5:0.25! A5:0.25 B5:0.5 R:0.25 E6:0.25 D6:0.5 B5:0.5 C6:0.25 B5:0.25 A5:0.5 G5:0.5",
      "D5:0.25! G5:0.25 A5:0.5 R:0.25 D6:0.25 E6:0.5! D6:0.25 B5:0.25 G5:0.5 R:0.5 E5:0.5",
      "C5:0.25! F5:0.25 A5:0.5 R:0.25 E6:0.25 B5:0.5! C6:0.5 A5:0.25 B5:0.25 E5:1",
      "R:0.5 B5:0.25 A5:0.25 E5:0.5 D6:0.75! B5:0.25 A5:0.5 B5:1"]
KM2 = KM[:3] + ["A5:0.25! E6:0.25 A6:0.5! R:0.5 G6:0.25 E6:0.25 D6:0.5 B5:0.5 A5:1"]
# v8 前奏: 16分のアルペジオ（2小節ごとにフィルターが開いていく: 4本のパートで、閉じた音 → 開いた音）・4分で刻むアナログの鍵盤（ディレイ）・のびる上の音
ARP = [S.track(f"16分のアルペジオ（フィルター{f}Hz）", "lead", patch="surgeHappySaws", volume=v, pan=pn, reverb=0.3, fx=[HP(200), LP(f), DL(0.75, 0.18, 0.28)])
       for f, v, pn in ((800, 0.034, -0.15), (1400, 0.03, 0.15), (2600, 0.027, -0.1), (4800, 0.024, 0.1))]
# v11（人間「シンセは伸ばす音を遠のく感じ。最初のピアノはいらない。静かなシンセから始めて」）: 鍵盤の音（ピアノに聞こえた）をやめて、響きの多いシンセのパッド。
#   和音は弾いたあと少し早めに離して、残りは長い響き（release と残響・ピンポンディレイ）で遠くへ消えていくようにする
SKR = [S.track(f"遠のくシンセ{i + 1}", "pad", patch="surgePadVerbPad", volume=0.03, pan=(-0.35, 0.35, -0.1, 0.1)[i], reverb=0.7, sustain=2.5, release=2.2,
               fx=[HP(200), LP(3800), DL(1.5, 0.22, 0.35)]) for i in range(4)]
SKL = S.track("遠のくシンセ（低い音）", "pad", patch="surgePadVerbPad", volume=0.026, pan=0.0, reverb=0.6, sustain=2.5, release=2.0, fx=[HP(60), LP(2200)])
TOP = S.track("のびる上の音", "pad", patch="kfbSupersawSwell", volume=0.02, pan=0.0, reverb=0.4, fx=[HP(250), LP(4600)])

# ---- 手の道具 ----
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def shape_lo(c): return G2.low_shape(c, with_third=True)
def shape_open(c): return G2.open_shape(c) or G2.low_shape(c, with_third=True)
def vtrs(trs, b, c, s, half=True):
    """和音を声部ごとのパートに。s の ? に音が入る。half=True なら、和音が小節の途中で変わる所で後半の音に切り替える（s は2拍ずつの2つを | で分ける）"""
    a, z = sorted(voice(c0(b), c, len(trs))), sorted(voice(c1(b), c, len(trs)))
    if "|" in s: s1, s2 = s.split("|")
    else: s1 = s2 = None
    for j, t in enumerate(trs):
        if s1 is not None: t.bar(b, s1.replace("?", N(a[j])) + " " + s2.replace("?", N(z[j] if half else a[j])))
        else: t.bar(b, s.replace("?", N(a[j])))
def pad(b, c=64, s="?:2|?:2"): vtrs(PAD, b, c, s)
def scoop(b, pat, sc=True):
    return                                                              # v4 バンド中心: しゃくる大きな和音は使わない
    """しゃくって入る大きな和音（wide9 の並び）。根音が A・B のときは高くなりすぎるので1オクターブ下げる（C6 をこえない）"""
    v = wide9(c0(b), 60, len(SAW))
    if v[0] >= 69: v = [x - 12 for x in v]
    for j, t in enumerate(SAW):
        tk = grid(pat, lambda i, j=j: v[j % len(v)]).split()
        if sc:
            for k, x in enumerate(tk):
                if not x.startswith("R"): tk[k] = x + "/"; break
        t.bar(b, " ".join(tk))
# v4 バンド中心: シンセの弦・オルガン・エレピ・しゃくる大きな和音・ふくらむシンセは使わない（鍵盤はピアノ、シンセはパッド1つと場面のキメだけ）
def strings(b, c=67, s="?:2|?:2"): pass
def organ(b, s, c=70): pass
def ep(b, s, c=70): vtrs(PRS, b, max(c, 67), s)                       # 前はエレピだった刻み・分散は、ピアノの右手で弾く
def stab(b, s, c=71): vtrs(STAB, b, c, s)
def swell(b, c=64): pass
TRI = [None]
def gtr(b, pl, pr, feel=8):
    if "|" in S.chords[b]: pl, pr = (pl[:8] + "D" + pl[9:]) if pl else pl, (pr[:8] + "D" + pr[9:]) if pr else pr
    a, z = simple(c0(b)), simple(c1(b))
    TRI[0] = G2.triad(a, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))); t1 = TRI[0]
    t2 = G2.triad(z, t1, top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))) if z != a else None
    if pl: SL.bar(b, pl, shape_lo(a), shape_lo(z) if z != a else None, feel=feel)
    if pr: SR.bar(b, pr, t1, t2, feel=feel)
def acou(b, pat, feel=8):
    a, z = simple(c0(b)), simple(c1(b))
    if "|" in S.chords[b]: pat = pat[:8] + "D" + pat[9:]
    SA.bar(b, pat, shape_open(a), shape_open(z) if z != a else None, feel=feel)
def clean(b, pat): SCg.arp(b, pat, shape_open(simple(c0(b))))
def hands(b, rh, lh):
    for k, t in enumerate(PRS): t.bar(b, " ".join(f"{N(sorted(v)[k % len(v)])}:{L:g}" if v else f"R:{L:g}" for v, L in rh))
    for k, t in enumerate(PBS): t.bar(b, " ".join(f"{N(v[k % len(v)])}:{L:g}" if v else f"R:{L:g}" for v, L in lh))
def piano(b, kind, c=67):
    lo = 33 if kind in ("ballad", "end") else 40                    # ベースが鳴っている所では、左手を低くしすぎない（低音のにごりを防ぐ）
    a, z = sorted(voice(c0(b), c, 4))[1:], sorted(voice(c1(b), c, 4))[1:]; ra, rz = low_root(c0(b), lo), low_root(c1(b), lo)
    A, Z = [ra, ra + 12], [rz, rz + 12]
    if kind == "whole": hands(b, [(a, 2), (z, 2)], [(A, 2), (Z, 2)])
    elif kind == "ballad":                                          # 落ちサビ: 左手は根音と5度を分けて、右手は2拍めの裏から
        hands(b, [(None, 1.5), (a, 2.5)] if a == z else [(None, 1.5), (a, 0.5), (z, 2)], [([ra, ra], 1), ([ra + 7, ra + 7], 1), (Z, 2)])
    elif kind == "push":
        hands(b, [(a, 1), (None, 0.5), (a, 0.5), (None, 0.5), (z, 1), (z, 0.5)], [(A, 1.5), ([ra, ra], 0.5), (None, 0.5), (Z, 1.5)])
    elif kind == "end": hands(b, [(a, 4)], [(A, 4)])
# ---- ベース（5弦。場面ごとに弾き方を書き分ける。/ はスライドで入る音）----
def sev(ch):
    q = _re.match(r"[A-G][#b]?(.*)", ch)[1]
    return 11 if "maj" in q else (9 if ("6" in q and not q.startswith("m")) else 10)
def bass(b, kind, i=0):
    """v12（人間「ベースのメロディもう少し変化をつけて」）: 場面の中の小節の位置（4小節ずつの句）で弾き方を変える。
    1小節め＝踏みしめる、2小節め＝上へ動く、3小節め＝リズムを変える、4小節め＝次の句へのつなぎ（8小節めは大きめのつなぎ）"""
    _, i, L_, _k = S.scene_of(b)
    ca, cz = c0(b), c1(b); a, z = low_root(ca, 28), low_root(cz, 28); t3 = third(ca); s7 = sev(ca); sp = a != z
    nx = low_root(c0(min(b + 1, S.nb - 1)), 28); ap = nx - 1 if nx - 1 >= 28 else nx + 1; ph = i % 4; big = i % 8 == 7 or i == L_ - 1
    if kind == "a1":                                               # A1: 静かに。のばす音を中心に、句ごとに少しずつ動く
        if sp: BASS.bar(b, (f"{N(a)}:1.5 {N(a + 7)}:0.5 {N(z)}:1.5 {N(ap)}:0.5", f"{N(a)}:1 {N(a + 12)}:1 {N(z)}:1.5 {N(z + 7)}:0.5")[i % 2])
        else: BASS.bar(b, (f"{N(a)}:2.5 {N(a + 7)}:0.5 {N(a)}:0.5 {N(ap)}:0.5", f"{N(a)}:1.5 {N(a + 12)}:0.5/ {N(a + s7)}:1 {N(a + 7)}:0.5 {N(ap)}:0.5",
                           f"{N(a)}:1 R:0.5 {N(a)}:0.5 {N(a + t3)}:1 {N(a + 7)}:1",
                           f"{N(a)}:1 {N(a + 7)}:0.5 {N(a + 12)}:0.5/ {N(a + s7)}:0.5 {N(a + 7)}:0.5 {N(a + 5)}:0.5 {N(ap)}:0.5")[ph])
    elif kind == "a2":                                             # A2: 歌の休みに、スライドとハンマリングで旋律を弾く
        if ph % 2 == 0: BASS.bar(b, (f"{N(a)}:1 R:0.5 {N(a)}:0.25 {N(a + 2)}:0.25 {N(a + t3)}:0.5/ {N(a + 7)}:0.5 {N(z + 12)}:0.5/ {N(z + s7 if not sp else z + 10)}:0.5",
                                     f"{N(a)}:0.5 {N(a + 7)}:0.5 {N(a + 12)}:1/ R:0.5 {N(z + 7)}:0.5 {N(z + t3)}:0.5 {N(z)}:0.5")[ph // 2])
        else: BASS.bar(b, (f"{N(a)}:1.5 {N(a)}:0.5 R:0.5 {N(z)}:0.5 {N(z + 7)}:0.25 {N(z + 9)}:0.25 {N(ap)}:0.5",
                           f"{N(a)}:0.75 {N(a)}:0.25 {N(a + 12)}:0.5 {N(a + s7)}:0.5 {N(z + 7)}:0.5 {N(z + 5)}:0.5 {N(z + t3 if not sp else z + 4)}:0.5 {N(ap)}:0.5")[ph // 2])
    elif kind == "pre":                                            # B: 4分で踏みしめて、2小節めは上がり、後半は8分で押して最後は駆け上がる
        if i < 4: BASS.bar(b, (" ".join([f"{N(a)}:1"] * 2 + [f"{N(z)}:1"] * 2), f"{N(a)}:1 {N(a + 7)}:1 {N(z + 12)}:1 {N(z + 7)}:1",
                                f"{N(a)}:1.5 {N(a)}:0.5 {N(z)}:1 {N(z + s7)}:1", f"{N(a)}:1 {N(a + t3)}:1 {N(z + 7)}:1 {N(ap)}:1")[i])
        else: BASS.bar(b, " ".join([f"{N(a)}:0.5"] * 4 + [f"{N(z)}:0.5"] * 3 + [f"{N(z + 12)}:0.5/"]) if i % 2 == 0 else
                       f"{N(a)}:0.5 {N(a)}:0.5 {N(a + 7)}:0.5 {N(a + 12)}:0.5 {N(z)}:0.25 {N(z + 2)}:0.25 {N(z + t3 if not sp else z + 4)}:0.5 {N(z + 7)}:0.5 {N(ap + 12)}:0.5/")
    elif kind in ("cho", "cho2"):                                  # サビ: 8分で押す型を4つ。4小節めは上へ駆け上がって次の句へ
        lo = low_root(ca, 23) if kind == "cho2" else a
        pats = (f"{N(lo)}:0.5 {N(a)}:0.5 {N(a)}:0.5 {N(a + 12)}:0.5 {N(z)}:0.5 {N(z)}:0.5 {N(z)}:0.5 {N(z + 12)}:0.5",
                f"{N(lo)}:0.5 {N(a)}:0.5 {N(a + 7)}:0.5 {N(a + 12)}:0.5 {N(z)}:0.5 {N(z + 7)}:0.5 {N(z + 12)}:0.5 {N(z + s7 if not sp else z + 10)}:0.5",
                f"{N(lo)}:0.75 {N(a)}:0.25 R:0.5 {N(a + 12)}:0.5 {N(z)}:0.5 {N(z)}:0.25 {N(z)}:0.25 {N(z + 12)}:0.5 {N(z + 7)}:0.5",
                f"{N(lo)}:0.5 {N(a)}:0.5 {N(a + 12)}:0.5 {N(a)}:0.5 {N(z)}:0.25 {N(z + 2)}:0.25 {N(z + t3 if not sp else z + 4)}:0.25 {N(z + 5)}:0.25 {N(z + 7)}:0.5 {N(ap + 12)}:0.5/")
        if big: pats = pats[:3] + (f"{N(lo)}:0.5 {N(a + 12)}:0.5 {N(a + 7)}:0.25 {N(a + 5)}:0.25 {N(a + t3)}:0.5 {N(z)}:0.25 {N(z + 2)}:0.25 {N(z + 4 if sp else z + t3)}:0.25 {N(z + 5)}:0.25 {N(z + 7)}:0.25 {N(z + 9)}:0.25 {N(ap + 12)}:0.5/",)
        BASS.bar(b, pats[3 if big else ph])
    elif kind == "drop":                                           # ドロップ: のばして、裏でオクターブ（2小節めはスライドで下りる）
        BASS.bar(b, (f"{N(a)}:1.5 {N(a + 12)}:0.5 {N(a)}:1 {N(a + 7)}:0.5 {N(a + 12)}:0.5", f"{N(a + 12)}:1.5\\ {N(a)}:1 R:0.5 {N(a + 7)}:0.5 {N(ap)}:0.5")[i % 2])
    elif kind == "intro": BASS.bar(b, (f"{N(a)}:0.5 R:0.5 {N(a)}:0.5 {N(a)}:0.5 R:0.5 {N(a)}:0.5 {N(a + 12)}:0.5 {N(a + 10)}:0.5",
                                       f"{N(a)}:0.5 R:0.5 {N(a)}:0.5 {N(a + 7)}:0.5 R:0.5 {N(a + 12)}:0.5 {N(a + s7)}:0.5 {N(a + 7)}:0.5",
                                       f"{N(a)}:0.75 {N(a)}:0.25 R:0.5 {N(a)}:0.5 {N(a + t3)}:0.5 {N(a + 7)}:0.5 {N(a + 12)}:1/",
                                       f"{N(a)}:0.5 R:0.5 {N(a + 12)}:0.5 {N(a + 7)}:0.5 {N(a + 5)}:0.5 {N(a + t3)}:0.5 {N(a + 2)}:0.5 {N(ap)}:0.5")[ph])
    elif kind == "solo": BASS.bar(b, (f"{N(a)}:0.75 {N(a)}:0.25 R:0.5 {N(a + 7)}:0.5 {N(a + 12)}:1/ {N(a + 10)}:0.5 {N(a + 7)}:0.5",
                                      f"{N(a)}:0.5 {N(a + 12)}:0.5 R:0.5 {N(a + 12)}:0.5 {N(a + s7)}:0.5 {N(a + 7)}:0.5 {N(a + 5)}:0.5 {N(ap)}:0.5")[i % 2])
    elif kind == "high": BASS.bar(b, f"{N(a + 12)}:0.5 {N(a + 10)}:0.25 {N(a + 12)}:0.75 {N(a + 12)}:0.5 {N(z + 12)}:1 {N(z + 12)}:0.5 {N(z + 7)}:0.5")
    elif kind == "hold": BASS.bar(b, (f"{N(a)}:4", f"{N(a)}:3 {N(a + 7)}:1", f"{N(a)}:2 {N(a + 12)}:2", f"{N(a)}:3 {N(ap)}:1")[ph] if not sp else f"{N(a)}:2 {N(z)}:2")
    elif kind == "low": BASS.bar(b, f"{N(low_root(ca, 23))}:4")
# ---- ドラム（場面ごとに型を書く。フィルは短く、アクセントで決める）----
DRS = {"band": [dict(k="X.....x...x.....", s="....X.......X...", h=NO, c="C.r.r.r.r.r.r.r."), dict(k="X.....x.X.......", s="....X..o....X.o.", h=NO, c="r.r.r.r.r.r.r.r.")],
       "a1": [dict(k="X.......X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.....X...", s="....X..o....X...", h="x.x.x.x.x.x.x.O.")],
       "a1b": [dict(k="X.......X.x.....", s="....X.......X...", h="x...x...x...x..."), dict(k="X.....x.....X...", s="....X......oX...", h="x...x...x...x...")],
       "a2": [dict(k="X.......X.x.....", s="....X.......X...", h=NO, c="r.u.r.u.r.u.r.u."), dict(k="X.....x.....X...", s="....X..o....X..o", h=NO, c="r.u.r.u.r.u.r.u.")],
       "pre": [dict(k="X.......X.......", s="....X.......X...", h=NO, t="..4...4...4...4."), dict(k="X.......X...X...", s="....X.......X...", h=NO, t="..4...4.4.4...4.")],
       "pre2": [dict(k="X...X...X...X...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X.X.X...", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
       "cho": [dict(k="X.....x.X.x.....", s="....X.......X...", h="..O...O...O...O."), dict(k="X.....x.X.....x.", s="....X.......X..o", h="..O...O...O...O.")],
       "cho2": [dict(k="X.....x.X.x.....", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....x.X.....x.", s="....X..o....X...", h=NO, c="r.r.r.r.r.r.r.r.")],
       "top": [dict(k="X.x.....X.x.....", s="....X.......X...", h=NO, c="c...c...c...c..."), dict(k="X.x.....X.x...x.", s="....X.......X.x.", h=NO, c="c...c...c...c...")],
       "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.")],
       "solo": [dict(k="X.......X.x.....", s="....X.......X...", h=NO, c="u...u...u...u..."), dict(k="X.....x.X.......", s="....X.......X...", h=NO, c="u...u...u.u.u...")],
       "build": [dict(k="X.......X.......", s="....X.......X...", h="x...x...x...x...")],
       "light": [dict(k="X.......X.......", s="........X.......", h="x.......x.......")]}
TR = _rnd.Random(30205)
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "SKS1K2K4", "S.S.1144", "1122SS44"]; LIN4 = ["SK1K", "1K4K", "SS4K", "K2K4", "S.4K", "11SS"]
def put_lin(bar, seq):
    st = 16 - len(seq); L = {k: list(bar[k]) for k in "kshtc"}
    for j, ch in enumerate(seq):
        p = st + j
        for k in "kshtc": L[k][p] = "."
        if ch == "S": L["s"][p] = "X" if j == 0 else "x"
        elif ch == "K": L["k"][p] = "x"
        elif ch == "N": L["c"][p] = "N"; L["k"][p] = "X"
        elif ch == ".": pass
        else: L["t"][p] = ch
    for k in "kshtc": bar[k] = "".join(L[k])
def drum(b, kind, fill=None, crash_=False, i=0, stop=None, bar_=None):
    g = bar_ or DRS[kind][i % len(DRS[kind])]; bar = {"k": g["k"], "s": g["s"], "h": g.get("h", NO), "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    if stop is not None: bar = {k: bar[k][:stop] + "." * (16 - stop) for k in "kshtc"}
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
# ギターの型（8分で振る: 0・4・8・12 がダウン）
G8L = ("D-u-D-u-D-U-d-u-", "D-u-d-U-D-u-d-U-", "D---D-U---U-D-u-", "D-u-D-U---U-D-U-")
G8R = ("D-U-d-u-D-U-d-u-", "D---d-U-D-u-d-U-", "D-u-D-u-d-U-D-U-", "D-U---U-D-U-d-u-")
GRING = "D-------D-------"; GHIT = ("D---------------", "D-------D---D---")
AG8 = ("D-u-D-U-D-u-D-U-", "D---D-U---U-D-U-", "D-u-d-U-D-u-d-U-")
AG16 = ("D-duD-du-udUD-du", "D-du-udUD-du-udu", "D.duD-du-udUD-du")
CARP = ("0-2-1-3-2-4-3-1-", "0-1-2-3-4-3-2-1-", "0---2-1-3---2-4-", "0-2-3-1-4-2-3-5-")
M_H = ["R:1.5 E5:0.25 A5:0.25 B5:0.25 C6:0.25 E6:1.5!", "D6:0.5 C6:0.5 B5:0.5 A5:0.25 B5:0.75 E5:1.5",
       "R:1.5 E5:0.25 G5:0.25 B5:0.25 C6:0.25 D6:1! B5:0.5", "C6:0.5 B5:0.5 G5:1 R:0.5 A5:0.25 B5:0.25 E6:1!",
       "R:1.5 E5:0.25 A5:0.25 B5:0.25 C6:0.25 G6:1.5!", "F6:0.5 E6:0.5 D6:0.5 C6:0.25 B5:0.75 A5:1.5",
       "R:1.5 G5:0.25 C6:0.25 D6:0.25 E6:0.25 B5:1! G5:0.5", "A5:0.5 G5:0.5 E5:0.5 D5:0.5 E5:2"]
M_D = M_H + ["R:1.5 E6:0.25 D6:0.25 C6:0.25 B5:0.25 A5:1.5!", "B5:0.5 D6:0.5 G6:1! F6:0.5 E6:0.5 D6:1",
             "R:1 C6:0.5 B5:0.5 A5:0.5 B5:0.5 E6:1!", "E6:2! D6:0.5 B5:0.5 A5:1"]
M_S = ["A5:0.5 C6:0.25 E6:0.25 A6:1! G6:0.5 E6:0.5 D6:0.5 E6:0.5", "D6:0.75 E6:0.25 D6:0.5 B5:0.5 G5:2", "R:4", "R:4",
       "E6:0.5 E6:0.5 C6:0.25 D6:0.25 E6:0.5 A6:1.5! G6:0.5", "E6:0.5 D6:0.5 B5:0.5 D6:0.5 G5:2",
       "C6:0.5 E6:0.5 A6:1! G6:0.5 E6:0.5 B5:1", "A5:3 R:1"]
RIFG = ["R:4", "R:4", "A3:0.5 C4:0.5 E4:0.5 F4:0.5 E4:1! C4:1", "B3:0.75 A3:0.25 B3:0.5 D4:0.5 E4:2!", "R:4", "R:4",
        "A3:0.5 C4:0.5 E4:1 D4:0.5 C4:0.5 G3:1", "E3:3! R:1"]
RA = "A2:0.25! A2:0.25 C3:0.5 A2:0.25 D3:0.25 R:0.25 Eb3:0.25 E3:0.5! G3:0.5 E3:0.25 D3:0.25 C3:0.5"
RB = "A2:0.25! R:0.25 A2:0.25 A2:0.25 G2:0.5 A2:0.5! C3:0.25 D3:0.25 C3:0.25 A2:0.25 E3:1!"
def tr_(s, k): return " ".join(_re.sub(r"^([A-G][#b]?)(\d)", lambda m: nm(midi(m[1] + m[2]) + k), x) if not x.startswith("R") else x for x in s.split())
def leadg(b, s_): LEAD.bar(b, tr_(s_, -12))                            # v4: リードのギターは書いた旋律の1オクターブ下で弾く（ギターの高音は少し低めに）
RIFU = [RA, RB, RA, RB, tr_(RA, 5), RB, "A2:0.5! R:0.5 A2:0.5! R:0.5 C3:0.25 D3:0.25 E3:0.5! R:1", "R:2 E2:0.25 G2:0.25 A2:0.25 C3:0.25 E3:1!"]
RIFK = ["X.x.X.x..XX.X.x.", "X..xX.X.x.xxX...", "X.x.X.x..XX.X.x.", "X..xX.X.x.xxX...", "X.x.X.x..XX.X.x.", "X..xX.X.x.xxX...", "X...X.....x.X...", "......x.x.x.X..."]

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "はじまりのサビ":                              # v9: 静かなサビ。シンセの鍵盤が和音をのばす（刻まない）。4小節ごとに音の種類が1つずつ増える
        vtrs(SKR, b, 64, "?:3 R:1" if "|" not in S.chords[b] else "?:1.5 R:0.5|?:1.5 R:0.5"); SKL.bar(b, f"{N(low_root(c0(b), 36))}:3 R:1" if "|" not in S.chords[b] else f"{N(low_root(c0(b), 36))}:1.5 R:0.5 {N(low_root(c1(b), 36))}:1.5 R:0.5")
        if i >= 4: pad(b, 64, "?:4")                       # 5小節め: パッド
        if i >= 8:                                         # 9小節め: 16分のアルペジオ（フィルターが2小節ごとに開く）とベースののばし
            tones = sorted(voice(c0(b), 64, 4)); ORD = ((0, 1, 2, 3, 1, 2, 3, 2), (0, 2, 1, 3, 2, 3, 1, 2))[i % 2]
            if not last:
                ARP[min(3, (i - 8) // 2)].bar(b, " ".join(f"{N(tones[ORD[k % 8]] + (12 if k >= 8 and ORD[k % 8] < 2 else 0))}:0.25{'!' if k % 4 == 0 else ''}" for k in range(16)))
                bass(b, "hold")
        if i >= 12 and not last:                           # 13小節め: ドラムが入ってだんだん細かく → のびる上の音がオクターブ上がって前奏へ
            TOP.bar(b, ("A4:4", "E4:4", "A4:2 C5:2", "E5:4")[i - 12])
            DB = (dict(k="X.......X.......", s=NO, h="x...x...x...x..."), dict(k="X.......X.......", s="........x.......", h="x.x.x.x.x.x.x.x."),
                  dict(k="X...X...X...X...", s="....x.......x.x.", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X...X...", s="x.x.x.x.xxxxXXXX", h=NO))[i - 12]
            drum(b, None, bar_=DB)
        if i == 13: RIS.bar(b, "D4:8")
        if last:                                           # v25: 最後の小節は、2拍めの終わりで伴奏の響きを全部止めて、歌の「こえ」だけが残る（逆回しのシンバルもなし）→ キメへ
            #   （残響が2拍のうちに消えるように、3拍めまで待たずに止める）
            vtrs(SKR, b, 64, "?:2 R:2"); SKL.bar(b, f"{N(low_root(c0(b), 36))}:2 R:2"); pad(b, 64, "?:2 R:2")
            BASS.bar(b, f"{N(low_root(c0(b), 28))}:2 R:2"); TOP.bar(b, "E5:2 R:2")
            ARP[3].bar(b, " ".join(f"{N(tones[ORD[k % 8]] + (12 if k >= 8 and ORD[k % 8] < 2 else 0))}:0.25{'!' if k % 4 == 0 else ''}" for k in range(8)) + " R:2")
            drum(b, None, bar_=dict(k="X...X...........", s="xxxxXXXX........", h=NO))
    elif n == "キメ":                                      # v27（人間の録音「新規録音_10」→ キメ11「11なんだけど、ドラムは、だん、ダダン」）:
        #   1拍め「ジャン」Am（のばす）→ 休み → 2拍めの裏「ジャ」E（短く、すぐミュート）→ 3拍め「ジャン！」Am（強く、のばして切る）→ 4拍めは休み。
        #   いちばん上の音が A・G#・A（録音の歌い方のとおり、真ん中だけ半音下がって戻る）。ドラム（キックとスネア）も同じ所で「だん、ダダン」
        T_ = [(0.0, 0.75, False, "!"), (2.5, 0.25, True, ""), (3.0, 0.625, True, "!")]   # v34: 最後の「ジャン！」は 8分と32分ぶんのばしてからミュート（3分の2ミュート）
        def kime_line(ns_, mute=True, only=None):
            out, t_ = [], 0.0
            for q_, ((st_, L_, mu_, ac_), n_) in enumerate(zip(T_, ns_)):
                if n_ is None or (only is not None and q_ not in only): continue
                if st_ > t_: out.append(f"R:{st_ - t_:g}")
                out.append(f"{n_}:{L_:g}{ac_}"); t_ = st_ + L_
                # v35（人間「ジャン、ジャカジャンになってる」）: ミュートの「チャッ」（x）が「カ」に聞こえていたので鳴らさない。音を離して響きを止めるだけにする
                if mu_ and mute: out.append("R:0.25"); t_ += 0.25
            out.append(f"R:{4 - t_:g}"); return " ".join(out)
        AmV, EV = ["A2", "E3", "A3", "C4", "E4", "A4"], ["E2", "B2", "E3", "G#3", "B3", "G#4"]
        for trs in (GKL, GKR, GKA):                       # 「ジャジャン」（3分の2ミュート）
            for k_, t_ in enumerate(trs): t_.bar(b, kime_line([AmV[k_], AmV[k_], AmV[k_]], only=(1, 2)))
        for trs in (GJL, GJR, GJA):                       # 最初の「ジャン」（半ミュート）
            for k_, t_ in enumerate(trs): t_.bar(b, kime_line([AmV[k_], AmV[k_], AmV[k_]], only=(0,)))   # v29（人間「am.am.am.でやってみて」）: 3つとも Am
        SV_ = [["A4", "C5", "E5", "A5"]] * 3
        for k_, t_ in enumerate(STK): t_.bar(b, kime_line([v_[k_] for v_ in SV_], mute=False, only=(1, 2)))
        for k_, t_ in enumerate(STJ): t_.bar(b, kime_line([v_[k_] for v_ in SV_], mute=False, only=(0,)))
        BASS.bar(b, kime_line(["A2", "A2", "A2"]))
        # v28（人間「フロアの重さを出して、バスドラの重さも」）: フロアタム（いちばん低いタム）を同じ所で強く。キックの下に 808 の低音を短く重ねる
        # v30（人間「これだ。もっと爆発する感じでもいい」）: 1つめと3つめの「ジャン」にクラッシュとインパクト（ドーン）を重ね、808 も長めに
        drum(b, None, bar_=dict(k="X.........X.X...", s="X.........x.X...", h=NO, t="D.........d.D..."))   # v32: シンバルなし（休みに響きが残るため）
        SUBK.bar(b, "A1:0.75! R:1.75 A1:0.25 R:0.25 A1:0.625! R:0.375")
        KTRG.bar(b, "C1:0.75! R:1.75 C1:0.5 C1:0.625! R:0.375")                       # 胸に来る「ドッ」（60〜100Hz の胴とアタック）をキックと同じ所に
    elif n == "前奏・バンド":                              # バンドが入る: リードのシンセのフック・キメ・歪みギター・アコギの8分・ベース
        leadg(b, M_H[i]); gtr(b, G8L[i % 4], G8R[i % 4]); acou(b, AG8[i % 3]); bass(b, "intro")
        stab(b, ("?:0.5! R:1 ?:0.25, R:0.75 ?:0.5 R:1", "?:0.5! R:1.5 ?:0.25, R:0.25 ?:0.5! R:1")[i % 2]); pad(b, 64, "?:4"); strings(b, 69, "?:4")
        drum(b, "band", fill="lin4" if i == 3 else ("lin8" if last else None), crash_=i in (0, 4), i=i)
        if i == 0: IMP.bar(b, "C2:4")
    elif n == "A1":                                        # A1: 前半はクリーンギターの分散和音とベースと8分のハイハットだけ。9小節めからアコギとエレピ
        clean(b, CARP[i % 4]); bass(b, "a1"); drum(b, "a1" if i < 8 else "a1b", fill="lin4" if i in (7, 15) else None, crash_=i == 8, i=i)
        if i >= 8: acou(b, AG8[(i + 1) % 3]); ep(b, "R:1 ?:0.5 R:1.5 ?:0.5 R:0.5" if "|" not in S.chords[b] else "R:1 ?:0.5 R:0.5|?:0.5 R:1.5")
        if i % 8 == 0: pad(b, 60, "?:4")
        if i == 15: SWL[0].bar(b, "R:2 E4:2")
    elif n in ("B1", "B2"):                                # B: オルガンの16分のカッティング → 後半はキメとストリングスが上がる。最後の小節は全部消えて無音（静けさは音の種類で）
        if last:
            REV.bar(b, "R:3 C4:1"); continue          # 3拍は完全に無音 → 最後の1拍だけ逆回しで吸いこむ
        gtr(b, GRING if i < 4 else G8L[i % 4], G8R[i % 4] if i >= 2 else None); bass(b, "pre", i); acou(b, AG8[i % 3] if i < 4 else AG16[i % 3], 8 if i < 4 else 16)
        organ(b, "R:0.25 ?:0.25, R:0.25 ?:0.25 R:0.25 ?:0.25, R:0.25 ?:0.25 R:0.25 ?:0.25, R:0.25 ?:0.25 R:0.25 ?:0.25, R:0.25 ?:0.25")
        piano(b, "push" if i >= 2 else "whole", 67)                       # v4: オルガンのかわりに、ピアノが和音で押す
        strings(b, 64 + 2 * i, "?:4")
        if i >= 4: stab(b, ("R:0.5 ?:0.25! R:0.75 ?:0.25 R:0.75 ?:0.25 R:0.75 ?:0.25 R:0.25", "?:0.25! R:0.75 ?:0.25 R:0.75 ?:0.25! R:0.25 ?:0.25 R:0.25 ?:0.5! R:0.5")[i % 2])
        drum(b, "pre" if n == "B1" else "pre2", fill="lin8" if i == L - 2 else None, crash_=i == 0, i=i)
        if i == L - 3: RIS.bar(b, "D4:8")
        if i == L - 2: swell(b, 64)
    elif kd == "chorus" and n in ("サビ1", "サビ2"):        # サビ: 1拍めで、しゃくって入る大きな和音・インパクト・クラッシュ。左は白玉、右は8分、アコギは16分
        two = n == "サビ2"
        if i % 4 == 0: scoop(b, "X-------x-----x-")
        else: scoop(b, ("x-----x-x-------", "x-------x---x-x-", "X-------x-------")[i % 4 - 1], False)
        gtr(b, GRING if i % 2 == 0 else G8L[i % 4], G8R[i % 4]); acou(b, AG16[i % 3], 16); bass(b, "cho2" if two else "cho")
        strings(b, 69 if not two else 72, "?:2|?:2"); pad(b, 64); piano(b, "push", 69)
        if i % 2 == 1: stab(b, "R:0.5 ?:0.25! R:1.25 ?:0.25 R:0.25 ?:0.5! R:1")
        if two and i >= 8: RIF[2].bar(b, ("E5:2 D5:1 C5:1", "B4:2 G4:2", "C5:1.5 B4:0.5 A4:2", "G#4:2 B4:2")[i % 4] if "|" not in S.chords[b] or i % 4 != 3 else "A4:2 G#4:2")
        drum(b, "cho" if not two or i < 8 else "cho2", fill=("lin8" if i == 15 else ("lin4" if i % 4 == 3 else None)), crash_=i % 4 == 0, i=i)
        if i % 8 == 0: IMP.bar(b, "C2:4")
        if i == 7: CYR.bar(b, "R:1 C4:3")
        if last: DIVE.bar(b, "R:2 C4:2")
    elif n == "ドロップ":                                  # ドロップ: リードのシンセがフックをのばして歌い、大きな和音がポンプで刻む。前半は半分の速さ → 9小節めから全員
        KEYM.bar(b, (KM + KM2)[i]) if i < 8 else leadg(b, M_D[i])          # v13: 前半8小節は鍵盤の旋律、9小節めからリードのギターが答える
        scoop(b, ("x.xx.x.xx.x.xx.x", "x.xx.x.xx.xx.x.x")[i % 2], i % 4 == 0)
        gtr(b, GHIT[i % 2], GHIT[i % 2] if i < 8 else G8R[i % 4]); bass(b, "drop" if i < 8 else "cho")
        stab(b, ("?:0.5! R:1 ?:0.25, R:0.75 ?:0.5 R:1", "?:0.5! R:1.5 ?:0.25, R:0.25 ?:0.5! R:1")[i % 2])
        drum(b, "half" if i < 8 else "cho", fill="lin8" if i in (7, 11) else None, crash_=i in (0, 8), i=i)
        if i == 0: IMP.bar(b, "C2:4")
        if i == 10: RIS.bar(b, "D4:8")
    elif n == "A2":                                        # A2: ライドのベル・アコギが最初から・ベースはスライドの旋律・オルガンが低く。後半はリフのギター（オクターブ）が歌の休みに
        clean(b, CARP[(i + 2) % 4]) if i < 8 else None
        acou(b, AG8[i % 3]); bass(b, "a2", i); drum(b, "a2", fill="lin4" if i in (7, 15) else None, crash_=i == 0, i=i)
        organ(b, "?:2|?:2", 60) if i % 2 == 0 else None
        if i >= 8 and i % 2 == 1:
            r = low_root(c0(b), 45); RIF[0].bar(b, f"R:2.5 {N(r + 7)}:0.5 {N(r + 12)}:0.5 {N(r + 10)}:0.5"); RIF[2].bar(b, f"R:2.5 {N(r + 19)}:0.5 {N(r + 24)}:0.5 {N(r + 22)}:0.5")
    elif n == "間奏ソロ":                                  # 間奏: リードのシンセとリフのギター（オクターブ）が掛け合う → 最後の2小節は一緒に
        KEYM.bar(b, KM2[i]) if i < 4 else leadg(b, M_S[i]); RIF[0].bar(b, RIFG[i]);   # v13: 頭の4小節は鍵盤の旋律
        RIF[2].bar(b, tr_(RIFG[i], 12) if RIFG[i] != "R:4" else "R:4")
        gtr(b, G8L[i % 4] if i >= 4 else GRING, G8R[i % 4]); bass(b, "solo"); pad(b, 64, "?:4")
        organ(b, "R:0.5 ?:0.5, R:0.5 ?:0.5 R:0.5 ?:0.5, R:0.5 ?:0.5" if i in (2, 3) else "R:4")
        drum(b, "solo", fill="lin8" if last else ("lin4" if i == 3 else None), crash_=i in (0, 4), i=i)
    elif n == "ユニゾン":                                  # 和音を消して、リフのギター（左右とオクターブ）・ベース・キックが16分でそろう。最後の2小節はキメ
        for t in RIF[:2]: t.bar(b, tr_(RIFU[i], 12))
        RIF[2].bar(b, tr_(RIFU[i], 24) if i >= 4 else "R:4"); BASS.bar(b, RIFU[i] if i < 6 else tr_(RIFU[i], 0))
        drum(b, None, bar_=dict(k=RIFK[i], s="....X.......X..." if i < 6 else ("....X.......X..." if i == 6 else "....x...x...X..."), h=NO,
                               c=("C" if i in (0, 4) else ".") + "." * 15 if i < 6 else ("C...C.....c.C..." if i == 6 else "............C...")))
        if i in (2, 3): leadg(b, ("R:2.5 E6:0.25 G6:0.25 A6:0.5! R:0.5", "R:4")[i - 2]); vtrs(PRS, b, 67, ("R:4", "R:2.5 ?:0.25! R:0.25 ?:0.5! R:0.5")[i - 2])   # 呼びかけはギター、答えはピアノ
        if i in (4, 5): leadg(b, ("R:2.5 A6:0.25 G6:0.25 D6:0.5! R:0.5", "R:4")[i - 4]); vtrs(PRS, b, 70, ("R:4", "R:2.5 ?:0.25! R:0.25 ?:0.5! R:0.5")[i - 4])
        if i == 7: RIS.bar(b, "R:1 D4:3")
    elif n == "ひとつの和音":                              # 1つの和音で8小節かけて息をためる: アコギ 8分 → 16分、ベースは1オクターブずつ上がる、スネアは 4分 → 8分 → 16分
        if last:                                           # 最後の小節: 1拍めにE7sus4、2拍めにE7 を全員で打って、あとは無音
            vtrs(STAB, b, 71, "?:1!|?:1! R:2")
            for st_ in (SL, SR): st_.bar(b, "D---D---........", shape_lo("Esus4"), shape_lo("E"), switch=4)
            BASS.bar(b, "E2:1! E2:1! R:2")
            drum(b, None, bar_=dict(k="X...X...........", s="X...X...........", h=NO, c="C...C...........")); continue
        acou(b, AG8[i % 3] if i < 4 else AG16[i % 3], 8 if i < 4 else 16); gtr(b, GRING if i < 2 else G8L[i % 4], None if i < 4 else G8R[i % 4])
        BASS.bar(b, ("F1:4", "F1:2 C2:2", "F2:1 F2:1 F2:1 F2:1", "F2:0.5 " * 7 + "F2:0.5", "A2:0.5 " * 4 + "C3:0.5 " * 4, "E3:0.5 " * 4 + "F3:0.5 " * 4, "F3:0.25 " * 16)[i].strip())
        strings(b, 60 + 3 * i, "?:4"); pad(b, 64, "?:4")
        if i >= 2: ep(b, " ".join(["?:0.5"] * 8) if i % 2 == 0 else "R:0.5 ?:0.5 " * 4)
        drum(b, None, bar_=[dict(k="X.......X.......", s="....X.......X...", h="x...x...x...x..."), dict(k="X.......X.......", s="....X.......X...", h="x...x...x...x..."),
                             dict(k="X...X...X...X...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X...X...", s="....X...x...X...", h="x.x.x.x.x.x.x.x."),
                             dict(k="X...X...X...X...", s="x...x...x...x...", h="x.x.x.x.x.x.x.x."), dict(k="X.X.X.X.X.X.X.X.", s="x.x.x.x.x.x.x.x.", h=NO),
                             dict(k="X.X.X.X.X.X.X.X.", s="xxxxxxxxxxxxXXXX", h=NO)][i], crash_=i in (0, 4), i=i)
        if i == 4: RIS.bar(b, "D4:12")
        if i == 6: swell(b, 64)
    elif n == "落ちサビ":                                  # 落ちサビ: ピアノとパッドとストリングスだけ（ドラムなし）。最後の小節で F#7sus4 → 逆回しとスネアのロールで転調へ
        piano(b, "ballad", 67); pad(b, 60, "?:4"); strings(b, 64, "?:4") if i >= 4 else None
        if last:
            REV.bar(b, "R:2 C4:2"); CYR.bar(b, "R:1 C4:3"); BASS.bar(b, "R:2 F#1:2/"); D.set(b, "................", "........xxxxXXXX", NO)
    elif n == "転調サビ":                                  # 転調したサビ（ロ短調）: いちばん強い。後半8小節はクラッシュで刻み、リフのギター（オクターブ上）が歌の休みに対旋律
        if i % 4 == 0: scoop(b, "X-------x-----x-")
        else: scoop(b, ("x-----x-x-------", "x-------x---x-x-", "X-------x-------")[i % 4 - 1], False)
        gtr(b, G8L[i % 4], G8R[i % 4]); acou(b, AG16[i % 3], 16); bass(b, "cho2"); strings(b, 72, "?:2|?:2"); pad(b, 64); piano(b, "push", 69)
        if i % 2 == 1: stab(b, "R:0.5 ?:0.25! R:1.25 ?:0.25 R:0.25 ?:0.5! R:1")
        if i in (3, 7, 11): RIF[2].bar(b, "R:2.5 " + " ".join(f"{N(x)}:0.5" for x in sorted(voice(c0(b), 76, 3))))
        drum(b, "top" if i >= 16 else ("cho" if i < 8 else "cho2"), fill=("lin8" if i in (7, 15, 22) else ("lin4" if i % 4 == 3 else None)), crash_=i % 4 == 0, i=i)
        if i in (0, 8, 16): IMP.bar(b, "C2:4")
        if i == 23: gtr(b, GRING, GRING); vtrs(STAB, b, 71, "?:1! R:3"); DIVE.bar(b, "R:1 C4:3")
    elif n == "終わり":                                    # 終わり: ここで1回だけの旋律。アコギとピアノとベースと軽いドラム → エレピとストリングス → パッドだけで消える
        if i < 4: acou(b, AG8[i % 3]); piano(b, "whole", 67); bass(b, "hold"); drum(b, "light", i=i)
        elif i < 8: ep(b, "R:0.5 ?:0.5 R:1 ?:0.5 R:0.5 ?:0.75 R:0.25"); strings(b, 64, "?:4"); piano(b, "end", 67) if i == 7 else None
        pad(b, 62, "?:4")
        if i == 8: clean(b, "0-1-2-3-4-3-2-1-")
        if i == 11: vtrs(STAB, b, 71, "?:1, R:3")
for _st in (SL, SR, SCg, SA): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 6.0
S.desc = ("仮: 楽譜の写真の編成（鍵盤・ギター4本・5弦ベース・ドラム、176・イ短調）を土台に、旋律・和音・歌詞・展開を一から書いた歌もの。歌：重音テト（クリア）。"
          "終電のあとのタクシー。街の灯を魚の群れに、言えなかった言葉を小石にたとえる。和音を消したユニゾン、1つの和音でためる場面、落ちサビ、ロ短調へ転調した最後のサビ。プラックなし。v9: 静かなサビで始まり、だんだん盛り上がって前奏へ。")
finish(S, LY, V, 0, flat=True)
post(_sys.argv[1], S, VOCAL, "clear", gains={"はじまりのサビ": 2.5, "キメ": 1.75, "前奏・バンド": 1.45, "A1": 1.12, "B1": 1.4, "サビ1": 1.38, "ドロップ": 1.3, "A2": 1.08, "B2": 1.25,
     "サビ2": 1.38, "間奏ソロ": 1.4, "ユニゾン": 1.3, "ひとつの和音": 1.3, "落ちサビ": 2.0, "転調サビ": 1.25, "終わり": 2.0}, swing=0.0, feel="tight", human=0.3)
# ---- 調声（この曲用）: A は話すように裏の音を弱く。サビは言いよどむ連打を弱く→跳ぶ音をしゃくって強く。落ちサビはやわらかく。転調は全部を一段強く ----
from vt3x_lib import load, save, remark
def tune(x):
    mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]; sc = x["scene"]
    up = x["prev"] is not None and x["midi"] > x["prev"]; rep = x["prev"] is not None and x["midi"] == x["prev"]
    # v12（人間「もうちょい歌を、歌って感じで歌って」）: 8分をみんな「?」（弱く）にしていたので話し声に近かった。弱くするのはやめて、
    #   のばす音はビブラート、上がる音はしゃくり、句の頭は少し強く。音と音はつなげて歌う（legato）
    if k == "verse" or sc in ("B1", "B2"):
        if x["head"]: mk += "!/"                               # v17: 句の頭は下からすくって入る
        if L_ >= 1: mk += "~"
        if up and x["midi"] >= x["prev"] + 3: mk += "/"
    elif sc in ("落ちサビ", "はじまりのサビ"):
        if L_ >= 1: mk += "~"
        if up and x["midi"] >= x["prev"] + 3: mk += "/"
    elif k == "chorus":
        if up and x["midi"] >= x["prev"] + 3: mk += "!/"     # 跳んだ音はしゃくって強く
        elif x["head"]: mk += "!"
        if L_ >= 1: mk += "~"
    elif k == "outro":
        if x["tail"] and L_ >= 1: mk += "~"
    return mk
remark(_sys.argv[1], S, tune)
js = load(_sys.argv[1]); base = {"はじまりのサビ": -0.2, "A1": -0.18, "A2": -0.14, "B1": -0.08, "B2": -0.05, "サビ1": 0.08, "サビ2": 0.1, "落ちサビ": -0.22, "転調サビ": 0.16, "終わり": -0.2}; dyn = []
for n_, b0, L_, k_ in S.scenes:
    if n_ not in base: continue
    for q in range(0, L_, 2):
        st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * 0.1
        dyn += [[st, base[n_] + lift - 0.04], [st + 3, base[n_] + lift + 0.04], [st + 7.5, base[n_] + lift]]
js["vocals"][0]["dynamics"] = dyn
# v2: 「natural」の自動の山と谷は、場面で決めた強さとぶつかる（ひとつの和音の途中で -7dB 下がった）ので外す。強弱は場面ごとに書いた音と human で作る
js["dynamics"] = False
# v3: 声の芯（声の明るさ・まぜるやわらかい声・EQ・子音・しゃくりの深さ）は、人間が「めちゃくちゃ好き」と言った眠れない辞書（u15-02 v4vo）の調声を出発点にする。
#   この曲の印（話すように弱く・言いよどむ連打・跳ぶ音のしゃくり）と場面ごとの強さは上で書いたまま（落ちサビだけで試して PQ 6.62 → 6.86）
_nj = load("/mnt/user-data/outputs/vbq/u15-02-0302a-v4vo.json")["vocals"][0]
for _k, _v in _nj.items():
    if _k not in ("notes", "dynamics", "vibratoMap"): js["vocals"][0][_k] = _v
js["vocals"][0].update({"legato": 0.0, "vibMinSec": 0.45, "vibStart": 0.3, "consonant": 2.2,
                        "auto": 0.9, "humanPitch": 0.85, "glideFloor": 0.07, "vibrato": 40})
# v17（人間「音程とかも歌にして」）: 音程の動きを人の歌に近づける。auto（動く前の準備・出だしのずれ・句の終わりで力が抜ける）0.55 → 0.9、
#   humanPitch（音が変わったあと少し行きすぎて戻る・音の中のゆれ）0.5 → 0.85、glideFloor（短い音でも音程の移りに 0.07 秒かける）、ビブラート 34 → 40 セント
# v14（人間「何歌ってるか全くわからない」）: v12 で入れた legato 0.55 は、176 の速さでは子音がつぶれて言葉がにじむので 0 にもどす。子音を強く（1.85 → 2.2）
# v2 ミックスダウン（v1 のサビ1を測った）: ベース -16.1・ドラム -25.1・ギターの壁 -29.3・パッド -24.7 → ベースがドラムより +9.1dB 大きい（目安 -3〜0）
#   → ベース -5dB、キックとスネアを上げる（0.85→1.2・0.95→1.35）
js["drumMix"]["kick"]["level"] = 1.2; js["drumMix"]["snare"]["level"] = 1.35
# v4: サビ（16小節）だけを書き出して比べた: 歌 そのまま 6.68 ／ -3dB 7.06 ／ +2dB 6.59 → 歌は -3dB（人間「伴奏に対して声を大きくしすぎない」とも合う）
js["vocalLevel"] = round(js.get("vocalLevel", 0.6) * 10 ** (-2 / 20), 4)   # v14: 歌が聞き取れないので -6dB → -2dB にもどす（点数より言葉が先）       # v5: さらに -2dB（サビで 7.22 → 7.37）、v7: もう -1dB（全体 7.45 → 7.5 をこえるため。歌は伴奏の上にまだはっきり出ている）
# v5: 歌の帯域（2.4kHz あたり）を、左右のギター・アコギ・ピアノ・パッド・キメで少しあける（-4dB）。サビで 7.17 → 7.22
for p_ in js["parts"]:
    if p_["role"].startswith(("Lギター", "Rギター", "アコギ", "ピアノ", "きらめくパッド", "シンセのキメ", "16分のアルペジオ", "遠のくシンセ", "リフのギター", "クリーンギター")):
        p_.setdefault("fx", []).append({"type": "eq", "low": 0, "mid": -5, "midHz": 2400, "high": 0})   # v14: 言葉の聞こえる帯域を、歌のうしろの音で広くあける
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
for st in (SL, SR, SCg, SA): st.velocity(js)
# ---- ミックスダウン（dB）: 1回めは v1 で決めた出発点。書き出したら場面ごと・パートごとに測って直す ----
MIXDB = {"Lギター": -10, "Rギター": -10, "リフのギター": -6, "リードのギター": -4, "パッド": -2, "大きな和音": -2, "キメ": -2, "指弾き": -4, "ハイハット": -6, "シンバル": -6,
         "クリーンギター": 4, "アルペジオ": 0, "遠のくシンセ": 0, "アコギ": 4, "ストリングス": -1, "オルガン": -3, "エレピ": 0}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
save(_sys.argv[1], js)
