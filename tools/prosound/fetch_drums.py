#!/usr/bin/env python3
"""プロ音源（ドラム）の取り寄せ: Naked Drums（Wilkinson Audio。SFZ 化 kinwie。CC BY 4.0・クレジット必要）の録音を、
強さの層ぜんぶ × くり返し10通り × マイクごと（近いマイク・上・中央の左右・近い部屋・遠い部屋）に、曲づくりで使う長さに切ってまとめる。

使い方: python3 -I tools/prosound/fetch_drums.py <NakedDrums の git（--filter=blob:none で clone したもの。Data/ だけ checkout）> <出力の置き場>
  出力: <楽器>-close.flac（近いマイク）・<楽器>-amb.flac（8ch: OHL OHR MSL MSR CRL CRR FRL FRR）・index.json。元の録音はリポジトリに入れない（約 350MB）
"""
import sys, re, json, io, time, urllib.parse, urllib.request, concurrent.futures as cf
from pathlib import Path
import numpy as np, soundfile as sf
REPO, OUT = Path(sys.argv[1]), Path(sys.argv[2]); ONLY = sys.argv[3:]; ND = Path("Wilkinson Audio/Naked Drums"); DATA = REPO / ND / "Data"; SR = 44100
BASE = "https://raw.githubusercontent.com/sfzinstruments/WilkinsonAudio.NakedDrums/master/"; RR = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
AMB = lambda p: {"OH": f"{p}_oh", "MS": f"{p}_ms", "CR": f"{p}_cr", "FR": f"{p}_fr"}
I = {  # 楽器: (元のキー, 近いマイク, 部屋の名前, 長さ秒, くり返しの数, 音量のグループ名)
    "Kick": ("KEY_KICK", {"In": "kick_in", "Sub": "kick_sub"}, "kick", 1.6, 10, None),
    "Snare": ("KEY_SNR1", {"Top1": "snare_top1", "Top2": "snare_top2", "Bot": "snare_bot"}, "snare", 1.6, 10, None),
    "SideStick": ("KEY_SIDE", {"Top1": "snare_top1", "Top2": "snare_top2", "Bot": "snare_bot"}, "snare", 0.9, 10, None),
    "HatTight": ("KEY_HH_TGH", {"Hat": "hats_di"}, "hats", 0.7, 10, None), "HatClosed": ("KEY_HH_CLS", {"Hat": "hats_di"}, "hats", 0.9, 10, None), "HatPedal": ("KEY_HH_PDL", {"Hat": "hats_di"}, "hats", 0.7, 8, None),
    "HatHalf": ("KEY_HH_HLF", {"Hat": "hats_di"}, "hats", 2.2, 8, None), "HatOpen": ("KEY_HH_OPN", {"Hat": "hats_di"}, "hats", 4.0, 8, None),
    **{f"Tom{i}": (f"KEY_TOM{i}", {"Tom": f"tom{i}_di"}, f"tom{i}", 2.6, 8, None) for i in range(1, 6)},
    "Ride": ("KEY_RD_BOW", {"Ride": "ride_di"}, "ride", 5.0, 8, None), "RideBell": ("KEY_RD_BEL", {"Ride": "ride_di"}, "ride", 5.0, 6, None),
    "Crash1": ("KEY_CRS1_EDG", {}, "crash1", 6.5, 6, "TRIM_CRS1_EDG"), "Crash2": ("KEY_CRS2_EDG", {}, "crash2", 6.5, 6, "TRIM_CRS2_EDG"),
    "Splash1": ("KEY_SPL1", {}, "splash1", 4.0, 4, None), "China1": ("KEY_CHN1", {}, "china1", 5.0, 4, None),
}
dfs = lambda t: {m[0]: m[1] for m in re.findall(r"#define \$(\w+)\s+(\S+)", t)}
macro = dfs((DATA / "macro.txt").read_text())
def plan(inst, group, key, vol, rr):
    text = (DATA / "group" / f"{group}.txt").read_text(); local = dfs(text); m = re.search(r"master_volume=\$(\w+)", text); md = float(macro.get(m[1], 0)) if m else 0.0
    b = next(b for b in text.split("<group>")[1:] if f"key=${key}\n" in b + "\n" and (not vol or f"group_volume=${vol}" in b))
    gv = re.search(r"group_volume=\$(\w+)", b); trim = md + (float(local.get(gv[1], macro.get(gv[1], 0))) if gv else 0.0); code = re.search(r"file/(\w+)\.txt", b)[1]; vt = int(re.search(r"region/v(\d)\.txt", b)[1])
    f = dfs((DATA / "file" / f"{code}.txt").read_text()); n = min(rr, len([k for k in f if k.startswith("CODE_")]) // vt); vv = [float(f.get(f"V{l}VOL", 0)) for l in range(1, vt + 1)]
    return trim, vt, n, vv, {(l, r): f"{f['MIC']}_{f['ART']}_{f[f'VEL{l}']}_{RR[r]}-{f[f'CODE_{r * vt + l:02d}']}.flac" for l in range(1, vt + 1) for r in range(n)}
def get(name):
    for t in range(5):
        try: return sf.read(io.BytesIO(urllib.request.urlopen(BASE + urllib.parse.quote(str(ND / "Samples" / name)), timeout=40).read()), always_2d=True)
        except Exception as e:
            if t == 4: raise
            time.sleep(1 + t)
OUT.mkdir(parents=True, exist_ok=True); ix = json.loads((OUT / "index.json").read_text()) if (OUT / "index.json").exists() else {}
for inst, (key, close, amb, sec, rr, vol) in I.items():
    if (ONLY and inst not in ONLY) or (not ONLY and inst in ix): continue
    t0 = time.time(); P = {m: plan(inst, g, key, vol, rr) for m, g in {**close, **AMB(amb)}.items()}; vt = P["OH"][1]; n = min(p[2] for p in P.values()); L = int(sec * SR); hits = [(l, r) for l in range(1, vt + 1) for r in range(n)]
    jobs = [(m, h, P[m][4][h]) for m in P for h in hits]; R = {}
    with cf.ThreadPoolExecutor(10) as ex:
        for (m, h, _), (x, sr) in zip(jobs, ex.map(lambda j: get(j[2]), jobs)):
            assert sr == SR, sr; x = x[:L].astype(np.float32); f = min(len(x), int(0.12 * SR)); y = np.zeros((L, x.shape[1]), np.float32); y[:len(x)] = x
            if len(x) >= L: y[-f:] *= np.linspace(1, 0, f)[:, None] ** 2
            R[m, h] = y
    lo = lambda l: int(macro[f"V{vt}{l}L"]); hi = lambda l: int(macro[f"V{vt}{l}H"]); st = lambda y: y if y.shape[1] == 2 else np.repeat(y, 2, 1)
    A = np.concatenate([np.concatenate([st(R[m, h]) for m in ("OH", "MS", "CR", "FR")], 1) for h in hits]); sf.write(OUT / f"{inst}-amb.flac", A, SR, subtype="PCM_24")
    if close: sf.write(OUT / f"{inst}-close.flac", np.concatenate([np.concatenate([R[m, h][:, :1] for m in close], 1) for h in hits]), SR, subtype="PCM_24")
    ix[inst] = dict(slot=L, layers=vt, rr=n, ranges=[(lo(l), hi(l)) for l in range(1, vt + 1)], close=list(close), trim={m: P[m][0] for m in P}, vvol={m: P[m][3] for m in P}, chan={m: int(R[m, hits[0]].shape[1]) for m in P})
    (OUT / "index.json").write_text(json.dumps(ix, ensure_ascii=False, indent=1)); print(inst, "層", vt, "くり返し", n, "録音", len(jobs), f"{time.time() - t0:.0f}秒", flush=True)
