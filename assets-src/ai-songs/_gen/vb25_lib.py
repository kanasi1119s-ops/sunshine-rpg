import random as _random
# ボカロ曲インスト25曲（作り直し・vb25）の部品（2026-10-25）。
# 表は docs/sound/vp25b-plan.md、依頼文は docs/sound/vocaloid-inst-prompt.md、学んだ型は docs/sound/vocaloid-study.md。
# vp25_lib（場面・度数・ドラムの型）を土台に、ボカロ曲のための部品を足す:
#   ・歌の役のシンセ（声のように聞こえるリード）と、1オクターブ下の重ね（くじらさんの方法）
#   ・歌のような音程の動き（跳躍だけのしゃくり、長い音の後半だけの浅いビブラート）
#   ・ボカロのドラムの型（16分の4つ打ちロック・ハーフ・ジャージークラブ・ドラムンベース・トラップ・ディスコ・8ビート）
#   ・止め（全員休み）・1拍の完全な無音・最後のサビ前の「こもり」（ローパスの写しへの入れかえ）
from vp25_lib import *
from vp25_lib import put_fill as _vp25_put_fill
from lm25_lib import midi, nm, shift_oct, tok_beats

VGROOVE = {
    # 名前: (キック, スネア, ハイハット)  16分×16
    "vrock": ("X...X...X...X...", "....X.......X...", "XxxxXxxxXxxxXxxx"),       # 16分の4つ打ちロック（wowaka 型）
    "vrock2": ("X.x.X...X.x.X...", "....X..o....X..o", "X.x.X.x.X.x.X.x."),      # 8ビート寄りの疾走
    "beat8": ("X.....x.X.......", "....X.......X...", "X.x.X.x.X.x.X.x."),
    "punk": ("X.X.....X.X.....", "....X.......X...", "X.x.X.x.X.x.X.x."),       # ポップパンクの2ビート寄り
    "half": ("X.........X.....", "........X.......", "X.x.X.x.X.x.X.x."),      # Half feel
    "halfdrive": ("X.....X...X.....", "........X.......", "XxxxXxxxXxxxXxxx"),
    "four": ("X...X...X...X...", "....X.......X...", "..O...O...O...O."),       # 4つ打ち（裏で開く）
    "four16": ("X...X...X...X...", "....X.......X...", "xxOxxxOxxxOxxxOx"),
    "disco": ("X...X...X...X...", "....X.......X...", "x.O.x.O.x.O.x.O."),
    "jersey": ("X..X..X.X..X..X.", "....X.......X...", "x.x.x.x.x.x.x.x."),    # ジャージークラブ（キックの3つ割り）
    "dnb": ("X.........X.....", "....X.......X...", "x.x.x.x.x.x.x.x."),       # ドラムンベース（倍のノリ）
    "trap": ("X.......X.X.....", "........X.......", "xxxxxxxxxxxxXxXx"),      # トラップ（ハットの細かい連打）
    "boombap": ("X.....x...X..x..", "....X.......X...", "x.x.x.x.x.x.x.x."),
    "shuffle": ("X.....X...X.....", "....X.......X...", "x..x..x.x..x..x."),
    "twostep": ("X.......x.x.....", "....X.......X...", "x.xox.x.x.xox.x."),
    # 2026-10-25 人間「ドラム、ギターはブンブンサテライツにしよう」→ ビッグビート（ブレイクビーツを太く鳴らすロック）の型
    "bigbeat": ("X.....X.X.......", "....X.......X...", "x.O.x.x.x.O.x.x."),
    "break1": ("X.........X.X...", "....X..x.x..X...", "x.x.x.x.x.x.x.xO"),
    "break2": ("X.X.......X.....", "....X......xX..x", "x.xOx.x.x.xOx.x."),
    "none": ("................", "................", "................"),
}


def vgroove(D, b, name, ghosts=0.3, seed=0, k=None, s=None, h=None, vary=True):
    gk, gs, gh = VGROOVE[name]
    put_groove(D, b, (k or gk, s or gs, h or gh), ghosts=ghosts, seed=seed, hat_vary=vary)


def halt(D, b, beats_on=0, total_beats=4, n=16):
    """止め: 頭の beats_on 拍だけ叩いて、あとは全員休む（ドラム側）"""
    on = int(beats_on * n / total_beats)
    D.K[b] = ("X" + "." * (on - 1) if on else "") + "." * (n - on)
    D.S[b] = ("X" + "." * (on - 1) if on else "") + "." * (n - on)
    D.H[b] = "." * n


class Silence:
    """1拍の完全な無音や止めを記録して、全パートの音をその拍から消す（write の前に apply）"""
    def __init__(self, song):
        self.song = song; self.spans = []
        song._silences = getattr(song, "_silences", []) + [self]   # pro_drums が止め・無音の小節をよけるため

    def add(self, b, from_beat, to_beat):
        B = self.song.beats
        self.spans.append((b * B + from_beat, b * B + to_beat))

    def apply(self):
        for t in self.song.tracks:
            keep = []
            for st, L, x in t.ev:
                en = st + L
                cut = None
                for a, z in self.spans:
                    if st < z - 1e-6 and en > a + 1e-6:
                        cut = (a, z); break
                if cut is None: keep.append((st, L, x)); continue
                a, z = cut
                # 2026-10-26 人間「不自然に曲の音が小さくなるところがあったりして気になる」: 止めの所で、鳴っている音までぷつっと切ると
                #   急に音が消えたように聞こえる。止めの前から鳴っている音は、止めの終わりまで自然に鳴らす（新しい音を入れないだけにする）。
                #   太鼓は下で止める（バンドが「ジャン」と止めて、和音の響きが残る形）
                if st < a - 1e-6: keep.append((st, min(en, z) - st, x))
                # 無音の中で始まる音は消す
            t.ev = keep
        D = self.song.drums
        if D:
            n = D.n; B = self.song.beats
            for a, z in self.spans:
                b = int(a // B)
                i0 = int(round((a - b * B) * n / B)); i1 = int(round((z - b * B) * n / B))
                for arr in (D.K, D.S, D.H):
                    row = list(arr[b]);
                    for i in range(i0, min(i1, n)): row[i] = "."
                    arr[b] = "".join(row)
                for tr_ in (D.T, D.C):
                    tr_.ev = [(st, L, x) if not (a - 1e-6 <= st < z - 1e-6) else (st, L, "R:" + str(L)) for st, L, x in tr_.ev]
                    tr_.ev = [e for e in tr_.ev if not e[2].startswith("R:")]


# ---------------- 歌の役のシンセ ----------------
def voice_lead_spec(vol=0.21, pan=0.0, delay=0.75, bright=0.0, patch="picoLeadRound"):
    """歌の役（2026-10-25 人間「リードをもう少しクリアのがいい」「この感じいい」→ 25曲もこれで）: クリアなポップのリード（popLeadClear）。
    うねり・歪み・下の重ねなし。EQ は 3kHz を少しだけ。ピンポンディレイ 10%・プレート 14%、ビブラートは浅く音の後半だけ"""
    fx = [{"type": "filter", "kind": "highpass", "freq": 170, "q": 0.7},
          {"type": "eq", "low": 0, "mid": 1.0 + bright, "midHz": 3000, "high": 0},
          {"type": "pingpong", "beats": delay, "mix": 0.16, "feedback": 0.3},
          {"type": "plate", "mix": 0.18}]
    return P(patch=patch, volume=vol, pan=pan, phrase=8, reverb=0.14, noRestrike=True, mono=True, gainDb=3, fx=fx,
             vibrato={"rate": 5.5, "depth": 14, "delay": 0.5}, autoScoop=False, breath=True)


def voice_low_spec(vol=0.21, patch="picoLeadRound"):
    """1オクターブ下の重ね（ローパス 2kHz、−9dB 相当）"""
    fx = [{"type": "filter", "kind": "highpass", "freq": 120, "q": 0.7},
          {"type": "filter", "kind": "lowpass", "freq": 2000, "q": 0.7},
          {"type": "plate", "mix": 0.12}]
    return P(patch=patch, volume=round(vol * 0.36, 3), pan=0.0, phrase=8, reverb=0.12, noRestrike=True, mono=True, gainDb=0, fx=fx, autoScoop=False)


_TOK = re.compile(r"^([A-G][#b]?-?\d)(:)([0-9.]+)(.*)$")


def sing(s):
    """歌のような音程の動きを付ける: 長二度より大きく上へ跳ぶ音には短いしゃくり（/@0.06）、
    1.5拍以上の音にはビブラート（~。パートの vibrato の delay で後半だけ揺れる）"""
    out, prev = [], None
    for x in s.split():
        m = _TOK.match(x)
        if not m: out.append(x); continue
        n, _, L, mk = m.groups()
        p = midi(n); Lf = float(L)
        if prev is not None and p - prev >= 4 and Lf >= 0.5 and "/" not in mk: mk += "/@0.06"
        if Lf >= 1.5 and "~" not in mk: mk += "~"
        out.append(f"{n}:{L}{mk}"); prev = p
    return " ".join(out)


def plain(s):
    """記号を外す（重ねのパート用）"""
    out = []
    for x in s.split():
        m = _TOK.match(x)
        if not m: out.append(x); continue
        n, _, L, mk = m.groups()
        out.append(f"{n}:{L}")
    return " ".join(out)


class _NoTrack:
    """重ねなしのときの空のパート（台本が V.low に書いても鳴らない）"""
    spec = {}; ev = []
    def bar(self, *a, **k): return 0
    def at(self, *a, **k): return 0


class Voice:
    """歌の役（本体＋1オクターブ下の重ね）。v.bar(b, 音の並び) で両方に置く。lo=False で重ねなし"""
    def __init__(self, song, vol=0.21, delay=0.75, bright=0.0, patch="picoLeadRound", low=False):
        self.main = song.track("歌の役（声のシンセ）", "lead", **voice_lead_spec(vol, 0.0, delay, bright, patch))
        # 重ねのパートはいつも作る（台本が V.low に直接書く「こもった歌」に使う）。low=False のときは、歌の役を写して重ねない
        self.double = low
        # 2026-10-26 人間「どの曲もリードの音が同じなのが気になる」→ 曲ごとに歌の役の音色を変えた（生楽器も使う）。
        #   生楽器（笛・弦・金管・サックスなど）は1オクターブ下が出ないので、下の重ねはやわらかいシンセにする
        lowp = patch if patch.startswith(("pico", "pop", "voice", "modern", "bright", "surge", "chip")) else "modernPad"
        self.low = song.track("歌の役（こもった写し）", "pad", **voice_low_spec(vol, lowp))

    def bar(self, b, s, off=0.0, low=True):
        # 2026-10-26 人間（03）「後半のテトの低い声に合わせてるリードの音がデカくて歪みが強いため、声が聞こえにくい」:
        #   歌の版では、歌が低い（真ん中の音が E4 より下の）小節は、歌の下のリードを鳴らさない（低い声はリードに埋もれやすい）
        if _os.environ.get("VB_VOCAL") == "1":
            ps = [midi(t.split(":")[0].rstrip("~/\\!,")) for t in s.split() if t and t[0] in "ABCDEFG"]
            if ps and sorted(ps)[len(ps) // 2] < 64:
                if low and self.double: self.low.bar(b, shift_oct(plain(s), -1), off)
                return
        self.main.bar(b, sing(s), off)
        if low and self.double: self.low.bar(b, shift_oct(plain(s), -1), off)

    def at(self, beat, s, low=True):
        self.main.at(beat, sing(s))
        if low and self.double: self.low.at(beat, shift_oct(plain(s), -1))


def melody(S, K, bars, lines, oct=4):
    """度数の行（1小節1つ）を、bars の小節に置くための音名の並びにする"""
    return [K.mel(l, oct=oct) for l in lines]


# ---------------- 伴奏の部品 ----------------
def piano_arp16(ch, lo="C4", hi="C6", pat=(0, 1, 2, 3, 2, 1, 2, 3)):
    """右手の16分の分散和音（1小節＝16音）"""
    t = tones(ch, lo, hi)
    seq = [t[pat[i % len(pat)] % len(t)] for i in range(16)]
    return " ".join(f"{nm(m)}:0.25" for m in seq)


def piano_left8(ch, lo="C2"):
    r = low(ch, lo)
    return " ".join(f"{nm(r if i % 2 == 0 else r + 12)}:0.5" for i in range(8))


def kick_bass(S, b, style="oct8", lo="E1"):
    return bass_line(S, b, style, lo=lo)


def vtag(S):
    """書き出しの名前（vb25-NN-slug）と、ドラムの音源（crocell-punch を含む）"""
    pass


def playable(S):
    """人間が叩ける打ち込みにする（2026-10-25 人間「テンポは速いけど、打ち込みの数も多い必要はない。人間が絶対叩けない打ち込みが多すぎるのも違う」）。
    ・16分のハイハットは、16分の速さが 1秒に 10 打を超える（テンポ 150 より上）と片手では刻めないので、8分にする（強い打ちは残す）
    ・キックの16分の連打（となりどうし）は、テンポ 150 より上では後ろを消す（1つの足で踏めない）
    ・スネア・タムは両手なので16分のフィルはよいが、32分（0.125 拍）の連打は消す（テンポ 120 より上）
    S.allow_fast（場面の名前の集合）に入れた場面だけは、そのまま（トラップのハットの細かい連打など、打ち込みの音楽として作る所）"""
    D = S.drums
    if D is None: return 0
    n = D.n; B = S.beats; changed = 0
    allow = getattr(S, "allow_fast", set())
    tmap = {e["bar"] - 1: e["bpm"] for e in S.tempo}
    bpm = S.bpm
    for b in range(S.nb):
        if b in tmap: bpm = tmap[b]
        name = S.scene_of(b)[0]
        if name in allow: continue
        rate = bpm / 60 * (n / B)          # 1秒の16分の数
        if rate > 10:
            h = list(D.H[b])
            for i in range(1, n, 2):
                if h[i] != "." and h[i] != "O": h[i] = "."; changed += 1
                elif h[i] == "O" and h[i - 1] == ".": h[i - 1] = "O"; h[i] = "."; changed += 1
            D.H[b] = "".join(h)
            k = list(D.K[b])
            for i in range(1, n):
                if k[i] != "." and k[i - 1] != ".": k[i] = "."; changed += 1
            D.K[b] = "".join(k)
    if bpm > 120:
        for tr_ in (D.T,):
            tr_.ev = [e for e in tr_.ev if e[1] > 0.13]
    if changed: print(f"  人間が叩ける打ち込みにした: {changed}打を減らした")
    return changed


# 2026-10-25 人間「電子音をもっと現代的に。ボカロっぽいシンセじゃない」→ 作曲ソフトに現代的なシンセ10種を足した（docs/sound/modern-synth-study.md）。
# 書き出しのときに、古いシンセの音色を新しいものへ置きかえる（台本の中の名前はそのままでよい）。チップチューンの音はそのまま（わざとの懐かしい音）
MODERN = {"squareLead": "modernLead", "sawLead": "brightLead", "supersawPad": "modernSupersaw", "pluckSynth": "modernPluck",
          "warmPad": "modernPad", "synthBass1": "modernBass", "synthBass2": "modernBass", "polysynth": "fbChord"}


def modernize(S):
    n = 0
    for t in S.tracks:
        p = t.spec.get("patch")
        if p in MODERN and not getattr(S, "keep_old_synth", False):
            t.spec["patch"] = MODERN[p]; n += 1
    if n: print(f"  現代的なシンセに置きかえた: {n}パート")


def muffle(S, tracks, bars, freq=800):
    """最後のサビの前の「こもり」: tracks の、bars の間の音を、ローパスを掛けた写しのパートへ移す（写しは1つの楽器に1つ作る）"""
    bars = set(bars); B = S.beats
    for t in tracks:
        cp = S.track(t.role + "（こもり）", t.inst, **dict(t.spec))
        fx = [f for f in cp.spec.get("fx", []) if f.get("kind") != "lowpass"]
        cp.spec["fx"] = [{"type": "filter", "kind": "lowpass", "freq": freq, "q": 0.9}] + fx
        keep = []
        for e in t.ev:
            if int(e[0] // B) in bars: cp.ev.append(e)
            else: keep.append(e)
        t.ev = keep
    return S


def ride(D, b, pattern="x.x.x.x.", note="D2"):
    """ライド（8分の型。x=ふつう・X=強く・B=ベル）。シンバルのパートに書く"""
    step = D.song.beats / len(pattern)
    for i, c in enumerate(pattern):
        if c == ".": continue
        nn = "F2" if c == "B" else note
        D.C.at(b * D.song.beats + i * step, f"{nn}:{step:g}" + ("!" if c in "XB" else ""))


SEASON = {"蝉": "C4", "夕方の蝉": "C#4", "鈴虫": "D4", "コオロギ": "D#4", "雨": "E4", "風鈴": "F4", "小鳥": "F#4", "波": "G4",
          "雪の鈴": "G#4", "秋風": "A4", "そよ風": "A#4", "手拍子": "B4", "カウベル": "C5", "指パッチン": "C#5", "花火": "D5"}


def season(S, bar, kind, beats=16, vol=0.09, pan=0.0, every=None):
    """季節の音（作曲ソフトの seasonFx。2026-10-25 人間「季節を感じれる様な音も欲しい」）。
    bar 小節目から beats 拍ぶん。every を書くと、その拍ごとに鳴らし直す（長い雨や虫の声をつなぐ）"""
    key = f"season-{kind}"
    t = getattr(S, "_season", {}).get(key)
    if t is None:
        t = S.track(f"季節の音（{kind}）", "pad", patch="seasonFx", volume=vol, pan=pan, reverb=0.15, modulate=False)
        S.__dict__.setdefault("_season", {})[key] = t
    st = bar * S.beats; step = every or beats; k = 0
    while k < beats - 1e-6:
        L = min(step, beats - k); t.at(st + k, f"{SEASON[kind]}:{L:g}"); k += L
    return t


def depth(S):
    """深み・スケール・頭の中を支配する感じ（2026-10-25 人間「音に深みとスケール、頭の中を支配する感じが欲しい」）。
    ・左右いっぱいの深いパッド（低めの和音をのばす。小さく）を、止め・ブレイク以外の全場面に
    ・サビ（chorus）では高いきらめき（C6〜C7 のベル。2小節に1回）
    ・空間はホールを薄く（--space hall --space-wet 0.15。曲に空間の指定があればそちら）"""
    if getattr(S, "no_depth", False): return
    PADD = [S.track(f"深いパッド{i + 1}", "pad", patch="modernPad", volume=0.04, pan=[-0.75, 0.75][i], reverb=0.5) for i in range(2)]
    SPK = S.track("高いきらめき", "bell", patch="popBell", volume=0.045, pan=0.5, reverb=0.6)
    for b in range(S.nb):
        n, i, L, k = S.scene_of(b)
        if k in ("break",): continue
        ch = S.chords[b].split("|")[0]
        w = voice(ch, 55, 2, spread=True)
        for j in range(2): PADD[j].bar(b, f"{nm(w[j])}:{S.beats}")
        if k in ("chorus", "drop") and i % 2 == 1:
            t = tones(ch, "C6", "C7")[:S.beats]
            SPK.bar(b, " ".join(f"{nm(x)}:1" for x in t))
    if "--space" not in S.flags: S.flags += " --space hall --space-wet 0.15"



def kick_vary(S):
    """2026-10-26 人間「ずったん！ずったん！っていう感じのツービートぽいのドラムパターン多いけど、音数を増やしすぎずもう少し工夫できないかな。
    単調でちょっと…バスドラのパターンをちょっと変えると…」:
    いちばん多かったのは、4つ打ち（X...X...X...X...）と、その8分の足し（X.X.X...X.X.X...）にスネアの 2・4拍が乗った「ずったん」の続き。
    同じキックの形が続く所で、キックの置き場所だけを変える（音の数は同じか少なく。2・4拍のスネアとはなるべく重ねない＝スネアが抜けて聞こえる）。
    4小節を1つの句として「元の形 → 変えた形 → 元の形 → 句の終わりの形」（1・3小節目は元のまま＝単調のよさを残す）。8小節ごとに別の形を選ぶ。
    曲ごとに選ぶ形を変える。エレクトロのキット（踊る4つ打ちが芯の曲）は、サビの4つ打ちには手をつけない"""
    if getattr(S, "_pro", False): return   # プロの演奏のフレーズを当てはめた曲は、自動の遊びを重ねない
    if getattr(S, "no_spice", False): return
    D = getattr(S, "drums", None)
    if D is None or D.n != 16: return
    FOUR = ["X.....X.X.....x.", "X..x....X.x.....", "X.......X.x..x..", "X.x.....X.....x.", "X..x..x.X.......", "X.......X..x..x.",
            "X.....x...x.....", "X.x...x.X.......", "X......xX.....x.", "X..x....X...x..."]
    SIX = ["X.x...x.X.x.....", "X.x.....X.x..x..", "X..x..x.X.x.....", "X.x.....X.x...x.", "X.x...x...x..x..", "X..x....X.x...x."]
    TWO = ["X.........x.....", "X......x........", "X.........x.x...", "X..x......x.....", "X.....x.........", "X.......x..x....", "X..x....x.......", "X......x...x...."]
    THREE = ["X.....x.x.......", "X..x....x.......", "X.......x.x.....", "X......x..x.....", "X.x.......x.....", "X.......x....x..", "X..x......x..x..", "X.....x...x....."]
    rng = _random.Random(int(S.no) * 31 + 11)
    hits = lambda g: {j for j, c in enumerate(g) if c in "Xx"}
    run, prev, n, choice = 0, None, 0, {}
    for b in range(S.nb):
        g = D.K[b]; hk = hits(g)
        try: name, i, L, kind = S.scene_of(b)
        except Exception: run, prev = 0, None; continue
        if hk == {0, 4, 8, 12}: fam = "four"
        elif hk == {0, 2, 4, 8, 10, 12}: fam = "six"
        elif 0 in hk and 8 in hk and 2 <= len(hk) <= 3 and hk <= {0, 2, 6, 8, 10, 14}: fam = "two"
        else: fam = None
        if fam is None or kind in ("break", "intro", "outro") or i == L - 1 or (fam == "four" and four_floor_ok(S)) or name in getattr(S, "plain_scenes", ()):   # 2026-10-26「その曲に合ったドラム」: 踊る4つ打ちはくずさない
            run, prev = 0, None; continue
        key = (g.upper(), "".join("x" if c in "Xx" else "." for c in D.S[b]))
        run = run + 1 if key == prev else 0
        prev = key
        pos = run % 4
        if pos in (0, 2): continue
        calm = kind in ("verse", "bridge")
        pool = {"four": FOUR, "six": SIX, "two": TWO if calm else TWO + THREE}[fam]
        ck = (name, fam, run // 8, pos)
        if ck not in choice: choice[ck] = rng.randrange(len(pool))
        sn = hits(D.S[b]) - {0}
        for t in range(len(pool)):
            cand = pool[(choice[ck] + t) % len(pool)]
            hc = hits(cand)
            if hc & sn or len(hc) > len(hk) + (1 if fam == "two" else 0): continue
            k2 = list(cand)
            if g[0] == "x": k2[0] = "x"
            D.K[b] = "".join(k2); n += 1
            break
    if n: print(f"  キックの置き場所を変えた: {n}小節")

def spice(S):
    """2026-10-26 人間「ドラム全体的にもう少し遊びと言うかアクセントあってもいいかも。単調な部分が多すぎる。単調の方がいい部分もあるけどね」:
    同じ形の小節が続く所だけ、続いた数に合わせて少しずつ遊びを足す（1小節目はそのまま＝単調のよさを残す）。
    Aメロ（verse）・静かな所（break・bridge・outro）は控えめ（4小節に1回の開いたハイハットだけ）。サビ・間奏・ソロ・Bメロは、
    キックの食い（4拍目の裏）・裏拍のハイハットのアクセント・スネアのゴースト・2拍の短いフィルを、ずらしながら入れる"""
    if getattr(S, "_pro", False): return   # プロの演奏のフレーズを当てはめた曲は、自動の遊びを重ねない
    if getattr(S, "no_spice", False): return   # 曲の台本の側で叩き方を細かく変えている曲（24 のジャズのドラムなど）は足さない
    D = getattr(S, "drums", None)
    if D is None or D.n != 16: return
    rng = _random.Random(int(S.no) * 7 + 3); n = 0; run = 0
    for b in range(1, S.nb):
        sk = lambda g: "".join(c if c in "XO" else "." for c in g)   # 強い打ちだけの骨組み（ゴーストの散らし方のちがいは同じとみなす）
        same = sk(D.K[b]) == sk(D.K[b - 1]) and sk(D.S[b]) == sk(D.S[b - 1]) and (D.K[b] + D.S[b]).strip(".") != "" \
            and D.H[b].strip(".") != "" and b - 1 >= 0
        run = run + 1 if same else 0
        if not same: continue
        try: name, i, L, kind = S.scene_of(b)
        except Exception: continue
        if name in getattr(S, "plain_scenes", ()): continue   # 台本で「ふつうのまま」と決めた場面には遊びを足さない
        k, sn, h = list(D.K[b]), list(D.S[b]), list(D.H[b])
        calm = kind in ("verse", "break", "bridge", "outro", "intro")
        if run % 4 == 3 and h[14] in "xX" and k[14] == ".": h[14] = "o"; n += 1                      # 4小節目の終わりに開いたハイハット
        if not calm:
            if run % 2 == 1 and k[14] == "." and sn[14] == "." and k[12] == ".": k[14] = "x"; n += 1     # 4拍目の裏で次の小節へ食う
            if run % 4 == 2:
                for q in (2, 6, 10, 14):
                    if h[q] == "x": h[q] = "X"                                                       # 裏拍のアクセントで前へ押す
                if sn[7] == "." and k[7] == ".": sn[7] = "x"; n += 1                                    # スネアのゴースト
            if run % 8 == 7 and i != L - 1:
                fill = rng.choice(["..x.xXxX", "x.x.X.X.", ".xx.XxXX"])                               # 小さな2拍のフィル（3拍目〜）
                for q, c in enumerate(fill):
                    if c != ".": sn[8 + q] = c; h[8 + q] = "." if c in "Xx" else h[8 + q]
                n += 1
        D.K[b], D.S[b], D.H[b] = "".join(k), "".join(sn), "".join(h)
    if n: print(f"  ドラムに遊びを足した: {n}か所")


# 2026-10-26 人間「フィルもただ回すだけの単調なフィルじゃなくて、アクセントになるようなカッコいいフィルにして欲しい」:
#   台本の put_fill（small・snare16・tomdown・tomtrip）を、アクセント（キックと同時に打つ強い音）と「間（休み）」のあるフィルに置きかえる。
#   1つの種類につき形を数個用意し、曲の番号と小節で選ぶ（同じ曲の中で同じ形を続けない・曲ごとに出方が変わる）。
#   K・S は 16文字（"." は元の小節のまま、" " は休みにする）、T はタムの音の並び（4拍分）、keep はハイハットを残す長さ
FILL_VARIANTS = {
    "small": [
        dict(K="............X...", S="....X.......X.XX", keep=12),                        # タ・タタッ（キックと同時の頭）
        dict(K="..............X.", S="....X......oX.X ", keep=12),                        # 4拍目の裏をキックで蹴って次へ
        dict(K="............X..X", S="....X.......X.X.", keep=12),                        # ドン・タ・ドン
    ],
    "snare16": [
        dict(K="........X..X..X.", S="....X...XooXooX ", keep=8),                         # 3・3・2 のキメ（ドン、ドン、ドン）＋間のゴースト
        dict(K="........X.....X.", S="....X...X.oX..XX", keep=8),                         # タッ・タタッ・タタ（休みを入れる）
        dict(K="..........X...X.", S="....X...oxXo.xXX", keep=8),                         # 裏で強く打って前へ押す
        dict(K="........X...X...", S="....X...XxxXXxxX", keep=8),                         # 拍の頭にアクセントの連打
    ],
    "tomdown": [
        dict(K="........X..X..X.", S="....X...........", T="R:2 C4:0.25! A3:0.25 A3:0.25 F3:0.25! F3:0.25 D3:0.25 A2:0.25! A2:0.25", keep=8),   # 3・3・2 で下る
        dict(K="........X.....X.", S="....X.......X...", T="R:2 C4:0.25! A3:0.25 F3:0.25 R:0.25 R:0.5 D3:0.25 A2:0.25!", keep=8),        # 下って一瞬止まり、スネアで「タン」→ 低い太鼓
        dict(K="..........X...X.", S="....X...X.......", T="R:2.25 A3:0.25 F3:0.25! D3:0.25 R:0.25 D3:0.25 A2:0.5!", keep=8),           # スネアのアクセントから下る
        dict(K="........X...X...", S="....X...........", T="R:2 C4:0.25! C4:0.25 A3:0.25 A3:0.25 F3:0.25! F3:0.25 D3:0.25! A2:0.25!", keep=8),   # ふつうの下りに強弱
    ],
    "tomtrip": [
        dict(K="........X.....X.", S="....X...........", T="R:2 C4:0.3333! A3:0.3333 A3:0.3334 F3:0.3333! D3:0.3333 A2:0.3334!", keep=8),   # 3連の頭にアクセント
        dict(K="........X...X...", S="....X.......X...", T="R:2 C4:0.3333! A3:0.3333 F3:0.3334 R:1 ", keep=8),                       # 3連で下りて、スネアの「タン」
        dict(K="...........X..X.", S="....X...X.......", T="R:2.6667 F3:0.3333! D3:0.3333 D3:0.3334 A2:0.6666!", keep=8),              # スネアから3連で落ちる
    ],
}
_fill_last = {}


def put_fill(D, b, kind):
    vs = FILL_VARIANTS.get(kind)
    if not vs:
        return _vp25_put_fill(D, b, kind)
    S = D.song
    rnd = _random.Random(int(S.no) * 97 + b * 13)
    order = list(range(len(vs))); rnd.shuffle(order)
    last = _fill_last.get((S.no, kind))
    i = order[0] if order[0] != last or len(order) == 1 else order[1]
    _fill_last[(S.no, kind)] = i
    v = vs[i]; n = D.n; keep = v["keep"]
    def merge(old, new, lo):
        return "".join(("." if c == " " else (c if c != "." else (old[j] if j < lo else "."))) for j, c in enumerate(new))
    D.K[b] = merge(D.K[b], v["K"], 8 if v.get("T") else keep)
    D.S[b] = merge(D.S[b], v["S"], keep)
    D.H[b] = D.H[b][:keep] + "." * (n - keep)
    if v.get("T"):
        D.T.ev = [e for e in D.T.ev if not (b * S.beats - 1e-6 <= e[0] < (b + 1) * S.beats - 1e-6)]
        D.tom(b, v["T"])


# 2026-10-26 人間「ドラムで学んだ演奏ってプログレッシブのテクニックだから曲に合わない。シンプルなドラムのフレーズ色々入れて欲しい」
#   「曲に合ったものを入れて欲しい」「全部同じにするとつまらなくなる（同じでもいいけど）」:
#   シンプルな形の部品。曲の台本で S.dmoves = [("場面", "技", 引数...)] と、その曲に合うものだけを選んで書く（全曲に同じものは入れない）
DM_BEAT = {
    "2beat":   ("X...X...X...X...", "..X...X...X...X.", "X.x.X.x.X.x.X.x."),   # ドッタ・ドッタ（ポップパンクの2ビート）
    "8sync":   ("X.....X...X.....", "....X.......X...", "X.x.X.x.X.x.X.x."),   # 8ビート（キックが食う）
    "8sparse": ("X.......X.......", "....X.......X...", "X.x.X.x.X.x.X.x."),   # 8ビート（キックは1・3拍だけ。すき間が多い）
    "march":   ("X.......X.......", "....X..xx...X.xx", "x...x...x...x..."),   # マーチ（吹奏楽のスネア）
    "shuffle": ("X.....X...X.....", "....X.......X...", "x..x..x.x..x..x."),   # はねる（3連の刻み）
    "kickhat": ("X.......X.......", "................", "X.x.X.x.X.x.X.x."),   # キックとハイハットだけ（スネアは後から入る）
    "kick":    ("X.......X.......", "................", "................"),   # キックだけ（心臓の音）
    "tick":    ("................", "................", "X...x...x...x..."),   # ハイハットの4分だけ（時計の秒針）
}
DM_FILL = {
    # 名前: (キック, スネア, タム, ハイハットを残す長さ)  None はさわらない
    "snare4": (None, "....X.......XXXX", None, 12),                 # タカタカ（4拍目だけ）
    "snare8": (None, "....X...xxxXXXXX", None, 8),                  # タカタカタカタカ（だんだん強く）
    "count3": ("....X...X...X...", "....X...X...X...", None, 0),     # タン・タン・タン（さん、にい、いち）
    "ks":     ("X.......X.X.X.X.", "....X....X.X.X.X", None, 8),     # ドタドタドタドタ（キックとスネアの交互）
    "tomup":  (None, "....X...........", "R:2 A2:0.25 A2:0.25 D3:0.25 D3:0.25 F3:0.25 F3:0.25 A3:0.25 C4:0.25!", 8),   # 低い太鼓から高い太鼓へ（流れ星）
    "stop":   (None, None, None, None),                               # 4拍目だけドラムを止める
}


def dmoves(S):
    """S.dmoves の技を当てはめる。技:
      beat 名前 [i0 i1]     … 場面の i0〜i1 小節目（省略で全部）の土台を、DM_BEAT の形に（ハイハットの強弱は put_groove が付ける）
      fill 名前 [i]         … 場面の i 小節目（省略で最後）にフィル
      build16               … 場面の全体で、スネアを 4分 → 8分 → 16分 と細かく強く（盛り上げ）
      tribal [i0 i1]        … 低いタムで祭り太鼓のような型（キック＋フロア／ロータム）
      kui                   … この場面へ半拍前から食って入る（前の小節の4拍目の裏にキックとクラッシュ、頭のクラッシュは消す）
      lift                  … この場面の前の小節だけ、ハイハットを16分に（ためて入る）"""
    plan = getattr(S, "dmoves", None)
    D = getattr(S, "drums", None)
    if not plan or D is None or D.n != 16: return
    B = S.beats; done = []
    def rng_of(name):
        out = []
        for n, b0, L, k in S.scenes:
            if n == name: out.append((b0, L))
        assert out, ("場面がない", name)
        return out
    for mv in plan:
        name, op, args = mv[0], mv[1], list(mv[2:])
        for b0, L in rng_of(name):
            if op == "beat":
                g = args[0]; i0, i1 = (args[1], args[2]) if len(args) > 2 else (0, L - 1)
                for i in range(i0, min(i1, L - 1) + 1):
                    b = b0 + i
                    if b in getattr(S, "keep_drums", set()): continue
                    keep_crash = D.K[b][0] if D.K[b][0] != "." else "X"
                    put_groove(D, b, DM_BEAT[g], ghosts=0.0 if g in ("kick", "tick", "kickhat") else 0.25, seed=b, hat_vary=g not in ("tick",))
                    D.T.ev = [e for e in D.T.ev if not (b * B - 1e-6 <= e[0] < (b + 1) * B - 1e-6)]
            elif op == "fill":
                g = args[0]; i = args[1] if len(args) > 1 else L - 1
                b = b0 + i
                k, s_, tm, keep = DM_FILL[g]
                if g == "stop":
                    D.K[b] = D.K[b][:12] + "...."; D.S[b] = D.S[b][:12] + "...."; D.H[b] = D.H[b][:12] + "...."
                    D.T.ev = [e for e in D.T.ev if not (b * B + 3 - 1e-6 <= e[0] < (b + 1) * B - 1e-6)]
                else:
                    cut = 4 if g == "count3" else (8 if tm else (keep or 0))
                    if k: D.K[b] = D.K[b][:cut] + k[cut:]
                    if s_: D.S[b] = D.S[b][:4] + s_[4:]
                    if keep is not None: D.H[b] = D.H[b][:keep] + "." * (16 - keep)
                    if tm:
                        D.T.ev = [e for e in D.T.ev if not (b * B - 1e-6 <= e[0] < (b + 1) * B - 1e-6)]
                        D.T.bar(b, tm)
            elif op == "build16":
                for i in range(L):
                    b = b0 + i; f = i / max(1, L - 1)
                    pat = "x...x...x...x..." if f < 0.34 else ("x.x.x.x.x.x.x.x." if f < 0.67 else "xxxxxxxxxxxxXXXX")
                    if i == L - 1: pat = "xxxxxxxxXXXXXXXX"
                    D.S[b] = pat; D.H[b] = "." * 16
            elif op == "tribal":
                i0, i1 = (args[0], args[1]) if len(args) > 1 else (0, L - 2)
                for i in range(i0, min(i1, L - 1) + 1):
                    b = b0 + i
                    D.K[b] = "X.......X......."; D.S[b] = "............X..."; D.H[b] = "x...x...x...x..."
                    D.T.ev = [e for e in D.T.ev if not (b * B - 1e-6 <= e[0] < (b + 1) * B - 1e-6)]
                    D.T.bar(b, "A2:0.5! D3:0.25 D3:0.25 A2:0.5 D3:0.5 A2:0.5! D3:0.25 D3:0.25 R:0.5 D3:0.5")
            elif op == "kui":
                if b0 == 0: continue
                p = b0 - 1
                D.K[p] = D.K[p][:14] + "X" + D.K[p][15]; D.S[p] = D.S[p][:14] + "X" + D.S[p][15]
                D.H[p] = D.H[p][:14] + ".."
                D.C.ev = [e for e in D.C.ev if not (abs(e[0] - b0 * B) < 1e-6)]
                D.C.at(p * B + 3.5, "C2:4!")
                D.K[b0] = "." + D.K[b0][1:]
            elif op == "lift":
                if b0 == 0: continue
                p = b0 - 1
                if p in getattr(S, "keep_drums", set()): continue
                h = D.H[p]
                D.H[p] = "".join(("X" if j % 4 == 0 else "x") if (h[j] != "." or (j and h[j - 1] != ".")) else "." for j in range(16))
        done.append(f"{name}={op}" + ("(" + ",".join(map(str, args)) + ")" if args else ""))
    print("  シンプルなドラムの技: " + "・".join(done))


def keepers(S):
    """2026-10-26 人間「エイトビートもライドで刻むとか、ハイハット以外もつかって曲に合うように変えてほしい。これ重要」:
    曲の台本で S.keepers = {"場面の名前": "刻み方"} と決めた場面だけ、ハイハットの刻みを別の楽器に持ちかえる（全曲・全場面に同じことはしない）。
    刻む位置と強弱（アクセント）は、台本と遊び（spice）で決まったハイハットのものをそのまま使う。
      ride   … ライドの弓（胴）で刻む。ハイハットは足で2・4拍に軽く
      bell   … 表拍をライドのカップ（ベル）、裏をライドの弓で。明るく前に出る
      wash   … 4分でクラッシュを刻む（シンバルの壁。最後のサビなど一番大きい所）。ハイハットは足だけ
      open   … 裏拍だけ開いたハイハット（跳ねて前へ進む）
      quarter… ハイハットを4分だけに減らす（間をあけて、歌を聞かせる）
      openq  … 表拍で開いたハイハット「シャー」、裏で閉じる「チ」
      open24 … 2拍目と4拍目の裏だけ開く「チッチッチッチャー」。ほかは閉じる
      closed … 開くのをやめて閉じた刻みだけ（引きしめる）
      floor  … フロアタムで8分を刻む（低く太く、ためる所）。最後の小節（フィル）は台本のまま
    クラッシュ（シンバルのパート）はそのまま残り、ライドとは別のパートなので鳴りが止まらない。すでにライドを書いてある小節・止め・キメの小節はさわらない"""
    plan = getattr(S, "keepers", None)
    D = getattr(S, "drums", None)
    if not plan or D is None or D.n != 16: return
    B = S.beats; n = 0
    sil = [sp for sl in getattr(S, "_silences", []) for sp in sl.spans]
    def silent(b): return any(a < (b + 1) * B - 1e-6 and z > b * B + 1e-6 for a, z in sil)
    def cym_at(b, j, names): return any(abs(e[0] - (b * B + j / 4)) < 1e-6 and str(e[2]).split(":")[0] in names for e in D.C.ev)
    has_ride = lambda b: any(b * B - 1e-6 <= e[0] < (b + 1) * B - 1e-6 and str(e[2]).startswith(("D2", "F2")) for e in D.C.ev)
    FOOT = "....o.......o..."
    for name, b0, L, kind in S.scenes:
        mode = plan.get(name)
        if not mode: continue
        for b in range(b0, b0 + L):
            h = D.H[b]
            if h.strip(".") == "" or silent(b) or has_ride(b) or b in getattr(S, "keep_drums", set()): continue
            if mode in ("ride", "bell", "wash"):
                toks = []
                for j in range(16):
                    c = h[j]
                    if mode == "wash":
                        hit = j % 4 == 0 and not cym_at(b, j, ("C2", "G2", "B2"))
                        nt = "G2"; acc = j == 0 or c == "X"
                    else:
                        hit = c in "xXoO"
                        nt = "F2" if (mode == "bell" and j % 4 == 0) else "D2"
                        acc = (j == 0) if nt == "F2" else c in "XO"   # カップは強く鳴るので、毎拍は強めない（小節の頭だけ）
                    toks.append((j, nt, acc) if hit else None)
                hits_ = [x for x in toks if x]
                if not hits_: continue
                s = []; pos = 0
                for i, (j, nt, acc) in enumerate(hits_):
                    if j > pos: s.append(f"R:{(j - pos) / 4:g}")
                    nxt = hits_[i + 1][0] if i + 1 < len(hits_) else 16
                    s.append(f"{nt}:{(nxt - j) / 4:g}" + ("!" if acc else "")); pos = nxt
                D.R.bar(b, " ".join(s))
                D.H[b] = "".join("o" if (FOOT[j] == "o" and D.S[b][j] not in "xX") else "." for j in range(16))
            elif mode == "open":
                D.H[b] = "".join(("O" if j % 4 == 2 and c in "xXoO" else c) for j, c in enumerate(h))
            elif mode == "openq":     # 2026-10-26 人間「オープンとクローズのハイハットの使い分け」: 表拍を開いて「シャー」、裏は閉じて「チ」（大きなサビ）
                D.H[b] = "".join(("O" if j % 4 == 0 and c != "." else ("x" if c in "Oo" else c)) for j, c in enumerate(h))
            elif mode == "open24":    # 2拍目と4拍目の裏だけ開く「チッチッチッチャー」（ロックの定番。ほかは閉じる）
                D.H[b] = "".join(("O" if j in (6, 14) and c != "." else ("x" if c == "O" else c)) for j, c in enumerate(h))
            elif mode == "closed":    # 開くのをやめて、ぴったり閉じた刻みだけ（Aメロを引きしめる）
                D.H[b] = h.replace("O", "x")
            elif mode == "quarter":
                D.H[b] = "".join(("X" if j == 0 else "x") if j % 4 == 0 and h[j] != "." else "." for j in range(16))
            elif mode == "floor":
                if b == b0 + L - 1 or any(b * B - 1e-6 <= e[0] < (b + 1) * B - 1e-6 for e in D.T.ev): continue
                D.T.bar(b, " ".join(f"D3:0.5" + ("!" if j % 4 == 0 else "") for j in range(0, 16, 2)))
                D.H[b] = "." * 16
            n += 1
    if n: print(f"  刻みの楽器を持ちかえた: {n}小節（" + "・".join(f"{k}={v}" for k, v in plan.items()) + "）")


def vwrite(S, extra_flags=""):
    """vb25 の名前で書き出す。S.kit が crocell-punch のときもフラグを書く"""
    path = sys.argv[1] if len(sys.argv) > 1 else f"/tmp/vp25/vb25-{S.no}-{S.slug}.json"
    pro_drums(S)
    kick_vary(S)
    spice(S)
    dmoves(S)
    keepers(S)
    playable(S)
    depth(S)
    modernize(S)
    kitflag = {"electro": "--drums electro", "naked": "--drums naked", "jpop": "--drums jpop", "crocell-punch": "--drums crocell-punch",
               "crocell": "--drums crocell", "crocell-punch-heavy": "--drums crocell-punch-heavy", "jazz": "--drums jazz", "naked-x": "--drums naked"}.get(S.kit, "")
    # 2026-10-26 人間「何曲かギターの音がデカすぎて聞こえてこない音とかもある」: 歪みギターのバッキング（リード・ソロ以外）を全曲で 0.88 倍
    for t in S.tracks:
        if t.inst == "distGuitar" and not any(w in t.role for w in ("リード", "ソロ")) and not getattr(t, "_gtr_scaled", False):
            t.spec["volume"] = round(t.spec.get("volume", 0.1) * 0.88, 4); t._gtr_scaled = True
    # 2026-10-26 人間「25の曲と同じギターサウンド使ってる場合すこし歪みを優しくしよう。で軽く透明感あるといいな」:
    #   25 と同じ音（バッキング jpop-rock-drive・リード warm-lead-a）の曲では、歪みを約 0.8 倍に浅くし、
    #   こもる 400Hz を少し引いて、空気の高域（8kHz 〜）を少し足す（軽く透き通る音に）
    if not getattr(S, "_gtr_clear", False):
        S._gtr_clear = True
        for t in S.tracks:
            tone = t.spec.get("guitarTone")
            if tone == "jpop-rock-drive" and t.inst == "distGuitar":
                t.spec["ampDrive"] = round(float(t.spec.get("ampDrive", 0.35)) * 0.8, 3)
            elif tone == "warm-lead-a" and t.inst in ("distGuitar", "leadGuitar"):
                t.spec["ampDrive"] = round(float(t.spec.get("ampDrive", 1.0)) * 0.8, 3)
            else: continue
            # 2026-10-26 人間「このギター音源の曲全体的に丸み変えてもらってもいいかな。ちょっと音が強いんだよね」:
            #   前の「空気の高域を足す」（5kHz +1・高い所 +1.5）をやめ、3.5kHz の持ち上げも外して、6kHz（リードは 6.5kHz）から上をなだらかに落とす。
            #   大きさも 0.9 倍（少し弱く）
            lead = tone == "warm-lead-a"
            t.spec["volume"] = round(t.spec.get("volume", 0.1) * 0.9, 4)
            t.spec["fx"] = [f for f in t.spec.get("fx", []) if not (f.get("type") == "eq" and f.get("midHz") in (3000, 3500) and f.get("mid", 0) > 0)] + \
                [{"type": "eq", "low": 0, "mid": -1.5, "midHz": 400, "high": 0},
                 {"type": "eq", "low": 0, "mid": -1.0, "midHz": 3500, "high": -2},
                 {"type": "filter", "kind": "lowpass", "freq": 6500 if lead else 6000, "q": 0.6}]
    # 2026-10-26 人間「リフギターが目立つ曲はベースが全体的に埋もれがち」: 歪みギター（リフ・刻み）のある曲では、
    #   ベースを 1.2 倍（人間の好み「1.2」）にして、ギターの 100Hz より下と 250Hz のこもりを削ってベースの居場所を空ける
    if any(t.inst in ("distGuitar", "leadGuitar") for t in S.tracks) and not getattr(S, "_bass_room", False):
        S._bass_room = True
        for t in S.tracks:
            if t.inst == "bass":
                t.spec["volume"] = round(t.spec.get("volume", 0.2) * 1.2, 4)
                t.spec["fx"] = list(t.spec.get("fx", [])) + [{"type": "eq", "low": 1.5, "mid": 1.5, "midHz": 700, "high": 0}]
            elif t.inst in ("distGuitar", "leadGuitar"):
                t.spec["fx"] = [{"type": "filter", "kind": "highpass", "freq": 100, "q": 0.7},
                                {"type": "eq", "low": 0, "mid": -2.5, "midHz": 250, "high": 0}] + list(t.spec.get("fx", []))
    # 場面の始まりの秒（書き出しのあとの「場面ごとの大きさの段差」の直しに使う。vb25_level.py）
    secs, sec, bpm = [], 0.0, S.bpm
    tmap = {e["bar"] - 1: e for e in S.tempo}; starts = {b0: (n_, k_) for n_, b0, L_, k_ in S.scenes}
    for b in range(S.nb):
        if b in tmap: bpm = tmap[b]["bpm"]
        if b in starts: secs.append({"t": round(sec, 3), "name": starts[b][0], "kind": starts[b][1], "bar": b})
        sec += S.beats * 60 / bpm
    secs.append({"t": round(sec, 3), "name": "_end", "kind": "end", "bar": S.nb})
    open(path + ".secs", "w").write(_json.dumps(secs, ensure_ascii=False))
    declutter(S)
    sep_channels(S)
    kit0 = S.kit
    if S.kit not in ("electro", "naked", "jpop"): S.kit = "jpop"   # 太鼓の設定（音量など）は jpop と同じ扱い
    S.write(path)
    S.kit = kit0
    open(path + ".flags", "w").write(f"{kitflag} {S.flags} {extra_flags}".strip())


# ================= 歌（重音テト）の版と BGM の版（2026-10-25。01 で決めた作り方を、25曲で使えるように部品にした） =================
# 人間「ここで作った曲の BGM と重音テトが歌う2種類にしよう」「BGM にはリードいらない。テトが歌うのにはリード入れてね」
#   「テトの声はノイズが入りやすいから注意」「抑揚・ビブラート・しゃくりを丁寧に」「この声で曲を作っていこう」（参考の声に寄せた設定）
import os as _os, re as _re, json as _json
VOCAL = _os.environ.get("VB_VOCAL") == "1"
_SMALL = set("ゃゅょぁぃぅぇぉゎ")
FLAT = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def morae(txt):
    """歌詞を音の単位に分ける。小さい「ゃゅょ」などは前の字に、「っ」も前の字につける（「っ」の音は無いので、前の音を短く切って表す）"""
    out = []
    for c in txt.replace(" ", "").replace("　", ""):
        if (c in _SMALL or c == "っ") and out: out[-1] += c
        else: out.append(c)
    return out


class Lyrics:
    """歌詞と旋律を小節ごとに合わせて記録する（音の数＝歌詞の拍の数。ー は前の音をのばす）"""
    def __init__(self, S): self.S = S; self.ev = []; self.bad = 0; self.full = []   # full: 「っ」を消す前のかな（動画の歌詞の表示のため）

    def bar(self, b, line, words):
        ks = morae(words); t = b * self.S.beats; k = 0
        for x in line.split():
            L = tok_beats(x)
            if not x.startswith("R"):
                kk = ks[k] if k < len(ks) else "ー"
                self.ev.append((t, L, _re.sub(r"[!?/~\\]+$", "", x.split(":")[0]), kk)); self.full.append((t, kk)); k += 1
            t += L
        if ks and k != len(ks):
            self.bad += 1; print(f"  注意: {b + 1}小節目の歌詞の数が合いません（音 {k}・歌詞 {len(ks)}「{words}」）")

    def flow(self, bars, mel, text, tag=""):
        """歌詞を句（/ で区切る）ごとに、旋律の音へ順に置く。句の終わりが旋律の息つぎ（休み）と合わないときは知らせる"""
        notes = []
        for b, line in zip(bars, mel):
            t = b * self.S.beats
            for x in line.split():
                L = tok_beats(x)
                if not x.startswith("R"): notes.append((t, L, _re.sub(r"[!?/~\\]+$", "", x.split(":")[0])))
                t += L
        phrases = [morae(p) for p in text.split("/") if p.strip()]
        k = 0
        for pi, ph in enumerate(phrases):
            for kana in ph:
                if k >= len(notes): break
                st, L, nn = notes[k]
                self.ev.append((st, L, nn, kana)); self.full.append((st, kana)); k += 1   # 「っ」は歌の仕組み（sing.py）が、音の終わりで息を止めて表す（2026-11-30）
            if 0 < k < len(notes):
                gap = notes[k][0] - (notes[k - 1][0] + notes[k - 1][1])
                if gap < 0.45: self.bad += 1; print(f"  注意: {tag} {pi + 1}つ目の句「{''.join(ph)}」の終わりが息つぎと合いません（{int(notes[k - 1][0] // self.S.beats) + 1}小節目）")
        total = sum(len(p) for p in phrases)
        if total != len(notes): self.bad += 1; print(f"  注意: {tag} 歌詞の数 {total}・音の数 {len(notes)}")

    def lines(self, bars, mel, words):
        for b, m, w in zip(bars, mel, words):
            if w: self.bar(b, m, w)


def _tr_note(nn, T):
    m = midi(nn) + T
    return f"{FLAT[m % 12]}{m // 12 - 1}"


def _tr_root(r, T):
    return FLAT[(_PC[r[0]] + (1 if r[1:2] == "#" else -1 if r[1:2] == "b" else 0) + T) % 12]


def _tr_chord(c, T):
    mm = _re.match(r"^([A-G][#b]?)([^/]*)(?:/([A-G][#b]?))?$", c)
    if not mm: return c
    return _tr_root(mm.group(1), T) + mm.group(2) + ("/" + _tr_root(mm.group(3), T) if mm.group(3) else "")


_NOPITCH = {"kick", "snare", "hihat", "tom", "crash"}
_NOPITCH_PATCH = {"cymbalFx", "seasonFx", "fxRiser", "kawaiiFx", "toysFx"}


def teto(S, LY, V, transpose=0, level=None, special=None, vib=None, lead_vol=0.12, vocal_level=0.6, lo=57, hi=78, settings=None):
    """BGM（歌の役なし）か歌の版（テト＋小さなリード）を書き出す。VB_VOCAL=1 で歌の版。
    level: 場面の種類ごとの強さ（−1〜1）。special: 場面の名前ごとの強さ。vib: 種類ごとのビブラートの深さ（セント）"""
    if VOCAL:
        if V is not None:
            # 2026-10-26 人間「全体的にリードの歪みが強くて歌声が聴きにくい」: 歌の版では、歌の下のリードを小さく・丸くして、
            #   声の聞こえる帯域（2〜4kHz）を空ける。1オクターブ下の重ねは外す
            V.main.spec["volume"] = lead_vol * 0.6
            # 2026-10-26 人間（13）「リードと歌をずらしてるのはわざと？」→ わざとではない。リードのやまびこ（0.75拍のピンポンディレイ）が
            #   歌から遅れて聞こえていた。歌の版では、リードは歌を支えるだけなので、やまびこを外して歌とぴったり重ねる
            V.main.spec["fx"] = [f for f in V.main.spec["fx"] if not (f.get("type") == "eq" and f.get("midHz") == 3000) and f.get("type") != "pingpong"] + \
                [{"type": "eq", "low": 0, "mid": -4, "midHz": 2800, "high": -3}, {"type": "filter", "kind": "lowpass", "freq": 3800, "q": 0.7}]
            V.main.spec["human"] = 0.0   # 歌の版のリードは、人の揺れをつけずに歌と同じ所で鳴らす
            S.tracks = [t for t in S.tracks if t is not V.low]
    elif V is not None:
        S.tracks = [t for t in S.tracks if t not in (V.main, V.low)]
    vwrite(S)
    path = sys.argv[1] if len(sys.argv) > 1 else f"/tmp/vp25/vb25-{S.no}-{S.slug}.json"
    js = _json.load(open(path))
    dg = getattr(S, "drum_scale", 1.0)   # 曲ごとのドラム全体の音量（キック・スネア・ハイハット・シンバル・タム）
    if abs(dg - 1.0) > 1e-6:
        for p in js["parts"]:
            if p["instrument"] in ("kick", "snare", "hihat", "crash", "tom", "ride"): p["volume"] = round(p.get("volume", 0.1) * dg, 4)
    if transpose:
        for p in js["parts"]:
            if p["instrument"] in _NOPITCH or p.get("patch") in _NOPITCH_PATCH: continue
            out = []
            for x in p["notes"].split():
                mm = _re.match(r"^([A-G][#b]?-?\d)(.*)$", x)
                out.append(_tr_note(mm.group(1), transpose) + mm.group(2) if mm and not x.startswith("R") else x)
            p["notes"] = " ".join(out)
        js["chords"] = " ".join(_tr_chord(c, transpose) for c in js["chords"].split())
    if VOCAL:
        sec_of = {}
        for n_, b0, L_, k_ in S.scenes:
            for bb in range(b0, b0 + L_): sec_of[bb] = (n_, k_)
        # 歌の役（リード）と同じ「アヴォイドノート」の直しを歌にも（強い拍か1拍以上の音が、和音の音の半音上でぶつかるとき半音下へ）
        fx_ = 0; B_ = S.beats; ev = []
        for st, L, nn, kana in LY.ev:
            bar = min(int(st // B_ + 1e-6), S.nb - 1); pcs = chord_pcs(S.chords[bar].split("|")[0]); m0 = midi(nn); pos = st - bar * B_
            if not getattr(S, "keep_vocal_notes", False) and (L >= 1 - 1e-6 or abs(pos) < 1e-6 or abs(pos - 2) < 1e-6) and m0 % 12 not in pcs and (m0 - 1) % 12 in pcs:   # keep_vocal_notes＝曲が旋律を先に決めて、和音のほうを合わせた曲（2026-12-07）
                nn = nm(m0 - 1); fx_ += 1
                if _os.environ.get("VB_DEBUG"): print(f"    直し {bar + 1}小節 {pos:g}拍 {nm(m0)}→{nn}（{S.chords[bar]}）")
            ev.append((st, L, nn, kana))
        if fx_: print(f"  歌のアヴォイドノートを直した: {fx_}か所")
        ev = sorted(ev); toks = []; t = 0.0; prev_m = None; prev_end = -9; flip = False; moved = 0
        for idx, (st, L, nn, kana) in enumerate(ev):
            if st > t + 1e-6: toks.append(f"R:{st - t:g}")
            m = midi(nn) + transpose
            while m < lo: m += 12; moved += 1
            while m > hi: m -= 12; moved += 1
            name_, kind_ = sec_of.get(int(st // S.beats), ("", ""))
            head = st - prev_end > 0.4
            nxt_gap = (ev[idx + 1][0] - (st + L)) if idx + 1 < len(ev) else 9
            tail = nxt_gap > 0.4
            mk = ""
            # しゃくり（/）: 4半音以上の上への跳躍で 0.5拍以上の音、サビの句の頭（1つおき）
            if kana != "ー" and ((prev_m is not None and m - prev_m >= 4 and L >= 0.5) or (head and kind_ == "chorus" and idx % 2 == 0)): mk += "/"
            if L >= 1.5: mk += "~"                                   # ビブラート: 1.5拍以上の音
            if kind_ == "chorus" and head and "!" not in mk: mk += "!"  # 強く: サビの句の頭
            if kind_ in ("verse", "bridge") and tail:                 # Aメロ・Cメロの句の終わり: 長い音は1つおきにフォール、短い音は弱く
                if L >= 1.0 and flip: mk += "\\"
                elif L < 1.0: mk += "?"
                flip = not flip
            toks.append(f"{FLAT[m % 12]}{m // 12 - 1}{mk}:{L:g}:{kana}"); t = st + L; prev_m = m; prev_end = st + L
        if moved: print(f"  注意: テトの音域の外の音を {moved} 回オクターブで動かした（旋律を見直す）")
        LV = {"verse": -0.35, "pre": 0.0, "chorus": 0.35, "bridge": -0.55, "break": -0.4, "outro": -0.3, "solo": 0.0}
        LV.update(level or {})
        dyn = []
        for n_, b0, L_, k_ in S.scenes:
            v0 = (special or {}).get(n_, LV.get(k_, 0.0))
            if k_ == "pre": dyn += [[b0 * S.beats, v0 - 0.2], [(b0 + L_) * S.beats - 0.5, v0 + 0.25]]
            else: dyn += [[b0 * S.beats, v0], [(b0 + L_) * S.beats - 0.5, v0 + (0.1 if k_ == "chorus" else 0.0)]]
        VB = {"verse": 26, "pre": 28, "chorus": 36, "bridge": 32, "break": 30}; VB.update(vib or {})
        vib_map = [[b0 * S.beats, VB.get(k_, 24)] for n_, b0, L_, k_ in S.scenes]
        # 2026-10-25 人間（03）「もう少し1文字1文字の言葉をはっきり」→ 子音 1.4→1.6・やわらかい声 0.3→0.22・残響 0.2→0.16
        toks = join_tail(toks)
        voc = {"voice": "teto", "notes": " ".join(toks), "volume": 1.0, "pan": 0, "reverb": 0.16,
               "blend": {"voice": "teto-soft", "amount": 0.22}, "formant": 1.075, "breathy": 0.1, "vibrato": 34, "vibratoRate": 5.3, "vibratoMap": vib_map,
               "eq": [["peak", 220, 0.8, 3], ["peak", 1600, 1.2, 2], ["peak", 2000, 2.0, 9], ["hshelf", 6500, 0.7, 10]], "deess": -3.0,
               "scoop": 0.5, "dynamics": dyn, "consonant": 1.6, "air": 4.0}
        voc.update(settings or {})
        js["vocals"] = [voc]
        js["vocalLevel"] = vocal_level   # 2026-10-25 人間「全体に、伴奏より圧倒的に声が大きく聞こえる」→ 既定 0.85→0.6（耳の重みで歌は伴奏より約 −5.4dB）
        js["title"] = js["title"].replace("（仮）", "（歌：重音テト・仮）")
    # 2026-10-26 点数 7.5 を目指す（人間「少なくとも 7.5」）: 合成のベース（modernBass）が点数を下げていた（23: 7.22→7.60、21: 6.99→7.35）。
    #   S.live_bass = True の曲は、シンセベースのパートを録音の指弾きベース（--bass bnb）で鳴らす。S.patch_swap = {"前": "後"} で音色を入れかえる
    if getattr(S, "live_bass", False):
        for p_ in js["parts"]:
            if p_["instrument"] == "bass" and p_.get("patch") in ("modernBass", "synthBass1", "synthBass2"):
                p_.pop("patch", None); p_["fx"] = []
        fl = open(path + ".flags").read().strip()
        if "--bass" not in fl: open(path + ".flags", "w").write(fl + " --bass bnb")
    # 2026-10-26 人間（02）「オープンとクローズの動作で出すハイハットの音もっと繊細でいい」: S.open_hat_vol の曲は、
    #   開いたハイハット（O）を別のパートに分けて小さくする（閉じた刻みはそのまま）
    ohv = getattr(S, "open_hat_vol", None)
    if ohv:
        for p_ in list(js["parts"]):
            if p_["instrument"] == "hihat" and p_["notes"].startswith("g:") and "O" in p_["notes"]:
                g_ = p_["notes"][2:]
                op = dict(p_); op["role"] = "ハイハット（開く）"; op["notes"] = "g:" + "".join("O" if c == "O" else "." for c in g_)
                op["volume"] = round(p_.get("volume", 0.07) * ohv, 4)
                p_["notes"] = "g:" + "".join("." if c == "O" else c for c in g_)
                js["parts"].append(op)
    for a_, b_ in getattr(S, "patch_swap", {}).items():
        for p_ in js["parts"]:
            if p_.get("patch") == a_: p_["patch"] = b_
            elif p_.get("instrument") == a_: p_["instrument"] = b_
    _json.dump(js, open(path, "w"), ensure_ascii=False)
    print(("  歌（重音テト）を入れた" if VOCAL else "  BGM（歌の役なし）") + (f"・{transpose:+d}半音" if transpose else "") + (f"・歌詞の数が合わない小節 {LY.bad}" if LY and LY.bad else ""))


def phrase_counts(lines, beats=4):
    """旋律の行（1小節ずつ）を、息つぎ（0.45拍以上の休み）で句に分けて、句ごとの音の数を返す（歌詞の拍の数を合わせるため）"""
    out, n, t, last_end = [], 0, 0.0, None
    for line in lines:
        for x in line.split():
            L = tok_beats(x)
            if x.startswith("R"):
                pass
            else:
                if last_end is not None and t - last_end >= 0.45 and n: out.append(n); n = 0
                n += 1; last_end = t + L
            t += L
    if n: out.append(n)
    return out


def sing_bass(S, b, style, lo=28, hi=52):
    """歌うベース（既定 E1〜E3）。08 の作り方を共通にしたもの。r＝根音、c1・c2＝根音の上の和音の音、o＝オクターブ、a・w＝次の根音へ寄る音。
    style: walk（歩く）/ climb（上る）/ drive（押す8分）/ run（駆ける8分）/ ride（ゆったり）/ fall（下る）"""
    ch = S.chords[b].split("|")[0]; r = low(ch, "E1")
    nx = low(S.chords[b + 1].split("|")[0], "E1") if b + 1 < S.nb else r
    if nx - r > 6: nx -= 12
    if r - nx > 6: nx += 12
    up = [t for t in tones(ch, nm(r + 1), nm(r + 12))]
    c1 = up[0] if up else r + 4; c2 = up[1] if len(up) > 1 else r + 7
    o = r + 12
    a = nx - 1 if nx > r else (nx + 1 if nx < r else nx + 2)
    w = nx - 2 if nx > r else nx + 2
    P_ = {"walk": [(r, 1, "!"), (c2, 0.5, ""), (o, 0.5, ""), (c1 + 12, 1, ""), (w, 0.5, ""), (a, 0.5, "")],
          "climb": [(r, 0.5, "!"), (r, 0.5, ""), (c1, 0.5, ""), (c2, 0.5, ""), (o, 1, "!"), (c2, 0.5, ""), (a, 0.5, "")],
          "drive": [(r, 0.5, "!"), (r, 0.5, ""), (o, 0.5, ""), (r, 0.5, ""), (c2, 0.5, "!"), (o, 0.5, ""), (c1 + 12, 0.5, ""), (a, 0.5, "")],
          "run": [(r, 0.5, "!"), (c1, 0.5, ""), (c2, 0.5, ""), (o, 0.5, ""), (c2, 0.5, ""), (c1, 0.5, ""), (w, 0.5, ""), (a, 0.5, "")],
          "fall": [(o, 0.5, "!"), (c2, 0.5, ""), (c1, 0.5, ""), (r, 0.5, ""), (o, 1, "!"), (c2, 0.5, ""), (a, 0.5, "")],
          "ride": [(r, 1.5, "!"), (c2, 0.5, ""), (o, 1, ""), (a, 1, "")]}[style]
    fix = lambda m: m + 12 if m < lo else (m - 12 if m > hi else m)
    return " ".join(f"{nm(fix(m))}:{d:g}{acc}" for m, d, acc in P_)


def join_tail(toks):
    """2026-10-26 人間（02）「曲調はいいのに歌詞、歌がスムーズに聞こえない」: 句の最後の1音だけが、半拍〜1拍の休みのあとに取り残されて
    「さんにいいち（休み）で」のように言葉の途中で息つぎしていた。休みのあとの1音だけの句（その次も休み）は、前の句の最後の音をのばして
    休みをなくし、ひと続きに歌う（前の句が2音以上のときだけ。「ご、ご」のような1音ずつの掛け声はそのまま）"""
    def grp(ts):
        gs, cur = [], []
        for k, t in enumerate(ts):
            if t.startswith("R:"):
                if float(t[2:]) >= 0.45 - 1e-6 and cur: gs.append(cur); cur = []
                continue
            cur.append(k)
        if cur: gs.append(cur)
        return gs
    n = 0
    for _ in range(50):
        gs = grp(toks); done = False
        for gi in range(1, len(gs)):
            g, pg = gs[gi], gs[gi - 1]
            if len(g) != 1 or len(pg) < 2: continue
            rk = [k for k in range(pg[-1] + 1, g[0]) if toks[k].startswith("R:")]
            r = sum(float(toks[k][2:]) for k in rk)
            if not (0.45 - 1e-6 <= r <= 1.0 + 1e-6): continue
            last = toks[pg[-1]].split(":")
            last[1] = f"{float(last[1]) + r:g}"
            toks[pg[-1]] = ":".join(last)
            for k in sorted(rk, reverse=True): del toks[k]
            n += 1; done = True; break
        if not done: break
    if n: print(f"  句の最後の1音の前の息つぎをなくした: {n}か所")
    return toks


def sep_channels(S):
    """2026-10-26（作り込みの見直しで見つかった不具合）: 書き出しの MIDI では、音色・左右・残響などが同じパートは1つのチャンネルを分け合い、
    エフェクト（fx）・アンプ・音量の持ち上げはチャンネルに1つだけ＝最後に置いたパートのものになる。そのため、こもらせたパートのローパスや
    ソロのペダルが、同じチャンネルのほかのパートにも掛かることがあった。エフェクトなどがちがうパートは、左右を 0.01 ずつずらして別のチャンネルにする"""
    keyf = lambda t: (t.spec.get("patch") or t.inst, round(float(t.spec.get("pan", 0) or 0), 2), t.inst, t.spec.get("reverb"), t.spec.get("chorus"),
                      t.spec.get("bright"), t.spec.get("duck"), t.spec.get("detune"), t.spec.get("attack"), t.spec.get("release"))
    sig = lambda t: _json.dumps({k: t.spec.get(k) for k in ("fx", "gainDb", "amp", "ampDrive", "ampTone", "ampGate", "guitarTone", "ampCabIr")}, sort_keys=True, default=str)
    used = set(); n = 0
    groups = {}
    for t in S.tracks:
        if t.inst in ("kick", "snare", "hihat", "tom", "crash", "ride"): continue
        groups.setdefault(keyf(t), []).append(t)
    for t in S.tracks: used.add(keyf(t))
    for k, ts in groups.items():
        sigs = []
        for t in ts:
            sg = sig(t)
            if sg not in sigs: sigs.append(sg)
            j = sigs.index(sg)
            if j == 0: continue
            pan = round(float(t.spec.get("pan", 0) or 0), 2); step = 0
            while True:
                step += 1; cand = round(pan + (0.01 * step if pan <= 0 else -0.01 * step), 2)
                t.spec["pan"] = cand
                if keyf(t) not in used: break
            used.add(keyf(t)); n += 1
    if n: print(f"  エフェクトのちがうパートを別のチャンネルに分けた: {n}パート")


def declutter(S):
    """2026-10-26 人間「ミックスのバランスをよくするのが大事」: 品質チェックで、後半の曲に 200〜500Hz のこもりが多かった（14・15・16）。
    パートごとに、こもりの元になる低い中域を少しずつ削る（ベース・キック・歌の役・効果音はそのまま）:
      パッド・ストリングス・オルガン・ブラス … 低い棚 −3dB・320Hz −2.5dB（背景は奥へ）
      ピアノ・エレピ・ギター・アコギ・ハープ … 320Hz −1.5dB（芯は残す）
    S.no_declutter = True の曲は何もしない"""
    if getattr(S, "no_declutter", False) or getattr(S, "_decluttered", False): return
    S._decluttered = True
    BG = ("pad", "strings", "drawbarOrgan", "organ", "brass", "choir")
    MID = ("piano", "epiano", "keys", "guitar", "distGuitar", "acousticGuitar", "nylonGuitar", "harp", "accordion", "marimba", "pizzicato")
    n = 0
    for t in S.tracks:
        r = t.role
        if any(w in r for w in ("歌の役", "効果音", "季節", "ベース", "キック")): continue
        if t.inst in BG and (t.spec.get("patch") or "") not in ("fxRiser", "seasonFx", "cymbalFx"):
            t.spec["fx"] = list(t.spec.get("fx", [])) + [{"type": "eq", "low": -3, "mid": -2.5, "midHz": 320, "high": 0}]; n += 1
        elif t.inst in MID and (t.spec.get("patch") or "") not in ("guitarFx", "cymbalFx"):
            t.spec["fx"] = list(t.spec.get("fx", [])) + [{"type": "eq", "low": 0, "mid": -1.5, "midHz": 320, "high": 0}]; n += 1
    if n: print(f"  こもりの元を削った: {n}パート")


def pro_drums(S):
    """2026-10-26 人間「ドラム、ライド使ってる場面はライド使ってほしいし、フィルはあってもいいと思うし、アクセントって大事。
    あれだけドラムの素材勉強してきたのに生かされてないね」:
    学んだドラムのフレーズ集（プロのドラマーの8小節の演奏 2,628個。docs/sound/drum-phrase-library.md）から、場面に合う演奏を選んで当てはめる。
    ・場面の種類で強さを選ぶ（Aメロは軽く、Bメロは中くらい、サビは強く。Aメロ・Cメロは一段弱く、サビは2・4拍を強く）
    ・台本でライドを使っていた場面、Cメロはライドの演奏を選ぶ／Half feel の場面は half の演奏を選ぶ
    ・場面の最後の小節にフィル（プロの演奏の、4・8小節目のフィル）。直前と同じ演奏・同じ種類のフィルは続けない
    ・止め・1拍の無音・ドラムの無い小節・場面の頭の特別な入り（前奏の最初・ブレイク）は、台本のまま残す
    S.no_pro_drums = True の曲（24 のジャズ・3拍子の曲など）は何もしない"""
    # 2026-10-26 人間（02）「曲がぐじゃぐじゃに聞こえる。前の方がよいかも。全部変えるんじゃなくて、曲に合わせて変えてほしい」:
    #   全曲に当てはめるのをやめ、曲ごとに S.pro_scenes（当てはめる場面の名前の集まり）を書いた曲・場面だけにする。
    #   02 では、合う演奏が見つからないとき条件をゆるめて、ハーフの演奏・ファンク・細かく刻む演奏（double）・
    #   速さのちがう演奏まで混ざっていた → 台本と同じ感じ（ふつう／ハーフ）・速さ 0.88〜1.15 倍・選んだジャンルだけに限り、
    #   見つからない場面は台本のまま残す
    want = getattr(S, "pro_scenes", None)
    if not want or getattr(S, "no_pro_drums", False) or getattr(S, "no_spice", False): return
    D = getattr(S, "drums", None)
    if D is None or D.n != 16 or S.beats != 4: return
    styles = drum_styles(S)
    # 2026-10-26 人間「打ち込みの単純作業を入れただけのドラムだとさみしい曲がある。特にエイトビート、2ビート系」:
    #   ダンス系の曲でも、4つ打ちでない場面（エイトビート・2ビート）は、人が叩いた演奏に置きかえる（4つ打ちの場面は打ち込みのまま）
    only_beat = False
    if not styles:
        if any(w in S.genre for w in ("トラップ", "ドラムンベース", "3拍子", "スウィング", "ジャズ")):
            print("  プロの演奏のフレーズ: この曲のジャンル（" + S.genre + "）は打ち込みのドラムが芯なので、台本のまま"); return
        styles = ["pop", "dance", "funk", "rock"]; only_beat = True
    try:
        from loud25_drums import Library, _notes, TOM, CYM
    except Exception as e:
        print("  プロの演奏のフレーズ: 読めない", e); return
    lib = Library(seed=int(S.no) * 13 + 5)
    B = S.beats
    sil = [sp for sl in getattr(S, "_silences", []) for sp in sl.spans]
    def silent(b): return any(a < (b + 1) * B - 1e-6 and z > b * B + 1e-6 for a, z in sil)
    def hits(g): return sum(1 for c in g if c in "xXoO")
    def groove(b):
        return hits(D.K[b]) >= 2 and sum(1 for c in D.S[b] if c in "xX") >= 1 and not silent(b) and b not in getattr(S, "keep_drums", set())   # keep_drums: 台本で決めた小節（キメなど）
    KMAP = {"verse": "verse", "pre": "pre", "chorus": "chorus", "interlude": "inter", "solo": "solo", "bridge": "bridge",
            "build": "pre", "drop": "chorus", "intro": "intro", "outro": "outro"}
    n_bars = 0; ids = []
    for name, b0, L, kind in S.scenes:
        if kind not in KMAP or name not in want: continue
        runs, cur = [], []
        for b in range(b0, b0 + L):
            if groove(b): cur.append(b)
            elif cur: runs.append(cur); cur = []
        if cur: runs.append(cur)
        for run in runs:
            if len(run) < 2: continue
            if only_beat and sum(1 for b in run if {j for j, c in enumerate(D.K[b]) if c in "xX"} >= {0, 4, 8, 12}) >= len(run) / 2: continue   # 4つ打ちの場面はそのまま
            a, z = run[0] * B, (run[-1] + 1) * B
            ride = any(a - 1e-6 <= e[0] < z and str(e[2]).startswith("D2") for e in D.C.ev)
            half = sum(1 for b in run if D.S[b][8] in "xX" and D.S[b][4] not in "xX" and D.S[b][12] not in "xX") >= len(run) / 2
            cond = {}
            if ride or kind == "bridge": cond["need_ride"] = True
            cond["feel"] = "half" if half else "normal"
            dyn = "soft" if kind in ("verse", "bridge", "intro", "outro") else ("hard" if kind in ("chorus", "drop") else None)
            cond["styles"] = styles
            if hasattr(S, "pro_max_ghost"): cond["max_ghost"] = S.pro_max_ghost   # ゴーストが多すぎて細かくなりすぎないように
            if S.bpm >= 150: cond["styles"] = [s for s in styles if s != "funk"] or styles   # 速い曲にファンクの演奏は合わない
            # 条件をゆるめない（合わない演奏が混ざるのを防ぐ）。速さの近い演奏だけ
            pool = [p for p in lib.candidates(kind=KMAP[kind], **cond) if 0.88 <= S.bpm / p["bpm"] <= 1.15]
            if not pool:
                print(f"  プロの演奏のフレーズ: {name} は合う演奏がないので台本のまま"); continue
            ok_ids = {p["id"] for p in pool}
            bk = (lib.all, lib.by_id); lib.all = pool; lib.by_id = {p["id"]: p for p in pool}
            try:
                bars = lib.fit(len(run), kind=KMAP[kind], bpm=S.bpm, dynamics=dyn, crash_start=(run[0] == b0), **cond)
            except Exception as e:
                print("  プロの演奏のフレーズ: 選べない", name, e); bars = None
            finally:
                lib.all, lib.by_id = bk
            if not bars or any(b.get("_id") not in ok_ids for b in bars):
                print(f"  プロの演奏のフレーズ: {name} は合う演奏がそろわないので台本のまま"); continue
            for t in (D.T, D.C):
                t.ev = [e for e in t.ev if not (a - 1e-6 <= e[0] < z - 1e-6)]
            for b, bar in zip(run, bars):
                D.K[b], D.S[b], D.H[b] = bar["k"], bar["s"], bar["h"]
                if bar["t"].strip("."): D.T.bar(b, _notes(bar["t"], TOM))
                if bar["c"].strip("."): D.C.bar(b, _notes(bar["c"], CYM))
            n_bars += len(run); ids += [x for x in dict.fromkeys(bb.get("_id") for bb in bars) if x]
    if n_bars:
        S._pro = True
        print(f"  プロの演奏のフレーズを当てはめた: {n_bars}小節・{len(set(ids))}種類")


def drum_styles(S):
    """2026-10-26 人間「その曲に合ったドラムにしてほしい」: 曲のジャンルに合う、プロの演奏のジャンル（フレーズ集の style）を選ぶ。
    バンドで叩くジャンル（ロック・J-POP のバンド・ピアノロック・ニューメタル・ダンスロック）、ブームバップ、レトロポップだけ当てはめる。
    ダンス（ディスコ・ハウス・フューチャーベース・EDM）・テクノポップ・エレクトロニカ・トラップ・ドラムンベース・ジャズ・3拍子は、
    打ち込みのドラム（4つ打ちなど）がそのジャンルの芯なので当てはめない（None）。S.drum_styles で曲ごとに上書きできる"""
    if hasattr(S, "drum_styles"): return S.drum_styles
    g = S.genre
    if any(w in g for w in ("3拍子", "スウィング", "ジャズ")): return None
    if "ニューメタル" in g or "ラップロック" in g: return ["rock", "loudrock", "hiphop", "funk"]
    if "ブームバップ" in g: return ["hiphop", "funk", "soul"]
    if "レトロポップ" in g: return ["funk", "soul", "pop", "dance"]
    if "ダンスロック" in g or "テクノ×バンド" in g: return ["rock", "dance", "pop", "funk"]
    if any(w in g for w in ("ロック", "J-POP")) and not any(w in g for w in ("ダンス（", "ハウス", "トラップ", "ドラムンベース")): return ["rock", "pop", "funk"]
    return None


def four_floor_ok(S):
    """ダンス系（4つ打ちが芯）の曲か"""
    g = S.genre
    return any(w in g for w in ("ダンス", "ディスコ", "ハウス", "フューチャーベース", "テクノポップ", "エレクトロ", "ハイパーポップ", "グリッチ", "K-POP"))
