#!/usr/bin/env python3
"""曲のドラム・ベース・ギターを、プロ音源（tools/prosound）で弾き直して、ミックス用のステム（44.1kHz・24ビット・左右）に書き出す。
使い方: python3 tools/prosound/render_band.py <曲の JSON> <出力の置き場> [--gtr ギターの JSON] [--old 前のステムの置き場（大きさをそろえる）…] [--only drums,bass,piano,wallL] [--seed n] [--tones 音づくりの表.json] [--patch "drums=arena,bass=flatpick,piano=felt"] [--sec 秒]
--patch: 見本帳（patches.py）の番号か名前で、音源を選ぶ。左は、曲の JSON の楽器の名前（drums はドラムぜんぶ）。右の音源が、どの種類でもよい（ピアノのパートを、シンセで鳴らすなど）
音づくりの表: {"ステムの名前": ["green か black", "音色（guitar.TONES）", {"drive": .4, …}, たね]}。書いていないギターのステムは作らない（前の音のまま使う）"""
import sys, os, re, json, glob, subprocess, tempfile, time
import numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from dsp import *
import drums as D, bass as B, guitar as G, piano as PN, midi
LAT = .003                                                       # どの楽器も、書いた拍の 3ミリ秒あとに音の頭がくるようにそろえる
kwt = lambda x: (lambda y: y + .6 * eq(y, hpf(1500)))(eq(x, hpf(100)))
def midi_of(song, inst, tmp):
    """曲の JSON から、その楽器だけの MIDI（人間らしいずれと強さ入り）を作る"""
    j = json.load(open(song)); P = [dict(p) for p in j["parts"] if p["instrument"] in inst]
    if not P: return None
    for p in P:
        if inst[0] in ("bass", "piano"): p["volume"] = .1         # 強さが上限（127）で頭打ちにならないように
    k = {a: b for a, b in j.items() if a not in ("vocals", "vocalLevel", "vocalRide")}; k.update(parts=P, title="p"); f = f"{tmp}/p.json"; json.dump(k, open(f, "w"), ensure_ascii=False)
    r = subprocess.run(["node", os.path.dirname(H) + "/composer/song.mjs", "build", f, "--out", tmp], capture_output=True, text=True); m = f"{tmp}/p.mid"; assert os.path.exists(m), r.stdout + r.stderr; o = f"{tmp}/{inst[0]}.mid"; os.replace(m, o); return o
def main():
    A = sys.argv[1:]; opt = lambda k, d=None: A[A.index(k) + 1] if k in A else d; song, out = A[0], A[1]; os.makedirs(out, exist_ok=True); only = (opt("--only") or "").split(",") if opt("--only") else None; seed = int(opt("--seed", 1)); old = [a for i, a in enumerate(A) if i and A[i - 1] == "--old"]; W = lambda k: not only or k in only; t0 = time.time()
    j = json.load(open(song)); ch = j["chords"].split() if isinstance(j["chords"], str) else j["chords"]; dur = float(opt("--sec", len(ch) * j.get("barsPerChord", 1) * j.get("repeats", 1) * j.get("beats", 4) * 60 / j["bpm"] + 2))
    def save(k, y, db_=None):
        y = y if y.ndim > 1 else np.stack([y, y], 1); y = y[:int(dur * SR)]; f = [g for o in old for g in glob.glob(f"{o}/*-{k}.flac")]
        if f: x, _ = sf.read(f[0], dtype="float32"); g = db(kwt(x)) - db(kwt(y)); y = y * 10 ** (g / 20)
        pk = float(np.abs(y).max()); y = y * (.97 / pk) if pk > .97 else y; sf.write(f"{out}/{k}.flac", y, SR, subtype="PCM_24"); print(f"○ {k} 山 {min(pk, .97):.2f} 大きさ {db(y):.1f}dB 高さごと {np.round(ltas(y) - ltas(y).max()).astype(int).tolist()} {time.time() - t0:.0f}秒", flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        PT = dict(q.split("=") for q in (opt("--patch") or "").split(",") if q)
        for k, pt in PT.items():
            if not W(k): continue
            import play as PL, patches, kits; p = patches.get(int(pt) if pt.isdigit() else pt); m = midi_of(song, ("kick", "snare", "hihat", "tom", "crash", "ride") if k == "drums" else (k,), tmp)
            if not m: print("×", k, "のパートが、曲にありません"); continue
            if k == "drums": ev = [(t + LAT, i, v) for t, i, v in kits.events(m)]
            else: R, _, _ = midi.read(m); q = 96 / np.median([r[4] for r in R]); ev = [(t + LAT, d, n, float(np.clip(v * q, 8, 127))) for t, d, c, n, v, i in R]
            save(k, PL.render(p["no"], [e for e in ev if e[0] < dur], dur, float(j["bpm"]), seed, PN.pedals(m) if k != "drums" else (), LAT)); PL.free()
        W_ = W; W = lambda k: W_(k) and k not in PT
        if W("drums"):
            m = midi_of(song, ("kick", "snare", "hihat", "tom", "crash", "ride"), tmp)
            if m: save("drums", D.mix(D.render([(t + LAT, k, v) for t, k, v in D.events(m)], dur, seed), opt("--drumtone", "jisho_stem"), show=False))
        if W("bass"):
            m = midi_of(song, ("bass",), tmp)
            if m: save("bass", B.tone(B.render([(t + LAT, *r) for t, *r in B.events(m)], dur, seed), opt("--bass", "pop"), show=False))
        if W("piano"):
            m = midi_of(song, ("piano",), tmp)
            if m:
                R, _, _ = midi.read(m); w = [float(q) for p in j["parts"] if p["instrument"] == "piano" and isinstance(p["notes"], str) for q in re.findall(r"%(\d+)", p["notes"])]; k = (np.median(w) if w else 84) / np.median([r[4] for r in R]); c0 = min(r[2] for r in R)
                y = PN.tone(PN.render([(t, d, p, v * k) for t, d, c, p, v, i in R], dur, seed, PN.pedals(m, c0) if "--nopedal" not in A else (), lat=LAT), opt("--piano", "pop")); save("piano", y + plate(y, 2.0) * float(opt("--pianowet", .16)))
    if opt("--gtr"):
        P = G.parse(opt("--gtr")); T = json.load(open(opt("--tones"))); 
        for k, (g, tn, kw, sd) in T.items():
            if not W(k): continue
            Q = {}; src = kw.pop("from", k)                      # from: 別のステムの演奏（同じ弾き方・同じ弦の音）を、別のアンプに通す
            for i, p in enumerate([p for p in P if p["stem"] == src]):
                if p["notes"]: Q[p["pan"]] = Q.get(p["pan"], 0) + G.string(p["notes"], dur, g, sd * 100 + i, lat=LAT) * 10 ** (p["k"].get("gainDb", 0) / 20)
            wet = kw.pop("wet", 0); sec = kw.pop("sec", 1.8); y = 0
            for q, x in Q.items(): z = G.pan(G.tone(x, tn, **kw), q); y = z if isinstance(y, int) else y + z
            save(k, y + plate(y.mean(1), sec) * wet if wet else y)
if __name__ == "__main__": main()
