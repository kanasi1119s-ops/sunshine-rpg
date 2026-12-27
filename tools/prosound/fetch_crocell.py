#!/usr/bin/env python3
"""プロ音源（ドラム）: メタルのキット CrocellKit（DrumGizmo。CC BY 4.0。クレジット必要）を、kits.py が読む形にする。
元の zip（5.6GB）は落とさない。目次と、選んだ打音の頭だけを取り出す（やり方は tools/soundfont/dg-extract.py と同じ）。
使い方: python3 -I tools/prosound/fetch_crocell.py <出力の置き場（例 /home/claude/pro/kits）> [楽器の名前…]
出力: <置き場>/cro/<楽器>.flac（マイクの数だけのチャンネル・16ビット）と kit.json。形は fetch_kits.py と同じ
マイク: C1・C2＝近く（キックは中と外、スネアは上と下）、OL・OR＝上、RL・RR＝部屋、XL＝上のまん中"""
import sys, os, re, json, time, importlib.util, threading, xml.etree.ElementTree as ET, concurrent.futures as cf
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
H = Path(__file__).resolve().parent; q = importlib.util.spec_from_file_location("dg", H.parent / "soundfont/dg-extract.py"); dg = importlib.util.module_from_spec(q); q.loader.exec_module(dg)
OUT = Path(sys.argv[1]) / "cro"; OUT.mkdir(parents=True, exist_ok=True); SR = 44100; URL = dg.KITS["crocell"]["url"]; P = "CrocellKit/"; J = OUT / "kit.json"; ix = json.loads(J.read_text()) if J.exists() else {}
MIC = {"OL": "OHLeft", "OR": "OHRight", "RL": "AmbLeft", "RR": "AmbRight", "XL": "OHCenter"}
I = {  # 楽器: (録音の名前…, 近くのマイク, 秒, 打つ数)
    "Kick": (("KDrumR", "KDrumL"), ("KDrumInside", "KDrumOutside"), 1.2, 40), "Snare": (("Snare",), ("SnareTop", "SnareBottom"), 1.3, 40), "Rim": (("SnareRimShot",), ("SnareTop", "SnareBottom"), 1.3, 12), "SideStick": (("SnareRim",), ("SnareTop", "SnareBottom"), .8, 10),
    "HatTight": (("HihatClosed",), ("Hihat",), .5, 26), "HatPedal": (("HihatPedal",), ("Hihat",), .6, 10), "HatHalf": (("HihatSemiOpen",), ("Hihat",), 1.8, 14), "HatOpen": (("HihatOpen",), ("Hihat",), 3.0, 14),
    "Tom1": (("Tom1",), ("Tom1",), 2.0, 14), "Tom2": (("Tom2",), ("Tom2",), 2.0, 14), "Tom3": (("FTom1",), ("FTom1",), 2.2, 14), "Tom4": (("FTom2",), ("FTom2",), 2.4, 14),
    "Ride": (("RideR",), ("Ride",), 4.0, 16), "RideBell": (("RideRBell",), ("Ride",), 4.0, 10), "Crash1": (("CrashL",), (), 5.5, 10), "Crash2": (("CrashR",), (), 5.5, 10), "China": (("ChinaR",), (), 4.5, 8), "China2": (("ChinaL",), (), 4.5, 8), "Splash": (("SplashL",), (), 3.0, 7)}
cd = dg.central_directory(URL); print("目次", len(cd), flush=True)
def hits(n):
    e = cd[P + n + "/" + n + ".xml"]; r = ET.fromstring(dg.head_of(URL, e, e[2])); o = []
    for s in r.iter("sample"): F = {a.get("channel"): (a.get("file"), int(a.get("filechannel"))) for a in s.iter("audiofile")}; o.append((float(s.get("power")), n, F))
    return sorted(o, key=lambda x: x[0])
def spread(a, n): return [a[int(round(i))] for i in np.linspace(int(len(a) * .06), len(a) - 1, min(n, len(a)))]
def one(job):
    (pw, n, F), need, sec = job; e = cd[P + n + "/" + next(iter(F.values()))[0]]; fmt, _ = dg.parse_wav(dg.head_of(URL, e, 65536)); tag, ch, sr, bits = fmt; fmt, raw = dg.parse_wav(dg.head_of(URL, e, 4096 + int(sec * sr) * ch * bits // 8)); assert (tag, bits) == (3, 32), fmt
    x = np.frombuffer(raw[:len(raw) // (ch * 4) * ch * 4], np.float32).reshape(-1, ch); y = x[:, [F[m][1] - 1 for m in need]]; return resample_poly(y, 147, 160, axis=0).astype(np.float32) if sr == 48000 else y
for inst, (names, close, sec, cnt) in I.items():
    if inst in ix or (sys.argv[2:] and inst not in sys.argv[2:]): continue
    t0 = time.time(); L = sum((spread(hits(n), cnt // len(names)) for n in names), []); mic = {**{f"C{i + 1}": m for i, m in enumerate(close)}, **MIC}; ch = list(mic); need = list(mic.values())
    with cf.ThreadPoolExecutor(8) as ex: Y = list(ex.map(one, [(h, need, sec) for h in L]))
    w = sf.SoundFile(str(OUT / f"{inst}.flac"), "w", SR, len(ch), "PCM_16"); at = 0; M = []
    for (pw, n, F), y in zip(L, Y):
        h = 1102; e = np.sqrt((y[:len(y) // h * h].reshape(-1, h, len(ch)) ** 2).mean((1, 2))); k = np.nonzero(e > max(e.max() * 10 ** (-58 / 20), 1e-5))[0]; n_ = min(len(y), int((k[-1] + 2) * h)) if len(k) else len(y); y = y[:n_].copy(); f = min(n_, int(.12 * SR)); y[-f:] *= (np.linspace(1, 0, f) ** 2)[:, None]
        # 頭の空白をそろえる（いちばん近いマイクの、鳴りはじめの 2ミリ秒前から）
        a = np.abs(y[:, 0] if close else y[:, ch.index("OL")]); o = max(0, int(np.argmax(a > a[:int(.3 * SR)].max() * .12)) - int(.002 * SR)); y = y[o:]; n_ = len(y); pk = float(np.abs(y).max()) or 1; lv = float(10 * np.log10((y[:int(.12 * SR)] ** 2).mean() + 1e-12)); w.write(y / pk * .97); M.append([round(pw, 6), 1, at, n_, pk / .97, lv]); at += n_
    w.close(); ix[inst] = dict(ch=ch, hits=M); J.write_text(json.dumps(ix)); print("cro", inst.ljust(9), f"{len(M)}打 × マイク {len(ch)}", f"{time.time() - t0:.0f}秒 通信の合計 {dg.fetched[0] / 1e6:.0f}MB", flush=True)
