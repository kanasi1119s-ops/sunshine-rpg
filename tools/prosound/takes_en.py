#!/usr/bin/env python3
"""英語の歌の、行ごとの「テイク選び」（2027-01-01「Blinker」で、1つの道具にまとめた）。本番の旋律・調声・伴奏の中で、言い方を 11 通り歌わせて、いちばん言葉に聞こえるものを出す。結果は、台本の SAY に手で書く
使い方: python3 台本.py mix 伴奏.flac bgm   … 先に、歌なしの伴奏を作る
        python3 tools/prosound/takes_en.py 台本.py 伴奏.flac 場面:行,行 場面:行 …   （行は 0 から。1行 40秒くらい）
  出てくるもの: 「声だけの点・伴奏の中の点」。名前は 今／息（t・p・k に息をまぜる w）／切（link 0）／長（con .72）／ゆ（el 1.0 子音の多い所で、前の短い音がゆずる）／大（fm 1.1）／小（fm 1.0）
  台本に SING・WORDS・PH・LINE・EN・how・VOX・TN があるもの（u18_12_blinker.py と同じ形）。モデルは faster-whisper の small（環境変数 WHISPER_SMALL）
  点がぶれるので、2つの点の合計で選ぶ。どれも低い行は、音を長くする（16分の「to a」→ 8分）・強い言葉に言いかえる（map → voice）"""
import sys, os, re, io, difflib, contextlib, importlib.util, numpy as np; from scipy import signal
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "../singer")]
WEAK = set("a the to of and but at is am i'm i i'd i'll i've you your you've you'll you're it it's that there's so on if in as was or my for by be have when would has are me we we're were from until than them had do".split()); LATE = set("along arrive arrived again across allowed until inside before because about asleep already alone".split())
def breath(words, PH):      # 強く言う音節の t・p・k に、息をまぜる
    o = {}
    for w in set(words):
        P = [p.split(".") for p in PH[w]]; ch = False
        for i, p in enumerate(P):
            if w not in WEAK and i == (1 if w in LATE else 0) and p[0] in ("t", "p", "k") and p[1] not in ("h", "r", "l", "w", "j"): P[i] = p[:1] + ["h"] + p[1:]; ch = True
        if ch: o[w] = "|".join(".".join(p) for p in P)
    return o
def main():
    A = sys.argv[1:]; sys.argv = ["x"]; sys.path.insert(0, os.path.dirname(os.path.abspath(A[0]))); sp = importlib.util.spec_from_file_location("m", A[0]); m = importlib.util.module_from_spec(sp)
    with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(m)
    import sing as S, sing_en, songvoc as SV, soundfile as sf; from songkit import n2m; from faster_whisper import WhisperModel
    W = WhisperModel(os.environ.get("WHISPER_SMALL", "small"), device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 2); SR = 44100; s, PH = m.s, m.PH; B, _ = sf.read(A[1], dtype="float32", always_2d=True); off = s.t0 - .12; TG = m.VOX["target"]
    nz = lambda t: re.sub(r"[^a-z' ]", " ", re.sub(r"\b([1-4])00\b", lambda g: "one two three four".split()[int(g[1]) - 1] + " hundred", t.lower().replace("’", "'")).replace("everyone", "every one")).split()
    def hear(x): y = signal.resample_poly(x.mean(1) / (np.abs(x).max() + 1e-9) * .8, 160, 441).astype(np.float32); return " / ".join(q.text.strip() for q in W.transcribe(y, language="en", beam_size=5, condition_on_previous_text=False, temperature=0.0)[0])
    pt = lambda ws, h: sum(b.size for b in difflib.SequenceMatcher(None, ws, nz(h), autojunk=False).get_matching_blocks()) / len(ws)
    def base(n, j):      # 台本の、その行の音（つなげる前）と言葉
        L = [l.split() for l in m.WORDS[n].split("|")]; ws = [w.lower() for w in L[j]]; c0 = sum(len(PH[w.lower()]) for l in L[:j] for w in l); c1 = c0 + sum(len(PH[w]) for w in ws); q = 0.0; c = 0; N = []
        for w in m.SING[n].replace("|", " ").split():
            if w[0] == "r": q += float(w[1:]); continue
            g = re.match(r"([A-G][#b]?\d)([a-z']*|~)([\d.]+)$", w); d = float(g[3]); b = m.AT[n] * 4 + q; q += d
            if g[2] != "~":
                if c0 <= c < c1: N.append([b, d, n2m(g[1]), None])
                c += 1
            elif c0 < c <= c1:
                if N[-1][2] == n2m(g[1]) and abs(N[-1][0] + N[-1][1] - b) < 1e-6: N[-1][1] += d
                else: N.append([b, d, n2m(g[1]), "ー"])
        return N, ws
    def judge(n, j, w={}, link=1, **o):
        N, ws = base(n, j); P = iter([("_" if i == 0 else "") + p for x in ws for i, p in enumerate((w[x] if x in w else "|".join(PH[x])).split("|"))]); N = [(b, d, p, t or next(P)) for b, d, p, t in N]; N = sing_en.link(N) if link else N; b0 = N[0][0] - 2; vd = {**m.EN, "enMap": None}; st = []; q = 0.0
        for b, d, p, t in N:
            if b - b0 > q + 1e-6: st.append(f"R:{b - b0 - q:g}")
            st.append(f"{SV.nm(p)}:{d:g}:{t}"); q = b - b0 + d
        vd["notes"] = " ".join(st + ["R:1"]); vd["draw"] = [[b - b0, d_] for b, d_ in m.TN.draw(N, s.sec, lambda b, i: m.how(N, b, i), 1, 1.0, {})]; vd |= o; x = S.render_song(dict(bpm=m.BPM, beats=4, vocals=[vd]), SR, dry=True); x = SV.treat((x if x.ndim > 1 else np.stack([x, x], 1)).astype(np.float32), ds=0)
        i0 = int((s.sec(b0) - off) * SR); a, z = max(0, int((s.sec(N[0][0]) - s.sec(b0) - .28) * SR)), int((s.sec(N[-1][0] + N[-1][1]) - s.sec(b0) + .35) * SR); y = x[a:z]; b = B[max(0, i0 + a):i0 + a + len(y)]; y = y[:len(b)]; kv, kb = SV.kw(y), SV.kw(b); on = np.convolve(np.abs(kv), np.ones(2000) / 2000, "same"); on = on > on.max() * .15
        y = y * 10 ** ((TG.get(n, TG["*"]) + 10 * np.log10((kb[on] ** 2).mean() / (kv[on] ** 2).mean())) / 20); h1, h2 = hear(y), hear(SV.space(b, y, m.VOX.get("space", 14.0)) + y); return pt(ws, h1), pt(ws, h2), h1, h2
    for q in A[2:]:
        n, js = q.split(":")
        for j in map(int, js.split(",")):
            ws = base(n, j)[1]; h = breath(ws, PH); V = {"今": {}, "切": dict(link=0), "長": dict(enCons=.72), "ゆ": dict(enElastic=1.0), "大": dict(formant=1.1), "小": dict(formant=1.0), "切長": dict(link=0, enCons=.72)} | ({"息": dict(w=h), "息長": dict(w=h, enCons=.72), "息切": dict(w=h, link=0), "息ゆ": dict(w=h, enElastic=1.0)} if h else {}); T = sorted(((*judge(n, j, **v), k) for k, v in V.items()), key=lambda r: -(r[0] + r[1]))
            print(f"{n}:{j} {' '.join(ws)}\n    " + " / ".join(f"{r[4]} {100 * r[0]:.0f}・{100 * r[1]:.0f}" for r in T[:6]) + f" | 今 {' '.join(f'{100 * v:.0f}' for v in next(r for r in T if r[4] == '今')[:2])} | {T[0][3][:60]}" + (f" | 息＝{h}" if T[0][4].startswith("息") else ""), flush=True)
if __name__ == "__main__": main()
