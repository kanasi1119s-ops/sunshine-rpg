"""プロ音源の音作りの道具: 圧縮・立ち上がりの強調・ゲート（dsp.c）と、イコライザー・歪み・測り方"""
import os, ctypes as C, subprocess, numpy as np
from scipy.signal import sosfilt, resample_poly, lfilter
H = os.path.dirname(os.path.abspath(__file__)); so = "/tmp/prosound-dsp.so"
if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(H + "/dsp.c"): subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", so, H + "/dsp.c", "-lm"], check=True)
_l = C.CDLL(so); _l.ftz(); _l.comp.restype = C.c_double; _l.limiter.restype = C.c_double; _f = lambda a: a.ctypes.data_as(C.POINTER(C.c_float)); d_ = C.c_double; SR = 44100
def _key(x, key, hp=0):
    k = x if key is None else key; k = np.abs(k).max(1) if k.ndim > 1 and hp == 0 else (k.mean(1) if k.ndim > 1 else k)
    return np.ascontiguousarray((sosfilt(hpf(hp), k) if hp else k).astype(np.float32))
def comp(x, thr=-20, ratio=4, att=10, rel=100, knee=6, makeup=0, mix=1, rms=0, hp=0, key=None, show=None):
    x = np.ascontiguousarray(x, np.float32); y = x if x.ndim > 1 else x[:, None]; k = _key(y, key, hp); g = _l.comp(_f(k), _f(y), len(y), y.shape[1], d_(SR), d_(thr), d_(ratio), d_(att), d_(rel), d_(knee), d_(makeup), d_(mix), d_(rms))
    if show: print(f"  圧縮 {show}: 平均 {g:.1f}dB")
    return x
def transient(x, att=0, sus=0, key=None):
    x = np.ascontiguousarray(x, np.float32); y = x if x.ndim > 1 else x[:, None]; _l.transient(_f(_key(y, key)), _f(y), len(y), y.shape[1], d_(SR), d_(att), d_(sus)); return x
def gate(x, thr=-40, rng=-20, hold=60, rel=80, key=None):
    x = np.ascontiguousarray(x, np.float32); y = x if x.ndim > 1 else x[:, None]; _l.gate(_f(_key(y, key)), _f(y), len(y), y.shape[1], d_(SR), d_(thr), d_(rng), d_(hold), d_(rel)); return x
def limit(x, ceil=-1.0, look=3.0, rel=70):
    """先読みのリミッター（山だけを、にごらせずにおさえる）。戻り値は、音と、いちばん下げた量 dB"""
    x = np.ascontiguousarray(x, np.float32).copy(); y = x if x.ndim > 1 else x[:, None]; p = np.abs(resample_poly(y, 4, 1, axis=0)).max(1); p = p[:len(p) // 4 * 4].reshape(-1, 4).max(1); e = np.maximum(np.abs(y).max(1), np.pad(p, (0, max(0, len(y) - len(p))))[:len(y)]).astype(np.float32); m = _l.limiter(_f(e), _f(y), len(y), y.shape[1], d_(SR), d_(10 ** (ceil / 20)), d_(look), d_(rel)); return x, float(m)
def _bq(b0, b1, b2, a0, a1, a2): return np.array([[b0 / a0, b1 / a0, b2 / a0, 1, a1 / a0, a2 / a0]])
def pk(f, g, q=1.0, sr=SR): A = 10 ** (g / 40); w = 2 * np.pi * f / sr; a = np.sin(w) / (2 * q); c = np.cos(w); return _bq(1 + a * A, -2 * c, 1 - a * A, 1 + a / A, -2 * c, 1 - a / A)
def ls(f, g, s=0.7, sr=SR): A = 10 ** (g / 40); w = 2 * np.pi * f / sr; c = np.cos(w); a = np.sin(w) / 2 * np.sqrt((A + 1 / A) * (1 / s - 1) + 2); r = 2 * np.sqrt(A) * a; return _bq(A * ((A + 1) - (A - 1) * c + r), 2 * A * ((A - 1) - (A + 1) * c), A * ((A + 1) - (A - 1) * c - r), (A + 1) + (A - 1) * c + r, -2 * ((A - 1) + (A + 1) * c), (A + 1) + (A - 1) * c - r)
def hs(f, g, s=0.7, sr=SR): A = 10 ** (g / 40); w = 2 * np.pi * f / sr; c = np.cos(w); a = np.sin(w) / 2 * np.sqrt((A + 1 / A) * (1 / s - 1) + 2); r = 2 * np.sqrt(A) * a; return _bq(A * ((A + 1) + (A - 1) * c + r), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - r), (A + 1) - (A - 1) * c + r, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - r)
def hpf(f, q=0.707, sr=SR): w = 2 * np.pi * f / sr; a = np.sin(w) / (2 * q); c = np.cos(w); return _bq((1 + c) / 2, -(1 + c), (1 + c) / 2, 1 + a, -2 * c, 1 - a)
def lpf(f, q=0.707, sr=SR): w = 2 * np.pi * f / sr; a = np.sin(w) / (2 * q); c = np.cos(w); return _bq((1 - c) / 2, 1 - c, (1 - c) / 2, 1 + a, -2 * c, 1 - a)
def eq(x, *s): return sosfilt(np.vstack(s), x, axis=0).astype(np.float32)
def sat(x, drive=2.0, mix=1.0, asym=0.0, os_=2):
    """真空管・テープのような、やわらかい歪み（os_ 倍の細かさで計算して、にごりを防ぐ）。大きさはほぼ変えない"""
    y = resample_poly(x, os_, 1, axis=0) if os_ > 1 else x; z = np.tanh(drive * (y + asym)) - np.tanh(drive * asym); z = z / drive / (1 - np.tanh(drive * asym) ** 2); z = resample_poly(z, 1, os_, axis=0)[:len(x)] if os_ > 1 else z
    return (x * (1 - mix) + z * mix).astype(np.float32)
db = lambda x: 10 * np.log10((np.asarray(x, np.float64) ** 2).mean() + 1e-14)
BANDS = [(30, 60), (60, 120), (120, 250), (250, 500), (500, 1000), (1000, 2000), (2000, 4000), (4000, 8000), (8000, 16000)]
def ltas(x, sr=SR):
    from scipy.signal import welch
    f, p = welch(x.mean(1) if x.ndim > 1 else x, sr, nperseg=8192); return np.array([10 * np.log10(p[(f >= a) & (f < b)].sum() * (f[1] - f[0]) + 1e-14) for a, b in BANDS])
_ir = {}
def plate(x, sec=2.0, pre=20, lo=280, hi=9000, seed=7, sr=SR):
    """プレート（鉄板）の残響。1本 → 左右の響きだけ。高い音ほど早く消える、すきまのない響き"""
    from scipy.signal import oaconvolve
    k = (sec, pre, lo, hi, seed, sr)
    if k not in _ir:
        n = int(sr * sec * 1.15); t = np.arange(n) / sr; R = np.random.default_rng(seed); f = np.fft.rfftfreq(n, 1 / sr); h = np.zeros((n, 2)); B = [(0, 250, 1.1), (250, 500, 1.08), (500, 1000, 1.0), (1000, 2000, .92), (2000, 4000, .76), (4000, 8000, .52), (8000, sr / 2, .32)]
        for c in range(2):
            F = np.fft.rfft(R.standard_normal(n))
            for a, b, m in B: h[:, c] += np.fft.irfft(F * ((f >= a) & (f < b)), n) * 10 ** (-3 * t / (sec * m))
        h *= (1 - np.exp(-t / .006))[:, None]; h = sosfilt(np.vstack([hpf(lo, sr=sr), hpf(lo, sr=sr), lpf(hi, sr=sr)]), h, axis=0); h = np.vstack([np.zeros((int(pre * sr / 1000), 2)), h]); _ir[k] = (h / np.sqrt((h ** 2).sum(0).mean())).astype(np.float32)
    x = x if x.ndim > 1 else np.stack([x, x], 1); return oaconvolve(x, _ir[k], axes=0)[:len(x)].astype(np.float32)
