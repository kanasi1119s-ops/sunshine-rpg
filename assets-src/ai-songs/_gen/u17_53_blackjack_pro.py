"""ブラックジャック（プロ音源版。曲・歌・歌詞は u17_53_blackjack と同じ。ドラム・ベース・ピアノ・歪みのギター・アコギを tools/prosound で弾き直し、混ぜ方を決め直した）
音の作り直し: python3 tools/prosound/render_band.py <曲の JSON> <置き場> --gtr <ギターの JSON> --tones assets-src/ai-songs/_gen/u17_53_blackjack_pro.tones.json → tools/prosound/swap_stems.py → いつものミックス"""
import u17_53_blackjack as B, kenban_lib as K
cfg = dict(B.cfg, desc="仮（プロ音源版）" + B.cfg["desc"][1:], ride_more=dict(B.cfg["ride_more"]), final={k: dict(v) for k, v in B.cfg["final"].items()},
           MIX={"bass": {"全部": 13.3, "端の席": -1.0, "濡れた靴": -0.9, "わざと": -1.5, "ひとりなら一": -2.1},
                "pad-kfbShimmerPad-sky-pad": {"全部": 8.0, "端の席": 1.6, "もう一枚": 2.4, "止まる": 2.4, "濡れた靴": 1.1, "もう一枚2": 2.1, "わざと": 2.3, "もう一枚3": 1.6, "最後の銀貨": 3.8, "十八": 3.8, "ぼくの番": 1.0, "ひとりなら一": 4.3},
                "piano-piano-keys": {"全部": -3.3, "ひとりなら一": 1.0},
                "drums": {"全部": -6.0},
                "distGuitar-riffA": {"全部": -4.0, "ぼくの番": 0.5, "ひとりなら一": 0.5},
                "distGuitar-riffB": {"全部": -2.0, "十八": -0.4, "ぼくの番": 2.4, "ひとりなら一": 2.4},
                "distGuitar-gtrL": {"全部": -8.0, "端の席": -2.7, "もう一枚": -5.5, "濡れた靴": -3.6, "もう一枚2": -5.5, "わざと": -4.1, "もう一枚3": -5.7, "最後の銀貨": -5.7, "ぼくの番": -5.9, "ひとりなら一": -5.9},
                "distGuitar-gtrLc": {"全部": -2.8, "銀貨": -2.2, "十七": -2.2, "止まる": -2.1, "濡れた靴": -1.6, "もう一枚2": 0.5, "わざと": -0.4, "十八": -1.9},
                "distGuitar-gtrR": {"全部": -4.6, "銀貨": 1.4, "十七": 1.4, "端の席": -0.6, "止まる": 1.7, "濡れた靴": -1.0, "わざと": -1.5, "十八": 1.3},
                "guitar-aco": {"全部": 0.9},
                "guitar-cleanL": {"全部": 10.8, "銀貨": 0.9, "十七": 0.9, "端の席": 0.9, "もう一枚": 0.9, "止まる": 0.9},
                "guitar-cleanR": {"全部": 9.8, "銀貨": 0.9, "十七": 0.9, "端の席": 0.9, "もう一枚": 0.9, "止まる": 0.9},
                "guitar-answer": {"全部": 11.2, "銀貨": -0.5, "十七": -0.5, "端の席": -0.5, "もう一枚": -0.5, "止まる": -0.5},
                "distGuitar-lead": {"全部": -2.7, "わざと": -1.4, "ぼくの番": 3.1, "ひとりなら一": 3.1},
                "guitar-alone": {"全部": 23.7, "最後の銀貨": -10.9, "十八": -10.9, "ぼくの番": -10.9, "ひとりなら一": -13.8},
                "guitar-coin": {"全部": 10.5, "ひとりなら一": -1.0}}, EQ={"distGuitar-gtrL": [("hp", 100), ("hs", 4500, -2)], "distGuitar-gtrR": [("hp", 100), ("hs", 4500, -2)], "distGuitar-gtrLc": [("hp", 110)], "riffA": [("hp", 120)], "riffB": [("hp", 120)], "distGuitar-lead": [("hp", 150)], "sky-pad": [("hp", 200), ("lp", 3500)], "guitar-aco": [("hp", 120)], "guitar-alone": [("hp", 90)]}, extra={k: v.replace("u17-53-blackjack-gtr", "u17-53-blackjack-pro-gtr") for k, v in B.cfg["extra"].items()})
K.main(cfg, __name__)
