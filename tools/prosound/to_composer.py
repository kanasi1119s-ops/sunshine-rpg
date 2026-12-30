#!/usr/bin/env python3
"""プロ音源（見本帳の番号）を、作曲ソフトで選んで鳴らせる音源（SF3）にする（2026-12-30 人間「最新の音源、作曲ソフトで使える用にして」）
使い方: python3 tools/prosound/to_composer.py build [番号 …]     … 鳴らす → 1音ずつ切る → SF3（assets-src/soundfont/pro/pro-番号.sf3）
        python3 tools/prosound/to_composer.py table              … 作曲ソフトが読む一覧（src/audio/pro-sounds.json）を書く
        python3 tools/prosound/to_composer.py list               … できているもの・まだのもの
番号は見本帳と同じ（1〜144）。145＝ゴスペルのドラム（gospel.py）・146 と 147＝スネアがスチールのドラム。
作り方: 見本帳の音を、高さと強さを変えて1音ずつ鳴らし、頭をそろえて切る。電子音のやまびこ・拍に合わせたへこみは、はずしておく（曲のテンポと合わなくなるため）。
録音そのものは git に入れない（取り寄せる道具だけ）。できあがった SF3 は、もとの録音の規約（docs/assets-credits.md）に合わせて、クレジットを一覧に書く。"""
import sys, os, json, re, time, subprocess, shutil, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path.insert(0, H)
import patches, play; from dsp import *
OUT = ROOT + "/assets-src/soundfont/pro"; WORK = os.environ.get("PRO_WORK", "/tmp/pro-sf3"); BASE = 400      # 作曲ソフトの中の番号＝400＋見本帳の番号
GOSPEL = dict(no=145, cat="ドラム", id="gospel", name="ゴスペル・チョップス", desc="高くて乾いたスネアと、音のはっきりした5つのタム。細かい連打やフィルに", engine="gospel", src="Naked Drums")
STEEL = [dict(no=146, cat="ドラム", id="steelpop", name="スチール・スネア", desc="鉄の胴のスネアが、明るく「カンッ」と抜ける。ポップやロックの速い曲に", engine="band", band="nakedsteel", src="Naked Drums・Frankensnare"),
         dict(no=147, cat="ドラム", id="gospelsteel", name="ゴスペル・チョップス（スチール）", desc="145番の、スネアだけを鉄の胴にしたもの。連打がもっと明るく聞こえる", engine="gospel", band="gospelsteel", src="Naked Drums・Frankensnare")]      # 2026-12-30 18:40 人間「スネアはスチール製の音のが良いかも」
CREDIT_X = {"Naked Drums": "Drum samples: Naked Drums by Wilkinson Audio, SFZ by kinwie (CC BY 4.0), edited"}
def allp(): return patches.P + [GOSPEL] + STEEL
def get(n): return next(p for p in allp() if p["no"] == n)
# ---- 太鼓: 鍵盤の番号（GM ＋ この作曲ソフトの決まり）・楽器の名前・鳴らす秒 ----
DRUM = [(36, "Kick", 1.0), (37, "SideStick", .8), (38, "Snare", 1.3), (40, "Rim", 1.3), (42, "HatTight", .6), (44, "HatPedal", .6), (46, "HatOpen", 1.6), (95, "HatHalf", 1.2), (50, "Tom1", 1.5), (48, "Tom1", 1.5), (47, "Tom2", 1.6), (45, "Tom3", 1.8), (43, "Tom4", 2.0), (41, "Tom4", 2.0), (49, "Crash1", 3.6), (57, "Crash2", 3.6), (51, "Ride", 2.8), (53, "RideBell", 2.8), (52, "China", 2.8), (55, "Splash", 2.0)]
LAY = {"Snare": ((36, 1, 52), (78, 53, 95), (118, 96, 127)), "SideStick": ((95, 1, 127),), "HatPedal": ((85, 1, 127),), "Rim": ((112, 1, 127),), "Splash": ((100, 1, 127),), "China": ((106, 1, 127),), "RideBell": ((104, 1, 127),)}
DEFLAY = ((62, 1, 80), (112, 81, 127))
def wav(d, name, x, a, L, fo=.03):
    """a 秒から L 秒を切り出す。頭は、音の立ち上がりの 3ミリ秒前にそろえる"""
    i = int(max(0, a - .01) * SR); y = x[i:i + int((L + .06) * SR)]; m = np.abs(y).max(1); pk_ = m.max()
    if pk_ < 2e-4: return None
    on = int(np.argmax(m[:int(.12 * SR)] > pk_ * .02)); y = y[max(0, on - int(.003 * SR)):][:int(L * SR)].copy(); f = min(len(y), int(fo * SR)); y[-f:] *= np.linspace(1, 0, f)[:, None]; y[:32] *= np.linspace(0, 1, 32)[:, None]
    e = np.abs(y).max(1); k = len(e) // 2205; q = e[:k * 2205].reshape(k, 2205).max(1); z = np.nonzero(q > q.max() * 10 ** (-54 / 20))[0]; n = min(len(y), int((z[-1] + 2) * 2205)) if len(z) else len(y); y = y[:n].copy(); f = min(n, int(.02 * SR)); y[-f:] *= np.linspace(1, 0, f)[:, None]      # 終わりの、ほとんど聞こえない所は切る
    sf.write(f"{d}/{name}.wav", y, SR, subtype="FLOAT"); return np.sqrt((y[:int(.35 * SR)] ** 2).mean()), np.abs(y).max()
def scale(d, name, g): x, _ = sf.read(f"{d}/{name}.wav", dtype="float32", always_2d=True); sf.write(f"{d}/{name}.wav", x * g, SR, subtype="FLOAT")
def sf3(d, no, lines, sec, rel, q, va, fade=.02):
    os.makedirs(OUT, exist_ok=True)
    if no in DRUMNO:
        json.dump(dict(name=f"Pro {no} {get(no)['id']}", hits=lines), open(f"{d}/kit.json", "w")); r = subprocess.run(["node", "tools/soundfont/kit-to-sf3.mjs", f"{d}/kit.json", f"{OUT}/pro-{no}.sf3", "--q", str(q)], cwd=ROOT, capture_output=True, text=True); assert r.returncode == 0, r.stdout[-500:] + r.stderr[-1500:]; return os.path.getsize(f"{OUT}/pro-{no}.sf3")
    f = f"{d}/pro-{no}.sfz"; open(f, "w").write("\n".join(lines) + "\n")
    r = subprocess.run(["node", "tools/soundfont/sfz-to-sf3.mjs", f, f"pro-{no}", "--program", str(BASE + no), "--seconds", f"{sec + .1:.2f}", "--rr", "1", "--q", str(q), "--release", str(rel), "--fade", str(fade), "--stereo", "--vel-atten", str(va), "--outdir", OUT], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0 and os.path.exists(f"{OUT}/pro-{no}.sf3"), r.stdout[-500:] + r.stderr[-1500:]; return os.path.getsize(f"{OUT}/pro-{no}.sf3")
DRUMNO = {p["no"] for p in allp() if p["cat"] == "ドラム"}
def drums(p, d):
    ev = []; J = []; t = .3
    for key, inst, L in DRUM:
        if any(j[1] == inst for j in J): J += [(key, *j[1:]) for j in list(J) if j[1] == inst and j[0] != key and not any(z[0] == key and z[3] == j[3] for z in J)]; continue
        for v, lo, hi in LAY.get(inst, DEFLAY): ev.append((t, inst, v)); J.append((key, inst, t, v, lo, hi, L)); t += L + .35
    extra = []
    if p["engine"] == "gospel":
        for key, inst, L in ((41, "Tom5", 2.2), (39, "SideSn", 1.2), (91, "Stack", 1.2)):
            J = [j for j in J if j[0] != key]
            for v, lo, hi in DEFLAY: ev.append((t, inst, v)); J.append((key, inst, t, v, lo, hi, L)); t += L + .35
    if p["engine"] in ("gospel", "band"):
        import songkit, drums as Dr; miss = {"Rim"} if p["engine"] == "band" else set(); ALT = {"Splash": "Splash1", "China": "China1"} if p["engine"] == "band" else {}; ev = [(a, ALT.get(i, i), v) for a, i, v in ev if i not in miss]; J = [(k, ALT.get(i, i), *z) for k, i, *z in J if i not in miss]; J += [(40, *j[1:]) for j in list(J) if j[1] == "Snare"] if miss else []; x = songkit.band(p.get("band", "gospel"), sorted(ev), t + 1, 1)
    else:
        x = None
        for _ in range(8):      # その音源にない太鼓は、はずす
            try: x = play.render(p["no"], sorted(ev), t + 1, 120, 1); break
            except (KeyError, AssertionError, ValueError, FileNotFoundError, IndexError) as e:
                bad = str(e).strip("'\""); hit = [n for n in {e_[1] for e_ in ev} if n == bad or n in bad]
                if not hit: raise
                ev = [e_ for e_ in ev if e_[1] not in hit]; J = [j for j in J if j[1] not in hit]; print("   ない太鼓:", hit)
    lines = []; seen = {}
    top = {}
    for key, inst, a, v, lo, hi, L in J:
        n = f"{inst}{v}"
        if n not in seen: seen[n] = wav(d, n, x, a, L);
        if seen[n]: top[inst] = max(top.get(inst, 0), seen[n][0])
    done = set()
    for key, inst, a, v, lo, hi, L in J:
        n = f"{inst}{v}"
        if not seen[n]: continue
        if n not in done: g = (top[inst] / seen[n][0]) ** .8; scale(d, n, min(g, 6)); done.add(n)      # 弱い音の録音も、大きさをほぼそろえておく（大きさの差は、作曲ソフトの「強さ」がつける）
        lines.append(dict(file=f"{n}.wav", key=key, lo=lo, hi=hi, inst=inst))
    pk_ = max(np.abs(sf.read(f"{d}/{n}.wav")[0]).max() for n in done); [scale(d, n, .95 / pk_) for n in done]
    return lines, 3.7, .35, 5, 640
# ---- 高さのある音: 種類ごとの、録る高さ・強さの段・長さ ----
def spec(p):
    c, i = p["cat"], p["id"]
    if c == "ベース": return dict(keys=range(24, 56, 3), vel=((66, 1, 88), (110, 89, 127)), L=3.0, rel=.09, q=5)
    if c == "ギター": return dict(keys=range(40, 86, 3), vel=((70, 1, 90), (112, 91, 127)), L=3.6 if i not in ("ambient", "singlead", "octlead", "slide", "loudclean") else 4.6, rel=.12, q=5)
    if c == "鍵盤": return dict(keys=range(24, 100, 5) if i != "koto" else range(38, 88, 4), vel=((58, 1, 80), (104, 81, 127)), L=5.0 if i not in ("rockorgan", "softorgan", "transistor") else 4.0, rel=.25, q=5)
    pad = i in ("airpad", "deeppad", "choirpad", "grain", "glimmer", "gatepad"); plk = i in ("glasspluck", "softpluck", "bell", "vocalchop", "octjump", "stab", "seq", "wire", "arpglow", "popchord", "futurechord")
    return dict(keys=range(36, 98, 5) if i not in ("wobble",) else range(24, 60, 4), vel=((96, 1, 127),) if pad else ((66, 1, 88), (110, 89, 127)), L=6.0 if pad else 2.6 if plk else 4.0, rel=.6 if pad else .18, q=5)
def pitched(p, d):
    S = spec(p); keys = list(S["keys"]); L = S["L"]; lines = []; R = {}; step = keys[1] - keys[0]; opt = dict(pump=0, echo=0) if p["engine"] == "synth" else None
    for vi, (v, lo, hi) in enumerate(S["vel"]):
        ev = [(.3 + j * (L + .9), L, k_, v) for j, k_ in enumerate(keys)]; dur = .3 + len(keys) * (L + .9) + 1
        if opt: import synths; x = synths.play(ev, dur, p["id"], 120, None, opt)
        else: x = play.render(p["no"], ev, dur, 120, 1 + vi)
        play.free()
        for (a, _, k_, _) in ev:
            r = wav(d, f"k{k_}v{v}", x, a, L, .05)
            if r: R[k_, v] = r
    if not R: raise RuntimeError("音が出ていない")
    tgt = np.median([r[0] for (k_, v), r in R.items() if v == S["vel"][-1][0]]); n = {}
    for (k_, v), r in R.items(): n[k_, v] = g = float(np.clip((tgt / r[0]) ** .85, .12, 9)); scale(d, f"k{k_}v{v}", g)      # 高さ・強さごとの大きさのでこぼこを、ならす
    pk_ = max(np.abs(sf.read(f"{d}/k{k_}v{v}.wav")[0]).max() for k_, v in R); [scale(d, f"k{k_}v{v}", .9 / pk_) for k_, v in R]
    for v, lo, hi in S["vel"]:
        K = [k_ for k_ in keys if (k_, v) in R]
        for j, k_ in enumerate(K): a = 0 if j == 0 else (K[j - 1] + k_) // 2 + 1; z = 127 if j == len(K) - 1 else (k_ + K[j + 1]) // 2; lines.append(f"<region> sample=k{k_}v{v}.wav pitch_keycenter={k_} lokey={a} hikey={z} lovel={lo} hivel={hi}")
    return lines, L, S["rel"], S["q"], 640
# ---- 効果音: 1つの番号＝1つの音（C4＝60 で、そのままの高さ） ----
def fx(p, d):
    i = p["id"]; L = 5.0
    if p["engine"] == "foley" and i not in ("slidedoor",):
        E = dict(chalk=[(60, [(.3, "Tap", 105)]), (62, [(.3, "Tick", 105)]), (64, [(.3, "Str", 105)]), (65, [(.3, "Long", 105)]), (67, [(.3, "Dot", 105)])], heart=[(60, [(.3, .7, 60, 110)])], clock=[(60, [(.3, .1, 36, 110)]), (62, [(.3, .1, 37, 105)]), (64, [(.3, 1.8, 52, 110)])], phone=[(60, [(.3, .8, 68, 100)]), (62, [(.3, .1, 36, 110)]), (64, [(.3, .1, 37, 110)])]).get(i)
        if E:
            lines = []; K = [k_ for k_, _ in E]
            for j, (k_, ev) in enumerate(E): x = play.render(p["no"], ev, 5.0, 120, 1); wav(d, f"k{k_}", x, .3, 4.5); a = 0 if j == 0 else k_; z = 127 if j == len(E) - 1 else K[j + 1] - 1; lines.append(f"<region> sample=k{k_}.wav pitch_keycenter={k_} lokey={a} hikey={z}")
        else:      # しずく・ウインドチャイム・チャイム・しゃべるシンセ: 高さを選べる
            keys = list(range(72, 109, 4)) if i in ("drop", "windchime") else list(range(48, 85, 4)); L = 3.0; ev = [(.3 + j * (L + .6), 1.2 if i == "talk" else 2.0, k_, 100) for j, k_ in enumerate(keys)]; x = play.render(p["no"], ev, .3 + len(keys) * (L + .6) + 1, 120, 1); lines = []
            for j, (a0, _, k_, _) in enumerate(ev): wav(d, f"k{k_}", x, a0, L); a = 0 if j == 0 else (keys[j - 1] + k_) // 2 + 1; z = 127 if j == len(keys) - 1 else (k_ + keys[j + 1]) // 2; lines.append(f"<region> sample=k{k_}.wav pitch_keycenter={k_} lokey={a} hikey={z}")
        F = [f for f in os.listdir(d) if f.endswith(".wav")]; pk_ = max(np.abs(sf.read(f"{d}/{f}")[0]).max() for f in F); [scale(d, f[:-4], .9 / pk_) for f in F]; return lines, 5.0, .3, 5, 480
    x = play.render(p["no"], [], 6.0, 120, 1); m = np.abs(x).max(1); on = int(np.argmax(m > m.max() * .004)); x = x[max(0, on - 200):]; x = x * .9 / np.abs(x).max(); f = int(.2 * SR); x[-f:] *= np.linspace(1, 0, f)[:, None]; sf.write(f"{d}/k60.wav", x, SR, subtype="FLOAT"); return ["<region> sample=k60.wav pitch_keycenter=60 lokey=0 hikey=127"], 6.0, .3, 5, 480
def build(no):
    p = get(no); d = f"{WORK}/{no}"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); t = time.time()
    lines, sec, rel, q, va = drums(p, d) if p["cat"] == "ドラム" else fx(p, d) if p["cat"] == "効果音" else pitched(p, d); play.free(); size = sf3(d, no, lines, sec, rel, q, va); shutil.rmtree(d, ignore_errors=True)
    print(f"○ {no:3d} {p['name']}  {size / 1e6:.2f}MB  {len(lines)}こ  {time.time() - t:.0f}秒", flush=True)
def table():
    T = []
    for p in allp():
        f = f"{OUT}/pro-{p['no']}.sf3"
        if not os.path.exists(f): continue
        cr = [CREDIT_X["Naked Drums"]] if p["no"] >= 145 else patches.credits([p["no"]]); T.append(dict(no=p["no"], id=p["id"], cat=p["cat"], name=p["name"], desc=p["desc"], program=None if p["no"] in DRUMNO else BASE + p["no"], credits=cr))
    o = ROOT + "/src/audio/pro-sounds.json"; open(o, "w").write("[\n" + ",\n".join(" " + json.dumps(t, ensure_ascii=False) for t in T) + "\n]\n"); print(o, len(T), "種類")
if __name__ == "__main__":
    A = sys.argv[1:]
    if A[:1] == ["build"]:
        N = [int(a) for a in A[1:]] or sorted([p["no"] for p in allp() if not os.path.exists(f"{OUT}/pro-{p['no']}.sf3")], key=lambda n: (n in DRUMNO, n)); bad = []
        for n in N:
            try: build(n)
            except Exception as e: bad.append(n); print(f"× {n:3d} {get(n)['name']}: {type(e).__name__}: {str(e)[-400:]}", flush=True)
        print("できなかった番号", bad)
    elif A[:1] == ["table"]: table()
    else: ok = {p["no"] for p in allp() if os.path.exists(f"{OUT}/pro-{p['no']}.sf3")}; print("できている", len(ok), "まだ", [p["no"] for p in allp() if p["no"] not in ok])
