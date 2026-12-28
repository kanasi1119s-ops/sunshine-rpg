#!/usr/bin/env python3
"""今の音（2026-12-29）: 「もうちょい現代的な音楽にならない？」を受けて足した、今のダンス曲の太鼓・低音・効果音。見本帳の番号は、まだ付けていない。
使い方: 台本で `import modern` と書くと、s.use("kg", "garage2") のように、名前で使える
  太鼓 garage2（2ステップ）・club（ジャージークラブ、速いダンス曲）  低音 warp（口をあけるようにうねる）・donk（短くはじける）  効果音 shutter（カメラのシャッター。fo=dict(seed=1) を付けて使う）
  曲の全体を切って編集する道具は songrun.py の EDIT（くり返す・止まる・こもる・切る・半分の速さ）"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import patches
D, B, F = "ドラム", "ベース", "効果音"
if not any(p["id"] == "garage2" for p in patches.P):
    patches.add(D, "garage2", "今のガラージ", "短くて芯のあるキックと、かわいたスネア。はねる16分の、細かいハット", "ekit", src="計算の音・SM Drums・MuldjordKit")
    patches.add(D, "club", "今のクラブ", "歪ませた長めのキックと、ひびきを短く切ったスネア。速くてはずむ曲に", "ekit", src="計算の音・MuldjordKit・DRSKit")
    patches.add(B, "warp", "うねる低音", "口をあけるように明るくなって、すぐ閉じる。はじめに少し上から落ちる", "bass", src="計算の音")
    patches.add(B, "donk", "はじける低音", "木をたたいたように、短くはじける", "bass", src="計算の音")
    patches.add(F, "shutter", "カメラのシャッター", "カシャ、という音。リズムも刻める", "foley", src="計算の音")
    patches.add(F, "firework", "花火", "ドーンと、パラパラ。上がっていく音は、ない", "foley", src="計算の音")
    patches.add(F, "crowd", "人ごみ", "ざわざわ。歌声を、こまかく切って重ねた", "foley", src="計算の音")
