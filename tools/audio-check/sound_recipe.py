#!/usr/bin/env python3
"""分けた音（1つの楽器）を、数字とことばで細かく調べて「音の作り方」を書き出す（2026-12-20）。
人間「音分けるツール、数字、文字列の構築まで詳しく分析できるようにして。」「リードの音が全然違うんだよなー」
（全体の平均だけ見て音を作ったら、リードが全然違う音になった。1音ずつ調べないと分からない。）

調べること:
  1. 音を1つずつ切り出す（音の出だしを見つけ、次の出だしまでを1音とする）。音ごとに
     - 高さ（音名）・長さ（拍）・大きさ
     - 立ち上がり（ms）・ピークから 50ms／100ms／200ms 後の大きさ（dB）＝どれだけ減るか（はじく音か、のびる音か）
     - 倍音の並び（基音を 0dB として 2〜16 倍音）を、出だし（10〜40ms）と、あと（120〜200ms）で別々に＝音の中で明るさが変わるか（フィルターの動き）
     - 出だしの音程の動き（しゃくり・ピッチの落ち）と、のびている間のゆれ（ビブラート）
  2. まとめ: 倍音の並びの中央値 → 波形の見立て（サイン・三角・矩形・ノコギリ・それ以外）、明るさの変わり方、包絡（ADSR）の数字
  3. 重なり: 同時に鳴っている音の数（和音か単音か）、左右の広がり、ユニゾン（倍音の線の太さからのずれの見立て）
  4. 動き方: 音域（低い〜高い音名）、1拍あたりの音の数、となりの音との間かくの分布（同じ・2度・3度…・跳躍）、上がる／下がるの割合
  5. リズムの文字列: 1小節を16に分けて、音の出だしがある所を x、ない所を . で書いた型（多い順）。曲の旋律そのものは書かない（写さないため）
  6. 空間: 音が止まったあとの響きの長さ（残響の見立て）・くり返し（ディレイ）の見立て
使い方: python3 -I tools/audio-check/sound_recipe.py 音.wav --bpm 132 [--from 秒 --to 秒] [--json 出力.json]
"""
import sys, json
import numpy as np, soundfile as sf, librosa

a = sys.argv[1:]
if not a: print(__doc__); sys.exit(1)
def opt(k, d=None, f=float):
    return f(a[a.index(k) + 1]) if k in a else d
path = a[0]; bpm = opt("--bpm", 120.0); t0 = opt("--from", 0.0); t1 = opt("--to", None); jout = opt("--json", None, str)
y, sr = sf.read(path, dtype="float32", always_2d=True)
y = y[int(t0 * sr):int(t1 * sr) if t1 else None]; m = y.mean(1); n = len(m); beat = 60 / bpm
NOTE = lambda f: librosa.hz_to_note(f) if f and f > 0 else "-"
db = lambda x: 20 * np.log10(np.maximum(x, 1e-12))

# ---------- 1. 音を切り出す ----------
hop = 128
env = librosa.feature.rms(y=m, frame_length=1024, hop_length=hop)[0]; edb = db(env); top = edb.max()
on = librosa.onset.onset_detect(y=m, sr=sr, hop_length=hop, backtrack=True, units="samples", pre_max=8, post_max=8, delta=0.06, wait=int(0.06 * sr / hop))
on = [o for o in on if edb[min(len(edb) - 1, o // hop + 4)] > top - 30]
N = 1 << 15; frq = np.fft.rfftfreq(N, 1 / sr)
def spectrum(x):
    w = np.hanning(len(x)); return np.abs(np.fft.rfft(x * w, N))
def f0_of(x):
    """倍音の和で基音を決める（いちばん強い山がオクターブ上でも、正しい基音を選ぶ）"""
    X = spectrum(x); cands = librosa.midi_to_hz(np.arange(36, 100, 0.25)); best, bf = -1, 0
    sc = lambda f: sum(X[int(f * h * N / sr) - 2:int(f * h * N / sr) + 3].max() / h ** 0.5 for h in range(1, 7) if f * h < sr / 2 - 500)
    for f in cands:
        s = sc(f)
        if s > best: best, bf = s, f
    # 1オクターブ下を選びがち（偶数の倍音だけでも点が入る）なので、基音の山が弱いときは上の候補へ
    while bf * 2 < 4200:
        k = int(bf * N / sr); k2 = int(2 * bf * N / sr)
        if X[max(1, k - 3):k + 4].max() < 0.25 * X[max(1, k2 - 3):k2 + 4].max(): bf *= 2
        else: break
    # 細かく合わせる
    k = int(bf * N / sr); lo, hi = max(1, int(k * 0.97)), int(k * 1.03) + 1; pk = lo + np.argmax(X[lo:hi])
    return frq[pk] if X[pk] > 0 else bf
def harmonics(x, f0, H=16):
    X = spectrum(x); out = []
    for h in range(1, H + 1):
        k = int(f0 * h * N / sr)
        if f0 * h > sr / 2 - 500: out.append(None); continue
        w = max(3, int(k * 0.012)); out.append(float(X[max(0, k - w):k + w + 1].max()))
    ref = out[0] or 1e-12
    return [None if v is None else round(float(db(v / ref)), 1) for v in out]

notes = []
for i, o in enumerate(on):
    e = on[i + 1] if i + 1 < len(on) else min(n, o + int(2 * sr))
    if e - o < int(0.05 * sr): continue
    x = m[o:e]; ev = env[o // hop:e // hop]
    if len(ev) < 4: continue
    pk = int(np.argmax(ev[:max(2, int(0.08 * sr / hop))])); pdb = db(ev[pk])
    lvl = lambda ms: (lambda v: v if v > -80 else None)(round(float(db(ev[pk + int(ms / 1000 * sr / hop)]) - pdb), 1)) if pk + int(ms / 1000 * sr / hop) < len(ev) else None
    seg_a = x[int(0.01 * sr):int(0.045 * sr)]; seg_b = x[int(0.12 * sr):int(0.2 * sr)] if len(x) > int(0.2 * sr) else None
    if seg_b is not None and np.sqrt(np.mean(seg_b ** 2)) < 1e-3 * (np.sqrt(np.mean(seg_a ** 2)) + 1e-12): seg_b = None     # 音が切れていたら「あと」は測らない
    if len(seg_a) < int(0.03 * sr): continue
    f0 = f0_of(x[int(0.02 * sr):int(min(len(x), 0.25 * sr))])
    # 音程の動き: 出だし 0〜60ms と 80ms 以降の高さの差（セント）
    def pitch_at(s, d=0.04):
        z = x[int(s * sr):int((s + d) * sr)]
        if len(z) < int(d * sr * 0.8): return None
        X = spectrum(z); k = int(f0 * N / sr); lo, hi = max(1, int(k * 0.9)), int(k * 1.1) + 1; return frq[lo + np.argmax(X[lo:hi])]
    pa, pb = pitch_at(0.005), pitch_at(0.09)
    scoop = round(1200 * np.log2(pa / pb), 0) if pa and pb else None
    notes.append(dict(t=round((o / sr) + t0, 3), beat=round(o / sr / beat, 2), len_beats=round((e - o) / sr / beat, 2), note=NOTE(f0), f0=round(float(f0), 1),
                      level_db=round(float(pdb - top), 1), attack_ms=round(pk * hop / sr * 1000), after50=lvl(50), after100=lvl(100), after200=lvl(200),
                      harm_start=harmonics(seg_a, f0), harm_later=harmonics(seg_b, f0) if seg_b is not None and len(seg_b) > 1000 else None, scoop_cents=scoop))

def med(vals):
    v = [x for x in vals if x is not None]; return round(float(np.median(v)), 1) if v else None
def med_vec(key):
    rows = [r[key] for r in notes if r[key]]
    if not rows: return None
    L = min(len(r) for r in rows); A = np.array([[np.nan if v is None else v for v in r[:L]] for r in rows], float)
    return [None if np.all(np.isnan(c)) else round(float(np.nanmedian(c)), 1) for c in A.T]
hs, hl = med_vec("harm_start"), med_vec("harm_later")

def wave_guess(h):
    if not h: return "不明"
    g = lambda k: h[k - 1] if len(h) >= k and h[k - 1] is not None else -80
    even = np.mean([g(2), g(4), g(6)]); odd = np.mean([g(3), g(5), g(7)]); hi = np.mean([g(k) for k in range(5, 11)])
    if hi < -35 and g(2) < -25 and g(3) < -25: return "サインに近い（倍音がほとんどない）"
    if g(3) > g(2) + 2 and g(4) < g(3) - 10: return "矩形波に近い音（3倍音が2倍音より強い）を、ローパスでこもらせた音"
    if odd - even > 8 and g(3) > -20: return "矩形波・パルス波に近い（奇数の倍音が強い）" if hi > -30 else "三角波に近い（奇数の倍音が少し・上はすぐ消える）"
    if g(2) > -10 and hi > -28: return "ノコギリ波に近い（偶数・奇数の倍音が順に弱くなる）"
    if g(2) > -10: return "ノコギリ波をこもらせた音（上の倍音が早く消える）"
    return "倍音の並びがふつうでない（FM・ベル・重ねた音の可能性）"

# ---------- 3. 重なり・広がり ----------
chroma = librosa.feature.chroma_cqt(y=m, sr=sr, hop_length=512)
poly = float(np.median((chroma > 0.6).sum(0)))
L_, R_ = y[:, 0], y[:, 1]; corr = float(np.corrcoef(L_, R_)[0, 1]) if np.std(R_) > 0 else 1.0
side = (L_ - R_) / 2; sm = float(db(np.std(side) / (np.std(m) + 1e-12)))
# ユニゾンの見立て: のびている音の倍音の山の太さ（-6dB の幅をセントで）
widths = []
for r in notes:
    if r["len_beats"] * beat < 0.25: continue
    o = int((r["t"] - t0) * sr); z = m[o + int(0.05 * sr):o + int(0.3 * sr)]
    if len(z) < int(0.2 * sr): continue
    X = spectrum(z); f0 = r["f0"]
    for h in (2, 3, 4):
        k = int(f0 * h * N / sr); lo, hi = max(1, int(k * 0.95)), int(k * 1.05)
        seg = X[lo:hi]; p = int(np.argmax(seg)); half = seg[p] / 2
        l = p
        while l > 0 and seg[l] > half: l -= 1
        rr = p
        while rr < len(seg) - 1 and seg[rr] > half: rr += 1
        wh = (rr - l) * sr / N; res = 2 * sr / len(z)
        if f0 * h > 0: widths.append(max(0.0, 1200 * np.log2((f0 * h + max(0, wh - res) / 2) / (f0 * h)) * 2))
detune = round(float(np.median(widths)), 1) if widths else None

# ---------- 4. 動き方 ----------
mids = [librosa.note_to_midi(r["note"]) for r in notes if r["note"] != "-"]
iv = np.diff(mids) if len(mids) > 1 else np.array([])
cats = {"同じ高さ": int((iv == 0).sum()), "2度（半音・全音）": int(((np.abs(iv) >= 1) & (np.abs(iv) <= 2)).sum()), "3度": int(((np.abs(iv) >= 3) & (np.abs(iv) <= 4)).sum()),
        "4〜5度": int(((np.abs(iv) >= 5) & (np.abs(iv) <= 7)).sum()), "6度〜オクターブ": int(((np.abs(iv) >= 8) & (np.abs(iv) <= 12)).sum()), "オクターブより広い": int((np.abs(iv) > 12).sum())}
up = int((iv > 0).sum()); dn = int((iv < 0).sum())

# ---------- 5. リズムの文字列 ----------
bar = beat * 4; pats = {}
if notes:
    first = notes[0]["t"] - t0; b0 = np.floor(first / bar)
    for b in range(int(b0), int((n / sr) / bar) + 1):
        s = ["."] * 16
        for r in notes:
            tt = r["t"] - t0 - b * bar
            if 0 <= tt < bar: s[min(15, int(round(tt / (bar / 16))) % 16)] = "x"
        k = "".join(s)
        if k != "." * 16: pats[k] = pats.get(k, 0) + 1
pats = sorted(pats.items(), key=lambda kv: -kv[1])[:6]

# ---------- 6. 空間 ----------
tails = []
for i, r in enumerate(notes[:-1]):
    gap = notes[i + 1]["t"] - r["t"]
    if gap < 0.35: continue
    o = int((r["t"] - t0) * sr / hop); e = int((notes[i + 1]["t"] - t0) * sr / hop)
    seg = edb[o:e]
    if len(seg) < 20: continue
    p = int(np.argmax(seg[:10])); tail = seg[p:]; tt = np.arange(len(tail)) * hop / sr
    sel = tail > tail[0] - 40
    if sel.sum() > 8:
        slope = np.polyfit(tt[sel], tail[sel], 1)[0]
        if slope < -1: tails.append(-60 / slope)
tails = [x for x in tails if x < 4.0]                                     # 4 秒より長いのは、次の音や重なりで測れていない
rt = round(float(np.median(tails)), 2) if tails else None
act = edb > top - 30                                                     # 鳴っている所だけで、ゆっくりした大きさの変化を引いてから見る
from scipy.ndimage import uniform_filter1d
e2 = (edb - uniform_filter1d(edb, int(2 * beat * sr / hop)))[act]
ac = np.correlate(e2 - e2.mean(), e2 - e2.mean(), "full")[len(e2) - 1:] if len(e2) > 10 else np.zeros(2); ac = ac / (ac[0] + 1e-12)
lags = {f"{q}拍": round(float(ac[int(q * beat * sr / hop)]), 2) for q in (0.25, 0.5, 0.75, 1.0, 1.5) if int(q * beat * sr / hop) < len(ac)}

# ---------- まとめ ----------
S = np.abs(librosa.stft(m, n_fft=8192, hop_length=2048)).mean(1); f8 = librosa.fft_frequencies(sr=sr, n_fft=8192)
bands = {f"{lo}-{hi}Hz": round(float(db(S[(f8 >= lo) & (f8 < hi)].mean() / S.max())), 1) for lo, hi in ((60, 150), (150, 400), (400, 1000), (1000, 2500), (2500, 5000), (5000, 10000), (10000, 16000))}
act_sec = float(act.sum() * hop / sr)
rep = dict(ファイル=path, テンポ=bpm, 鳴っている秒=round(act_sec, 1), 音の数=len(notes), 一拍あたりの音の数=round(len(notes) / max(0.5, act_sec / beat), 2),
           音域=f"{NOTE(librosa.midi_to_hz(min(mids)))}〜{NOTE(librosa.midi_to_hz(max(mids)))}" if mids else "-",
           長さの中央値_拍=med([r["len_beats"] for r in notes]),
           包絡=dict(立ち上がりms=med([r["attack_ms"] for r in notes]), ピークから50ms後dB=med([r["after50"] for r in notes]),
                   ピークから100ms後dB=med([r["after100"] for r in notes]), ピークから200ms後dB=med([r["after200"] for r in notes])),
           倍音_出だし=hs, 倍音_あと=hl, 波形の見立て=wave_guess(hs),
           出だしの音程の動き_セント=med([r["scoop_cents"] for r in notes]),
           同時に鳴る音の数=poly, 左右の相関=round(corr, 2), 左右の差_まん中比dB=round(sm, 1), ユニゾンのずれの見立て_セント=detune,
           となりの音との間かく=cats, 上がる=up, 下がる=dn, リズムの型=[dict(型=k, 小節数=v) for k, v in pats],
           残響の長さの見立て_秒=rt, くり返しの強さ=lags, 帯域dB=bands, 音ごと=notes)
def say(r):
    e = r["包絡"]; out = []
    out.append(f"音の数 {r['音の数']}（1拍に {r['一拍あたりの音の数']}）・音域 {r['音域']}・1音の長さ 約{r['長さの中央値_拍']}拍・同時に鳴る音 約{r['同時に鳴る音の数']:.0f}")
    kind = "はじく音（すぐ減る）" if (e["ピークから100ms後dB"] or 0) < -10 else "少し減ってのびる音" if (e["ピークから100ms後dB"] or 0) < -4 else "のびる音（ほとんど減らない）"
    out.append(f"包絡: 立ち上がり {e['立ち上がりms']}ms → 50ms後 {e['ピークから50ms後dB']}dB・100ms後 {e['ピークから100ms後dB']}dB・200ms後 {e['ピークから200ms後dB']}dB ＝ {kind}")
    out.append(f"波形の見立て: {r['波形の見立て']}")
    if r["倍音_出だし"]: out.append("倍音（出だし）: " + " ".join(f"{i + 1}:{v}" for i, v in enumerate(r["倍音_出だし"][:12]) if v is not None))
    if r["倍音_あと"]:
        out.append("倍音（あと）  : " + " ".join(f"{i + 1}:{v}" for i, v in enumerate(r["倍音_あと"][:12]) if v is not None))
        d = [b - a for a, b in zip(r["倍音_出だし"][3:10], r["倍音_あと"][3:10]) if a is not None and b is not None]
        if d: out.append(f"  → 4〜10倍音が、あとで平均 {np.mean(d):+.1f}dB ＝ " + ("音の中で暗くなる（フィルターが閉じていく）" if np.mean(d) < -4 else "明るさはあまり変わらない"))
    out.append(f"広がり: 左右の相関 {r['左右の相関']}・左右の差 {r['左右の差_まん中比dB']}dB・ユニゾンのずれ 約{r['ユニゾンのずれの見立て_セント']}セント・出だしの音程 {r['出だしの音程の動き_セント']}セント")
    out.append("動き: " + "・".join(f"{k} {v}" for k, v in r["となりの音との間かく"].items()) + f"（上がる {r['上がる']}・下がる {r['下がる']}）")
    out.append("リズムの型: " + " / ".join(f"{p['型']}×{p['小節数']}" for p in r["リズムの型"][:4]))
    out.append(f"空間: 残響の長さの見立て {str(r['残響の長さの見立て_秒']) + '秒' if r['残響の長さの見立て_秒'] else '測れない'}・拍のくり返しの強さ（大きいほど、その間かくで同じ大きさの動きがくり返す＝リズムかディレイ） {r['くり返しの強さ']}")
    out.append("帯域: " + " ".join(f"{k} {v}" for k, v in r["帯域dB"].items()))
    return "\n".join(out)
rep["ことば"] = say(rep)
print(rep["ことば"])
if jout: json.dump(rep, open(jout, "w"), ensure_ascii=False, indent=1)
