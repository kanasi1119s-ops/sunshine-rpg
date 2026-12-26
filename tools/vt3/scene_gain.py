# 仕上げの最後に、場面や小節ごとの大きさを直して、mp3 にする（混ぜ直しはいらない。1曲 1分ほど）
#   2026-12-26: 急に小さくなる所・小さすぎる前奏・さびしく聞こえる静かな場面を、混ぜたあとに見つけたとき用（U17-51・52）
# 使い方: python3 tools/vt3/scene_gain.py <台本.py> <v|b> <混ぜたままの音.flac> <出力.mp3>
#   台本の cfg に final={"v": {"場面": dB, "場面": [(はじめの小節, おわりの次, dB), …]}, "b": {…}} と書く（v＝歌入り・b＝伴奏だけ）
import sys, os, json, subprocess, tempfile, numpy as np, soundfile as sf
src, ver, inp, out = sys.argv[1:5]; sys.path.insert(0, os.path.dirname(os.path.abspath(src))); sys.argv = ["x"]
m = __import__(os.path.basename(src)[:-3]); import kenban_lib as K
BAR = 4 * 60 / K.P.bpm; G = K.CFG.get("final", {}).get(ver, {}); HERE = os.path.dirname(os.path.abspath(__file__))
base = os.path.basename(inp)[:-5]; w = f"/tmp/vp25/cl/{base}.wav"; os.makedirs("/tmp/vp25/cl", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", inp, w], check=True)
subprocess.run(["bash", "/tmp/vp25/tools/v3_finish.sh", w], check=False, capture_output=True); fin = f"/tmp/vp25/out/{base}.fin.flac"      # いつもの仕上げ（大きさ・高さのバランス）
x, sr = sf.read(fin, always_2d=True); g = np.zeros(len(x))
for n, v in G.items():
    assert n in K.B0, ("ない場面", n)
    for a, z, d in ([(0, K.LEN[n], v)] if not isinstance(v, (list, tuple)) else v): g[int((K.B0[n] + a) * BAR * sr):int((K.B0[n] + z) * BAR * sr)] += d
k = int(0.35 * sr); h = np.hanning(2 * k + 1); g = np.convolve(np.pad(g, k, mode="edge"), h / h.sum(), "same")[k:-k]; y = x * (10 ** (g / 20))[:, None]
t = 0.85; a_ = np.abs(y); over = a_ > t; y[over] = np.sign(y[over]) * (t + (0.97 - t) * np.tanh((a_[over] - t) / (0.97 - t)))
f = tempfile.mktemp(suffix=".wav"); sf.write(f, y, sr, subtype="PCM_24")
af = f"highshelf=f=5000:g=3.5:t=s:w=0.6,highshelf=f=11000:g=1.5:t=s:w=0.6,alimiter=limit={os.environ.get('LIMIT', '0.82')}:level=false"      # v3_remix.sh と同じ
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-af", af, "-c:a", "libmp3lame", "-b:a", "256k", out], check=True)
for q in (f, w, fin, f"/tmp/vp25/out/{base}.wav"):
    if os.path.exists(q): os.remove(q)
print("○", os.path.basename(out), {k_: v for k_, v in G.items()})
