"""サビの見本（30秒くらい）を、すばやく作るための道具（2026-12-29「現代的とは全然違う気がする。あとメロディどうにかならないか…」）
曲の中身（旋律・言葉・型・音色）は、ここには置かない。1曲ずつ台本で書く。曲に仕上げるときは、この台本を元に、流れと編曲を書き足す。
  g = HK(globals(), 168, [("リフ", 2), ("サビ", 16), ("あと", 4)], {"サビ": "chorus"}, "/tmp/hk1", seed=1, parts=dict(kt="club", sub=36, …))
  g.sing({場面: "…"}, voice="clear", harm=[("サビ", 8, 16)])  → 歌・重ねる声・ハモリ
  g.mix(cfg={…}, loud={…}, target={…})                         → songrun が読む設定
melstat(NOTES, bpm) … 旋律のようすを数字で（旭さんの打ち込みと同じはかり方。1秒に 3.5〜5音・同じ音 30〜45%・5半音以上の跳び 15〜30%・幅 14〜21半音・のばす音は少し）"""
from pk_lib import *
import modern
R8 = lambda n: " | ".join(["r4"] * n)
def melstat(N, bpm):
    N = sorted(N); b = 60 / bpm; iv = np.array([y[2] - x[2] for x, y in zip(N, N[1:]) if (y[0] - (x[0] + x[1])) * b < .24]); pr = np.array([x[2] for x in N]); L = np.array([x[1] for x in N]); f = np.round((np.array([x[0] for x in N]) % 1) * 4) % 4
    return dict(音数=len(N), 秒あたり=round(len(N) / (L.sum() * b), 2), 同じ音=round(float(np.mean(iv == 0)), 2), 跳び=round(float(np.mean(abs(iv) >= 5)), 2), 大跳び=round(float(np.mean(abs(iv) >= 7)), 2), 幅=int(pr.max() - pr.min()), 裏16=round(float(np.mean((f == 1) | (f == 3))), 2), 長い=round(float(np.mean(L >= 1.4)), 2))
class HK:
    def __init__(g, G, bpm, SC, KIND, work, seed, parts, sw16=0.0, tail=2.5):
        k = g.k = Kit(bpm, SC, KIND, work, seed=seed, sw16=sw16, tail=tail); s = g.s = k.s; g.G = G; g.KIND = KIND; g.RG = np.random.default_rng(seed); g.VCH = []
        for n, p in parts.items(): s.use(n, p[0], **p[1]) if isinstance(p, tuple) else s.use(n, p, **(dict(opt=dict(pump=0, close=1)) if p == 79 else dict(opt=dict(pump=0)) if p in (80, 92) else dict(opt=dict(echo=0)) if p in (81, 87, 89, 90, 95, 97, 98, 115) else {}))
        s.use("mel", 88); G.update(k=k, s=s, SC=SC, AT=k.AT, BPM=bpm, KIND=KIND)
    def ch(g, st, b, pat, v=88, lo=54, hi=72, n=4, gate=.88, reg=None, **o): g.k.comp(st, b, pat, v=v, reg=reg or st, lo=lo, hi=hi, n=n, gate=gate, **o)
    def sus(g, st, b, v=80, lo=54, hi=72, **o): g.ch(st, b, "O_______________" if len(g.k.cs(b)) == 1 else "O_______O_______", v, lo, hi, gate=1.0, **o)
    def dr(g, st, b, v=1.0, **K): g.s.dr(st, b, v=v, hum=.0025, **K)
    def bass(g, st, b, pat, v=100, lo=28, gate=.9): g.k.bl(st, b, pat, v, gate=gate, lo=lo)
    def hit(g, st, beat, i, v): g.s.hit(st, beat, i, v)
    def mel(g, st, b, txt, v=90, **o): g.s.mel(st, b, txt, v=v, **o)
    def six(g, st, b, txt, v=80, d=.2, **o): g.s.six(st, b, txt, v=v, d=d, **o)
    def cells(g, b, txt, st="vch"):
        """切った声: "G#5と.25 r.25 …" """
        q = 0.0
        for w in txt.replace("|", " ").split():
            if w[0] == "r": q += float(w[1:]); continue
            m = re.match(r"([A-G][#b]?\d)([ぁ-ゖー]+)([\d.]+)$", w); g.VCH.append((b * 4 + q, float(m[3]), n2m(m[1]), m[2])); q += float(m[3])
    def sing(g, SING, voice="clear", harm=(), dyn=None, dbl=None, vib=13, up=False, more=None):
        k, G = g.k, g.G; D = {n: SING.get(n, R8(l)) for n, l in k.SC}; N = k.sung(D); k.lead(N); G["NOTES"] = N; g.VX = VX = k.vox(); VX.N["voc"] = N; g.voice = voice; PC = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("maj7", "maj9")) and x == split_(k.at(b))[0] and d >= .45)] or pcs(k.at(b))
        CN = [e for e in N if dbl is None or any((k.AT[n] + a) * 4 - .6 <= e[0] < (k.AT[n] + z) * 4 - .6 for n, a, z in dbl)]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VX.N["voc2"] = sorted(sum((VX.under(N, PC, (k.AT[n] + a) * 4 - .6, (k.AT[n] + z) * 4 - .6, up=up) for n, a, z in harm), []))
        def tune(x):
            L, u = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; return ("!" if x["head"] or L >= .7 else "") + ("/" if u and x["midi"] >= x["prev"] + 5 and L >= .4 else "") + ("~" if L >= 1.4 else "")
        # 声だけなら burst 1.1 でも聞き取れる。伴奏の中で、か・た・は・ぱ行が消えるので、子音を強くした（2026-12-29）
        CL = dict(hCons=1.9, zCons=2.0, sCons=1.3, consMain=1, burst=1.6, consonant=1.3) | (more or {}); g.DY = k.dyn(dyn or {n: (.2, .3) for n, _ in k.SC if n in SING})
        def run(only=()):
            W = lambda n: not only or n in only; V = {kd: vib for kd in set(g.KIND.values())}
            if W("voc"): VX.sing("voc", N, voice, tune, V, g.DY, more=dict(human=.2) | CL)
            if W("dbl1"): VX.sing("dbl1", CN, voice, tune, {q: vib * .7 for q in V}, [], human=.42, more=SV_(.2, .985) | dict(zCons=1.2))
            if W("dbl2"): VX.sing("dbl2", CN, voice, tune, {q: vib * .7 for q in V}, [], human=.42, more=SV_(.2, 1.02) | dict(zCons=1.2))
            if W("voc2") and VX.N["voc2"]: VX.sing("voc2", VX.N["voc2"], voice, lambda x: "", {q: vib * .6 for q in V}, [], human=.3, more=SV_(.35, .97) | dict(zCons=1.2))
            if W("vch") and g.VCH: VX.chops("vch", g.VCH, gate=.44, voice=voice, tune=lambda x: "", vib={q: 0 for q in V}, dyn=[], human=.1, more=dict(formant=1.05))
        g.run = run; g.s.use("vch", 87); g.s.ev["vch"] = []; k.melodize(N); return N
    def mix(g, cfg, loud, target, KICKS, BASSES=("sub",), duo=-12, back=8, plate=-20, hall=-27, air=-15.5, KTGT=(-2.5, 0, -3, -4.4, -4.8, -5.2, -6.4, -8.4, -12), title="", **o):
        d = lambda **q: q
        G = g.G; vk = dict(dyn=("voc", 2600, 1.8, o.pop("yield_", 5)))
        def C(vocal=True):
            c = {n: {q: w for q, w in v.items() if not (q == "dyn" and not vocal)} for n, v in cfg(D_, H_, vk if vocal else {}).items()}; c["vch"] = c.get("vch") or d(lv=-16, eq=[H_(220), ("pk", 420, -2, 1), ("pk", 3000, 2, .9), ("hs", 8000, 2)], comp=(-2, 3, 4, 60), duck=1, pl=-20, hl=-25); c.setdefault("_verbduck", dict(pl=2.5, hl=2.5, rm=.5)); (not vocal) and c.update(mel=d(lv=-18)); return c
        sfx = lambda v: v if isinstance(v, dict) else {"*": v}
        G.update(cfg=C, LOUD=loud, KTGT=list(KTGT), TOP=0.0, MONO=130, KICKS=tuple(KICKS), BASSES=tuple(BASSES), LEADS={"*": []}, SKIP=("mel", "vch") + tuple(o.pop("SKIP", ())), FADE=1.0, RAMP=.02, LUFS=-13.5, TITLE=title, DESC="仮（サビの見本）", VOX=dict(vx=g.VX, main="voc", duo=[("dbl1", duo, -.85, .2), ("dbl2", duo, .85, .2)], hold=2.0, bright=0, air=air, back=[("voc2", back, .75)], space=o.pop("space", 7), target=sfx(target), plate=sfx(plate), hall=sfx(hall)))
        G.update(o)
        g.go = lambda: g._go()
    def _go(g):
        G = g.G
        if G["__name__"] == "__main__":
            st = melstat(G["NOTES"], G["BPM"]); len(sys.argv) < 2 and print(st)
            if len(sys.argv) > 1 and sys.argv[1] == "sing": g.run(sys.argv[2:]); sys.exit()
            if len(sys.argv) > 1 and sys.argv[1] == "mel": print(st); sys.exit()
            songrun.main(G)
