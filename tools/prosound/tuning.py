#!/usr/bin/env python3
"""1音ずつの、音程の線（手で描いたような調声）。2026-12-31 人間「音程ってこんな感じに調整してる？」（Synthesizer V で、手で線を描いた画面2枚）から作った
画面から学んだこと（曲や歌は写していない。線の動き方だけ）:
  ① 音と音のあいだで、終わりを 3〜4半音 ガクッと落としてから、下から次の音へ上がる（とくに、さ行・か行・た行の前。キレが出る）
  ② 長い音は、2半音くらい下でためて、少しおくれて上がる（「あ」の出だし）
  ③ ビブラートは、1回ごとに深さも速さもちがう
  ④ 息の前は、すっと下へ抜ける。息のあとの出だしは、上へ行きすぎてから下がり、そこから着く形もある
使い方: D = draw(歌の音, 拍→秒, 決めごと, 種) → VX.sing(…, more=dict(draw=D))。歌わせるのは tools/singer/sing.py の "draw"
  決めごと(b, i) → dict(dip=谷の深さの倍率, late=ためる割合 0〜1, head="下"か"上"か"なし", vib=ビブラートの深さ（半音）, tail="落"・"抜"・"上"・"なし", talk=話すように下がる量（半音）, leap=跳ぶ前の準備と行きすぎの倍率)
  手で描く音は hand={音の番号: [線, …]}（線 = [[0＝はじまり・1＝終わり, 秒, 半音], …]）"""
import numpy as np
S1 = set("かきくけこさしすせそたちつてとはひふへほぱぴぷぺぽ"); V1 = set("がぎぐげござじずぜぞだぢづでどばびぶべぼ"); N1 = set("なにぬねのまみむめもらりるれろやゆよわを"); O1 = set("あいうえおん")
def kind(k):
    if "." in k or k.startswith("_") or k in EN_V:      # 英語の音節（tools/singer/sing_en.py の書き方）: はじめの子音で決める（2026-12-31）
        c = k.lstrip("_").split(".")[0]; return "無" if c in ("p", "t", "k", "f", "s", "S", "T", "h", "tS") else "濁" if c in ("b", "d", "g", "v", "D", "z", "Z", "dZ") else "鳴" if c in ("m", "n", "N", "l", "r", "w", "j") else "母"
    c = k[0]; return "無" if c in S1 else "濁" if c in V1 else "鳴" if c in N1 else "母"
EN_V = {"aI", "aU", "eI", "oU", "OI", "a", "A", "V", "{", "e", "E", "i", "I", "O", "o", "u", "U", "3", "@"}
def draw(N, sec, rule, seed=1, amount=1.0, hand=None):
    """N=[(拍, 長さ, 高さ, かな)]。→ [[拍, {"p": [線…], "v": 0 か 1, "s": 0}], …]"""
    N = sorted(N); R = np.random.default_rng(seed); O = []; hand = hand or {}
    for i, (b, L, p, w) in enumerate(N):
        s, e = sec(b), sec(b + L); d = e - s; q = rule(b, i); pv = N[i - 1] if i else None; nx = N[i + 1] if i + 1 < len(N) else None; gp = s - sec(pv[0] + pv[1]) if pv else 9; gn = sec(nx[0]) - e if nx else 9; J = lambda a, k=.18: float(a * R.normal(1, k)); P = []; own = False; A = amount
        if i in hand: O.append([b, dict(p=hand[i], v=0, s=0)]); continue
        head, tail = gp > .07, gn > .16
        # ① 次の音とのあいだの谷（この音の終わり → 次の音のはじまり）
        if nx and gn <= .16:
            k = kind(nx[3]); dn = sec(nx[0] + nx[1]) - sec(nx[0]); up = nx[2] - p; lo_ = {"無": .56, "濁": .42}.get(k, .30); sh = float(np.clip((min(d, dn) - .10) / .28, lo_, 1.0)); D = {"無": 2.9, "濁": 1.7, "鳴": .85, "母": .35}[k] * q.get("dip", 1) * sh * A
            if up >= 4: D += .7 * q.get("leap", 1) * A      # 跳ぶ前は、いちど しゃがむ
            if up == 0 and k in "鳴母" and w[0] != nx[3][0]: D += .25 * A      # 同じ高さがつづくときも、1字ずつ、ほんの少し
            if D > .12:
                D = J(D); a1 = min(.075, .38 * d) * R.uniform(.85, 1.15); a2 = min(.022, .12 * d); r1 = min(.040, .22 * dn) * R.uniform(.85, 1.2); r2 = min(.095, .50 * dn); P.append([[1, -a1, 0], [1, -a2, -D * .72], [1, gn + .004, -D], [1, gn + r1, -D * .24], [1, gn + r2, 0]])
        # 上へ大きく跳んだあとの、行きすぎ
        if pv and not head and p - pv[2] >= 4 and d >= .17: o = J(.34 + .025 * (p - pv[2])) * q.get("leap", 1) * A * min(1, d / .3); P.append([[0, .035, 0], [0, min(.075, .4 * d), o], [0, min(.15, .75 * d), 0]])
        # ④ 句の出だし
        if head:
            h = q.get("head", "下"); z = min(1, d / .3)
            if h == "下": x = J(1.5) * A * (.55 + .45 * z); P.append([[0, -.05, -x], [0, .012, -x * .85], [0, min(.055, .3 * d), -x * .2], [0, min(.11, .6 * d), 0]])
            elif h == "上": x = J(1.4) * A * z; P.append([[0, -.05, x], [0, .0, x * .8], [0, min(.055, .28 * d), -x * .75], [0, min(.13, .62 * d), 0]])
        # ② 長い音の「ため」
        if d >= .34 and R.random() < q.get("late", 0): x = J(1.8) * A; h_ = min(.12, .26 * d) * R.uniform(.8, 1.25); P.append([[0, -.03, 0], [0, .012, -x * .9], [0, h_ * .55, -x], [0, h_, -x * .92], [0, h_ + min(.085, .2 * d), .22 * A], [0, h_ + min(.17, .36 * d), 0]])
        # ③ 1回ごとにちがうビブラート（後ろ半分）
        vb = q.get("vib", 0) * A
        if vb > 0 and d >= .52:
            own = True; x0 = s + d * R.uniform(.38, .50); x1 = e - (.10 if tail else .06); T = [[0, x0 - s, 0]]; x = x0; sg = -1; j = 0
            while x < x1 - .05: x += R.uniform(.078, .108) * (1.08 - .02 * min(j, 4)); g = min(1, .35 + .22 * j); x < x1 and T.append([0, x - s, sg * J(vb, .26) * g * (1.0 if sg < 0 else .8)]); sg = -sg; j += 1
            T.append([0, x1 - s + .03, 0]); len(T) > 3 and P.append(T)
        # ④ 句の終わり
        z9 = float(np.clip(gn - .03, .04, .30))      # 次の音に、はみ出さない
        if tail and d >= .17:
            h = q.get("tail", "落"); u = min(1, d / .35)
            if h == "落": x = J(2.8) * A * u; a1 = min(.11, .42 * d); P.append([[1, -a1, 0], [1, -a1 * .45, -x * .22], [1, .02, -x], [1, max(.03, z9), -x * 1.25]])
            elif h == "抜": x = J(1.1) * A * u; P.append([[1, -min(.14, .4 * d), 0], [1, 0, -x * .7], [1, z9, -x * 1.6]])
            elif h == "上": x = J(1.9) * A * u; a1 = min(.17, .55 * d); P.append([[1, -a1, 0], [1, -a1 * .5, x * .35], [1, -.01, x], [1, z9, x * 1.05]])
        # 話すように: 1音の中で、ほんの少し下がっていく
        tk = q.get("talk", 0) * A
        if tk and .14 < d < .6 and not tail: P.append([[0, 0, tk * .4], [0, d * .5, 0], [1, 0, -tk * .6], [1, .02, 0]])
        P and O.append([b, dict(p=[[[a, round(x, 4), round(float(y), 3)] for a, x, y in ln] for ln in P], v=0 if own else 1, s=0)])
    return O
