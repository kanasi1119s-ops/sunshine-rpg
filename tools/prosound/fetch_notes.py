#!/usr/bin/env python3
"""プロ音源（音の高さがある楽器いろいろ）の取り寄せ: 高さ × 強さ × くり返しの録音を、1つの FLAC と一覧（JSON）にまとめ、録音ごとに「はじいた瞬間・高さのずれ・大きさ」を測る。
使い方: python3 -I tools/prosound/fetch_notes.py <一覧の置き場（ls_<名前>.txt）> <出力の置き場> <楽器の名前…>
出力: <名前>-<弾き方>.flac・<名前>.json（弾き方ごとに [高さ, 強さの段, くり返し, 始まり, 長さ, 山の大きさ, はじいた瞬間, ずれセント, 大きさ dB, 確かさ, はじめの高い分セント]）"""
import sys, re, json, io, time, urllib.parse, urllib.request, concurrent.futures as cf
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
LS, OUT = Path(sys.argv[1]), Path(sys.argv[2]); SR = 44100; PC = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11); HP = butter(2, 200, "hp", fs=SR, output="sos")
N = r"(?P<n>[A-Ga-g][b#]?)(?P<o>-?\d)"; W = r"\.(?:wav|flac)$"; OWN = {"VCSL": "sgossner", "spanish-classical-guitar": "freepats"}; DY = ["ppp", "pp", "p", "mp", "m", "mf", "f", "ff", "fff"]
S = {  # 名前: (リポジトリ, {弾き方: 正規表現}, 長さ秒, チャンネル[, 名前の書き方が何オクターブずれているか（書かなければ測る）])
    "growly": ("karoryfer.growlybass", {"reg": rf"^sustain/{N}_(?P<l>[a-z]+)_rr(?P<r>\d){W}", "stac": rf"^staccato/{N}_staccato_rr(?P<r>\d){W}", "rel": rf"^release/{N}_rel_rr(?P<r>\d){W}"}, 5.5, 1, -1),
    "fashion": ("karoryfer.fashionbass", {"reg": rf"^notes/{N}_(?P<l>[a-z]+)_rr(?P<r>\d){W}", "rel": rf"^release/{N}_release_rr(?P<r>\d){W}"}, 5.5, 1),
    "spaghetti": ("karoryfer.pastabass", {"reg": rf"^samples/spaghetti/{N}_vl(?P<l>\d)_rr(?P<r>\d){W}"}, 5.5, 1),
    "linguine": ("karoryfer.pastabass", {"reg": rf"^samples/linguine/{N}_vl(?P<l>\d)_rr(?P<r>\d){W}"}, 5.5, 1),
    "tagliatelle": ("karoryfer.pastabass", {"reg": rf"^samples/tagliatelle/{N}_vl(?P<l>\d)_rr(?P<r>\d){W}"}, 3.0, 1),
    "fetuccine": ("karoryfer.pastabass", {"reg": rf"^samples/fetuccine/{N}_vl(?P<l>\d)_rr(?P<r>\d){W}"}, 5.5, 1),
    "swag": ("karoryfer.swagbass", {"reg": rf"^notes/{N}_(?P<l>[a-z]+)_rr(?P<r>\d){W}", "rel": rf"^release/{N}_release_rr(?P<r>\d){W}"}, 5.5, 1),
    "biglittle": ("karoryfer.big-little-bass", {"reg": rf"^Samples/big_little_pluck_{N}_(?P<l>[a-z]+)_rr(?P<r>\d){W}"}, 5.0, 1),
    "babyblue": ("karoryfer.black-and-blue-basses", {"reg": rf"^Samples/babyblue/reg/babyblue_{N}_(?P<l>[a-z]+)_rr(?P<r>[1-4]){W}"}, 5.5, 1),
    "meat": ("karoryfer.meatbass", {"reg": rf"^Samples/pizz/{N}_vl(?P<l>\d)_rr(?P<r>\d){W}"}, 4.5, 1),
    "sneaky": ("karoryfer.sneakybass", {"reg": rf"^Samples/finger/sneakybass_{N}_finger_rr(?P<r>\d){W}", "pluck": rf"^Samples/pluck/sneakybass_{N}_pluck_rr(?P<r>\d){W}"}, 4.5, 1, -1),
    "rubner": ("dsmolken.double-bass", {"reg": rf"^pizz/pizz_{N}_(?P<l>[a-z])(?P<r>[a-d]){W}"}, 4.5, 1),
    "steinway": ("SplendidGrandPiano", {"reg": rf"^Samples/(?P<l>[A-Za-z]+) {N}{W}"}, 9.0, 2),
    "yamahaC3": ("BengtNilsson.HeadroomPiano", {"reg": rf"^Samples/HEADROOM PIANO LEVEL(?P<l>\d) CLOSE (?P<k>\d+){W}", "far": rf"^Samples/HEADROOM PIANO LEVEL(?P<l>\d) DECCA (?P<k>\d+){W}"}, 9.0, 2),
    "osiris": ("Osiris_Piano", {"reg": rf"^UC/B/Piano_UC_MicB_{N}_vl(?P<l>\d){W}"}, 8.0, 2),
    "cp80": ("GregSullivan.E-Pianos", {"reg": rf"^CP80/Samples/(?P<k>\d+)-[A-G]#?-?\d-(?P<l>[A-Z]+){W}"}, 9.0, 2),
    "pianet": ("GregSullivan.E-Pianos", {"reg": rf"^Pianet T/Samples/(?P<k>\d+)_[A-G]#?\d_(?P<l>P|FF){W}", "rel": rf"^Pianet T/Samples/(?P<k>\d+)_[A-G]#?\d_release{W}"}, 7.0, 2),
    "wurli": ("GregSullivan.E-Pianos", {"reg": rf"^Wurlitzer EP200/Samples/{N}(?P<l>[a-z]+){W}"}, 7.0, 2),
    "knight": ("VCSL", {"reg": rf"Upright Piano, Knight/Sustains/Player_vl(?P<l>\d)_rr(?P<r>\d)_{N}{W}"}, 8.0, 2),
    "yupright": ("VCSL", {"reg": rf"Upright Piano, Yamaha/Sustains/Upright1_Sus_{N}_vl(?P<l>\d)_rr(?P<r>\d){W}"}, 8.0, 2),
    "emily": ("karoryfer.emilyguitar", {"reg": rf"^notes/{N}_(?P<l>[a-z]+)_rr(?P<r>\d){W}", "rel": rf"^release/{N}_release_rr(?P<r>\d){W}"}, 6.0, 1),
    "archE": ("karoryfer.shinyguitar", {"reg": rf"^Samples/electric/{N}_vl(?P<l>\d)_rr(?P<r>\d)_2{W}", "rel": rf"^Samples/electric/{N}_release_rr(?P<r>\d)_2{W}"}, 6.0, 1),
    "archA": ("karoryfer.shinyguitar", {"reg": rf"^Samples/acoustic/{N}_vl(?P<l>\d)_rr(?P<r>\d)_1{W}", "rel": rf"^Samples/acoustic/{N}_release_rr(?P<r>\d)_1{W}"}, 6.0, 1),
    "nylon": ("spanish-classical-guitar", {"reg": rf"^samples/{N}{W}"}, 6.0, 1),
    "caveman": ("karoryfer.caveman-cosmonaut", {f"{a}": rf"^Samples/{a}_{N}{W}" for a in ("all_all_all", "bass_all", "bass_16_1", "clarinet", "tremolo")}, 5.0, 1),
    "vibes": ("VCSL", {"reg": rf"Vibraphone/Soft Mallets/.*_{N}_v(?:l)?(?P<l>\d)(?:_rr(?P<r>\d))?.*{W}"}, 8.0, 2),
    "tranh": ("VCSL", {"reg": rf"Dan Tranh/Normal/{N}_(?P<l>mf|ff|f)_(?P<r>\d){W}", "vib": rf"Dan Tranh/Vibrato/{N}_vib_(?P<l>mf|ff)_(?P<r>\d){W}", "trem": rf"Dan Tranh/Tremolo/{N}_Trem_(?P<r>\d){W}"}, 6.0, 2),      # ダン・チャイン（ベトナムの16弦の琴。日本の箏と同じ仲間）
    "tenorsax": ("VCSL", {"reg": rf"Tenor Saxophone/Vibrato/.*_{N}_.*{W}", "plain": rf"Tenor Saxophone/Non-Vibrato/.*_{N}_(?:.*vl?(?P<l>\d))?.*{W}"}, 6.0, 1),
}
def get(u):
    for t in range(6):
        try: x, sr = sf.read(io.BytesIO(urllib.request.urlopen(u, timeout=60).read()), always_2d=True, dtype="float32"); return (resample_poly(x, 147, 160, axis=0).astype(np.float32) if sr == 48000 else resample_poly(x, 1, 2, axis=0).astype(np.float32) if sr == 88200 else resample_poly(x, 147, 320, axis=0).astype(np.float32) if sr == 96000 else x)
        except Exception:
            if t == 5: raise
            time.sleep(1.5 * (t + 1))
def onset(y):
    """はじいた瞬間。低い音は波そのものがゆっくりなので、200Hz より上だけで見る（指が弦にふれる小さな音には、だまされない）"""
    h = sosfilt(HP, y[:int(.6 * SR)]); k = 176; e = np.sqrt(np.convolve(h ** 2, np.ones(k) / k, "same")); m = e[:int(.45 * SR)].max(); i = int(np.argmax(e > .5 * m)); j = i
    while j > 0 and e[j] > .18 * m and i - j < 400: j -= 1      # 立ち上がりの、はじめまでもどる
    return j + k // 3
def _cents(z, f, rng):
    T = SR / f
    if len(z) < max(4.6 * T, 2200): return 0.0, 0.0
    w = np.hanning(len(z)); A = lambda v: np.fft.irfft(np.abs(np.fft.rfft(v, 4 * len(v))) ** 2)[:len(v)]; ac = A(z * w) / (A(w) + 1e-3 * len(z)); ac = ac / (ac[0] + 1e-20); c = Q = 0.0      # 窓の形のぶんを割って、長い周期でも正しく測る
    for q, r in ((1, rng), (2, 60), (4, 30), (8, 15), (16, 8)):      # 1周期 → 2周期 → … と、だんだん細かく測る
        if q * T > .45 * len(z): break
        T1 = T * 2 ** (-c / 1200); a = int(q * T1 * 2 ** (-r / 1200)) - 1; b = int(q * T1 * 2 ** (r / 1200)) + 3; j = a + int(np.argmax(ac[a:b])); d = ac[j - 1] - 2 * ac[j] + ac[j + 1]; p = float(np.clip((ac[j - 1] - ac[j + 1]) / (2 * d), -1, 1)) if d else 0.0; c = float(1200 * np.log2(SR * q / (j + p) / f)); Q = float(ac[j])
    return c, Q
def pitch(y, on, n, rng=130):
    """名前の高さ n と、本当の高さとのずれ。強くはじいた弦は、はじめ高くて、だんだん落ちつく。→ 落ちついた所のずれ（セント）・確かさ・はじめの高い分（セント。0.25秒で消えていく）"""
    f = 440 * 2 ** ((n - 69) / 12); k = lambda a, b: y[on + int(a * SR):on + int(b * SR)]; c, q = _cents(k(.03, .65), f, rng); a, qa = _cents(k(.012, .312), f, rng); b, qb = _cents(k(.45, .95), f, rng)
    if q > .5 and qa > .5 and qb > .5 and abs(a - c) < 90 and abs(b - c) < 60: g = float(np.clip((a - b) / (np.exp(-.162 / .25) - np.exp(-.7 / .25)), 0, 110)); return b - g * np.exp(-.7 / .25), q, g
    return c, q, 0.0
def octave(y, on, n):
    """名前の書き方が、本当の高さと何オクターブちがうか（-2〜2）"""
    z = y[on + 2205:on + 2205 + SR]
    if len(z) < 8000: return None
    P = np.abs(np.fft.rfft(z * np.hanning(len(z)), 4 * len(z))); F = np.fft.rfftfreq(4 * len(z), 1 / SR); f = 440 * 2 ** ((n - 69) / 12); pk = lambda q: P[max(0, int(np.searchsorted(F, q * .97))):int(np.searchsorted(F, q * 1.03)) + 1].max(initial=0); best = None
    for oc in range(-2, 3):
        g = f * 2 ** oc
        if g < 20 or g > 4000: continue
        a = np.array([pk(g * i) for i in range(1, 11)]); s = np.log(a[:10] + 1e-6 * P.max()).mean() - .6 * np.log(np.array([pk(g * (i + .5)) for i in range(1, 6)]) + 1e-6 * P.max()).mean() + .15 * oc
        if best is None or s > best[0]: best = (s, oc)
    return best[1]
def finish(name):
    """録音ごとに、はじいた瞬間・高さのずれ・大きさを測って、一覧に書く"""
    J = OUT / f"{name}.json"; ix = json.loads(J.read_text()); A = {a: sf.read(OUT / f"{name}-{a}.flac", dtype="float32", always_2d=True)[0].mean(1) for a in ix if a[0] != "_"}; V = []
    for a, x in A.items():
        if a == "rel": continue
        for m in ix[a]["items"][::3]: y = x[m[3]:m[3] + m[4]]; o = octave(y, onset(y), m[0]); V += [o] if o is not None else []
    oc = int(max(set(V), key=V.count)) if V else 0
    if len(S[name]) > 4: oc = S[name][4] - ix.get("_oct", 0)
    ix["_oct"] = ix.get("_oct", 0) + oc
    for a, x in A.items():
        for m in ix[a]["items"]:
            m[0] += 12 * oc; y = x[m[3]:m[3] + m[4]]; on = onset(y); c, q, g = pitch(y, on, m[0]) if a != "rel" else (0.0, 0.0, 0.0); m[6:] = [on, round(c, 1), round(float(10 * np.log10(((y[on:on + int(.4 * SR)] * m[5]) ** 2).mean() + 1e-12)), 2), round(q, 3), round(g, 1)]
        I = ix[a]["items"]; c = np.array([m[7] for m in I]); q = np.array([m[9] for m in I]); med = float(np.median(c[q > .5])) if (q > .5).any() else 0.0
        for m in I:
            if m[9] < .5 or abs(m[7] - med) > 70: m[7], m[10] = round(med, 1), 0.0      # 測れなかったものは、まわりの値にする
        print(name, a, len(I), "録音 高さ", min(m[0] for m in I), "〜", max(m[0] for m in I), "段", ix[a]["layers"], "書き方のずれ", ix["_oct"], "オクターブ ずれ（セント）中央 %.0f 幅 %.0f〜%.0f 測れない %d" % (med, np.percentile(c, 5), np.percentile(c, 95), int((q < .5).sum())), flush=True)
    J.write_text(json.dumps(ix)); verify(name, A)
def broken(y):
    """録音そのものがこわれていないか（大きすぎた所で、数の符号がひっくり返っている「バチッ」）。となりどうしの数のまん中から、全体の山の6割より大きくはなれている点があれば、こわれている"""
    y = np.asarray(y, np.float32).reshape(len(y), -1).mean(1); return len(y) > 9 and float(np.abs(y[1:-1] - .5 * (y[:-2] + y[2:])).max()) > .6 * float(np.abs(y).max())
def verify(name, A):
    """直した高さで鳴らしたつもりで測り直し、まだずれているものは、もう一度直す。直しきれないものは使わない印（最後の数字 1）をつける"""
    J = OUT / f"{name}.json"; ix = json.loads(J.read_text()); sk = fx = 0
    for a, x in A.items():
        if a == "rel": continue
        I = ix[a]["items"]; by = {}
        for m in I:
            y = x[m[3]:m[3] + m[4]]; f = 440 * 2 ** ((m[0] - 69) / 12); k = np.arange(int(.45 * SR)) / SR; z = y[m[6] + 900:m[6] + 900 + len(k)]; k = k[:len(z)] + 900 / SR; r = 2 ** (-(m[7] + m[10] * .8 * np.exp(-k / .25)) / 1200); u = np.cumsum(r) - r[0]; w = np.interp(u[u < len(z) - 1], np.arange(len(z)), z); c, q = _cents(w, f, 130); bad = 0
            if q > .55 and abs(c) > 9 and abs(c) < 70: m[7] = round(m[7] + c, 1); fx += 1
            elif q <= .4 or abs(c) > 12: bad = 1
            if broken(y): bad = 1
            m[11:] = [bad]; by.setdefault((m[0], m[1]), []).append(m)
        for g in by.values():
            if all(m[11] for m in g):
                for m in g: m[11] = 0 if len({h[0] for h in I if not h[11]}) < 6 else 1
            sk += sum(m[11] for m in g)
    J.write_text(json.dumps(ix)); print(name, "直した", fx, "使わない", sk, flush=True)
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[3:]:
        repo, arts, sec, nch = S[name][:4]; F = [l.strip() for l in open(LS / f"ls_{repo}.txt")]; J = OUT / f"{name}.json"; ix = json.loads(J.read_text()) if J.exists() else {}; base = f"https://raw.githubusercontent.com/{OWN.get(repo, 'sfzinstruments')}/{repo}/HEAD/"
        for art, rx in arts.items():
            if art in ix: continue
            t0 = time.time(); H = []
            for f in F:
                m = re.search(rx, f)
                if not m: continue
                g = m.groupdict(); n = int(g["k"]) if g.get("k") else PC[g["n"][0].lower()] + dict(b=-1).get(g["n"][1:], 1 if g["n"][1:] == "#" else 0) + 12 * (int(g["o"]) + 1); l = g.get("l") or "1"; r = g.get("r") or "1"; H.append((n, l.lower(), int(r) if r.isdigit() else ord(r) - 96, f))
            if not H: print("×", name, art, "見つからない"); continue
            L = sorted({h[1] for h in H}, key=lambda q: (DY.index(q) if q in DY else int(q) if q.isdigit() else 5)); H.sort(key=lambda h: (h[0], L.index(h[1]), h[2])); mx = int((sec if art not in ("rel", "stac") else 1.2) * SR); M = []; at = 0; w = sf.SoundFile(str(OUT / f"{name}-{art}.flac"), "w", SR, nch, "PCM_16")
            with cf.ThreadPoolExecutor(16) as ex:
                for (n, l, r, f), x in zip(H, ex.map(lambda h: get(base + urllib.parse.quote(h[3])), H)):
                    y = x[:mx]; y = y.mean(1, keepdims=True) if nch == 1 else (y[:, :2] if y.shape[1] > 1 else np.repeat(y, 2, 1)); y = np.ascontiguousarray(y); h = 1102; k = len(y) // h
                    if k < 2: continue
                    e = np.sqrt((y[:k * h].reshape(k, h, nch) ** 2).mean((1, 2))); q = np.nonzero(e > max(e.max() * 10 ** (-62 / 20), 1e-5))[0]; y = y[:int((q[-1] + 2) * h)]; f_ = min(len(y), int(.15 * SR)); y = y.copy(); y[-f_:] *= (np.linspace(1, 0, f_) ** 2)[:, None]; pk = float(np.abs(y).max()) or 1; w.write(y / pk * .97); M.append([n, L.index(l), r, at, len(y), pk / .97, 0, 0.0, 0.0, 0.0]); at += len(y)
            w.close(); ix[art] = dict(layers=L, items=M); J.write_text(json.dumps(ix)); print(name, art, len(M), "録音", f"{time.time() - t0:.0f}秒", flush=True)
        finish(name)
if __name__ == "__main__": main()
