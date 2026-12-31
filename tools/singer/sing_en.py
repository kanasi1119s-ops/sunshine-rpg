#!/usr/bin/env python3
"""英語の歌（2026-12-31、人間「英語で歌う曲を作りますか」）。重音テトの公式の英語音源（CVVC）を、WORLD の「声の設計図」の上でつなぐ。

曲の JSON の "vocals" で "voice": "teto-en" と書くと、sing.py がここを呼ぶ。歌詞は、かなの代わりに、1音節の発音を「.」でつないで書く。
  R:4 E4:1:l.aI.t F#4:0.5:_@ G#4:2:b.V.v ー:1@A4            … 「_」＝ことばの始まり・「ー」＝前の母音のまま音程だけ変える・いちばん前の「^」＝弱く言う音節（a・the・to や、later の ter など）
発音の記号（音源の原音設定と同じ）:
  母音 i（see） I（sit） E（bed） { （cat） A（hot） O（law） U（book） u（blue） V（cut） @（about） 3（bird） eI（day） aI（eye） OI（boy） aU（now） oU（go）
  子音 p b t d k g f v T（think） D（this） s z S（she） Z（vision） h tS（chair） dZ（joy） m n N（sing） l r w j（yes）

行ごとに変える時は "enMap": [[はじめの拍, 終わりの拍, {"enCons": .72, "formant": 1.0}], …]（句の頭の拍で決める）

つなぎ方（1音節ごと）: 「子音→母音（CV）」＋「母音のばし（VV）」＋「母音→次の子音（VC）」。子音が重なる所は「子音のかたまり（CC）」も使う。
  母音の頭を、音符のはじまりに合わせる。子音は、その前に置く（前の音符の長さの半分くらいまで。足りなければ、全部を同じ割合で縮める）。
音源はリポジトリに入れない（再配布の禁止）。置き場所は SUNSHINE_VOICEBANKS の下の「teto_en/重音テト音声ライブラリー/重音テト英語音源」。"""
import os, sys, functools
import numpy as np
from scipy import signal
from scipy.ndimage import uniform_filter1d
import pyworld as pw
import sing as S
FP = S.FP
DI = ("aI", "aU", "eI", "oU", "OI"); MONO = ("a", "A", "V", "{", "e", "E", "i", "I", "O", "o", "u", "U", "3", "@"); VOW = set(DI + MONO)
UNV = {"p", "t", "k", "f", "s", "S", "T", "h", "tS"}; SON = {"m", "n", "N", "l", "r", "w", "j"}; STOP = {"p", "t", "k", "b", "d", "g", "tS", "dZ"}
CONS = UNV | SON | {"b", "d", "g", "v", "D", "z", "Z", "dZ"}
TAIL = {**{c: 45 for c in ("p", "t", "k", "b", "d", "g")}, **{c: 70 for c in ("tS", "dZ")}, **{c: 85 for c in ("s", "S", "f", "T")}, **{c: 60 for c in ("z", "v", "D", "Z")}, **{c: 60 for c in SON}, "h": 60}      # 子音が続く時、はじめの子音にかける長さ（ミリ秒）
DIR = "teto_en/重音テト音声ライブラリー/重音テト英語音源"
SAME = {"V": ("@", "A"), "@": ("V", "3"), "A": ("a", "O"), "a": ("A",), "O": ("o", "A"), "o": ("O",), "E": ("e", "{"), "e": ("E",), "U": ("u", "@"), "3": ("@",), "I": ("i",), "i": ("I",), "{": ("E",)}      # 音源に無い組み合わせ（「bV」など）の時、いちばん近い母音


RAWK = 1.0      # 録音の音と、設計図から作った音の大きさの比（下の probe で測った）


class BankEn:
    def __init__(self):
        d = next((p for p in (os.path.join(r, DIR) for r in S.bank_roots()) if os.path.isdir(p)), None)
        if not d: raise SystemExit(f"英語の音源が見つかりません（{DIR}）。公式サイト https://kasaneteto.jp/utau/ の「英語音源ライブラリー」を SUNSHINE_VOICEBANKS に置いてください")
        self.o = {}
        for line in open(os.path.join(d, "oto.ini"), "rb").read().decode("utf-8-sig").splitlines():
            if "=" not in line: continue
            w, r = line.split("=", 1); f = r.split(",")
            if len(f) < 6 or f[0] in self.o: continue
            self.o[f[0]] = dict(wav=os.path.join(d, w), offset=float(f[1] or 0), consonant=float(f[2] or 0), cutoff=float(f[3] or 0), pre=float(f[4] or 0), ovl=float(f[5] or 0), alias=f[0])

    def get(self, *names):
        for a in names:
            if a in self.o: return self.o[a]
        for a in names:      # 近い母音で（二重母音の中の文字は、置きかえない）
            P = a.split(" ")
            for i, w in enumerate(P):
                v = next((x for x in DI + MONO if w.endswith(x) or w == x), None)
                for y in SAME.get(v, ()):
                    b = " ".join(P[:i] + [w[:len(w) - len(v)] + y] + P[i + 1:])
                    if b in self.o: return self.o[b]
        return None


@functools.lru_cache(maxsize=1)
def bank(): return BankEn()


def parse(ly):
    """「_l.aI.t」→ (はじめの子音, 母音, 終わりの子音, ことばの始まりか)"""
    w = "_" in ly[:2]; P = [p for p in ly.lstrip("_^").split(".") if p]; k = [i for i, p in enumerate(P) if p in VOW]; bad = [p for p in P if p not in VOW and p not in CONS]
    if len(k) != 1 or bad: raise ValueError(f"英語の発音「{ly}」が読めません（母音は1つ。知らない記号: {bad}）")
    return P[:k[0]], P[k[0]], P[k[0] + 1:], w


@functools.lru_cache(maxsize=256)
def ana(wav):
    f0, sp, ap, sr = S.analyze(wav); E = sp.sum(1); v = f0 > 0; ref = np.percentile(E[v], 70) if v.sum() > 20 else np.percentile(E, 90); return f0, np.log(np.maximum(sp, 1e-13)), ap, sr, E, float(ref)


@functools.lru_cache(maxsize=256)
def raw(wav):
    x, sr = S.sf.read(wav, dtype="float64", always_2d=True); x = x.mean(1); return signal.sosfiltfilt(signal.butter(2, 140 / (sr / 2), "high", output="sos"), x), sr


def end_of(o): return -o["cutoff"] if o["cutoff"] < 0 else len(ana(o["wav"])[0]) * FP - o["cutoff"] - o["offset"]


class Unit:
    """音源の1か所を、出力の時刻へ写したもの。pts＝[(もとの時刻 ms〔offset から〕, 出力の時刻 ms)]。fi・fo＝入りと出の重ねる範囲（出力の時刻 ms）。vr＝大きさの基準にする母音の範囲（もとの時刻 ms）"""
    def __init__(self, o, pts, fi, fo, vr=None, gain=0.0):
        f0, lsp, ap, sr, E, ref = ana(o["wav"]); src = [p[0] for p in pts]; out = [p[1] for p in pts]
        for i in range(1, len(out)): out[i] = max(out[i], out[i - 1] + .01)
        self.k0 = int(np.ceil(out[0] / FP)); k1 = max(self.k0 + 2, int(np.floor(out[-1] / FP)) + 1); t = np.arange(self.k0, k1) * FP; s = o["offset"] + np.interp(t, out, src); x = np.clip(s / FP, 0, len(f0) - 1.001); i = x.astype(int); w = (x - i)[:, None]
        self.lsp = lsp[i] * (1 - w) + lsp[i + 1] * w; self.ap = ap[i] * (1 - w) + ap[i + 1] * w; self.v = f0[np.round(x).astype(int)] > 0; self.sr = sr
        if vr:
            a, b = (int(np.clip((o["offset"] + q) / FP, 0, len(E) - 1)) for q in vr); q = E[a:max(b, a + 2)]; ref = float(np.median(q)) if len(q) else ref
        self.lsp = self.lsp - np.log(ref + 1e-20) + gain * np.log(10) / 10
        e = np.ones(len(t))
        if fi and fi[1] > fi[0]: e *= np.sin(np.clip((t - fi[0]) / (fi[1] - fi[0]), 0, 1) * np.pi / 2) ** 2
        if fo and fo[1] > fo[0]: e *= np.cos(np.clip((t - fo[0]) / (fo[1] - fo[0]), 0, 1) * np.pi / 2) ** 2
        self.e = e; self.alias = o["alias"]; self.src = src; self.out = out; self.off = o["offset"]; self.wav = o["wav"]; self.ref = ref

    def cover(self, a, b):      # この区間（出力の時刻 ms）の「声でない所」を、どれだけ受け持っているか
        i0, i1 = int(round(a / FP)) - self.k0, int(round(b / FP)) - self.k0; i0, i1 = max(0, i0), min(len(self.e), max(i1, i0 + 1)); return float((self.e[i0:i1] * ~self.v[i0:i1]).sum() / max(1, round((b - a) / FP))) if i1 > i0 else 0.0


def phrase(B, P, opt, log=None):
    """1つの句（休みのない音節の並び）→ (Unit の並び, 子音の区間 [(はじめ, 終わり, 子音)], 終わりの時刻)。P＝[dict(on, nu, co, T, E)]（時刻は ms）"""
    U = []; LAB = []; n = len(P); lead = float(opt.get("enLead", 0.0)); XV = 60.0
    # --- 1) 子音の置き場所を決める（右から左へ） ---
    J = []      # 音節 i の頭: dict(units=[(oto, はじめ, 先行発声の時刻, 縮める割合)], tc=前の母音が終わる時刻, tail=前の子音)
    for i, p in enumerate(P):
        T = p["T"] - lead; q = P[i - 1] if i else None; K = (list(q["co"]) if q else []) + list(p["on"]); room = (T - (q["T"] - lead)) if q else 1e9; nu = p["nu"]; h = "" if q else "- "; ch = []; tail = []; cc = False
        if not K: J.append(dict(T=T, ch=[], tc=T, K=[], tail=[])); continue
        cv = B.get(h + K[-1] + nu if len(K) == 1 else K[-1] + nu, K[-1] + nu, "- " + K[-1] + nu); assert cv, ("音源に無い", K[-1] + nu)
        ch = [cv]; rest = K[:-1]; cl = None
        if len(K) >= 2:      # かたまり（st, tr, str …）
            for m in (3, 2):
                if len(K) >= m and (not q or len(p["on"]) >= m or len(K) - m >= 0):
                    a = "".join(K[-m:]); x = B.get(h + a if len(K) == m and not q else a) if (("- " + a) in B.o and len(p["on"]) >= m) else None
                    if x: cl = x; rest = K[:-m]; break
            if cl: ch.insert(0, cl)
        if not q and rest:      # 句の頭で、かたまりが無い子音（めったにない）
            x = B.get("- " + rest[0]); ch.insert(0, x) if x else None; rest = []
        if q and len(rest) + (1 if cl else 0) >= 2 and len(rest) >= 2:      # 終わりの子音が2つ以上（want some）: 「n t-」で、2つめを鳴らす
            x = B.get(f"{rest[0]} {''.join(rest[1:])}-", f"{rest[-2]} {rest[-1]}-"); cc = bool(x) and len(rest) == 2 or bool(x) and f"{rest[0]} {''.join(rest[1:])}-" in B.o
            if x: ch.insert(0, x)
        tail = K[0] if q else None
        # 長さ: それぞれの先行発声 ＋ はじめの子音（VC の後ろ）の分
        L = [max(o["pre"], 12.0) for o in ch]; own = q is not None and len(K) > 1 and not cc and not (cl and not rest)      # はじめの子音が、次の部品にも入っている時は、二重に長くしない
        d0 = float(TAIL.get(K[0], 60)) if own else 0.0
        if q is not None and len(K) == 1 and K[0] in STOP: d0 = float(opt.get("enClose", 0.0)) * (50.0 if K[0] in ("p", "t", "k") else 45.0 if K[0] == "tS" else 34.0)      # はじける音の前の、口を閉じている間（音源の「先行発声」には、はじけてからの分しか入っていない）
        tot = sum(L) + d0; r = min(1.0, float(opt.get("enCons", (.56, .64, .74)[min(len(K), 3) - 1])) * room / tot) if q else 1.0
        if q and float(opt.get("enElastic", 0.0)) > 0: cd, vm = need(q["co"], p["on"], q["nu"], q.get("weak") or room < 200); r = float(np.clip((room - vm) / tot, .3, max(min(1.0, cd * 1.25 / tot), min(1.0, .45 * room / tot))))
        t = T; pos = []
        for o, l in zip(ch[::-1], L[::-1]): pos.append((o, t - l * r, t, r)); t -= l * r
        ov = min(max(ch[0]["ovl"], 14.0), .6 * L[0]) * r
        J.append(dict(T=T, ch=pos[::-1], tc=t - d0 * r + (ov * .5 if q else 0), K=K, tail=tail, r=r, ov=ov, d0=d0 * r))
    # --- 2) 音をならべる ---
    for i, (p, j) in enumerate(zip(P, J)):
        nu = p["nu"]; T = j["T"]; last = i == n - 1; nx = J[i + 1] if not last else None; co = p["co"] if last else []
        # この母音が終わる時刻
        if not last: tz = nx["tc"]
        else: tz = p["E"] - (0 if not co else 35 if co[0] in STOP else 70 if co[0] in SON else 50); tz = max(tz, T + 40)
        Lv = tz - T
        # 頭の子音と、母音の出だし
        if not j["K"]:
            if i == 0: o = B.get("- " + nu, nu); a0 = 0.0; pre = 0.0; fi = (T - 12, T + 10)
            else:      # 母音 → 母音（go away）
                pv = P[i - 1]["nu"]; o = B.get(f"{pv} {nu}", nu); pre = o["pre"]; w = min(pre * .6, .4 * (T - J[i - 1]["T"]), 110.0); a0 = pre - w; fi = (T - w, T - w * .3)
            st = T - (pre - a0) - (12 if i == 0 else 0)
            pts = [(a0, st + (12 if i == 0 else 0))] if i == 0 else [(a0, st)]; pts.append((pre, T)) if pre > a0 else None
        else:
            o, s0, s1, r = j["ch"][-1]; pre = o["pre"]; a0 = 0.0; ovl = min(max(o["ovl"], 14.0), .6 * max(pre, 12.0)) * r; fi = (s0, s0 + ovl) if (i or len(j["ch"]) > 1) else (s0, s0 + 8); pts = [(0.0, s0), (pre, T)]
            for q_, (oc, c0, c1, r_) in enumerate(j["ch"][:-1]):      # かたまり
                oo = min(max(oc["ovl"], 12.0), .6 * max(oc["pre"], 12.0)) * r_; nxs = j["ch"][q_ + 1]; ov2 = min(max(nxs[0]["ovl"], 14.0), .6 * max(nxs[0]["pre"], 12.0)) * r_; e_ = end_of(oc)
                U.append(Unit(oc, [(0.0, c0), (oc["pre"], c1), (min(e_, oc["pre"] + ov2 + 10), c1 + ov2 + 1)], (c0, c0 + (oo if i or q_ else 8)), (c1, c1 + ov2)))
        E_ = end_of(o); C_ = max(o["consonant"], pre + 20); avail = E_ - pre; VCw = 0.0
        # 母音 → 次の子音（VC）の、母音の部分の長さ
        if not last or co or True: VCw = min(200.0 if nu in DI else 110.0, (.62 if nu in DI else .5) * float(opt.get("enVC", 1.0)) * Lv)
        hold = tz - T - VCw * .35      # ここまでは、出だしの音とのばす音で
        vr = (pre + min(40, avail * .3), pre + min(180, avail))
        if nu in DI and avail > 60:      # 二重母音: はじめの口の形をのばして、終わりの VC で動く
            h0 = min(70.0, .35 * avail); h1 = min(120.0, .55 * avail)
            pts += [(pre + hold * 1.0, tz)] if hold <= h1 else [(pre + h0, T + h0), (pre + h1, max(T + h1, tz - 1))]
            U.append(Unit(o, pts, fi, (tz - VCw, tz - VCw * .15), vr))
        elif Lv <= avail - 15 or Lv < 260: U.append(Unit(o, pts + [(pre + min(avail, Lv), tz)], fi, (tz - VCw, tz - VCw * .2), vr))
        else:      # 長い母音: 「のばす音」に乗りかえる
            x1 = min(avail - 30, 190.0); sus = B.get(f"{nu} {nu}")
            if sus is None: U.append(Unit(o, pts + [(pre + x1 * .6, T + x1 * .6), (pre + avail, tz)], fi, (tz - VCw, tz - VCw * .2), vr))
            else:
                U.append(Unit(o, pts + [(pre + min(avail, x1 + 5), T + x1 + 5)], fi, (T + x1 - 80, T + x1), vr)); sp = sus["pre"] + 60; se = end_of(sus) - 120; ln = tz - (T + x1 - 80); rate = min(1.0, (se - sp) / ln)
                U.append(Unit(sus, [(sp, T + x1 - 80), (sp + ln * rate, tz)], (T + x1 - 80, T + x1), (tz - VCw, tz - VCw * .2), (sp, sp + min(400, se - sp))))
        # 母音 → 次の子音 / 句の終わり
        if not last:
            K = nx["K"]
            if K:
                vc = B.get(f"{nu} {K[0]}", f"{nu} {K[0]}-"); s0n = nx["ch"][0][1]; ov = nx["ov"]
                if vc:
                    pv = vc["pre"]; e_ = end_of(vc); z1 = max(s0n + ov, tz + 8); U.append(Unit(vc, [(pv - VCw, tz - VCw), (pv, tz), (min(e_, pv + (z1 - tz)), z1)], (tz - VCw, tz - VCw * .15), (s0n, z1), (max(0, pv - 130), pv - 25)))
                # 子音の区間（声か息か）
                B_ = [tz + (0 if nx["d0"] else 0)] + [c0 for _, c0, _, _ in nx["ch"]][1 if not nx["d0"] else 0:] + [nx["T"]]; m = len(K)
                if len(B_) == m + 1: [LAB.append((B_[a], B_[a + 1], K[a])) for a in range(m)]
                else: ed = np.linspace(tz, nx["T"], m + 1); [LAB.append((ed[a], ed[a + 1], K[a])) for a in range(m)]
        else:
            if not co:
                x = B.get(f"{nu} -"); pv = x["pre"]; rel = float(opt.get("enRel", 130.0)); te = tz + rel; U.append(Unit(x, [(pv - VCw, tz - VCw), (pv, tz), (min(end_of(x), pv + rel), te)], (tz - VCw, tz - VCw * .15), (tz + 5, te), (max(0, pv - 130), pv - 25))); fin = te
            else:
                x = B.get(f"{nu} {co[0]}-" if len(co) == 1 else f"{nu} {co[0]}", f"{nu} {co[0]}"); pv = x["pre"]; e_ = end_of(x)
                if len(co) == 1: ln = min(e_ - pv, 210.0 if co[0] in ("s", "S", "z", "f", "T", "Z") else 190.0); te = tz + ln; U.append(Unit(x, [(pv - VCw, tz - VCw), (pv, tz), (pv + ln, te)], (tz - VCw, tz - VCw * .15), (te - 45, te), (max(0, pv - 130), pv - 25))); LAB.append((tz, te, co[0])); fin = te
                else:
                    y = B.get(f"{co[0]} {''.join(co[1:])}-", f"{co[0]} {co[1]}-"); d = TAIL.get(co[0], 60) * .9; t2 = tz + d
                    if y is None: y = B.get(f"@ {co[-1]}-")
                    oy = min(max(y["ovl"], 14.0), 40.0); py = y["pre"]; U.append(Unit(x, [(pv - VCw, tz - VCw), (pv, tz), (min(e_, pv + d + 4), t2 + 4)], (tz - VCw, tz - VCw * .15), (t2 - oy, t2 + 2), (max(0, pv - 130), pv - 25)))
                    ln = min(end_of(y) - py, 260.0); te = t2 + ln; bk = min(py, oy + 6); U.append(Unit(y, [(py - bk, t2 - bk), (py, t2), (py + ln, te)], (t2 - oy, t2), (te - 50, te))); LAB.append((tz, t2, co[0])); ed = np.linspace(t2, te, len(co)); [LAB.append((ed[a], ed[a + 1], co[a + 1])) for a in range(len(co) - 1)]; fin = te
    if P[0]["on"]:      # 句の頭の子音
        B_ = [c0 for _, c0, _, _ in J[0]["ch"]] + [J[0]["T"]]; K = J[0]["K"]; ed = B_ if len(B_) == len(K) + 1 else np.linspace(B_[0], B_[-1], len(K) + 1); [LAB.append((ed[a], ed[a + 1], K[a])) for a in range(len(K))]
    if log is not None: log += [(u.alias, u.k0 * FP, (u.k0 + len(u.e)) * FP) for u in U]
    return U, LAB, fin


DIP = {**{c: (-9.0, -7.0) for c in "bdg"}, **{c: (-3.0, -8.0) for c in "mnN"}, "v": (-6.0, -5.0), "D": (-6.0, -5.0), "z": (-4.0, 0.0), "Z": (-4.0, 0.0), "dZ": (-6.0, 0.0), "l": (-2.5, -5.0), "r": (-2.5, -4.0), "w": (-3.0, -6.0), "j": (-2.0, -3.0)}      # (全体, 700Hz より上) dB
WEAK = {"@", "3", "i", "I"}
pre_ = lambda k: k[:len(k) - len(k.lstrip("_^"))]
# 子音の大きさの目標（まわりの母音より何 dB 下か）。録音は、同じ「s」でも 20dB くらいばらつくので、足し引きではなく、1つずつ測ってそろえる（2027-01-01 人間「satellite歌にノイズない？」「結構な頻度であるよね」→ +14dB の足し算で、母音より 8〜13dB 大きい「ジッ」が 28 か所できていた）
CLV = {"s": -9.0, "S": -8.5, "tS": -9.5, "f": -14.0, "T": -15.0, "t": -8.0, "k": -8.5, "p": -11.0, "h": -11.0, "z": -13.0, "Z": -12.0, "dZ": -9.0, "v": -17.0, "D": -16.0, "b": -9.0, "d": -9.0, "g": -10.0}
CBD = {**{c: 3500.0 for c in ("s", "z")}, **{c: 1800.0 for c in ("S", "tS", "Z", "dZ")}, **{c: 1500.0 for c in ("f", "T", "v", "D")}, "h": 900.0}
@functools.lru_cache(maxsize=32)
def _hp(f, sr): return signal.butter(2, f / (sr / 2), "high", output="sos")
def peak_rms(z, sr, f=700.0, win=.008):
    """この音の中で、いちばん大きい 8ミリ秒の大きさ（f Hz より上だけ）"""
    if len(z) < 32: return 1e-9
    q = signal.sosfilt(_hp(f, sr), z) ** 2; n = max(16, int(win * sr)); return float(np.sqrt(np.convolve(q, np.ones(n) / n, "same").max() + 1e-18))
CDUR = {**{c: 72.0 for c in ("p", "t", "k")}, **{c: 52.0 for c in "bdg"}, "tS": 105.0, "dZ": 80.0, "s": 100.0, "S": 105.0, "f": 88.0, "T": 78.0, "h": 55.0, "v": 55.0, "D": 45.0, "z": 72.0, "Z": 72.0, "m": 60.0, "n": 58.0, "N": 60.0, "l": 55.0, "r": 56.0, "w": 55.0, "j": 50.0}      # 話す時の、子音1つの長さ ms
def need(co, on, nu, weak): K = list(co) + list(on); return sum(CDUR.get(c, 60) for c in K) * (1.0 if len(K) < 2 else .88 if len(K) == 2 else .8), (58.0 if weak else 84.0) + (16.0 if nu in DI else 0.0)      # (子音の長さ, 母音のいちばん短い長さ)
def elastic(PC, fac, most=.075, gap=.05):
    """子音の多い所では、その前の短い音（半拍より短い音）を、少し早めに言う。強い音の頭は動かさない（人が速い歌で、自然にやっていること）。PC＝音節の並び（build_vocal_en の中の形。時刻は秒）・fac(拍)＝その行での、ゆずる量の倍率"""
    for i in range(len(PC) - 2, -1, -1):
        p, q = PC[i], PC[i + 1]
        f = fac(p["beat"])
        if q["head"] or f <= 0: continue
        L = p["events"][0][1] - p["start"]; c, v = need(p["co"], q["on"], p["nu"], p.get("weak") or L < .2); lack = (c + v) / 1000 - (q["start"] - p["start"])
        if lack <= 0: continue
        lim = most * f if L < .2 else .02; pv = PC[i - 1] if i else None
        if p["head"]: lim = min(.12, max(0.0, p["start"] - (pv["end"] + gap))) if pv else .12
        d = min(lack, lim); p["start"] -= d; e = p["events"][0]; p["events"][0] = (e[0] - d,) + tuple(e[1:])
        if not p["head"] and pv: pv["end"] -= d; e = pv["events"][-1]; pv["events"][-1] = (e[0], e[1] - d) + tuple(e[2:])


def even(x, sr, labs, lvl=0.0, up=5.0):
    """仕上げのそろえ: 音色と圧縮のあとで、子音を1つずつ、すぐそばの母音とくらべて、目標（CLV）より大きければ下げる。息の音・はじける音は、小さすぎれば up dB まで上げる"""
    h = int(.005 * sr); n = len(x) // h; e = (x[:n * h].reshape(n, h) ** 2).mean(1); e = np.convolve(e, np.ones(8) / 8, "same"); g = {}; ed = int(.005 * sr); C = {}
    for a, b, c in labs:
        if c not in CLV: continue
        f = CBD.get(c, 700.0 if c in UNV else 2500.0)
        if f not in C: C[f] = signal.sosfiltfilt(_hp(f, sr), x); g[f] = np.ones(len(x))
        i, j = max(0, int((a - .002) * sr)), min(len(x), int((b + .004) * sr)); u, w = max(0, int((a - .35) * sr) // h), min(n, int((b + .35) * sr) // h + 1)
        if j - i < 64 or w - u < 4: continue
        V = np.sqrt(np.percentile(e[u:w], 90)); q = peak_rms(x[i:j], sr, f); T = V * 10 ** ((CLV[c] + lvl) / 20); k = min(1.0, T / (q + 1e-12)) if q > T or c not in UNV else min(10 ** (up / 20), T / (q + 1e-12)) if q > V * 1e-2 else 1.0
        z = np.ones(j - i); m = min(ed, (j - i) // 3); z[:m] = np.linspace(0, 1, m); z[-m:] = np.linspace(1, 0, m); r = 1 + (k - 1) * z; s_ = g[f][i:j]; g[f][i:j] = np.where(np.abs(np.log(r)) > np.abs(np.log(np.maximum(s_, 1e-6))), r, s_)
    y = x.copy()
    for f in C: y += C[f] * (g[f] - 1)
    return y


def link(N, flap=False, gap=.02):
    """歌の中の、自然なつながり（辞書どおりの発音を、1音ずつ全部言うと、速い所で言葉がつぶれる）。N＝[(拍, 長さ, 高さ, 発音)] → 同じ形
      1) 子音にはさまれた t・d は、言わない（kindest face → kindes' face・old smile → ol' smile・hands → han'z）
      2) t・d のあとの you は、つながる（would you → wʊ-dʒu・at you → æ-tʃu）　3) 同じ子音が続く時は、1つにまとめる（this side → thi-side）
      4) flap=True: 言葉の中の、弱い音節の前の t を、軽くはじく（little・later → d に近い音。water は world に聞こえたので、ふつうは使わない）"""
    N = [list(e) for e in sorted(N)]; Q = [i for i, e in enumerate(N) if e[3] not in ("ー", "-", "~")]
    for i, j in zip(Q, Q[1:] + [None]):
        on, nu, co, w = parse(N[i][3])
        if len(co) >= 3 and co[-1] in ("z", "s") and co[-2] in ("d", "t") and co[-3] in ("n", "l"): co = co[:-2] + co[-1:]
        near = j is not None and N[j][0] - max(N[k][0] + N[k][1] for k in range(i, j)) < gap
        if near:
            o2, n2, c2, w2 = parse(N[j][3])
            if co and co[-1] in ("t", "d") and o2 == ["j"]: o2 = ["tS" if co[-1] == "t" else "dZ"]; co = co[:-1]
            elif len(co) >= 2 and co[-1] in ("t", "d") and co[-2] in ("n", "l", "s", "z", "m") and o2 and o2[0] not in ("h", "j"): co = co[:-1]
            if co and o2 and (co[-1] == o2[0] or (co[-1], o2[0]) in (("z", "s"), ("t", "d"), ("d", "t"), ("t", "tS"), ("d", "dZ"), ("v", "f"), ("z", "S"), ("s", "S"))): co = co[:-1]
            if flap and not co and not w2 and o2 == ["t"] and n2 in WEAK and not (n2 == "I" and c2 == ["N"]): o2 = ["d"]
            N[j][3] = pre_(N[j][3]) + ".".join(o2 + [n2] + c2)
        N[i][3] = pre_(N[i][3]) + ".".join(on + [nu] + co)
    return [tuple(e) for e in N]


def build_vocal_en(vdef, bpm, sr_out, total_sec=None, seed=1, tempo=None, beats=4, log=None):
    B = bank(); notes = S.parse_notes(vdef["notes"]); b2s = S.tempo_clock(bpm, tempo, beats); rng = np.random.default_rng(seed); PC = []; rest = True
    for q in notes:
        s, e = b2s(q["beat"]), b2s(q["beat"] + q["len"])
        if q["lyric"] is None: rest = True; continue
        if q["lyric"] in ("ー", "-", "~") and PC and not rest: PC[-1]["end"] = e; PC[-1]["events"].append((s, e, q["midi"], q["vel"], q["fl"], q["beat"])); continue
        on, nu, co, w = parse(q["lyric"]); PC.append(dict(on=on, nu=nu, co=co, start=s, end=e, events=[(s, e, q["midi"], q["vel"], q["fl"], q["beat"])], head=rest, beat=q["beat"], word=w, weak=q["lyric"].startswith("^"))); rest = False
    if not PC: return np.zeros(int(sr_out * (total_sec or 1)))
    MP = lambda b: next((o_ for a_, z_, o_ in vdef.get("enMap") or () if a_ - .01 <= b < z_ - .01), {})
    if vdef.get("enElastic") or any("enElastic" in o_ for _, _, o_ in vdef.get("enMap") or ()): elastic(PC, lambda b: float(MP(b).get("enElastic", vdef.get("enElastic") or 0.0)))
    total = max(total_sec or 0, max(p["end"] for p in PC) + 1.5); vib0 = float(vdef.get("vibrato", 16)); sc0 = float(vdef.get("scoop", 0.0)); DRW = sorted((float(b), d) for b, d in vdef.get("draw", ())); DB = [b for b, _ in DRW]; EV = []; pm = None
    def drawn(bt):
        import bisect; i = bisect.bisect_left(DB, bt - .04); return DRW[i][1] if i < len(DB) and abs(DB[i] - bt) <= .04 else None
    for p in PC:
        for k, (s, e, m, v, fl, bt) in enumerate(p["events"]):
            vb = S.interp_map(vdef.get("vibratoMap"), bt, vib0) * (1.6 if "~" in fl else 1.0); sc = float(vdef.get("slashScoop", 1.4)) if "/" in fl else sc0 if sc0 > 0 and k == 0 and (p["head"] or (pm is not None and m - pm >= 4 and e - s >= .35)) else 0.0; dw = drawn(bt) if DRW else None
            if dw: vb *= float(dw.get("v", 1.0)); sc *= float(dw.get("s", 1.0))
            EV.append({"s": s, "e": e, "m": m, "fl": fl, "vib": vb, "scoop": sc, **({"draw": dw["p"]} if dw else {})}); pm = m
    t, semis = S.pitch_curve(EV, total, rng, vdef); hz = 440.0 * 2 ** ((semis + float(vdef.get("transpose", 0)) - 69) / 12); NF = len(hz); out = np.zeros(int(total * sr_out) + sr_out); PH = []
    for i, p in enumerate(PC): PH.append([i]) if p["head"] or not PH else PH[-1].append(i)
    SIB = []; ENDS = []; LABS = []; FM0 = float(vdef.get("formant", 1.0)); cl = float(vdef.get("clean", 1.0)); hc = float(vdef.get("hiClean", 0.0)); br = float(vdef.get("breathy", 0.0)); UG = float(vdef.get("enUnv", 0.0)); VG = float(vdef.get("enVoi", 0.0)); FG = float(vdef.get("enFric", 0.0)); TG = float(vdef.get("enStop", 0.0)); DP = float(vdef.get("enDip", 0.0)); CG = lambda c: (UG if c in UNV else VG) + (FG if c in ("s", "S", "tS", "f", "T") else .6 * FG if c in ("z", "Z", "dZ") else TG if c in ("p", "t", "k") else 0.0)      # 子音の強さ dB（息の音・はじける音）
    WK = float(vdef.get("enWeak", 0.0)); WG = float(vdef.get("enGap", 0.0))
    for ph in PH:
        P = [dict(on=PC[i]["on"], nu=PC[i]["nu"], co=PC[i]["co"], weak=PC[i]["weak"], T=PC[i]["start"] * 1000, E=PC[i]["end"] * 1000) for i in ph]; mp = MP(PC[ph[0]]["beat"]); fm = float(mp.get("formant", FM0)); U, LAB, fin = phrase(B, P, {**vdef, **mp}, log); K0 = min(u.k0 for u in U); K1 = max(u.k0 + len(u.e) for u in U); sr = U[0].sr; nb = U[0].lsp.shape[1]; nf = K1 - K0
        LS = np.zeros((nf, nb)); AP = np.zeros((nf, nb)); WS = np.zeros(nf); WV = np.zeros(nf)
        for u in U: sl = slice(u.k0 - K0, u.k0 - K0 + len(u.e)); w = u.e[:, None]; LS[sl] += u.lsp * w; AP[sl] += u.ap * w; WS[sl] += u.e; WV[sl] += np.where(u.v, u.e, 0)
        Wn = np.maximum(WS, 1e-9); lsp = LS / Wn[:, None]; ap = np.clip(AP / Wn[:, None], 0, 1); tt = (np.arange(nf) + K0) * FP; auto = WV / Wn > .5; voiced = np.ones(nf, bool); vowel = np.ones(nf, bool); g = np.zeros(nf); gh = np.zeros(nf)
        LABS += [(a / 1000, b / 1000, c) for a, b, c in LAB]
        for a, b, c in LAB:      # 声か息かは、発音から決める（録音の分析だけだと、息の子音が「ジジッ」と鳴る）
            m = (tt >= a) & (tt < b); mi = (tt >= a + 8) & (tt < b - (4 if c != "h" else 14)); vowel[m] = c in ("w", "j", "r", "l")
            if c in UNV: voiced[mi] = False; g[m] += CG(c)
            elif c not in SON: voiced[m] = auto[m]; g[m] += CG(c)
            else: g[m] += float(vdef.get("enSon", 0.0))
            if DP > 0 and c in DIP:      # 声の出る子音（b d g v m n l r w …）の所で、音をはっきり へこませる。つないだだけだと、母音がずっと続いて聞こえて、言葉の切れ目が消える
                lo_, hi_ = DIP[c]; w_ = np.clip(np.minimum(tt - a + 6, b + 4 - tt) / 14, 0, 1); g += DP * lo_ * w_; gh += DP * hi_ * w_
            if c in ("s", "S", "z", "tS", "dZ", "f", "T", "Z", "t", "k"): SIB.append((a / 1000 - .005, b / 1000 + .01))
        fq = np.arange(nb) * (sr / 2) / (nb - 1)
        if cl > 0 and vowel.sum() > 3: sm = uniform_filter1d(ap, 9, axis=0, mode="nearest"); cap = .03 + .42 * np.clip((fq - 1800) / 6500, 0, 1); ap = np.where((vowel & voiced)[:, None], ap * (1 - cl) + np.minimum(sm, cap[None, :]) * cl, ap)
        if abs(fm - 1) > 1e-3: sb = np.clip(np.arange(nb) / fm, 0, nb - 1); lo = np.floor(sb).astype(int); hi = np.minimum(lo + 1, nb - 1); ww = sb - lo; lsp = lsp[:, lo] * (1 - ww) + lsp[:, hi] * ww; ap = ap[:, lo] * (1 - ww) + ap[:, hi] * ww
        if br > 0: wg = np.clip((fq - 1500) / 4000, 0, 1) * br; ap = ap + (1 - ap) * wg[None, :] * .6
        if hc > 0: ap = ap * np.clip(1 - (voiced & vowel).astype(float)[:, None] * np.clip((fq - 3000) / 2500, 0, 1)[None, :] * hc * .85, .02, 1)
        # 強弱
        dyn = np.array([S.interp_map(vdef.get("dynamics"), PC[i]["beat"], 0.0) + .25 * (np.mean([e[3] for e in PC[i]["events"]]) - 1) / .18 * .5 for i in ph]); mid = np.array([(PC[i]["start"] + PC[i]["end"]) * 500 for i in ph]); dy = np.clip(np.interp(tt, mid, dyn), -1, 1)
        tilt = np.where(dy > 0, 2.0, 1.5) * dy; lsp = lsp + (tilt[:, None] * np.clip(np.log2(np.maximum(fq, 1) / 800) / 3, 0, 1)[None, :] / 10 + (dy[:, None] * 8 + np.convolve(g, np.ones(3) / 3, "same")[:, None]) / 10) * np.log(10)
        if DP > 0: lsp = lsp + np.convolve(gh, np.ones(3) / 3, "same")[:, None] * np.clip(np.log2(np.maximum(fq, 1) / 700), 0, 1)[None, :] / 10 * np.log(10)
        sp = np.exp(lsp) * np.minimum(WS, 1.0)[:, None] ** 2 + 1e-16; f0 = np.where(voiced & (WS > .02), hz[np.clip(np.arange(K0, K1), 0, NF - 1)], 0.0)
        y = pw.synthesize(np.ascontiguousarray(f0, dtype=np.float64), np.ascontiguousarray(sp, dtype=np.float64), np.ascontiguousarray(np.clip(ap, 0, 1), dtype=np.float64), sr, FP); t0 = K0 * FP / 1000; pts = []; PI = []
        for i in ph:      # 1音節ずつの大きさをそろえる
            p = PC[i]; a, b = p["start"] + .03 - t0, min(p["end"], p["start"] + .6) - .04 - t0
            if b - a < .04: a, b = p["start"] - t0, p["end"] - t0
            z = y[max(0, int(a * sr)):max(0, int(b * sr))]
            if len(z) < 64: continue
            PI.append(i); pts.append((p["start"] - t0, p["end"] - t0, 20 * np.log10(np.sqrt(np.mean(z ** 2)) + 1e-12) - S.interp_map(vdef.get("dynamics"), p["beat"], 0.0) * 8))
        rw = float(vdef.get("enRaw", 1.0)); LVL = vdef.get("enLevel"); VR = 1.0
        if LVL is not None:      # この句の、母音の大きさ（強く歌う音節の、まん中の値）
            LVL = float(LVL); VR = 10 ** (np.median([q[2] + S.interp_map(vdef.get("dynamics"), PC[i]["beat"], 0.0) * 8 for q, i in zip(pts, PI) if not PC[i]["weak"]] or [q[2] for q in pts] or [-20.0]) / 20)
        if rw > 0:      # 息の子音（p t k f s sh th ch）は、録音の音をそのまま使う（設計図から作り直すと、はじける所がぼやけて、言葉が聞こえにくい）
            for a, b, c in LAB:
                if c not in UNV or c == "h" or b - a < 14: continue
                u = max(U, key=lambda u: u.cover(a, b))
                if u.cover(a, b) < .3: continue
                x, xr = raw(u.wav); sa, sb = np.interp([a, b], u.out, u.src); ln = b - a + 6; s0 = sb + 3 - ln if c in STOP and b < u.out[-1] - 8 else sa if c in STOP else sa + max(0.0, (sb - sa - ln)) * .55; i0 = int((u.off + s0) / 1000 * xr); nn = int(ln / 1000 * xr); seg = x[max(0, i0):i0 + nn]
                if xr != sr or len(seg) < 32: continue
                q0 = int(((a - 3) / 1000 - t0) * sr); w = np.minimum(1, np.minimum(np.arange(len(seg)) / (.004 * sr), np.arange(len(seg))[::-1] / (.006 * sr))) * rw; j0 = max(0, -q0); q1 = min(len(y), q0 + len(seg)); d_ = np.interp((a + b) / 2, tt, dy) * 8 + CG(c)
                if LVL is not None: g_ = peak_rms(seg, sr, CBD.get(c, 700.0)) / np.sqrt(u.ref + 1e-20) * RAWK; d_ = float(np.clip(20 * np.log10(VR * 10 ** ((CLV.get(c, -10.0) + LVL) / 20) / (g_ + 1e-12)), -24.0, 30.0))
                if q1 - q0 - j0 > 16: seg = seg[j0:q1 - q0]; w = w[j0:q1 - q0]; y[q0 + j0:q1] = y[q0 + j0:q1] * (1 - w) + seg * w * 10 ** (d_ / 20) / np.sqrt(u.ref + 1e-20) * RAWK
        if LVL is not None:      # 設計図から作った子音（h・z・v・th・b d g …）は、目標より大きい所だけを下げる
            for a, b, c in LAB:
                if c not in CLV or (c in UNV and c != "h" and rw > 0): continue
                i0, i1 = max(0, int((a / 1000 - t0) * sr)), min(len(y), int((b / 1000 - t0) * sr)); g_ = peak_rms(y[i0:i1], sr, CBD.get(c, 2500.0)); w_ = VR * 10 ** ((CLV[c] + LVL) / 20) / (g_ + 1e-12)
                if i1 - i0 < 64 or w_ >= 1: continue
                f_ = min(int(.006 * sr), (i1 - i0) // 3); e_ = np.ones(i1 - i0); e_[:f_] = np.linspace(0, 1, f_); e_[-f_:] = np.linspace(1, 0, f_); h_ = signal.sosfiltfilt(_hp(CBD.get(c, 2500.0), sr), y[max(0, i0 - 400):i1 + 400])[i0 - max(0, i0 - 400):][:i1 - i0]; y[i0:i1] -= h_ * (1 - w_) * e_
        if pts:
            ref = np.median([q[2] for q, i in zip(pts, PI) if not PC[i]["weak"]] or [q[2] for q in pts]); cx, cg = [], []
            for (a, b, r), i in zip(pts, PI): c = float(np.clip(ref - r, -10, 10)) * .85 + (WK if PC[i]["weak"] else 0.0); cx += [a + .01, b - .03]; cg += [c, c]
            gd = np.interp(np.arange(len(y)) / sr, cx, cg); k = max(1, int(.02 * sr)); gd = np.convolve(np.pad(gd, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), mode="valid"); vm = S.voiced_mask(y, sr); y = y * 10 ** (np.where(gd > 0, gd * vm, gd) / 20)
        if WG > 0:      # 母音で始まる言葉（all・every・I'm …）の頭を、ほんの一瞬だけ のどで切る（前の言葉と、くっついて聞こえないように）
            for i in ph[1:]:
                if PC[i]["word"] and not PC[i]["on"]: c = int((PC[i]["start"] - .012 - t0) * sr); h = int(.026 * sr); a, z = max(0, c - h), min(len(y), c + h); z > a and y.__setitem__(slice(a, z), y[a:z] * 10 ** (-WG * np.cos(np.linspace(-np.pi / 2, np.pi / 2, 2 * h)[a - c + h:z - c + h]) ** 2 / 20))
        if sr != sr_out: y = signal.resample_poly(y, sr_out, sr)
        n0 = int(round(K0 * FP / 1000 * sr_out)); y = y[-n0:] if n0 < 0 else y; n0 = max(0, n0); m = min(len(y), len(out) - n0); out[n0:n0 + m] += y[:m]
    amp = np.ones(len(t)); ED = float(vdef.get("endDecay", 0.0))
    for i, ev in enumerate(EV):
        nx = EV[i + 1] if i + 1 < len(EV) else None; d = ev["e"] - ev["s"]
        if nx is None or nx["s"] - ev["e"] > .2:
            ENDS.append((ev["s"], ev["e"], (nx["s"] - ev["e"]) if nx else 9.0))
            if ED > 0 and d >= .3: sel = (t >= ev["s"]) & (t < ev["e"] + .4); x = (t[sel] - ev["s"]) / d; amp[sel] *= 10 ** (-ED * min(d / .8, 1.0) * np.clip((x - .5) / .5, 0, 1.3) ** 1.6 / 20)
        if d >= .6: sel = (t >= ev["s"]) & (t < ev["e"] + .05); x = (t[sel] - ev["s"]) / d; amp[sel] *= 10 ** ((.8 * np.sin(np.pi * np.clip(x / .7, 0, 1)) * (x < .7) - 1.0 * np.clip((x - .7) / .3, 0, 1) ** 2) / 20)
    amp *= 1 + .35 * getattr(S.pitch_curve, "vibpart", np.zeros(len(t)))[:len(t)]; out = out * np.interp(np.arange(len(out)) / sr_out, t[:len(amp)], amp); S.build_vocal.sibs = SIB; S.build_vocal.ends = ENDS; S.build_vocal.labs = sorted(LABS); return out[:int(total * sr_out)]
