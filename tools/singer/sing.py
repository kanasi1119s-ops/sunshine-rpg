#!/usr/bin/env python3
"""歌声エンジン（UTAU 式の音源を、WORLD で音程と長さを変えてつなぐ）。

曲の JSON の "vocals" に書いた歌（音符＋歌詞）から、歌声の WAV を作る。
  python3 tools/singer/sing.py render <曲.json> <出力.wav> [--sr 48000] [--dry]
  python3 tools/singer/sing.py mix <曲.json> <伴奏.wav>        … 伴奏の WAV に歌を混ぜて上書き（作曲ソフトの書き出しが呼ぶ）
  python3 tools/singer/sing.py ust <曲.json> <出力.ust> [--index 0]  … UTAU / OpenUtau / Synthesizer V で読める UST
  python3 tools/singer/sing.py check <曲.json>                  … 音源にない歌詞・音域を調べる

歌の書き方（"vocals" の 1 つ）:
  {"voice": "teto", "notes": "R:4 D4:1:よ E4:1:る F4:2:の ー:1@G4 R:1 ...", "volume": 1.0, "pan": 0, "reverb": 0.22}
  - 「音名:拍:歌詞」。歌詞はひらがな 1 音（「きゃ」「しゅ」のような小さい字つきも 1 音）。
  - 「R:拍」は休み。休みのあとは息つぎとして、歌い出しの音（単独音）から入る。
  - 「音名:拍:ー」は、前の音の母音のまま音程だけ変える（こぶし・メリスマ）。
  - 音名のあとに「!」で強く、「?」で弱く（例 "A4!:1:な"）。
  - "auto": 0〜1（2026-11-07）… 自動の歌い回し（音の移りの前の準備・出だしの小さなずれ・句の終わりの力の抜け）。使う曲だけ。
音源は配布できない（重音テトの規約で、音源の再配布は禁止）。リポジトリには入れず、
環境変数 SUNSHINE_VOICEBANKS（既定は assets-src/voicebanks と ~/voicebanks）に置く。
"""
import sys, os, json, re, math, hashlib
import numpy as np
import soundfile as sf
import pyworld as pw
from scipy import signal
try:      # とても小さい数を 0 にする（長い無音のある歌で、計算が何十倍もおそくなるのを防ぐ。tools/prosound/dsp.py が作った部品があるときだけ。2026-12-30）
    import ctypes as _ct; _ct.CDLL("/tmp/prosound-dsp.so").ftz()
except (OSError, AttributeError): pass

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FP = 5.0  # WORLD のフレーム間隔（ミリ秒）
CACHE = os.path.expanduser("~/.cache/sunshine-singer")

VOICES = {
    # 声の名前 → 音源のフォルダ（SUNSHINE_VOICEBANKS の下）と、つなぎ方
    "teto": {"dir": "teto/重音テト音声ライブラリー", "vcv": "重音テト連続音", "cv": "重音テト単独音", "extra": "重音テトエクストラ", "suffix": ""},
    # 弱音源（通常とささやきの中間。やわらかく息まじり）。歌詞のうしろに「弱」がついた名前で入っている
    "teto-soft": {"dir": "teto/重音テト音声ライブラリー", "vcv": "重音テト弱連続音", "cv": "重音テト弱単独音", "suffix": "弱"},
    # 滑らか音源（2026-11-11 人間「滑らか音源も使える用にしようか」）。音と音のつながりがなめらかな連続音（歌詞のうしろに「滑」）。
    # 入っているのは 72 種類のかな（「きゃ」「しゅ」「ふぁ」などの小さい字つき・休みのあとの子音の歌い出し・語尾の息はない）→ ない音は通常の音源（fallback）で歌う
    "teto-smooth": {"dir": "teto/重音テト音声ライブラリー", "vcv": "重音テト滑らか音源", "cv": "重音テト滑らか音源", "suffix": "滑", "fallback": "teto"},
}

def bank_roots():
    env = os.environ.get("SUNSHINE_VOICEBANKS")
    roots = [env] if env else []
    roots += [os.path.join(ROOT, "assets-src/voicebanks"), os.path.expanduser("~/voicebanks"), "/home/claude/voicebanks"]
    return [r for r in roots if r and os.path.isdir(r)]

# ---------- かな → 母音 ----------
VOWEL_OF = {}
for v, chars in {"a": "あかさたなはまやらわがざだばぱぁゃゎ", "i": "いきしちにひみりぎじぢびぴぃ", "u": "うくすつぬふむゆるぐずづぶぷぅゅゔ",
                 "e": "えけせてねへめれげぜでべぺぇ", "o": "おこそとのほもよろをごぞどぼぽぉょ", "n": "ん"}.items():
    for c in chars: VOWEL_OF[c] = v

def vowel_of(kana, prev="a"):
    for c in reversed(kana):
        if c in VOWEL_OF: return VOWEL_OF[c]
        if c == "ー": return prev
    return prev

_VOWEL_KANA = {"a": "あ", "i": "い", "u": "う", "e": "え", "o": "お", "n": "ん"}
SOKU_GAP = 0.11   # 「っ」で息を止める長さ（秒）。日本語の「っ」は 1 拍ぶんの無音だが、歌では 0.08〜0.15 秒ほど（速い曲でも聞こえる長さ）


def apply_sokuon(pieces):
    """「っ」のついた音（sok）は、終わりの SOKU_GAP 秒（音の長さの 45% まで）を無音にして、そこで止める。
    次の音は同じ句のまま（音程の線は続く・しゃくりは付けない）で、子音から入り直す（after_sok）"""
    for i, p in enumerate(pieces):
        if not p.get("sok"): continue
        nxt_start = pieces[i + 1]["start"] if i + 1 < len(pieces) else p["end"]
        stop = min(p["end"], nxt_start)
        gap = min(SOKU_GAP, 0.45 * (stop - p["start"]))
        p["end"] = stop - gap
        ev = [list(x) for x in p["events"]]
        ev[-1][1] = min(ev[-1][1], p["end"])
        p["events"] = [tuple(x) for x in ev if x[1] > x[0]]

# ---------- 原音設定 ----------
class Bank:
    def __init__(self, voice):
        conf = VOICES[voice]
        base = None
        for r in bank_roots():
            p = os.path.join(r, conf["dir"])
            if os.path.isdir(p): base = p; break
        if not base:
            raise SystemExit(f"歌声の音源「{voice}」が見つかりません。SUNSHINE_VOICEBANKS に置き場所を書いてください（探した場所: {bank_roots()}）")
        self.base = base
        self.suf = conf.get("suffix", "")
        self.vcv = self.read_oto(os.path.join(base, conf["vcv"])) if conf.get("vcv") else {}
        self.cv = self.read_oto(os.path.join(base, conf["cv"])) if conf.get("cv") else {}
        self.extra = self.read_oto(os.path.join(base, conf["extra"])) if conf.get("extra") else {}
        self.fb = Bank(conf["fallback"]) if conf.get("fallback") else None   # この音源にない音を歌う音源

    @staticmethod
    def read_oto(d):
        out = {}
        p = os.path.join(d, "oto.ini")
        if not os.path.exists(p): return out
        raw = open(p, "rb").read()
        try: txt = raw.decode("cp932")
        except UnicodeDecodeError: txt = raw.decode("utf-8", "replace")
        for line in txt.splitlines():
            if "=" not in line: continue
            wav, rest = line.split("=", 1)
            f = rest.split(",")
            if len(f) < 6: continue
            alias = f[0] or os.path.splitext(wav)[0]
            try: nums = [float(x) if x.strip() else 0.0 for x in f[1:6]]
            except ValueError: continue
            if alias not in out:
                out[alias] = {"wav": os.path.join(d, wav), "offset": nums[0], "consonant": nums[1], "cutoff": nums[2], "pre": nums[3], "ovl": nums[4]}
        return out

    def pick(self, lyric, prev_vowel):
        """前の母音（None は歌い出し）と歌詞から、使う音を決める"""
        s = self.suf
        if prev_vowel:
            a = self.vcv.get(f"{prev_vowel} {lyric}{s}")
            if a: return a, "vcv"
        for k in (f"- {lyric}{s}", f"{lyric}{s}"):
            a = self.cv.get(k)
            if a: return a, "cv"
        a = self.vcv.get(f"- {lyric}{s}")
        if a: return a, "vcv"
        if self.fb: return self.fb.pick(lyric, prev_vowel)
        return None, None

    def tail(self, vowel):
        s = self.suf
        for k in (f"{vowel} R{s}", f"{vowel} -{s}", f"{vowel} R", f"{vowel} -"):
            a = self.vcv.get(k)
            if a: return a
        return self.fb.tail(vowel) if self.fb else None

# ---------- WORLD の分析（キャッシュ） ----------
_ANA = {}
SP_DIM = 200  # スペクトル包絡を縮めて保存する次元（ディスクを節約。歌声には十分）
def analyze(path):
    """WORLD の分析（f0・スペクトル包絡・非周期性）。縮めた形で ~/.cache に保存して、次からはすぐ読む"""
    if path in _ANA: return _ANA[path]
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.md5((path + str(os.path.getmtime(path)) + f"v2-{SP_DIM}").encode()).hexdigest()
    cp = os.path.join(CACHE, key + ".npz")
    if os.path.exists(cp):
        z = np.load(cp); f0 = z["f0"].astype(np.float64); sr = int(z["sr"])
        csp = z["csp"].astype(np.float64); cap = z["cap"].astype(np.float64)
    else:
        x, sr = sf.read(path, dtype="float64")
        if x.ndim > 1: x = x.mean(axis=1)
        f0, t = pw.harvest(x, sr, f0_floor=90, f0_ceil=900, frame_period=FP)
        f0 = pw.stonemask(x, f0, t, sr)
        sp = pw.cheaptrick(x, f0, t, sr)
        ap = pw.d4c(x, f0, t, sr)
        csp = pw.code_spectral_envelope(sp, sr, SP_DIM)
        cap = pw.code_aperiodicity(ap, sr)
        np.savez_compressed(cp, f0=f0.astype(np.float32), csp=csp.astype(np.float16), cap=cap.astype(np.float16), sr=sr)
        csp = csp.astype(np.float16).astype(np.float64); cap = cap.astype(np.float16).astype(np.float64)
    fft = pw.get_cheaptrick_fft_size(sr)
    sp = pw.decode_spectral_envelope(np.ascontiguousarray(csp), sr, fft).astype(np.float32)
    ap = pw.decode_aperiodicity(np.ascontiguousarray(cap), sr, fft).astype(np.float32)
    r = (f0, sp, ap, sr)
    if len(_ANA) > 160: _ANA.pop(next(iter(_ANA)))
    _ANA[path] = r
    return r

# ---------- 楽譜を読む ----------
NOTE_RE = re.compile(r"^([A-G])(#|b)?(-?\d)([!?/~\\^]*)$")
def midi_of(name):
    m = NOTE_RE.match(name)
    if not m: raise ValueError(f"音名が読めません「{name}」")
    n = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[m.group(1)] + {"#": 1, "b": -1, None: 0}[m.group(2)]
    vel = 1.0 + 0.18 * m.group(4).count("!") - 0.2 * m.group(4).count("?")
    return 12 * (int(m.group(3)) + 1) + n, vel, m.group(4)

def parse_notes(text):
    """"D4:1:よ R:1 E4:1:ー" → [{"beat","len","midi","lyric","vel"}]（休みは lyric=None）"""
    out, beat = [], 0.0
    for tok in text.split():
        parts = tok.split(":")
        if parts[0] == "R":
            ln = float(parts[1]); out.append({"beat": beat, "len": ln, "midi": None, "lyric": None, "vel": 1, "fl": ""}); beat += ln; continue
        if len(parts) < 3: raise ValueError(f"「音名:拍:歌詞」の形ではありません「{tok}」")
        midi, vel, fl = midi_of(parts[0]); ln = float(parts[1]); ly = parts[2]
        # 2026-11-30 人間「テトさん、歌で『っ』を上手く使えてない」: 「きっ」のように「っ」がついた音は、母音のあとで息を止める（sok）。
        #   これまでは前の段階（歌詞の割りふり）で音を 6 割に縮めて休みにしていたため、①休みのあとが「新しい句」あつかいになり
        #   しゃくり・入りのやわらかさが付く ②前の音の母音が 0.2 秒かけて消えるので、止まった感じがしない（「きぃと」とにじむ）になっていた
        sok = len(ly) > 1 and ly.endswith(("っ", "ッ"))
        if sok: ly = ly[:-1]
        if ly in ("っ", "ッ"):          # 「っ」だけの音は、息を止める間（休み）
            out.append({"beat": beat, "len": ln, "midi": None, "lyric": None, "vel": 1, "fl": ""}); beat += ln; continue
        out.append({"beat": beat, "len": ln, "midi": midi, "lyric": ly, "vel": vel, "fl": fl, "sok": sok}); beat += ln
    return out

# ---------- 音程の線 ----------
def pitch_curve(events, total, rng, vdef):
    """events: [{"s","e","m","fl","vib","head","scoop"}]（秒）。5ms ごとの半音の値を返す。
    音の切りかわりはなめらかに。しゃくり（下からすくい上げる）・フォール・ビブラートは音ごとに"""
    n = int(total * 1000 / FP) + 2
    t = np.arange(n) * FP / 1000
    cur = np.full(n, np.nan)
    for ev in events:
        cur[(t >= ev["s"]) & (t < ev["e"])] = ev["m"]
    idx = np.where(~np.isnan(cur))[0]
    if len(idx) == 0: return t, np.full(n, 60.0)
    cur = np.interp(np.arange(n), idx, cur[idx])
    out = cur.copy()
    for i in range(1, len(events)):
        pv, ev = events[i - 1], events[i]
        ps, pe, pm = pv["s"], pv["e"], pv["m"]; s, e, m = ev["s"], ev["e"], ev["m"]
        if s - pe > 0.25 or pm == m: continue
        g = min(0.13, 0.45 * (e - s), 0.45 * (pe - ps)) * (1.0 + 0.04 * min(abs(m - pm), 7))
        GF = float(vdef.get("glideFloor", 0.0))   # 2026-11-17 人間「音程が素人っぽく」: 短い音でも、音程の移りにこれだけの時間はかける（秒。前後の音の長さの 6 割まで）
        if GF > 0: g = max(g, min(GF, 0.6 * (e - s), 0.6 * (pe - ps)))
        g *= float(vdef.get("glide", 1.0))   # 2026-10-26 人間「歌がもっと滑らかだといい」: 音と音の間の高さの移り方をゆっくりにする（1＝そのまま）
        a, b = s - 0.45 * g, s + 0.55 * g
        sel = (t >= a) & (t < b + 0.12)
        x = np.clip((t[sel] - a) / (b - a), 0, 1)
        sm = x * x * (3 - 2 * x)
        # 2026-11-17 人間「音程が素人っぽく」: お手本の人の歌（曲から歌を分けて測った 5 曲）は、音が変わったあと 25〜36% 行きすぎてから戻る。
        #   これまでは 6% で、機械のように「カクッ」と止まっていた。"humanPitch": 0〜1 で 6% → 最大 24%（1 半音まで）。使う曲だけ
        HP = float(vdef.get("humanPitch", 0.0)); ovk = 0.06 + 0.18 * HP
        ln_ = np.clip(((e - s) - 0.12) / 0.3, 0.25, 1.0) if HP > 0 else 1.0     # 短い音では行きすぎを小さく（短い音で大きく行きすぎると、音程が外れて聞こえる）
        ovv = np.sign(m - pm) * min(abs(ovk * (m - pm)), 0.06 * abs(m - pm) + 0.45 * HP) * (ln_ if HP > 0 else 1.0)
        ovv = np.sign(m - pm) * max(abs(ovv), 0.06 * abs(m - pm))
        over = ovv * np.exp(-np.clip((t[sel] - b), 0, None) / (0.05 + 0.02 * HP * ln_)) * (t[sel] > b)
        out[sel] = pm + (m - pm) * sm + over
    vibfree = None; vibarr = np.zeros(n)
    for ev in events:
        s, e, m = ev["s"], ev["e"], ev["m"]; d = e - s
        # しゃくり: 少し下から入って、すっと上がる
        sc = ev.get("scoop", 0.0)
        if sc > 0:
            ln = min(0.16, 0.45 * d)
            sel = (t >= s - 0.03) & (t < s + ln)
            x = np.clip((t[sel] - (s - 0.03)) / (ln + 0.03), 0, 1)
            out[sel] -= sc * (1 - x) ** 2
        # フォール: 終わりで少し下げる
        if "\\" in ev["fl"]:
            sel = (t >= e - 0.18) & (t < e + 0.05)
            x = np.clip((t[sel] - (e - 0.18)) / 0.23, 0, 1)
            out[sel] -= 1.6 * x ** 2
        # ビブラート: 長い音の後ろに。深さ（セント）は音ごと
        vb = ev.get("vib", 0.0)
        # 2026-11-11（HUMMING RELAY の作り直し）人間「しゃくり、ビブラート。とにかく細部まで細かく」: プロの調声は
        #   「1拍以上の長い音の後ろ 1/3〜1/2 だけ」にかける。"vibMinSec"（かける音の最短の長さ。既定 0.42 秒＝これまでどおり）と
        #   "vibStart"（音の長さの何割から始めるか。既定 0.33）を曲ごとに決められるようにした。"~" のついた音は短くてもかける
        if vb > 0 and d >= (0.42 if "~" in ev["fl"] else float(vdef.get("vibMinSec", 0.42))):
            st = s + max(0.2, float(vdef.get("vibStart", 0.33)) * d)
            sel = (t >= st) & (t < e)
            if not sel.any(): continue
            tt = t[sel] - st
            ramp = np.clip(tt / 0.4, 0, 1) ** 1.5 * np.clip((e - t[sel]) / 0.1, 0, 1)
            rate = float(vdef.get("vibratoRate", 5.4)) + 0.3 * np.sin(2 * np.pi * 0.6 * tt + m)
            vv = (vb / 100.0) * ramp * np.sin(2 * np.pi * np.cumsum(rate) * FP / 1000)
            out[sel] += vv; vibarr[sel] += vv
    # 2026-11-07 プロの歌声合成（Synthesizer V の「自動の歌い回し」）にならった、人の歌い方の細かい揺れ（"auto": 0〜1。使う曲だけ）
    #   ・準備: 上へ動く前にほんの少し下がり、下へ動く前にほんの少し上がる（音の移りの直前 0.08 秒）
    #   ・出だしのずれ: 音の頭が −15〜+8 セントずれて、0.12 秒で正しい高さに落ちつく（音ごとに違う）
    #   ・句の終わり: フォールのない句の最後の音は、終わり 0.12 秒で 25 セントだけ力が抜けて下がる
    #   ・ビブラート: 深さを音ごとに ±20%（上で vb に掛ける代わりに、ここで足し引きする）
    au = float(vdef.get("auto", 0.0))
    if au > 0:
        for i, ev in enumerate(events):
            s, e, m = ev["s"], ev["e"], ev["m"]; d = e - s
            if i > 0:
                pv = events[i - 1]
                if s - pv["e"] <= 0.25 and pv["m"] != m:
                    sgn = 1 if m > pv["m"] else -1
                    sel = (t >= s - 0.13) & (t < s - 0.03)
                    x = np.clip((t[sel] - (s - 0.13)) / 0.1, 0, 1)
                    out[sel] -= au * sgn * 0.12 * np.sin(np.pi * x)
            dev = au * rng.uniform(-0.15, 0.08)
            sel = (t >= s) & (t < s + 0.12)
            out[sel] += dev * (1 - np.clip((t[sel] - s) / 0.12, 0, 1)) ** 2
            nxt = events[i + 1] if i + 1 < len(events) else None
            if (nxt is None or nxt["s"] - e > 0.25) and "\\" not in ev["fl"] and d >= 0.3:
                sel = (t >= e - 0.12) & (t < e)
                out[sel] -= au * 0.25 * np.clip((t[sel] - (e - 0.12)) / 0.12, 0, 1) ** 2
        k = rng.uniform(0.8, 1.2)
        out += (k - 1) * vibarr * au
    # 2026-12-31 人間「音程ってこんな感じに調整してる？」（Synthesizer V で、1音ずつ手で描いた音程の線の画面）: 線を自由に描く（"draw"。書いた曲だけ）
    #   ev["draw"] = [線, …]。線 = [[どこから, 秒, 半音], …]（どこから: 0＝音のはじまり・1＝音の終わり）。点のあいだは、なめらかにつなぐ。線どうしは足し算
    if any(ev.get("draw") for ev in events):
        from scipy.interpolate import PchipInterpolator
        for ev in events:
            for ln in ev.get("draw") or ():
                P = sorted((ev["e" if a_ else "s"] + float(x_), float(y_)) for a_, x_, y_ in ln); X_, Y_ = [], []
                for x_, y_ in P:
                    if X_ and x_ - X_[-1] < 0.004: continue
                    X_.append(x_); Y_.append(y_)
                if len(X_) < 2: continue
                sel = (t >= X_[0]) & (t <= X_[-1])
                if sel.any(): out[sel] += PchipInterpolator(X_, Y_)(t[sel])
    drift = np.convolve(rng.standard_normal(n), np.ones(80) / 80, mode="same") * 0.35
    pitch_curve.vibpart = vibarr
    HP = float(vdef.get("humanPitch", 0.0))
    if HP > 0:
        # 音の中のこまかいゆれ（2026-11-17）: お手本の人の歌は、音の中で 17〜34 セントゆれている（自分の歌は 7〜10 セントで、まっすぐすぎた）。
        #   ・ゆっくりしたふらつき（1〜3Hz）・のどのふるえ（5〜6Hz のごく浅いゆれ。音ごとに大きさが違う）・こまかいざらつき（8Hz より上）
        r2 = np.random.default_rng(int(rng.integers(1 << 30)))
        def band(lo, hi):
            w = r2.standard_normal(n); sos = signal.butter(2, [lo * 2 * FP / 1000, hi * 2 * FP / 1000], "band", output="sos"); y = signal.sosfiltfilt(sos, w); return y / (np.std(y) + 1e-9)
        slow = band(0.8, 3.0) * 0.09; fine = band(8.0, 20.0) * 0.04
        mv = np.zeros(n)
        for ev in events:
            d = ev["e"] - ev["s"]
            if d < 0.18: continue
            sel = (t >= ev["s"]) & (t < ev["e"]); tt_ = t[sel] - ev["s"]
            a_ = r2.uniform(0.06, 0.17) * min(1.0, d / 0.4); f_ = r2.uniform(5.0, 6.3); ph_ = r2.uniform(0, 6.28)
            mv[sel] += a_ * np.clip(tt_ / 0.12, 0, 1) * np.sin(2 * np.pi * f_ * tt_ + ph_)
        lw = np.ones(n)                                    # 短い音（0.3 秒より短い）ではゆれを半分に
        for ev in events:
            if ev["e"] - ev["s"] < 0.3: lw[(t >= ev["s"]) & (t < ev["e"])] = 0.5
        out = out + HP * ((slow + fine) * lw + mv)
    return t, out + drift

def interp_map(mp, x, default):
    """[[拍, 値], ...] を x 拍で読む（間はなめらかに）"""
    if not mp: return default
    xs = [float(a) for a, _ in mp]; ys = [float(b) for _, b in mp]
    return float(np.interp(x, xs, ys))

# ---------- 1 音分をつくる ----------
def _frames(oto, tau, L, P_out, C_out):
    """oto の音を出力の時刻 tau（ms）へ写す。先行発声の点（母音の頭）と子音の終わりを、出力の P_out・C_out にそろえる"""
    f0o, sp, ap, sr = analyze(oto["wav"])
    nfr = len(f0o); total_ms = nfr * FP
    s0 = oto["offset"]; C = oto["consonant"]; P = min(oto["pre"], C)
    end = s0 - oto["cutoff"] if oto["cutoff"] < 0 else total_ms - oto["cutoff"]
    end = min(max(end, s0 + C + 20), total_ms - FP)
    if L <= C_out + 10:
        src = s0 + tau * (C / max(L, 1))
    else:
        xo = [0.0, P_out, C_out, L]; xs = [s0, s0 + P, s0 + C, end]
        if not (P_out < C_out): xo = [0.0, C_out, L]; xs = [s0, s0 + C, end]
        src = np.interp(tau, xo, xs)
    fi = np.clip(src / FP, 0, nfr - 1.001)
    i0 = fi.astype(int); w = (fi - i0)[:, None]
    lsp = np.log(np.maximum(sp, 1e-12))
    lsp2 = lsp[i0] * (1 - w) + lsp[i0 + 1] * w
    ap2 = ap[i0] * (1 - w) + ap[i0 + 1] * w
    fo = f0o[np.round(fi).astype(int)]
    return lsp2, ap2, fo, sr

def render_piece(oto, out_len, f0_target, vel, sr_out, opts=None):
    """oto の音を、出力の長さ out_len 秒に合わせて伸ばし、f0_target（Hz の配列、5ms ごと）の音程で作る。
    oto に "_blend": (別の声の oto, 重み) があれば、2つの声の「声の形（スペクトル包絡）」を混ぜてから 1 回だけ作る
    （波形を2本重ねると、子音が二重になって雑音のように聞こえるため）"""
    C = oto["consonant"]
    L = out_len * 1000
    k = len(f0_target)
    tau = np.arange(k) * FP
    # 先行発声を縮めたとき（短い音が続くとき）は、子音も同じ割合で縮める。縮めないと母音の頭がうしろにずれて、
    #   リズムが「引っかかる」（2026-10-19、人間「霧の底に眠るがなめらかじゃない」）
    P_out = min(oto.get("_pre_out", oto["pre"]), C)
    fs = P_out / max(min(oto["pre"], C), 1e-6)
    C_out = C * fs if fs < 0.999 else C
    C = C_out
    lsp2, ap2, fo, sr = _frames(oto, tau, L, P_out, C_out)
    bl = oto.get("_blend")
    if bl:
        o2, wgt = bl
        l2, a2, f2, sr2 = _frames(o2, tau, L, P_out, C_out)
        if sr2 == sr and l2.shape == lsp2.shape:
            # 2つの声の大きさの差は、母音のところの平均でそろえてから混ぜる
            vm = (fo > 0) & (f2 > 0)
            if vm.any():
                d = np.mean(l2[vm]) - np.mean(lsp2[vm]); l2 = l2 - d * 0.6
            if (float((opts or {}).get("sCons", 0.0)) > 0 and (opts or {}).get("_lyric", "")[:1] in SROW | ZROW) or (float((opts or {}).get("consMain", 0.0)) > 0 and is_unvoiced_cons((opts or {}).get("_lyric", ""))): wgt = (wgt * np.clip((tau - (P_out - 25)) / 45, 0, 1))[:, None]      # さ行と、ざ・だ・が・ば行の子音の所だけは、もう1つの声を混ぜない（下の sCons）。"consMain": 1 なら、か・た・は・ぱ行も
            lsp2 = lsp2 * (1 - wgt) + l2 * wgt
            ap2 = ap2 * (1 - wgt) + a2 * wgt
            fo = np.where(fo > 0, fo, np.where(f2 > 0, 0, 0))
    sp2 = np.exp(lsp2)
    # 連続音の頭（前の母音の部分）が、録音で「ひ」などのあとのため、かすれた息の音になっていることがある
    #   （例: 「い み」は「いひみ」から切り出していて、頭の「い」が息まじり）。重ねたときに「ザー」と雑音に聞こえるので、
    #   頭の部分の「かすれ」を、この音の母音（伸ばす部分）と同じくらいまでに抑える
    head = (tau < min(oto["ovl"] + 50, max(P_out - 20, 0))) & (fo > 0)
    tailv = (tau >= C) & (fo > 0)
    if head.any() and tailv.sum() >= 3:
        ref = np.median(ap2[tailv], axis=0)
        ap2 = np.where(head[:, None], np.minimum(ap2, ref[None, :] + 0.12), ap2)
    voiced = fo > 0
    # 有声・無声の見直し: 声の高さの分析（harvest）は、サ行・カ行・ハ行の「息の音」まで有声と言うことがある。
    #   有声のまま作ると、息の音が「ジジジ」というパルスの列になり、声でないひずみに聞こえる（2026-10-18、人間「声じゃないような歪」）。
    #   1〜4kHz のかすれ（非周期性）が大きいコマは無声にする
    nb1 = ap2.shape[1]; fq1 = np.arange(nb1) * (sr / 2) / (nb1 - 1)
    mid = (fq1 > 1000) & (fq1 < 4000)
    apm = ap2[:, mid].mean(1)
    vfix = bool((opts or {}).get("voicingFix", True))
    # 2026-11-13（人間「吐息のノイズ」→ 調べた原因1。docs/sound/composer-preferences.md）: この見直しを「前の母音の部分」にもかけていたので、
    #   「い→ひ」などで、きれいに声が出ている前の母音を 100ms も息だけの音に作り変えていた（母音と同じ大きさのささやきになる）。
    #   → 見直すのは子音のあたりだけ。前の母音の部分（重なり＋40ms まで、または先行発声の 60ms 前まで）は、もとの録音の「声あり」をそのまま使う。今後ここを外さない
    prev_vowel = tau < min(oto["ovl"] + 40, max(P_out - 60, 0))
    if vfix and is_unvoiced_cons((opts or {}).get("_lyric", "")): voiced = voiced & ((apm < 0.5) | prev_vowel)   # 息の子音のときだけ・子音のあたりだけ
    # 母音（先行発声の少しあと〜）は、歌なので必ず声にする。日本語の「き」「く」「し」などは、録音で母音が
    #   ささやき声（無声化）になっていて、そのままだと「フーッ」と息を吹きかけるような音になる（2026-10-18、人間「息を吹きかけるようなノイズ」）
    force = (tau >= (P_out + 45)) if vfix else np.zeros(k, bool)
    voiced = voiced | force
    fo = np.where(voiced, np.where(fo > 0, fo, f0_target), 0.0)
    # 母音らしいコマ（声の大きさが母音に近い）だけを「整える」対象にする
    en = lsp2.max(1) if lsp2.ndim == 2 else np.zeros(k)
    vref = np.percentile(en[voiced], 80) if voiced.sum() > 3 else 0
    vowelish = (voiced & (en > vref - np.log(10 ** (8 / 10)))) | force
    # ラ・ナ・マ・ヤ・ワ行などの有声の子音は、子音の所も「声」として整える（「り」の頭がザラつくため）
    if not is_unvoiced_cons((opts or {}).get("_lyric", "x")): vowelish = vowelish | voiced
    # ざ・だ行のこすれる音・はじける音（2026-12-28）: 上の整理が、ざ・じ・ど の子音の「ザッ」「ドッ」（かすれの成分）まで、きれいに消していた。
    #   そのため「ひざ」が「ひら」、「どさり」が「ロザリ」、「じぶん」が「いぶん」に聞こえていた。"zCons": 1〜3 を書いた歌だけ、この行の子音の所を、もとの録音のまま残す（1 より大きいと、1.5〜10kHz を強める）
    zc = float((opts or {}).get("zCons", 0.0)); cz = np.zeros(k, bool)
    if zc > 0 and (opts or {}).get("_lyric", "")[:1] in ZROW: cz = (tau < P_out + 15) & ~(tau < min(oto["ovl"] + 40, max(P_out - 110, 0))); vowelish = vowelish & ~cz
    # 母音の「かすれ」の整理: WORLD の分析では、テトの「い」などで高い音のかすれ（非周期性）が 1 コマごとにばらつき、
    #   作り直すと「サー」というザラついた雑音に聞こえる（2026-10-18、人間「空のあとに雑音」）。
    #   有声のところだけ、時間方向にならし（約 45ms）、周波数ごとの上限で抑える。clean=0 で止める
    cl = float((opts or {}).get("clean", 1.0))
    if cl > 0 and voiced.sum() > 3:
        nb0 = ap2.shape[1]; fq = np.arange(nb0) * (sr / 2) / (nb0 - 1)
        from scipy.ndimage import uniform_filter1d
        sm = uniform_filter1d(ap2, 9, axis=0, mode="nearest")
        capf = 0.03 + 0.42 * np.clip((fq - 1800) / 6500, 0, 1)
        cleaned = np.minimum(sm, capf[None, :])
        ap2 = np.where(vowelish[:, None], ap2 * (1 - cl) + cleaned * cl, ap2)
    # 元の録音の細かい揺れを、少しだけ残す
    med = np.median(fo[voiced]) if voiced.any() else 0
    jit = np.ones(k)
    if med > 0:
        r = np.where(voiced, fo / med, 1.0)
        w = max(1, min(15, len(r)))   # 2026-10-22 とても短い音（16分）で、窓が音より長いと形が合わず止まっていた
        r = r / np.convolve(r, np.ones(w) / w, mode="same")
        jit = np.clip(r, 0.985, 1.015) ** 0.6
    f0 = np.where(voiced, f0_target * jit, 0.0)
    o = opts or {}
    nb = sp2.shape[1]; freqs = np.arange(nb) * (sr / 2) / (nb - 1)
    # 声の明るさ（フォルマント）: 1.0=そのまま。1.04〜1.08 で、のどの響きが少し高く・軽く、透き通った声になる
    fm = float(o.get("formant", 1.0))
    if abs(fm - 1.0) > 1e-3:
        src_bins = np.clip(np.arange(nb) / fm, 0, nb - 1)
        lo = np.floor(src_bins).astype(int); hi = np.minimum(lo + 1, nb - 1); ww = src_bins - lo
        lsp2 = np.log(np.maximum(sp2, 1e-12))
        sp2 = np.exp(lsp2[:, lo] * (1 - ww) + lsp2[:, hi] * ww)
        ap2 = ap2[:, lo] * (1 - ww) + ap2[:, hi] * ww
    # 息まじり（breathy）: 0〜0.5。2kHz より上の「かすれ」を少し増やして、ふわっと抜ける声に
    br = float(o.get("breathy", 0.0))
    if br > 0:
        wgt = np.clip((freqs - 1500) / 4000, 0, 1) * br
        ap2 = ap2 + (1 - ap2) * wgt[None, :] * 0.6
    # 2026-11-07 人間「テトの歌にもノイズあったし」: 母音の間ずっと、倍音と倍音のすきま（5kHz より上）に「サー」というかすれ（雑音の成分）が
    #   入っていて、明るくする EQ（高い音を +10dB）で持ち上がり、ノイズに聞こえていた。"hiClean": 0〜1 で、声が出ている所（有声）の
    #   4kHz より上の雑音の成分だけを減らす（倍音＝声の明るさはそのまま。子音の「サ」「シ」などは有声でないので変わらない）
    hc = float(o.get("hiClean", 0.0))
    if hc > 0:
        vmask = ((f0 > 0) & ~cz).astype(float)[:, None]
        wgt = np.clip((freqs - 3000) / 2500, 0, 1)[None, :] * hc
        ap2 = ap2 * np.clip(1 - vmask * wgt * 0.85, 0.02, 1)   # hiClean は 1 より大きくしてもよい（1.15 で、高い所のかすれをほぼ全部とる）
    # 子音の強さ: 子音（伸ばさない部分）だけ大きく。「ぶ」「ば」などが埋もれないように
    cg = float(o.get("consonant", 1.0))
    if is_unvoiced_cons(o.get("_lyric", "")): cg = 1.0   # カ・サ・タ・ハ・パ行は強めない（破裂の「プチッ」になる）
    # ら行だけの子音の強さ（2026-12-25）: "rCons" を書いた歌だけ。ら行ははじく音が短いので、強めると「ら」が「だ」に聞こえる。書いていない歌は、これまでと同じ
    if o.get("rCons") is not None and o.get("_lyric", "")[:1] in "らりるれろ": cg = float(o["rCons"])
    # は行だけの子音の強さ（2026-12-28）: "hCons" を書いた歌だけ。「へたくそ」が「えたくそ」、「ほんもの」が「おんもの」に聞こえるため。
    #   は行は息の音だけで、破裂の「プチッ」はないので、強めてよい（2.0 で 約 +6dB）。書いていない歌は、これまでと同じ
    if o.get("hCons") is not None and o.get("_lyric", "")[:1] in "はひへほ": cg = float(o["hCons"])
    # 息の子音（か・さ・た・は行、「ち」「つ」など）のやわらかさ（2026-11-13）: "softCons": 0〜1。子音の部分だけを小さくする（0.5 で 約 −6dB）。
    #   速い曲で「ち」「し」が続くと、子音が母音と同じくらいの大きさで並んで、息のノイズに聞こえるため。母音は変えない
    sc_ = float(o.get("softCons", 0.0))
    if o.get("softTsu") and o.get("_lyric", "")[:1] == "つ": sc_ = max(sc_, float(o["softTsu"]))      # 「つ」が何度も続く所（「ツーツートツーツー」など）だけ、子音をやわらかく（2026-12-28。書いた歌だけ）
    if sc_ > 0 and is_unvoiced_cons(o.get("_lyric", "")):
        cm2 = (tau < min(C_out, L)).astype(float); cm2 = np.convolve(cm2, np.ones(5) / 5, mode="same")
        sp2 = sp2 * (1 - (1 - (1 - sc_) ** 2) * cm2[:, None])
    if abs(cg - 1.0) > 1e-3:
        cmask = (tau < min(C, L)).astype(float)
        cmask = np.convolve(cmask, np.ones(5) / 5, mode="same")
        # 高い帯域（サ行の「スー」）は強めない（強めると、かすれた雑音に聞こえる）
        fw = np.clip((6000 - freqs) / 3000, 0, 1)
        sp2 = sp2 * (1 + (cg ** 2 - 1) * cmask[:, None] * fw[None, :])
    if zc > 1 and cz.any():
        cm3 = np.convolve(cz.astype(float), np.ones(3) / 3, mode="same"); sp2 = sp2 * (1 + (zc ** 2 - 1) * cm3[:, None] * (np.clip((freqs - 1200) / 1200, 0, 1) * np.clip((11000 - freqs) / 2500, 0, 1))[None, :])
    # さ行の子音（2026-12-28）: ウィスパーの声で「さんじゅうびょう」が「はんじゅくよ」に聞こえた。調べると、混ぜている、やわらかい声のさ行が弱いうえに、
    #   あとの整理（デクリック・息の音の整理）が、句のはじめの「サ」を息と見なして下げていた。"sCons": 1〜2 を書いた歌だけ、子音の所は元の声だけで作り、整理もかけない（1 より大きいと、2.5〜11kHz を強める）
    if float(o.get("sCons", 0.0)) > 1 and o.get("_lyric", "")[:1] in SROW:
        cm4 = np.convolve((tau < max(P_out - 5, 10)).astype(float), np.ones(3) / 3, mode="same"); sp2 = sp2 * (1 + (float(o["sCons"]) ** 2 - 1) * cm4[:, None] * (np.clip((freqs - 2500) / 1500, 0, 1) * np.clip((12000 - freqs) / 2500, 0, 1))[None, :])
    # 強弱（フォルテ・ピアノ）: 強いほど明るく、弱いほどやわらかく息まじりに
    dyn = float(o.get("_dyn", 0.0))
    if abs(dyn) > 1e-3:
        tilt = (2.0 if dyn > 0 else 1.5) * dyn * np.clip(np.log2(np.maximum(freqs, 1) / 800) / 3, 0, 1)
        sp2 = sp2 * (10 ** (tilt / 10))[None, :]
    if o.get("_params"):
        # 1 本の声として合成するため、波形ではなく「声の設計図」（音程・スペクトル・かすれ）を返す
        # 録音ごとの大きさのちがいをそろえる: 母音の所の大きさを、どの音でも同じにしてから強弱をかける
        #   （音源の録音は1つずつ大きさがちがい、そのままだと 1 音ごとに急に大きく・小さくなる。2026-10-19）
        vm = (tau >= C) & (f0 > 0)
        if vm.sum() < 2: vm = f0 > 0                      # 母音が短い・息を抜く音（母音 R）など
        if vm.sum() < 2: vm = np.ones(len(f0), bool)
        E_ = sp2[vm].sum(1)
        # 息を抜く音（母音 R）は、だんだん小さくなる録音なので、いちばん大きい所（頭の母音）を基準にする
        ev = np.max(E_) if o.get("_tail") else np.median(E_)
        sp2 = sp2 * (VOWEL_REF / (ev + 1e-20))
        g = vel * 10 ** (dyn * 8 / 20)
        sp2 = sp2 * g * g
        # 子音の破裂（k・t・p）を、母音の大きさに合わせて抑える
        E = sp2.sum(1); kc = tau < C
        if kc.any() and (~kc).sum() > 2:
            ref = np.median(E[~kc]) * float(o.get("burst", 0.9)) ** 2
            sc = np.minimum(1.0, ref / (E + 1e-20)); sc[~kc] = 1.0
            sp2 = sp2 * sc[:, None]
        return {"f0": f0, "sp": sp2, "ap": np.clip(ap2, 0, 1), "sr": sr}
    y = pw.synthesize(np.ascontiguousarray(f0, dtype=np.float64), np.ascontiguousarray(sp2, dtype=np.float64), np.ascontiguousarray(np.clip(ap2, 0, 1), dtype=np.float64), sr, FP)
    if sr != sr_out:
        y = signal.resample_poly(y, sr_out, sr)
    # 子音の破裂（k・t・p の「パチッ」）を、母音の大きさに合わせて抑える（2026-10-18、人間「細かいノイズが何回か」）
    cs = int(min(C, L) / 1000 * sr_out)
    if cs > 10 and len(y) > cs + 100:
        vr = np.sqrt(np.mean(y[cs:] ** 2)) + 1e-9
        w1 = max(1, int(0.001 * sr_out))
        env = np.sqrt(np.convolve(y[:cs] ** 2, np.ones(w1) / w1, mode="same")) + 1e-9
        lim = vr * float(o.get("burst", 0.9))
        g = np.minimum(1.0, lim / env)
        # なめらかに（すぐ下げ、ゆっくり戻す）
        gs = np.empty_like(g); cur = 1.0
        for i in range(len(g)):
            cur = g[i] if g[i] < cur else cur + (g[i] - cur) * 0.004
            gs[i] = cur
        y[:cs] *= gs
    return y * vel * 10 ** (dyn * 8 / 20)

VOWEL_REF = 1.0
UNV = set("かきくけこさしすせそたちつてとはひふへほぱぴぷぺぽ")
ZROW = set("ざじずぜぞだぢづでどがぎぐげごばびぶべぼ")
SROW = set("さしすせそ")
def is_unvoiced_cons(ly):
    return bool(ly) and ly[0] in UNV

def breath_in(sr, length=0.26, seed=0):
    """息を吸う音（やわらかい雑音）"""
    r = np.random.default_rng(seed); n = int(length * sr)
    x = r.standard_normal(n)
    b, a = signal.butter(2, [900 / (sr / 2), 5200 / (sr / 2)], "band"); x = signal.lfilter(b, a, x)
    env = np.sin(np.linspace(0, np.pi, n)) ** 1.5 * np.linspace(0.6, 1.0, n)
    return x * env / (np.max(np.abs(x)) + 1e-9)

def tempo_clock(bpm, tempo=None, beats=4):
    """拍 → 秒（作曲ソフトの tempo-map.ts と同じ計算。ramp は 1/8 拍ごとの階段）。
    2026-10-26 人間（02）「歌の音程もこれで合ってるのか気になってきた」→ 調べると、テンポが途中で変わる曲（02・05・16・21）で、
    歌だけが一定のテンポで計算されていて、伴奏とずれていた（02 は前奏が 80 なので、歌が 6.6 秒早く入っていた）"""
    if not tempo: return lambda b: b * 60.0 / bpm
    segs = [[0.0, float(bpm)]]
    def put(beat, v):
        beat = max(0.0, round(beat * 1e6) / 1e6); v = max(20.0, min(300.0, float(v)))
        if beat <= segs[-1][0] + 1e-9: segs[-1][1] = v; return
        if abs(segs[-1][1] - v) < 1e-9: return
        segs.append([beat, v])
    pts = sorted(({"beat": (round(float(x["bar"])) - 1) * beats, "bpm": float(x["bpm"]), "ramp": float(x.get("ramp", 0) or 0) * beats} for x in tempo), key=lambda p: p["beat"])
    for p in pts:
        frm = segs[-1][1]; ramp = p["ramp"]
        if ramp > 0:
            n = max(1, math.ceil(ramp / 0.125 - 1e-9))
            for i in range(n): put(p["beat"] + i * ramp / n, frm + (p["bpm"] - frm) * ((i + 0.5) / n))
            put(p["beat"] + ramp, p["bpm"])
        else: put(p["beat"], p["bpm"])
    sec = [0.0]
    for i in range(1, len(segs)): sec.append(sec[-1] + (segs[i][0] - segs[i - 1][0]) * 60.0 / segs[i - 1][1])
    def f(b):
        b = max(0.0, b); i = len(segs) - 1
        while i > 0 and segs[i][0] > b + 1e-12: i -= 1
        return sec[i] + (b - segs[i][0]) * 60.0 / segs[i][1]
    return f

def build_vocal(vdef, bpm, bank, sr_out, total_sec=None, seed=1, tempo=None, beats=4):
    notes = parse_notes(vdef["notes"])
    spb = 60.0 / bpm
    b2s = tempo_clock(bpm, tempo, beats)
    rng = np.random.default_rng(seed)
    # 1) 歌う音を「ひとかたまり（ピース）」にまとめる（「ー」は前の音のピースに足す）
    pieces = []  # {lyric, start, end, events:[(s,e,midi,vel)], phrase_start}
    prev_rest = True
    for n in notes:
        s, e = b2s(n["beat"]), b2s(n["beat"] + n["len"])
        if n["lyric"] is None:
            prev_rest = True; continue
        if n["lyric"] in ("ー", "-", "~") and pieces and not prev_rest and not pieces[-1].get("sok"):
            pieces[-1]["end"] = e; pieces[-1]["events"].append((s, e, n["midi"], n["vel"], n["fl"], n["beat"])); continue
        if n["lyric"] in ("ー", "-", "~"):          # 休みや「っ」のあとの「ー」: 「あ」で歌わず、前の母音のまま入り直す（2026-11-30）
            n = {**n, "lyric": _VOWEL_KANA.get(pieces[-1]["vowel_hint"] if pieces else "a", "あ")}
        after_sok = bool(pieces) and pieces[-1].get("sok") and not prev_rest
        pieces.append({"lyric": n["lyric"], "start": s, "end": e, "events": [(s, e, n["midi"], n["vel"], n["fl"], n["beat"])], "head": prev_rest, "beat": n["beat"],
                       "after_sok": after_sok, "vowel_hint": vowel_of(n["lyric"], pieces[-1]["vowel_hint"] if pieces else "a")})
        if n.get("sok"): pieces[-1]["sok"] = True
        prev_rest = False
    apply_sokuon(pieces)
    if not pieces: return np.zeros((int(sr_out * (total_sec or 1)), 2))
    # 2) 音を選ぶ・前の母音（blend があれば、もう1つの声の同じ音も選んでおく）
    bl = vdef.get("blend")
    bank2 = Bank(bl.get("voice", "teto-soft")) if bl else None
    bamt = float(bl.get("amount", 0.5)) if bl else 0.0
    pv = None
    for p in pieces:
        if p["head"] or p.get("after_sok"): pv = None      # 「っ」のあとは、息を止めてから子音で入り直す（前の母音からつながる連続音を使わない）
        oto, kind = bank.pick(p["lyric"], pv)
        if oto is None:
            print(f"注意: 音源に「{(pv + ' ') if pv else ''}{p['lyric']}」がありません。「あ」で代わりに歌います", file=sys.stderr)
            oto, kind = bank.pick("あ", pv)
        if bank2 is not None:
            o2, _ = bank2.pick(p["lyric"], pv)
            if o2: oto = {**oto, "_blend": (o2, bamt)}
        p["oto"] = oto; p["kind"] = kind
        pv = vowel_of(p["lyric"], pv or "a")
        p["vowel"] = pv
    # 3) 先行発声・オーバーラップを、前の音の長さに合わせて縮める（UTAU と同じ考え方）
    for i, p in enumerate(pieces):
        pre, ovl = p["oto"]["pre"] / 1000, p["oto"]["ovl"] / 1000
        if i > 0 and not p["head"] and not p.get("after_sok"):
            q = pieces[i - 1]; room = (q["end"] - q["start"]) * 0.5
            if pre - ovl > room > 0:
                f = room / (pre - ovl); pre *= f; ovl *= f
        p["pre"], p["ovl"] = pre, max(ovl, 0.004)
        if pre < p["oto"]["pre"] / 1000 - 1e-4:
            p["oto"] = {**p["oto"], "_pre_out": pre * 1000}
    build_vocal.sibs = [(p["start"] - p["pre"], p["start"] + 0.01) for p in pieces if p["lyric"][:1] in SROW | ZROW]      # さ行の子音の時間（sCons を書いた歌だけで使う）
    last_end = max(p["end"] for p in pieces)
    total = max(total_sec or 0, last_end + 1.5)
    vib0 = float(vdef.get("vibrato", 16)); scoop0 = float(vdef.get("scoop", 0.0))
    events, prevm = [], None
    DRW = sorted((float(b_), d_) for b_, d_ in vdef.get("draw", ())); DRB = [b_ for b_, _ in DRW]      # 手で描いた音程の線: [[拍, {"p": [線, …], "v": 自動のビブラートの深さの倍率, "s": 自動のしゃくりの倍率}], …]
    def drawn(bt_):
        import bisect
        i_ = bisect.bisect_left(DRB, bt_ - 0.04); return DRW[i_][1] if i_ < len(DRB) and abs(DRB[i_] - bt_) <= 0.04 else None
    for p in pieces:
        for k, (s, e, m, v, fl, bt) in enumerate(p["events"]):
            vb = interp_map(vdef.get("vibratoMap"), bt, vib0) * (1.6 if "~" in fl else 1.0)
            sc = 0.0
            if "/" in fl: sc = float(vdef.get("slashScoop", 1.4))   # "/" のしゃくりの深さ（半音。既定 1.4＝これまでどおり。プロの目安は 0.5〜1.0）
            elif scoop0 > 0 and k == 0 and (p["head"] or (prevm is not None and m - prevm >= 4 and e - s >= 0.35)): sc = scoop0
            dw = drawn(bt) if DRW else None
            if dw: vb *= float(dw.get("v", 1.0)); sc *= float(dw.get("s", 1.0))
            events.append({"s": s, "e": e, "m": m, "fl": fl, "vib": vb, "scoop": sc, **({"draw": dw["p"]} if dw else {})})
            prevm = m
    t, semis = pitch_curve(events, total, rng, vdef)
    semis = semis + float(vdef.get("transpose", 0))
    hz = 440.0 * 2 ** ((semis - 69) / 12)
    out = np.zeros(int(total * sr_out) + sr_out)
    # 4) ピースごとの「声の設計図」を、フレーズごとに 1 本につないでから、まとめて合成する
    #    （波形を重ねると、つなぎ目で 2 つの声が二重になって「引っかかる」ため。2026-10-19）
    NF = len(hz)
    phrases, cur = [], []
    for i, p in enumerate(pieces):
        if p["head"] and cur: phrases.append(cur); cur = []
        cur.append(i)
    if cur: phrases.append(cur)
    rel_rng = np.random.default_rng(seed + 7717)
    for ph in phrases:
        items = []   # (k0, params, env)
        for i in ph:
            p = pieces[i]
            a = p["start"] - p["pre"]
            nxt = pieces[i + 1] if i + 1 < len(pieces) else None
            joined = nxt is not None and not nxt["head"] and not p.get("sok")
            LG = float(vdef.get("legato", 0.0))   # 2026-10-26: つなぎ目の重ね（秒）を足して、前の音の母音から次の音へなめらかに移る
            if joined: b = nxt["start"] - nxt["pre"] + nxt["ovl"] + LG
            ER = float(vdef.get("endRelease", 0.0)); ext_ = 0.12
            if not joined and ER > 0:
                # 2026-11-17 人間「歌の余韻が素人っぽく」: 句の終わりが、どの音も同じ 0.1 秒で切れていた（測ると 97〜100 ミリ秒で全部同じ）。
                #   のばした音ほど長く、句ごとに少しずつ違う長さで消えるようにする（"endRelease": 0〜1。使う曲だけ）
                dl_ = min((p["end"] - p["start"]) / 0.8, 1.0)
                ext_ = 0.12 + ER * (0.06 + 0.20 * dl_) * rel_rng.uniform(0.75, 1.3)
            if p.get("sok"): ext_ = 0.012                     # 「っ」: 余韻をのばさず、ここで息を止める
            if joined: pass
            else: b = p["end"] + ext_          # フレーズの終わりは、母音をそのまま自然に消す（息の音を足すと「ふっ」と引っかかるため）
            b = max(b, a + 0.05)
            k0 = int(round(a * 1000 / FP)); k1 = int(round(b * 1000 / FP))
            ft = hz[np.clip(np.arange(k0, k1), 0, NF - 1)]
            vel = np.mean([ev[3] for ev in p["events"]])
            dyn = interp_map(vdef.get("dynamics"), p["beat"], 0.0) + 0.25 * (vel - 1) / 0.18 * 0.5
            po = {**vdef, "_dyn": float(np.clip(dyn, -1, 1)), "_lyric": p["lyric"], "_params": True}
            pr = render_piece(p["oto"], (k1 - k0) * FP / 1000, ft, vel, sr_out, po)
            n = len(pr["f0"]); env = np.ones(n)
            # 2026-11-08 人間「白い息のリテイクですが、歌い始めにノイズがあります」: 母音から始まる句（「え」など）は、無音から 14ms で
            #   一気に立ち上がり「プツッ」と聞こえた。"headFade"（秒。既定 0.02＝これまでどおり）で、句の頭の入りをやわらかくできる。使う曲だけ
            hf_ = float(vdef.get("headFade", 0.02)) if p["lyric"] in VOWEL_HEADS else 0.02
            fi = max(1, int(round(((p["ovl"] + LG) if not (p["head"] or p.get("after_sok")) else (hf_ if p["head"] else 0.008)) * 1000 / FP)))
            fi = min(fi, n); env[:fi] = np.sin(np.linspace(0, np.pi / 2, fi + 1)[1:]) ** 2
            fo = max(1, int(round(((nxt["ovl"] + LG) if joined else (0.025 if p.get("sok") else (0.20 + (ext_ - 0.12) * 1.6))) * 1000 / FP))); fo = min(fo, n)
            env[n - fo:] *= np.cos(np.linspace(0, np.pi / 2, fo + 1)[:-1]) ** 2
            items.append((k0, pr, env))
            if not joined and not p.get("sok") and vdef.get("tails", False):
                tl = bank.tail(p["vowel"])
                if tl and bank2 is not None:
                    t2 = bank2.tail(p["vowel"])
                    if t2: tl = {**tl, "_blend": (t2, bamt)}
                if tl:
                    ta = p["end"] - tl["pre"] / 1000; tb = p["end"] + float(vdef.get("tailLen", 0.12))
                    kk0 = int(round(ta * 1000 / FP)); kk1 = int(round(tb * 1000 / FP))
                    ft2 = hz[np.clip(np.arange(kk0, kk1), 0, NF - 1)]
                    pr2 = render_piece(tl, (kk1 - kk0) * FP / 1000, ft2, vel * 0.9, sr_out, {**po, "_lyric": "", "_tail": True})
                    n2 = len(pr2["f0"]); e2 = np.ones(n2)
                    f2 = min(n2, int(round((max(tl["ovl"], 30) / 1000 + 0.03) * 1000 / FP)))
                    e2[:f2] = np.sin(np.linspace(0, np.pi / 2, f2 + 1)[1:]) ** 2
                    g2 = min(n2, int(round(110 / FP))); e2[n2 - g2:] *= np.cos(np.linspace(0, np.pi / 2, g2 + 1)[:-1]) ** 2
                    items.append((kk0, pr2, e2))
        K0 = min(k for k, _, _ in items); K1 = max(k + len(pr["f0"]) for k, pr, _ in items)
        srp = items[0][1]["sr"]; nb = items[0][1]["sp"].shape[1]
        LS = np.zeros((K1 - K0, nb)); AP = np.zeros((K1 - K0, nb)); WS = np.zeros(K1 - K0)
        FV = np.zeros(K1 - K0); WV = np.zeros(K1 - K0); WU = np.zeros(K1 - K0)
        for k, pr, env in items:
            sl = slice(k - K0, k - K0 + len(env)); w = env[:, None]
            LS[sl] += np.log(np.maximum(pr["sp"], 1e-20)) * w; AP[sl] += pr["ap"] * w; WS[sl] += env
            v = pr["f0"] > 0
            FV[sl] += np.where(v, pr["f0"], 0) * env; WV[sl] += np.where(v, env, 0); WU[sl] += np.where(v, 0, env)
        Wn = np.maximum(WS, 1e-9)
        spF = np.exp(LS / Wn[:, None]) * np.minimum(WS, 1.0)[:, None] ** 2 + 1e-16
        apF = np.clip(AP / Wn[:, None], 0, 1)
        f0F = np.where(WV > WU, FV / np.maximum(WV, 1e-9), 0.0)
        y = pw.synthesize(np.ascontiguousarray(f0F), np.ascontiguousarray(spF), np.ascontiguousarray(apF), srp, FP)
        # 1 音ずつの大きさを、強弱の設定どおりにそろえる（録音・母音・高さのちがいで急に大きく・小さくならないように。2026-10-19）
        t0s = K0 * FP / 1000
        pts = []
        for i in ph:
            p = pieces[i]
            a_ = p["start"] + 0.05 - t0s; b_ = p["end"] - 0.02 - t0s
            if b_ - a_ < 0.05: a_, b_ = p["start"] - t0s, p["end"] - t0s
            seg = y[max(0, int(a_ * srp)):max(0, int(b_ * srp))]
            if len(seg) < 64: continue
            r = 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-12)
            dyn = interp_map(vdef.get("dynamics"), p["beat"], 0.0)
            pts.append(((p["start"] + p["end"]) / 2 - t0s, r - dyn * 8, p["start"] - t0s, p["end"] - t0s))
        if len(pts) >= 1:
            ref = np.median([q[1] for q in pts])
            cx = []; cg = []
            for (c, r, s0_, e0_) in pts:
                corr = float(np.clip(ref - r, -12, 12))
                cx += [s0_ + 0.02, e0_ - 0.02]; cg += [corr, corr]
            tt = np.arange(len(y)) / srp
            gdb = np.interp(tt, cx, cg)
            k = max(1, int(float(vdef.get("gainSmooth", 0.03)) * srp)); gdb = np.convolve(np.pad(gdb, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), mode="valid")
            vm_ = voiced_mask(y, srp)                                   # 音量そろえで持ち上げるのは声の所だけ（息・子音は持ち上げない。下げるのは同じ）
            gdb = np.where(gdb > 0, gdb * vm_, gdb)
            y = y * 10 ** (gdb / 20)
        if srp != sr_out: y = signal.resample_poly(y, sr_out, srp)
        n0 = int(round(K0 * FP / 1000 * sr_out))
        if n0 < 0: y = y[-n0:]; n0 = 0
        m = min(len(y), len(out) - n0)
        out[n0:n0 + m] += y[:m]
    # 人間らしい音量のゆれ: 長い音は少しふくらんでから引く。ビブラートに合わせてわずかに大きさもゆれる
    amp = np.ones(len(t))
    ED = float(vdef.get("endDecay", 0.0))   # 句の最後の音を、後ろ半分でだんだん小さく（dB。2026-11-17。使う曲だけ）
    ends_ = []
    for i_, ev in enumerate(events):
        nx_ = events[i_ + 1] if i_ + 1 < len(events) else None
        if nx_ is None or nx_["s"] - ev["e"] > 0.2:
            ends_.append((ev["s"], ev["e"], (nx_["s"] - ev["e"]) if nx_ else 9.0))
            d_ = ev["e"] - ev["s"]
            if ED > 0 and d_ >= 0.3:
                sel = (t >= ev["s"]) & (t < ev["e"] + 0.4); x = (t[sel] - ev["s"]) / d_
                amp[sel] *= 10 ** (-ED * min(d_ / 0.8, 1.0) * np.clip((x - 0.5) / 0.5, 0, 1.3) ** 1.6 / 20)
    build_vocal.ends = ends_
    for ev in events:
        d = ev["e"] - ev["s"]
        if d < 0.6: continue
        sel = (t >= ev["s"]) & (t < ev["e"] + 0.05)
        x = (t[sel] - ev["s"]) / d
        amp[sel] *= 10 ** ((0.8 * np.sin(np.pi * np.clip(x / 0.7, 0, 1)) * (x < 0.7) - 1.0 * np.clip((x - 0.7) / 0.3, 0, 1) ** 2) / 20)
    vp = getattr(pitch_curve, "vibpart", np.zeros(len(t)))[: len(t)]
    amp *= 1 + 0.35 * vp
    ampS = np.interp(np.arange(len(out)) / sr_out, t[: len(amp)], amp)
    out = out * ampS
    # 2026-11-07 人間「このボカロ曲プロ仕様にして欲しい」: プロの調声では、句の前に「息を吸う音」を置いて人が歌っている感じを出す。
    #   "breaths": 0〜1（使う曲だけ）。句の頭（前に 0.45 秒以上の休み）の直前に、休みの長さに合わせた吸う音を、歌の平均の大きさ × 量 × 0.35 で
    br = float(vdef.get("breaths", 0.0))
    if br > 0:
        act = np.abs(out) > 1e-4
        ref = np.sqrt(np.mean(out[act] ** 2)) if act.any() else 0.05
        prev_end = -9.0
        for k, pc in enumerate(pieces):
            gap = pc["start"] - prev_end
            if pc["head"] and gap >= 0.45:
                L = min(0.34, max(0.16, gap * 0.45))
                b_ = breath_in(sr_out, L, seed=seed * 100 + k) * ref * br * 0.35 * (1.6 if gap > 1.5 else 1.0)
                n1 = int((pc["start"] - 0.04) * sr_out); n0 = n1 - len(b_)
                if n0 >= 0 and n1 <= len(out): out[n0:n1] += b_
            prev_end = pc["end"]
    return out[: int(total * sr_out)]

# ---------- 声の仕上げ（EQ・コンプ・残響） ----------
def biquad(kind, f, sr, q=0.707, db=0.0):
    A = 10 ** (db / 40); w = 2 * np.pi * f / sr; al = np.sin(w) / (2 * q); c = np.cos(w)
    if kind == "hp":
        b = [(1 + c) / 2, -(1 + c), (1 + c) / 2]; a = [1 + al, -2 * c, 1 - al]
    elif kind == "peak":
        b = [1 + al * A, -2 * c, 1 - al * A]; a = [1 + al / A, -2 * c, 1 - al / A]
    elif kind == "hshelf":
        sq = 2 * np.sqrt(A) * al
        b = [A * ((A + 1) + (A - 1) * c + sq), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - sq)]
        a = [(A + 1) - (A - 1) * c + sq, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - sq]
    return np.array(b) / a[0], np.array(a) / a[0]

def declick(x, sr, amount=1.0):
    """2026-11-07 人間「ノイズは曲全部チェックしないとダメだよ？」: 子音の頭（き・つ・ぜ など）や句の出だしで、合成の切りかわりが
    1〜2ms の「プチッ」になる所と、6kHz より上が一瞬だけとがる「パチパチ」を、その瞬間だけなめらかにする（プロのデクリックと同じ考え）。
    子音そのもの（サ行の息など）は残す: とがりが周りの 7 倍をこえる所だけ、前後 1.5ms を 5kHz より下の音と入れかえる"""
    if amount <= 0: return x
    b, a = signal.butter(2, 3000 / (sr / 2), "high"); hp = signal.lfilter(b, a, x)
    hd = np.abs(np.diff(hp, prepend=hp[0])); loc = np.convolve(hd, np.ones(int(0.01 * sr)) / int(0.01 * sr), mode="same") + 1e-7
    idx = np.where(((hd > 0.012) & (hd > 6 * loc)) | ((hd > 0.08) & (hd > 3 * loc)))[0]
    bl, al = signal.butter(4, 5000 / (sr / 2)); lp = signal.filtfilt(bl, al, x)
    w = int(0.0015 * sr); win = np.hanning(2 * w + 1) * min(1.0, amount)
    y = x.copy(); last = -10 ** 9
    for i in idx:
        if i - last < w: continue
        a0, a1 = max(0, i - w), min(len(x), i + w + 1)
        ww = win[(a0 - (i - w)):(a0 - (i - w)) + (a1 - a0)]
        y[a0:a1] = y[a0:a1] * (1 - ww) + lp[a0:a1] * ww; last = i
    # 破裂の「パッ」「プッ」（ぱ行・た行の頭）が、まわりの声の 3.5 倍をこえてとがる所は、そこだけ大きさを抑える（とがりを丸める）
    w20 = int(0.02 * sr)
    rms20 = np.sqrt(np.convolve(y * y, np.ones(w20) / w20, mode="same") + 1e-12)
    lim = 3.5 * rms20 + 0.01
    over = np.abs(y) > lim
    if over.any():
        gg = np.where(over, lim / (np.abs(y) + 1e-12), 1.0)
        from scipy.ndimage import minimum_filter1d
        gg = minimum_filter1d(gg, 2 * int(0.0007 * sr) + 1)   # 前後 0.7ms も一緒に
        gg = np.convolve(gg, np.hanning(int(0.001 * sr) + 1) / np.hanning(int(0.001 * sr) + 1).sum(), mode="same")
        y = y * (1 - (1 - gg) * min(1.0, amount))
    # パチパチ: 20ms ごとに 6kHz より上のとがり具合（尖度）を見て、とがった所だけ高い音を少し下げる
    b6, a6 = signal.butter(4, 6000 / (sr / 2), "high"); h6 = signal.filtfilt(b6, a6, y)
    n = int(0.02 * sr); g = np.ones(len(y))
    for s0 in range(0, len(y) - n, n):
        blk = h6[s0:s0 + n]; e2 = np.mean(blk ** 2)
        if e2 < 1e-10: continue
        k = np.mean(blk ** 4) / (e2 ** 2)
        if k > 20: g[s0:s0 + n] = 10 ** (-min(9.0, (k - 20) * 0.25) * amount / 20)
    g = np.convolve(g, np.ones(int(0.004 * sr)) / int(0.004 * sr), mode="same")
    return (y - h6) + h6 * g

def declick2(x, sr, amount=1.0, ratio=2.4):
    """デクリックのやり直し（2027-01-01 人間「satellite歌にノイズない？」）。前の declick は、声の1つ1つの振動の頭（1秒に400回くらいの、するどい山）まで
    「プチッ」とまちがえて、そのたびに高い音を抜いていた。とくに英語の声では、のばす音に、1秒に 6〜7 回の「チリチリ」を、かえって足していた（かける前は 1 回）。
    ここでは、前後 9ミリ秒の中に、同じくらいの大きさの山が1つもない、ひとりぼっちの山だけを直す。直し方も、抜くのではなく、まわりの山の大きさまで下げるだけ"""
    if amount <= 0 or len(x) < 2048: return x
    from scipy.ndimage import maximum_filter1d
    sos = signal.butter(2, 2500 / (sr / 2), "high", output="sos"); hp = signal.sosfiltfilt(sos, x); e = np.abs(hp); m = maximum_filter1d(e, 2 * int(.0004 * sr) + 1); I = np.nonzero((e >= m) & (e > .004))[0]
    if not len(I): return x
    a0, a1 = int(.0011 * sr), int(.009 * sr); w = int(.0011 * sr); g = np.ones(len(x)); win = np.hanning(2 * w + 1)
    for i in I:
        L, R_ = e[max(0, i - a1):max(0, i - a0)], e[i + a0:i + a1]; nb = max(L.max() if len(L) else 0, R_.max() if len(R_) else 0)
        if e[i] > ratio * nb + 1e-4: k = 1 - (1 - max(.12, 1.2 * nb / e[i])) * amount; s, t = max(0, i - w), min(len(x), i + w + 1); g[s:t] = np.minimum(g[s:t], 1 - (1 - k) * win[s - (i - w):t - (i - w)])
    return x - hp * (1 - g)

def voiced_mask(x, sr):
    """声が出ている所（音程のある所）は 1、息・子音（音程のない所）は 0 の、なめらかな目印（サンプルごと）"""
    if np.ndim(x) > 1: x = np.asarray(x).mean(1)                              # 2026-11-29: 左右2本の音が来ても落ちないように（短い試しの書き出しで落ちていた）
    N, H = 1024, int(sr * 0.005)
    if len(x) < N + H: return np.ones(len(x))
    n = 1 + (len(x) - N) // H
    idx = np.arange(N)[None, :] + (np.arange(n) * H)[:, None]
    m = np.ones(n); lo, hi = int(sr / 700), int(sr / 150)
    for a in range(0, n, 4000):
        fr = x[idx[a:a + 4000]]; fr = fr - fr.mean(1, keepdims=True)
        X = np.abs(np.fft.rfft(fr, axis=1)) ** 2
        ac = np.fft.irfft(X, axis=1); ac = ac / (ac[:, :1] + 1e-12)
        m[a:a + 4000] = np.clip((ac[:, lo:hi].max(1) - 0.4) / 0.2, 0, 1)        # 周期のはっきりさ 0.4 以下＝息、0.6 以上＝声
    m = np.convolve(m, np.ones(3) / 3, "same")
    return np.interp(np.arange(len(x)), np.arange(n) * H + N // 2, m)


def polish(x, sr, vdef):
    air = float(vdef.get("air", 1.5))
    # 2026-11-13（人間「吐息のノイズ」→ 調べた原因3）: 声を明るくする EQ（2kHz +9dB・6.5kHz から上 +10dB など）は、息の音・子音を母音より 3.6dB 多く持ち上げ、
    #   母音と同じくらい大きい息の音を 10 → 23 か所に増やしていた。→ 明るくする分（air と、この声の eq）は、声が出ている所にだけかける。
    #   音程のない所（息・子音）は、もとの録音どおりの大きさのまま。"eqVoicedOnly": false で前のとおり（使わない）
    def chain(y, a_, extra):
        for kind, f, q, db in [("hp", 110, 0.7, 0), ("peak", 280, 1.0, -2.5 - 0.5 * a_), ("peak", 3000, 0.9, 2.0), ("peak", 7200, 3.0, -2.5), ("hshelf", 10500, 0.7, a_)]:
            b, a = biquad(kind, f, sr, q, db); y = signal.lfilter(b, a, y)
        # 追加の EQ（2026-10-25 人間「この声に近づけられるかな？」→ 参考の声を測った差を埋めるため）: [["peak", Hz, Q, dB], ["hshelf", Hz, Q, dB], ...]
        for kind, f, q, db in (vdef.get("eq", []) if extra else []):
            b, a = biquad(kind, float(f), sr, float(q), float(db)); y = signal.lfilter(b, a, y)
        return y
    if vdef.get("eqVoicedOnly", True) and (vdef.get("eq") or air > 0):
        m = voiced_mask(x, sr)
        # 息・子音の側: 明るくする分はかけない。ただし低い所の持ち上げ（1kHz より下の eq）だけは同じにして、声とのつながりを保つ
        low_eq = [e for e in vdef.get("eq", []) if float(e[1]) < 1000]
        y0 = chain(x, 0.0, False)
        for kind, f, q, db in low_eq:
            b, a = biquad(kind, float(f), sr, float(q), float(db)); y0 = signal.lfilter(b, a, y0)
        x = chain(x, air, True) * m + y0 * (1 - m)
    else:
        x = chain(x, air, True)
    # ディエッサー: サ行・シ・ツの「シー」が強すぎる所だけ、4.5kHz より上を下げる（最大 -9dB）
    b, a = signal.butter(4, 4500 / (sr / 2), "high"); hi = signal.lfilter(b, a, x); lo = x - hi
    w5 = int(0.005 * sr)
    eh = np.sqrt(np.convolve(hi * hi, np.ones(w5) / w5, mode="same") + 1e-12)
    ea = np.sqrt(np.convolve(x * x, np.ones(w5 * 8) / (w5 * 8), mode="same") + 1e-12)
    ratio_db = 20 * np.log10(eh / ea)
    red = np.clip(ratio_db - float(vdef.get("deess", -6.0)), 0, 9)   # deess: ここより強いシーを下げる（大きいほどゆるい）
    red = np.convolve(red, np.ones(w5) / w5, mode="same")
    x = lo + hi * 10 ** (-red / 20)
    # なめらかなコンプ（RMS・比 3:1）
    win = int(0.05 * sr)
    rms = np.sqrt(np.convolve(x * x, np.ones(win) / win, mode="same") + 1e-12)
    lv = 20 * np.log10(rms + 1e-9)
    thr = -17.0
    gr = np.where(lv > thr, (thr - lv) * (1 - 1 / 1.8), 0.0)
    # 32 サンプルごとに追いかけ、その間はなめらかにつなぐ（段差があると「ジリジリ」とひずんで聞こえるため）
    idx = np.arange(0, len(gr), 32); gs = np.zeros(len(idx)); g = 0.0
    att, rel = np.exp(-32 / (0.030 * sr)), np.exp(-32 / (0.30 * sr))
    for j, i in enumerate(idx):
        tgt = gr[i]; c = att if tgt < g else rel
        g = tgt + (g - tgt) * c; gs[j] = g
    sm = np.interp(np.arange(len(gr)), idx, gs)
    x = x * 10 ** (sm / 20)
    return x

def reverb(x, sr, wet, seed=3):
    if wet <= 0: return np.stack([x, x], 1)
    rng = np.random.default_rng(seed)
    n = int(2.4 * sr); t = np.arange(n) / sr
    out = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / 2.1)
        ir[: int(0.022 * sr)] = 0  # プリディレイ
        b, a = biquad("hp", 300, sr); ir = signal.lfilter(b, a, ir)
        b, a = signal.butter(1, 6500 / (sr / 2)); ir = signal.lfilter(b, a, ir)
        ir /= np.sqrt(np.sum(ir ** 2))
        out.append(signal.fftconvolve(x, ir)[: len(x)])
    w = np.stack(out, 1) * wet
    return np.stack([x, x], 1) * (1 - 0.35 * wet) + w

VOWEL_HEADS = set("あいうえおんアイウエオン") | {"あ弱", "い弱", "う弱", "え弱", "お弱", "ん弱"}


def debreath(x, sr, amount=1.0):
    """息のような音（音程のない、ザーッ・ハーッという部分）を小さくする。2026-11-12 人間「吐息のノイズあるね」「あかりって歌詞のとこで全部ノイズ入ってる」。
    調べると、「り」の中の 0.06 秒ほどの音程のない部分と、次の「ひ」の子音（0.11 秒の息の音）が、母音と同じくらいの大きさで鳴っていた。
    音程のある所（母音）はそのまま。音程のない所だけ、amount 1.0 で 高い息の音 −10dB・そのほか −8.5dB（15ミリ秒でなめらかに）。言葉が聞き取れる分は残す。"""
    if amount <= 0 or len(x) < 2048: return x
    N, H = 1024, int(sr * 0.005)
    n = 1 + (len(x) - N) // H
    idx = np.arange(N)[None, :] + (np.arange(n) * H)[:, None]
    g = np.ones(n); lo, hi = int(sr / 700), int(sr / 150)
    freqs = np.fft.rfftfreq(N, 1 / sr); hfm = freqs >= 4000
    peak = 1e-12
    for a in range(0, n, 4000):
        fr = x[idx[a:a + 4000]]; fr = fr - fr.mean(1, keepdims=True)
        X = np.abs(np.fft.rfft(fr, axis=1)) ** 2
        ac = np.fft.irfft(X, axis=1); ac = ac / (ac[:, :1] + 1e-12)
        per = ac[:, lo:hi].max(1); tot = X.sum(1) + 1e-15; hf = X[:, hfm].sum(1) / tot
        peak = max(peak, tot.max())
        g[a:a + 4000] = np.where(per < 0.5, np.where(hf > 0.5, 10.0, 8.5), 0.0)
        g[a:a + 4000][tot < 1e-9] = 0.0
    k = np.ones(3) / 3; g = np.convolve(g, k, "same")                     # 15ミリ秒でならす
    gs = np.interp(np.arange(len(x)), np.arange(n) * H + N // 2, g)
    return x * 10 ** (-amount * gs / 20)


def chop_fx(v, sr, vd, bpm, tempo=None, beats=4):
    """ボーカルチョップの加工（2026-12-03 人間「D」＝テトの声でチョップを作る。音源（SF3）にはせず、書き出しのときにその場で加工する）。
    "chopFx": {"pitch": 半音（音を速く読んで高く・短くする。声の形ごと上がる＝かわいい高い声）, "gate": 音の長さの何割を残すか,
               "stutter": 何拍ごとに頭をくり返すか（0.25＝16分）, "reverse": true（音ごとに逆再生）, "crush": 0〜1（ざらざら）, "fade": 切り口のなめらかさ（秒）}
    音（歌詞のある音符）ごとに切り出して加工し、元の場所に置きなおす。休みの所は無音のまま"""
    fx = vd.get("chopFx")
    if not fx: return v
    b2s = tempo_clock(bpm, tempo, beats); spb = 60.0 / bpm; out = np.zeros_like(v); fade = max(64, int(float(fx.get("fade", 0.004)) * sr))
    notes = [n for n in parse_notes(vd["notes"]) if n["lyric"] is not None and n["lyric"] not in ("ー", "-", "~")]
    for n in notes:
        a = int(b2s(n["beat"]) * sr); b = min(len(v), int(b2s(n["beat"] + n["len"]) * sr))
        if b - a < 64: continue
        seg = v[a:b].copy(); L = len(seg)
        ps = float(fx.get("pitch", 0))
        if ps:
            r = 2 ** (ps / 12); idx = np.arange(0, L - 1, r); seg = np.interp(idx, np.arange(L), seg)
        if fx.get("reverse"): seg = seg[::-1].copy()
        g = float(fx.get("gate", 1.0))
        if g < 1.0: seg = seg[:max(64, int(L * g))]
        st = float(fx.get("stutter", 0))
        if st > 0:
            piece = seg[:max(64, int(st * spb * sr))].copy(); f_ = min(fade, len(piece) // 4); piece[-f_:] *= np.linspace(1, 0, f_)
            reps = int(np.ceil(L / len(piece))); seg = np.tile(piece, reps)[:L]
        cr = float(fx.get("crush", 0))
        if cr > 0:
            k = 1 + int(round(3 * cr)); h = np.repeat(seg[::k], k)[:len(seg)]; q = 2 ** (8 - int(round(4 * cr)))
            m = np.abs(h).max() + 1e-9; seg = (1 - cr) * seg + cr * np.round(h / m * q) / q * m
        seg = seg[:L]; f_ = min(fade, len(seg) // 4)
        if f_ > 0: seg[:f_] *= np.linspace(0, 1, f_); seg[-f_:] *= np.linspace(1, 0, f_)
        out[a:a + len(seg)] += seg
    return out

def render_song(song, sr_out, total_sec=None, dry=False):
    bpm = float(song["bpm"])
    mix = None
    for i, vd in enumerate(song.get("vocals", [])):
        if str(vd.get("voice", "")).startswith("ds:"):   # DiffSinger の声（ds_sing.py）。2026-10-27
            import ds_sing
            v = ds_sing.build_vocal_ds(vd, bpm, sr_out, total_sec, seed=11 + i, tempo=song.get("tempo"), beats=int(song.get("beats", 4)))
        elif str(vd.get("voice", "")) == "teto-en":      # 英語の歌（重音テト英語音源。sing_en.py）。2026-12-31
            import sing_en
            v = sing_en.build_vocal_en(vd, bpm, sr_out, total_sec, seed=11 + i, tempo=song.get("tempo"), beats=int(song.get("beats", 4)))
        else:
            bank = Bank(vd.get("voice", "teto"))
            v = build_vocal(vd, bpm, bank, sr_out, total_sec, seed=11 + i, tempo=song.get("tempo"), beats=int(song.get("beats", 4)))
        v = polish(v, sr_out, vd)
        # 大きさは「歌っている所の平均（RMS）」でそろえる（ピークでそろえると、一瞬のとがった音のせいで全体が小さくなる）
        act = np.abs(v) > 1e-4
        rms = np.sqrt(np.mean(v[act] ** 2)) + 1e-12 if act.any() else 1.0
        v = v * (10 ** (-20 / 20) / rms)
        v = np.tanh(v / 0.9) * 0.9                       # とがった所だけをやわらかく抑える
        v0_ = v.copy() if float(vd.get("sCons", 0.0)) > 0 else None
        # デクリックは、大きさをそろえたあと（最後の音）にかける（EQ・大きさの調整で、とがりの大きさが変わるため）
        if float(vd.get("declick2", 0.0)) > 0: v = declick2(v, sr_out, float(vd["declick2"]))      # 新しいデクリック（書いた曲だけ。前のものは使わない）
        else: v = declick(v, sr_out, float(vd.get("declick", 0.0)))
        if float(vd.get("declick", 0.0)) > 0 and not vd.get("declick2"): v = declick(v, sr_out, float(vd.get("declick", 0.0)))   # 2回目（1回目で丸めたあとに残った、となり合うとがりを取る）
        v = debreath(v, sr_out, float(vd.get("debreath", 0.0)))
        if str(vd.get("voice", "")) == "teto-en" and vd.get("enLevel") is not None: v = sing_en.even(v, sr_out, getattr(sing_en.S.build_vocal, "labs", []), float(vd["enLevel"]))      # 子音を、1つずつ、そばの母音とくらべてそろえる（2027-01-01）
        if v0_ is not None:      # さ行の子音の所は、整理の前の音にもどす（上の sCons）
            mk_ = np.zeros(len(v)); f_ = int(0.008 * sr_out)
            for a_, b_ in getattr(sing_en.S.build_vocal if str(vd.get("voice", "")) == "teto-en" else build_vocal, "sibs", []): i_, j_ = max(0, int(a_ * sr_out)), min(len(v), int(b_ * sr_out)); mk_[i_:j_] = 1.0
            mk_ = np.convolve(mk_, np.ones(f_) / f_, mode="same"); v = v * (1 - mk_) + v0_ * mk_
        v = chop_fx(v, sr_out, vd, bpm, song.get("tempo"), int(song.get("beats", 4)))   # ボーカルチョップの加工（chopFx があるときだけ）
        # その場所だけ息の音を小さくする（2026-11-17）: "debreathAt": [[秒, 強さ], …]。全体の debreath は 0.5 までの決まり（声が変わるため）なので、
        #   息の点検（tools/vt3/breath_check.py）が言った所の前後 0.12 秒だけ、音程のない部分を追加で下げる。母音とほかの言葉は変えない
        if vd.get("debreathAt"):
            w = np.zeros(len(v)); amt = max(float(a) for _, a in vd["debreathAt"])
            for t_, a_ in vd["debreathAt"]:
                c = int(float(t_) * sr_out); h = int(0.12 * sr_out); a0, a1 = max(0, c - h), min(len(v), c + h)
                if a1 > a0: w[a0:a1] = np.maximum(w[a0:a1], np.hanning(a1 - a0) ** 0.5 * float(a_) / amt)
            v = v * (1 - w) + debreath(v, sr_out, amt) * w
        st = reverb(v, sr_out, 0 if dry else float(vd.get("reverb", 0.22)), seed=5 + i)
        # 2026-11-17 人間「歌の余韻が素人っぽく」: 句の最後の音だけを、テンポに合わせたやまびこ（ディレイ）に送る（ミックスで言う「ディレイを投げる」）。
        #   "throw": 0〜1（大きさ。使う曲だけ）。あとに休みがある句だけ。やまびこは 500〜3500Hz だけにして、左右に交互に置く。歌っている間は鳴らない
        th_ = float(vd.get("throw", 0.0))
        if th_ > 0 and not dry and not str(vd.get("voice", "")).startswith("ds:"):
            beat_ = 60.0 / bpm; dt_ = beat_ if bpm >= 150 else 0.75 * beat_
            send = np.zeros(len(v))
            for (s_, e_, gap_) in getattr(build_vocal, "ends", []):
                if gap_ < 1.6 * dt_ or e_ - s_ < 0.2: continue
                a0 = int(max(s_, e_ - 0.4) * sr_out); a1 = min(len(v), int((e_ + 0.15) * sr_out))
                if a1 - a0 < 400: continue
                w_ = np.ones(a1 - a0); f_ = int(0.04 * sr_out); w_[:f_] = np.linspace(0, 1, f_); w_[-f_:] = np.linspace(1, 0, f_)
                send[a0:a1] += v[a0:a1] * w_ * min(1.0, gap_ / (3 * dt_))
            bq, aq = signal.butter(2, [500 / (sr_out / 2), 3500 / (sr_out / 2)], "band"); send = signal.lfilter(bq, aq, send)
            nd = int(dt_ * sr_out)
            for k_ in range(1, 5):
                g_ = th_ * 0.55 * (0.5 ** (k_ - 1)); sh = np.zeros(len(v)); 
                if k_ * nd >= len(v): break
                sh[k_ * nd:] = send[:len(v) - k_ * nd]
                L_, R_ = (0.75, 0.3) if k_ % 2 else (0.3, 0.75)
                st[:, 0] += sh * g_ * L_; st[:, 1] += sh * g_ * R_
        pan = float(vd.get("pan", 0)); g = float(vd.get("volume", 1.0))
        st[:, 0] *= g * math.cos((pan + 1) * math.pi / 4) * math.sqrt(2)
        st[:, 1] *= g * math.sin((pan + 1) * math.pi / 4) * math.sqrt(2)
        if mix is None: mix = st
        else:
            n = max(len(mix), len(st)); m2 = np.zeros((n, 2)); m2[: len(mix)] += mix; m2[: len(st)] += st; mix = m2
    return mix

# ---------- UST（UTAU の楽譜）に書き出す ----------
def write_ust(song, path, index=0):
    vd = song["vocals"][index]
    notes = parse_notes(vd["notes"])
    lines = ["[#VERSION]", "UST Version1.2", "[#SETTING]", f"Tempo={float(song['bpm']):.2f}", "Tracks=1",
             f"ProjectName={song.get('title', 'song')}", "VoiceDir=%VOICE%重音テト", "OutFile=", "CacheDir=", "Tool1=wavtool.exe", "Tool2=resampler.exe", "Mode2=True"]
    prev_v = None; k = 0
    for n in notes:
        ln = int(round(n["len"] * 480))
        lines.append(f"[#{k:04d}]"); k += 1
        lines.append(f"Length={ln}")
        if n["lyric"] is None:
            lines += ["Lyric=R", "NoteNum=60"]; prev_v = None; continue
        ly = n["lyric"]
        if ly in ("ー", "-", "~"): ly = prev_v_kana(prev_v)
        lines += [f"Lyric={ly}", f"NoteNum={n['midi']}", f"Intensity={int(100 * n['vel'])}"]
        prev_v = vowel_of(n["lyric"], prev_v or "a")
    lines.append("[#TRACKEND]")
    open(path, "w", encoding="cp932", newline="\r\n").write("\n".join(lines) + "\n")

def prev_v_kana(v):
    return {"a": "あ", "i": "い", "u": "う", "e": "え", "o": "お", "n": "ん"}.get(v or "a", "あ")

def check(song):
    bad = 0
    for i, vd in enumerate(song.get("vocals", [])):
        bank = Bank(vd.get("voice", "teto"))
        notes = parse_notes(vd["notes"])
        pv = None; lo, hi = 999, 0
        for n in notes:
            if n["lyric"] is None: pv = None; continue
            lo, hi = min(lo, n["midi"]), max(hi, n["midi"])
            if n["lyric"] in ("ー", "-", "~"): continue
            o, _ = bank.pick(n["lyric"], pv)
            if o is None: print(f"× 歌 {i}: 「{n['lyric']}」が音源にありません（{n['beat']} 拍目）"); bad += 1
            pv = vowel_of(n["lyric"], pv or "a")
        beats = sum(n["len"] for n in notes)
        print(f"歌 {i}: {sum(1 for n in notes if n['lyric'])} 音・{beats:g} 拍・音域 MIDI {lo}〜{hi}")
    return bad

def main():
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); sys.exit(1)
    cmd, sp = a[0], a[1]
    song = json.load(open(sp, encoding="utf-8"))
    def opt(k, d=None):
        return a[a.index(k) + 1] if k in a else d
    if cmd == "check": sys.exit(1 if check(song) else 0)
    if cmd == "ust": write_ust(song, a[2], int(opt("--index", 0))); print("ok", a[2]); return
    if cmd == "render":
        sr = int(opt("--sr", 48000))
        v = render_song(song, sr, dry="--dry" in a)
        sf.write(a[2], v.astype(np.float32), sr, subtype="PCM_24"); print("ok", a[2]); return
    if cmd == "vocalraw":   # 2026-12-01 ステム用: 伴奏（a[2]）と同じ長さ・同じ sr で、歌だけを描いて a[3] に書く（大きさ合わせ前）
        acc, sr = sf.read(a[2], dtype="float64", always_2d=True)
        v = render_song(song, sr, total_sec=len(acc) / sr); n = len(acc)
        if len(v) < n: v = np.vstack([v, np.zeros((n - len(v), 2))])
        sf.write(a[3], v[:n].astype(np.float32), sr, subtype="FLOAT"); print("ok", a[3]); return
    if cmd == "mix":
        acc, sr = sf.read(a[2], dtype="float64", always_2d=True)
        if "--vocal-wav" in a:   # 2026-12-01 混ぜ直し（remix）用: 描いておいた歌（vocalraw）を使い、歌い直さない
            v, _ = sf.read(a[a.index("--vocal-wav") + 1], dtype="float64", always_2d=True)
        else:
            v = render_song(song, sr, total_sec=len(acc) / sr)
        n = len(acc)
        if len(v) < n: v = np.vstack([v, np.zeros((n - len(v), 2))])
        g = float(song.get("vocalLevel", 1.0))
        v = v[:n]
        # 2026-12-25: 聞こえない大きさ（−240dB）のざらつき。長い無音にフィルタをかけると、計算が 10〜30倍おそくなるのを防ぐ
        grain_ = np.random.default_rng(1).standard_normal((n, 1)) * 1e-12; acc = acc + grain_; v = v + grain_
        # 歌の大きさを、伴奏の大きさに合わせて場所ごとに乗せる（ミックスのフェーダー操作のかわり）:
        #   2 秒ごとに「歌 − 伴奏」の差を合わせ（下の K 特性の重みで）、なめらかにつなぐ
        win = int(4.0 * sr); hop = int(0.25 * sr)
        vm = np.abs(v).max(1)
        # 2026-10-25 人間「伴奏に対して声がでかすぎる」「声の大きさ変わってないんじゃない？」: 音の強さ（RMS）でそろえると、
        #   低い音の多い伴奏（ベース・キック）は耳には小さく、声は大きく聞こえる（分けて測ると、声が伴奏より 5〜6 LU 大きかった）。
        #   耳の感じ方に近い重み（K 特性: 100Hz より下を弱め、1.5kHz より上を +4dB）を掛けてから比べ、
        #   「歌 − 伴奏」が −1dB（vocalLevel で上下。1＝−1dB）になるように合わせる
        def kw(x):
            bh, ah = signal.butter(2, 100 / (sr / 2), "high"); y = signal.lfilter(bh, ah, x)
            w0 = 2 * np.pi * 1500 / sr; A = 10 ** (4 / 40); al = np.sin(w0) / 2 * np.sqrt(2)
            cs = np.cos(w0); sq = 2 * np.sqrt(A) * al
            b = [A * ((A + 1) + (A - 1) * cs + sq), -2 * A * ((A - 1) + (A + 1) * cs), A * ((A + 1) + (A - 1) * cs - sq)]
            a_ = [(A + 1) - (A - 1) * cs + sq, 2 * ((A - 1) - (A + 1) * cs), (A + 1) - (A - 1) * cs - sq]
            return signal.lfilter(np.array(b) / a_[0], np.array(a_) / a_[0], y)
        am = kw(acc.mean(1)); vv = kw(v.mean(1))
        act = np.convolve((vm > 1e-3).astype(float), np.ones(int(0.05 * sr)), mode="same") > 0
        gains = []
        for i in range(0, n, hop):
            seg = slice(max(0, i - win // 2), min(n, i + win // 2))
            m = act[seg]
            if m.sum() < 0.2 * sr: gains.append(np.nan); continue
            ra = np.sqrt(np.mean(am[seg][m] ** 2)) + 1e-9; rv = np.sqrt(np.mean(vv[seg][m] ** 2)) + 1e-9
            gains.append(20 * np.log10(ra / rv) - 1.0 + 20 * math.log10(g))
        gd = np.array(gains)
        ok = ~np.isnan(gd)
        if ok.any():
            med = np.median(gd[ok]); gd = np.where(ok, np.clip(gd, med - 3, med + 3), np.interp(np.arange(len(gd)), np.where(ok)[0], gd[ok]))
            gd = np.convolve(np.pad(gd, 3, mode="edge"), np.ones(7) / 7, mode="valid")
            curve = np.interp(np.arange(n), np.arange(len(gd)) * hop, gd)
            # 2026-12-24: "vocalRide": [[はじめの拍, おわりの拍, dB], …] を書いた曲だけ、場面ごとに、上で合わせた大きさから上げ下げする。
            #   上の合わせ方は、どの場面でも「歌 − 伴奏」を同じ差にそろえるので、落ちサビのように「楽器を減らして、歌を近く」したい所でも、歌がいっしょに小さくなっていた
            if song.get("vocalRide"):
                b2r = tempo_clock(float(song["bpm"]), song.get("tempo"), int(song.get("beats", 4))); rd = np.zeros(n)
                for b0_, b1_, d_ in song["vocalRide"]: rd[max(0, int(b2r(b0_) * sr)):min(n, int(b2r(b1_) * sr))] = float(d_)
                k_ = int(0.15 * sr); c_ = np.cumsum(np.pad(rd, (k_, k_), mode="edge")); rd = (c_[2 * k_:] - c_[:-2 * k_]) / (2 * k_)
                curve = curve + np.pad(rd, (0, max(0, n - len(rd))), mode="edge")[:n]
            v = v * (10 ** (curve / 20))[:, None]
        # 2026-11-04 人間（無料のエフェクト「Vocal Doubler」を見せて「使える？」）: 同じ働きを作った。
        #   "vocalDouble": [{"from": 拍, "to": 拍, "amount": 0〜1}] の所だけ、歌の写しを2本、左右に重ねる。
        #   写しは 14ms と 23ms のおくれを、ゆっくり（0.31Hz・0.43Hz）±3ms ゆらす（音程が数セントだけ揺れて「別の人」に聞こえる）。
        #   低い所（180Hz 以下）と高い所（7kHz 以上）は写さない（子音が二重になってザラつかないように）
        dbl = song.get("vocalDouble")
        if dbl:
            b2s_ = tempo_clock(float(song["bpm"]), song.get("tempo"), int(song.get("beats", 4)))
            envd = np.zeros(n)
            for seg in dbl:
                s0, s1 = int(b2s_(seg["from"]) * sr), int(b2s_(seg["to"]) * sr)
                envd[max(0, s0):min(n, s1)] = float(seg.get("amount", 0.5))
            envd = np.convolve(envd, np.ones(int(0.3 * sr)) / int(0.3 * sr), mode="same")
            if envd.max() > 0:
                bb, ab = signal.butter(2, [180 / (sr / 2), 7000 / (sr / 2)], "band")
                src = signal.lfilter(bb, ab, v.mean(1))
                tt = np.arange(n) / sr
                for d0, rate, pan_, ph in ((0.014, 0.31, -0.75, 0.0), (0.023, 0.43, 0.75, 1.7)):
                    dly = (d0 + 0.003 * np.sin(2 * np.pi * rate * tt + ph)) * sr
                    idx = np.arange(n) - dly; i0 = np.clip(np.floor(idx).astype(int), 0, n - 1); fr = idx - np.floor(idx)
                    cp = (src[i0] * (1 - fr) + src[np.clip(i0 + 1, 0, n - 1)] * fr) * (idx >= 0) * envd * 0.55
                    v = v + np.stack([cp * (1 - pan_) / 2 * 1.4, cp * (1 + pan_) / 2 * 1.4], 1)
        # 歌のすき間を空ける: 歌っている間だけ、伴奏の 1.5〜4kHz（言葉が聞こえる帯域）を少し下げる（最大 -3dB）
        b1, a1 = signal.butter(2, [1500 / (sr / 2), 4000 / (sr / 2)], "band")
        mid = signal.lfilter(b1, a1, acc, axis=0)
        env = np.convolve(act.astype(float), np.ones(int(0.15 * sr)) / int(0.15 * sr), mode="same")
        # 2026-10-26 人間「リードの歪みが強くて歌声が聴きにくい」で -3 → -5dB にしたが、「前奏から Aメロに入るタイミングで音が小さくなる」
        #   （歌が入った瞬間に伴奏の中域が下がる）ので -2.5dB に。声の通り道は、リードを小さく丸くした方で空ける（vocalDuck で曲ごとに変えられる）
        acc = acc - mid * (1 - 10 ** (-float(song.get("vocalDuck", 2.5)) / 20)) * env[:, None]
        out = acc + v[:n]
        pk = np.max(np.abs(out))
        if pk > 0.98: out *= 0.98 / pk
        info = sf.info(a[2])
        sf.write(a[2], out, sr, subtype=info.subtype); print("ok 歌を混ぜました", a[2]); return
    print(__doc__); sys.exit(1)

if __name__ == "__main__":
    main()
