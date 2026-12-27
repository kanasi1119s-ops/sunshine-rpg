#!/usr/bin/env python3
"""プロ音源（ドラムセットいろいろ）の取り寄せ: マイクごとに録ったドラムの録音を、必要な強さ・くり返しだけ選んで、曲づくりで使う長さに切ってまとめる。
使い方: python3 -I tools/prosound/fetch_kits.py <録音の一覧の置き場（ls_<名前>.txt）> <出力の置き場> <キットの名前…>
出力: <キット>/<楽器>.flac（マイクの数だけのチャンネル・16ビット・1打ごとに大きさをそろえて入れる）と kit.json（マイクの名前・1打ごとの長さと本当の大きさ）
マイク: C1・C2＝近くのマイク、OL・OR＝上のマイク、RL・RR＝部屋のマイク、XL・XR＝そのほか（まん中の2本・窓ぎわ など）"""
import sys, re, json, io, time, urllib.parse, urllib.request, concurrent.futures as cf
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
LS, OUT = Path(sys.argv[1]), Path(sys.argv[2]); SR = 44100; ORG = "sfzinstruments/"
SEC = dict(Kick=1.1, Snare=1.3, Rim=1.2, SideStick=.8, Ghost=.9, HatTight=.5, HatClosed=.6, HatPedal=.6, HatHalf=1.8, HatOpen=3.0, Tom1=2.0, Tom2=2.0, Tom3=2.2, Tom4=2.4, Ride=5.0, RideBell=5.0, Ride2=5.0, Crash1=6.0, Crash2=6.0, China=4.5, Splash=3.0, Stir=4.0)
CNT = dict(Kick=30, Snare=36, Rim=12, SideStick=12, Ghost=12, HatTight=26, HatClosed=26, HatPedal=10, HatHalf=14, HatOpen=14, Tom1=16, Tom2=16, Tom3=16, Tom4=16, Ride=20, RideBell=10, Ride2=16, Crash1=10, Crash2=10, China=6, Splash=6, Stir=8)
# キット: (リポジトリ, {楽器: (正規表現。v＝強さ・r＝くり返し・m＝マイク, {マイク: 名前（2ch の録音は "名前*"）})})
def drs(n, *c): return (rf"Samples/{n}/(?P<v>\d+)-{n}-(?P<m>\w+)\.flac$", {**{f"C{i + 1}": x for i, x in enumerate(c)}, "OL": "OHL", "OR": "OHR", "RL": "AmbL", "RR": "AmbR"})
def vir(n, c=None): return (rf"Samples/(?P<m>\w+)/\w+/\w+?_{n}_vl(?P<v>\d+)(?:_rr(?P<r>\d+))?\.", {**({"C1": c} if c else {}), "O": "oh*", "R": "room*", "X": "mid*"})
def rus(n, *c): return (rf"Samples/{n}/(?P<m>\w+)/\w+?_vl(?P<v>\d+)_rr(?P<r>\d+)\.", {**{f"C{i + 1}": x for i, x in enumerate(c)}, "O": "oh*"})
def unr(d, n, *c, st=False): return (rf"Samples/{d}/(?P<m>\w+)/rr\d/{n}_vl(?P<v>\d+)_rr(?P<r>\d+)\.", {**{f"C{i + 1}": x for i, x in enumerate(c)}, **({"O": "oh*"} if st else {"OL": "ohl", "OR": "ohr"})})
def smd(p): return (rf"{p}/RR(?P<r>\d+)/(?P<v>\d+)_[^/]*(?P<m>)\.wav$", {"O": "*"})
def gog(n, c="snare"): return (rf"Samples/(?P<m>\w+)_mic/{n}_vl(?P<v>\d+)_rr(?P<r>\d+)\.", {"C1": c, "C2": "side", "OL": "oh", "RL": "wndw", "RR": "front", "XL": "retro"})
def swi(n, *c): return (rf"Samples/(?P<w>wet/)?{n}/\w+?_vl(?P<v>\d+)_rr(?P<r>\d+)(?:_(?P<m>\w+))?\.", {**{f"C{i + 1}": x for i, x in enumerate(c)}, "R": "wet*"})
def frk(n): return (rf"Samples/{n}/(?P<m>\w+)/\w+?_vl(?P<v>\d+)_rr(?P<r>\d+)\.", {"C1": "top", "C2": "btm", "O": "oh*"})
SM = r"SMDrum Stereo \(Samples\)/"; SC = r"SMD Cymbals Stereo \(Samples\)/"
KITS = {
    "drs": ("DrumGizmo.DRSKit", dict(Kick=drs("Kdrum_with_contact", "Kdrum_back", "Kdrum_front"), Snare=drs("Snare", "Snare_top", "Snare_bottom"), Rim=drs("Snare_rim", "Snare_top", "Snare_bottom"), HatTight=drs("Hihat_closed", "Hihat"), HatPedal=drs("Hihat_foot", "Hihat"), HatHalf=drs("Hihat_semi_open", "Hihat"), HatOpen=drs("Hihat_open", "Hihat"), Tom1=drs("Tom1", "Tom1"), Tom2=drs("Tom2", "Tom2"), Tom4=drs("Tom3", "Tom3"), Ride=drs("Ride_tip", "Ride"), RideBell=drs("Ride_shank_bell", "Ride"), Crash1=drs("Crash_left_shank"), Crash2=drs("Crash_right_shank"))),
    "mul": ("DrumGizmo.MuldjordKit", dict(Kick=drs("KdrumR", "KdrumR", "Trigger"), Snare=drs("Snare", "Snare_top", "Snare_bottom"), HatTight=drs("HihatClosed", "Hihat"), HatOpen=drs("HihatOpen", "Hihat"), Tom1=drs("Tom1", "Tom1"), Tom2=drs("Tom2", "Tom2"), Tom3=drs("Tom3", "Tom3"), Tom4=drs("Tom4", "Tom4"), Ride=drs("RideR", "RideR"), RideBell=drs("RideRBell", "RideR"), Crash1=drs("CrashL"), Crash2=drs("CrashR"), China=drs("China"))),
    "vir": ("virtuosity_drums", dict(Kick=vir("kick_snon", "kickmic"), Snare=vir("snare_center", "snaremic"), Rim=vir("snare_rimshot", "snaremic"), SideStick=vir("snare_crossstick", "snaremic"), HatTight=vir("hh_closed"), HatPedal=vir("hh_pedal"), HatHalf=vir("hh_half"), HatOpen=vir("hh_open"), Tom1=vir("htom_center"), Tom4=vir("ltom_center"), Ride=vir("ride_ride"), RideBell=vir("ride_bell"), Ride2=vir("flatride_ride"), Crash1=vir("crash_crash"), Crash2=vir("crash_sizzle"))),
    "rus": ("karoryfer.big-rusty-drums", dict(Kick=rus("kick_24/kick", "kick", "sn"), Snare=rus("snare_14/center", "top", "btm"), Rim=rus("snare_14/rimshot", "top", "btm"), SideStick=rus("snare_14/sidestick", "top", "btm"), HatTight=rus("hihat_14/tc", "cl"), HatClosed=rus("hihat_14/lc", "cl"), HatPedal=rus("hihat_14/chik", "cl"), HatHalf=rus("hihat_14/ho", "cl"), HatOpen=rus("hihat_14/open", "cl"), Tom1=rus("tom_14/center", "cl"), Tom2=rus("tom_15/center", "cl"), Tom3=rus("tom_18/center", "cl"), Tom4=rus("tom_22/center", "cl"), Ride=rus("ride_22/rd", "cl"), RideBell=rus("ride_22/bl", "cl"), Crash1=rus("crash_17/cr", "cl"), Crash2=rus("crash_sizzle_17/cr", "cl"), China=rus("china_18/cn", "cl"))),
    "bru": ("karoryfer.big-rusty-drums", dict(Kick=rus("kick_24_nodamp/kick", "kick", "sn"), Snare=rus("snare_14/brush", "top", "btm"), HatTight=rus("hihat_14/tc_brush", "cl"), HatPedal=rus("hihat_14/chik", "cl"), HatHalf=rus("hihat_14/ho_brush", "cl"), HatOpen=rus("hihat_14/open_brush", "cl"), Tom1=rus("tom_14/brush", "cl"), Tom4=rus("tom_18/brush", "cl"), Ride=rus("ride_sizzle_19/brush", "cl"), Crash1=rus("crash_17/brush", "cl"))),
    "unr": ("karoryfer.unruly-drums", dict(Kick=unr("k20", "kick_clean", "in", "out", st=True), Snare=unr("s14", "s14_center", "top", "btm"), Rim=unr("s14", "s14_rimshot", "top", "btm"), SideStick=unr("s14", "s14_sstick", "top", "btm"), HatTight=unr("h14", "hh_tight_tip", "cl"), HatPedal=unr("h14", "hh_footchik", "cl"), HatHalf=unr("h14", "hh_half_tip", "cl"), HatOpen=unr("h14", "hh_open_shank", "cl"), Tom1=unr("s13", "s13_tom_clean", "top"), Tom2=unr("s14", "s14_tom_clean", "top"), Tom4=unr("s22", "s22_tom_clean", "top"), Ride=unr("r20", "ride_bow", "cl", st=True), RideBell=unr("r20", "ride_bell", "cl", st=True), Crash1=unr("c16", "cr_edge", "cl", st=True))),
    "smd": ("SMDrums", dict(Kick=smd(SM + "Kik_Stereo"), Snare=smd(SM + "Snare65_Reg_Stereo"), Rim=smd(SM + "RimShot_Stereo"), SideStick=smd(SM + "SideStick_Stereo"), HatTight=smd(SC + r"Hi-Hat \(Samples\)/01 Hat Tight 1"), HatPedal=smd(SC + r"Hi-Hat \(Samples\)/05 Hat, Foot"), HatHalf=smd(SC + r"Hi-Hat \(Samples\)/02 Hat, Loose"), HatOpen=smd(SC + r"Hi-Hat \(Samples\)/03 Hat, Open"), Tom1=smd(SM + "Toms_Stereo/Tom1"), Tom2=smd(SM + "Toms_Stereo/Tom2"), Tom3=smd(SM + "Toms_Stereo/Tom3"), Tom4=smd(SM + "Toms_Stereo/Tom4"), Ride=smd(SC + r"Ride \(Samples\)/Ride 20 \(Samples\)"), RideBell=smd(SC + r"Ride \(Samples\)/Ride 20 Bell \(Samples\)"), Crash1=smd(SC + r"Crash \(Samples\)/Crash 16 \(Samples\)"), Crash2=smd(SC + r"Crash \(Samples\)/Crash 17 \(Samples\)"))),
    "gog": ("karoryfer.gogodze-phu-vol-ii", dict(Kick=gog("ks", "kick"), Snare=gog("sc"), SideStick=gog("ss"), HatTight=gog("ht", "snare"), HatPedal=gog("hf", "snare"), HatHalf=gog("hh", "snare"), HatOpen=gog("ho", "snare"), Tom1=gog("th"), Tom2=gog("tm"), Tom4=gog("tl"))),
    "swi": ("karoryfer.swirly-drums", dict(Kick=swi("marching_kick", "beater", "reso"), Snare=swi("snare_main", "top", "btm"), HatTight=swi("hat_tight", ""), HatPedal=swi("hat_foot", ""), HatHalf=swi("hat_half", ""), HatOpen=swi("hat_open", ""), Tom1=swi("tom_mhi", ""), Tom2=swi("tom_mlow", ""), Tom4=swi("tom_floor", ""), Ride=swi("ride", ""), Crash1=swi("crash", ""), Splash=swi("splash", ""))),
    "frk": ("karoryfer.frankensnare", {k: frk(d) for k, d in dict(S14a="14a_basic", S14p="14p_basic", S14s="14s_basic", S14d="14d_basic", S14t="14t_basic", S13="13b_basic", S12="12_basic", S16="16_basic", S20="20m_basic", S10="10_basic").items()}),
}
def get(u):
    for t in range(6):
        try: x, sr = sf.read(io.BytesIO(urllib.request.urlopen(u, timeout=60).read()), always_2d=True, dtype="float32"); return (resample_poly(x, 147, 160, axis=0).astype(np.float32) if sr == 48000 else x), sr
        except Exception:
            if t == 5: raise
            time.sleep(1.5 * (t + 1))
def spread(a, n): return [a[int(round(i))] for i in np.linspace(0, len(a) - 1, min(n, len(a)))]
for kit in sys.argv[3:]:
    repo, I = KITS[kit]; F = [l.strip() for l in open(LS / f"ls_{repo}.txt")]; D = OUT / kit; D.mkdir(parents=True, exist_ok=True); J = D / "kit.json"; ix = json.loads(J.read_text()) if J.exists() else {}; base = f"https://raw.githubusercontent.com/{ORG}{repo}/HEAD/"
    for inst, (rx, mic) in I.items():
        if inst in ix: continue
        t0 = time.time(); H = {}
        for f in F:
            m = re.search(rx, f)
            if not m: continue
            g = m.groupdict(); k = (int(g["v"]), int(g.get("r") or 1)); mm = "wet" if g.get("w") else (g.get("m") or ""); H.setdefault(k, {})[mm] = f
        need = {b: n.rstrip("*") for b, n in mic.items()}; H = {k: v for k, v in H.items() if all(n in v for n in need.values())}; V = sorted({k[0] for k in H}); cnt = CNT.get(inst, 30)
        if not H: print("× 見つからない", kit, inst); continue
        r = max(sum(k[0] == v for k in H) for v in V); vs = spread(V, max(4, int(np.ceil(cnt / r)))) if r > 1 else spread(V, cnt); ks = sorted(k for k in H if k[0] in vs)
        if len(ks) > cnt * 1.3: ks = [k for k in ks if k[1] <= max(3, int(cnt / len(vs)))]
        L = int(SEC.get(inst, 1.3) * SR); jobs = [(k, b, H[k][n]) for k in ks for b, n in need.items()]; R = {}
        with cf.ThreadPoolExecutor(16) as ex:
            for (k, b, f), (x, sr) in zip(jobs, ex.map(lambda j: get(base + urllib.parse.quote(j[2])), jobs)):
                if len(b) == 1: x = x if x.shape[1] > 1 else np.repeat(x, 2, 1); R[k, b + "L"], R[k, b + "R"] = x[:L, 0], x[:L, 1]
                else: R[k, b] = x[:L].mean(1)
        ch = []
        for b in mic: ch += [b + "L", b + "R"] if len(b) == 1 else [b]
        w = sf.SoundFile(str(D / f"{inst}.flac"), "w", SR, len(ch), "PCM_16"); at = 0; M = []
        for k in ks:
            n = min(L, max(len(R[k, c]) for c in ch)); y = np.zeros((n, len(ch)), np.float32)
            for i, c in enumerate(ch): y[:len(R[k, c]), i] = R[k, c][:n]
            if n < 2205: continue      # 録音が短すぎる（切れている）ものは使わない
            h = 1102; e = np.sqrt((y[:n // h * h].reshape(-1, h, len(ch)) ** 2).mean((1, 2))); q = np.nonzero(e > max(e.max() * 10 ** (-58 / 20), 1e-5))[0]; n = min(n, int((q[-1] + 2) * h)) if len(q) else n; y = y[:n]; f = min(n, int(.12 * SR)); y[-f:] *= (np.linspace(1, 0, f) ** 2)[:, None]
            pk = float(np.abs(y).max()) or 1; lv = float(10 * np.log10((y[:int(.12 * SR)] ** 2).mean() + 1e-12)); w.write(y / pk * .97); M.append([k[0], k[1], at, n, pk / .97, lv]); at += n
        w.close(); ix[inst] = dict(ch=ch, hits=M); J.write_text(json.dumps(ix)); print(kit, inst.ljust(9), f"{len(M)}打（強さ {len(vs)}段）× マイク {len(ch)}", f"{time.time() - t0:.0f}秒", flush=True)
