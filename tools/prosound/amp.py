"""学習式アンプ（NAM）と、録音したスピーカーの響き（キャビネットIR）で、弦の直の音をギターアンプの音にする。計算は 48kHz"""
import os, json, ctypes as C, subprocess, numpy as np, soundfile as sf
from concurrent.futures import ThreadPoolExecutor
from scipy.signal import resample_poly, oaconvolve
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); so = "/tmp/prosound-nam.so"; FS = 48000
if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(H + "/nam.c"): subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", so, H + "/nam.c", "-lm"], check=True)
_l = C.CDLL(so); _m = {}
def load(name):
    if name in _m: return _m[name]
    j = json.load(open(f"{R}/assets-src/nam-models/{name}.nam")); j = j["config"]["submodels"][-1]["model"] if "submodels" in j["config"] else j; cfg = []; rf = 1; L = j["config"]["layers"]
    for q in L:
        n = len(q["dilations"]); K = q.get("kernel_sizes") or [q["kernel_size"]] * n; h = q.get("head") or {}; a = q["activation"]; a = a[0] if isinstance(a, list) else a; a = a["type"] if isinstance(a, dict) else a
        cfg += [q["input_size"], q["channels"], h.get("out_channels", q.get("head_size")), h.get("kernel_size", 1), int(h.get("bias", q.get("head_bias", False))), n, {"Tanh": 0, "LeakyReLU": 1, "ReLU": 2}[a], int(bool(q.get("gated", False))), *K, *q["dilations"]]; rf += sum((k - 1) * d for k, d in zip(K, q["dilations"])) + h.get("kernel_size", 1) - 1
    _m[name] = (np.array(j["weights"], np.float32), np.array(cfg, np.int32), len(L), rf); return _m[name]
def nam(x, name, workers=2, block=240000):
    w, c, n, rf = load(name); x = np.ascontiguousarray(x, np.float32); y = np.zeros(len(x), np.float32); P = lambda a, t: a.ctypes.data_as(C.POINTER(t))
    def go(u): o = np.zeros(len(u), np.float32); _l.nam_run(P(w, C.c_float), P(c, C.c_int), n, P(u, C.c_float), P(o, C.c_float), C.c_long(len(u))); return o
    idle = go(np.zeros(rf + 16, np.float32))[-1]                   # 何も弾いていないときの出力（ずれ）。引いておかないと、静かな所との境で「プチッ」と鳴る
    def run(a):
        u = x[max(0, a - rf):a + block]; u = np.ascontiguousarray(np.concatenate([np.zeros(max(0, rf - a), np.float32), u]))      # はじめは、無音で暖めてから
        if np.abs(u).max() > 1e-6: y[a:a + block] = go(u)[rf:] - idle
    with ThreadPoolExecutor(workers) as ex: list(ex.map(run, range(0, len(x), block)))
    return y
_ir = {}
def ir(name):
    """'jester-dyne/greenback-4x12-01' や 'a+b'（2本のマイクをまぜる。頭をそろえて足す）"""
    if name in _ir: return _ir[name]
    o = []
    for f in name.split("+"):
        x, sr = sf.read(f"{R}/assets-src/ir/{f}.wav", always_2d=True, dtype="float32"); x = x.mean(1); x = resample_poly(x, FS, sr) if sr != FS else x; k = int(np.argmax(np.abs(x))); x = x[max(0, k - 24):][:int(.25 * FS)]; x = np.concatenate([np.zeros(max(0, 24 - k), np.float32), x]); x = x * np.sign(x[24]); o.append(x / np.sqrt((x ** 2).sum()))
    n = max(map(len, o)); s = sum(np.pad(x, (0, n - len(x))) for x in o); e = min(int(.05 * FS), len(s) // 3); s[-e:] *= np.linspace(1, 0, e); _ir[name] = (s / np.sqrt((s ** 2).sum())).astype(np.float32); return _ir[name]
def cab(x, name): return oaconvolve(x, ir(name))[24:24 + len(x)].astype(np.float32)
