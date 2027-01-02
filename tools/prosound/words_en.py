#!/usr/bin/env python3
"""英語の歌が、曲の中で言葉に聞こえるかを、1行ずつ確かめる（2027-01-01「satellite」で作った）
使い方: python3 tools/prosound/words_en.py 台本.py 曲.flac [場面,場面]   … 混ぜた曲で
        python3 tools/prosound/words_en.py 台本.py stem:voc [場面,場面]  … 声だけで
  台本に WORDS（場面 → "1行め | 2行め"）・PH（単語 → 音節の発音）・NOTES・SC・AT があるもの（u18_11_satellite.py と同じ形）
用意: pip install faster-whisper。モデルは small（環境変数 WHISPER_SMALL に置き場所。なければ自動で入手）
1行ずつ、となりの行の出だしが入らないように切って、前後に 0.5秒の無音を付けて聞かせる（2027-01-02。付けないと、短いかけ声の聞き取りが、大きくぶれた）
目安: 声だけで 70% より上・曲の中で 60% より上。ただの読み上げの声は、同じ伴奏の中でも 95% だった。大きなモデルでも点はぶれるので、±5% は気にしない。さいごは人が聞いて決める"""
import sys, os, re, io, contextlib, difflib, importlib.util
def main():
    A = sys.argv[1:]; sys.argv = ["x"]; sys.path.insert(0, os.path.dirname(os.path.abspath(A[0]))); sp = importlib.util.spec_from_file_location("m", A[0]); m = importlib.util.module_from_spec(sp)
    with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(m)
    import numpy as np, soundfile as sf; from scipy import signal; from faster_whisper import WhisperModel
    W = WhisperModel(os.environ.get("WHISPER_SMALL", "small"), device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 2); s = m.s; st = A[1].startswith("stem:"); x, SR = sf.read(s.path(A[1][5:]) if st else A[1], dtype="float32", always_2d=True); off = 0 if st else s.t0 - .12; T = [0, 0]
    nz = lambda t: re.sub(r"[^a-z' ]", " ", t.lower().replace("’", "'")).split()
    def hear(y): y = signal.resample_poly(y.mean(1) / (np.abs(y).max() + 1e-9) * .8, 160, SR * 160 // 16000).astype(np.float32); return " / ".join(q.text.strip() for q in W.transcribe(y, language="en", beam_size=5, condition_on_previous_text=False, temperature=0.0)[0])
    for n, l in m.SC:
        if len(A) > 2 and n not in A[2].split(","): continue
        N = [e for e in m.NOTES if m.AT[n] * 4 - .01 <= e[0] < (m.AT[n] + l) * 4 - .01]; i = 0
        for t in (q.strip() for q in m.WORDS.get(n, "").split("|") if q.strip()):
            c = sum(len(m.PH[w.lower()]) for w in t.split()); E = []
            while c and i < len(N): E.append(N[i]); c -= N[i][3] != "ー"; i += 1
            while i < len(N) and N[i][3] == "ー": E.append(N[i]); i += 1
            a, z = s.sec(E[0][0]) - off - .28, s.sec(E[-1][0] + E[-1][1]) - off + .35; z = min(z, s.sec(N[i][0]) - off - .09) if i < len(N) and s.sec(N[i][0]) - off - .09 > s.sec(E[-1][0] + E[-1][1]) - off - .05 else z; y = x[int(max(0, a) * SR):int(z * SR)].copy(); f = min(400, len(y) // 4); y[:f] *= np.linspace(0, 1, f)[:, None]; y[-f:] *= np.linspace(1, 0, f)[:, None]; h = hear(np.pad(y, ((SR // 2, SR // 2), (0, 0)))); p = nz(re.sub(r"\d", "", t).replace("closeV", "close")); k = sum(b.size for b in difflib.SequenceMatcher(None, p, nz(h), autojunk=False).get_matching_blocks()); T[0] += k; T[1] += len(p); print(f"{n} {int(E[0][0] // 4):>3} {'○' if k == len(p) else '△' if k >= .6 * len(p) else '×'} {t:<42}→ {h[:80]}", flush=True)
    print(f"合った単語 {T[0]} / {T[1]} … {100 * T[0] / max(1, T[1]):.0f} %")
if __name__ == "__main__": main()
