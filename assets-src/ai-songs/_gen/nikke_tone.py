# NIKKE のキャラクター曲で共通に使う音色（2026-12-13 人間「音色が同じようにキャラクター曲は作って欲しいな」）
# 見本は「眠れない辞書」（u15_02_0302a.py）の楽器と音作り:
#   主役のシンセ（modernLead）＋声のような丸いパルスの重ね（surgeFormantPulse）・左右のクリーンギター（crystal・コーラスなし）・
#   指弾きのベース・アコースティックピアノ（目立たない）・うしろの広がり（surgePadNeverending）・Naked Drums・部屋の響き
# 曲ごとに変えてよいのは、旋律・和音・リズム・その曲だけの FX と、音色の小さな調整（明るさ・響きの量）だけ。
from kp10_lib import rock_bass_spec

def setup(S):
    S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.1"

class Dual:
    """主役と、その重ねを同じ旋律で鳴らす"""
    def __init__(self, a, b): self.a, self.b = a, b; self.role = a.role
    def bar(self, b, s, *k, **kw): self.a.bar(b, s, *k, **kw); self.b.bar(b, s, *k, **kw)

def lead(S, lp=4800, bright=0.0, rev=0.24):
    """主役: modernLead（辞書と同じ fx）＋ surgeFormantPulse の重ね。bright は 1.4kHz を少しだけ上げ下げ（dB）"""
    a = S.track("主役（モダンな音）", "lead", patch="modernLead", volume=0.085, pan=0.0, reverb=rev,
                fx=[{"type": "filter", "kind": "lowpass", "freq": lp, "q": 0.6}, {"type": "eq", "low": 0, "mid": bright, "midHz": 1400, "high": 0},
                    {"type": "pingpong", "beats": 0.75, "mix": 0.14, "feedback": 0.25}])
    b = S.track("主役の重ね（声のような丸いパルス）", "lead", patch="surgeFormantPulse", volume=0.06, pan=0.0, reverb=rev - 0.04,
                fx=[{"type": "filter", "kind": "lowpass", "freq": lp - 300, "q": 0.6}, {"type": "eq", "low": -3, "mid": 1, "midHz": 1400, "high": -2}])
    return Dual(a, b)

def bass(S):
    return S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.15})

GT_SAMPLE = {1: "jpop-rock-drive", 3: "melodic-punk", 11: "electro-rock"}   # ギターの音の見本（tools/vt3/guitar_tone_gallery.py の番号）
# 見本の番号ごとの設定（guitarTone のもの＝録音のギター emily を通す。28〜＝作曲ソフトの内蔵アンプ＝録音のギターなし。曲の js の diGuitar は GT_DI[番号] のときだけ書く）
GT_SPEC = {**{k: {"guitarTone": v, "ampGate": 0.5} for k, v in GT_SAMPLE.items()}, 28: {"amp": "overdrive"}}
GT_DI = {1: True, 3: True, 11: True, 28: False}
def guitars(S, vol=0.075, sample=None, gainDb=-11, drive=None, fx=None):
    """sample=None: 辞書のクリーン（crystal）。sample=3/11: 見本の歪み（distGuitar・録音のギター emily を通す。曲の js に diGuitar="emily" を書くこと）"""
    if sample:
        T = lambda v, pn: {"volume": v * 0.8, "pan": pn, **GT_SPEC[sample], "chorus": 0, "humanPitch": 0, "noScoop": True, "gainDb": gainDb,
                             **({"ampDrive": drive} if drive is not None else {}), **({"fx": fx} if fx is not None else {})}   # fx を書くと見本の fx と入れかわる（見本の EQ も書くこと）
        # 見本の音は左右のダブル（double）を持つので、左右とも真ん中に置き、広がりはダブルにまかせる（左右に振ると 15 チャンネルをこえる）
        GL = [S.track(f"Lギター（見本{sample}）{i + 1}弦め", "distGuitar", **T(vol, 0.0)) for i in range(6)]
        GR = [S.track(f"Rギター（見本{sample}）{i + 1}弦め", "distGuitar", **T(vol, 0.0)) for i in range(6)]
        return GL, GR
    CSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.22, "humanPitch": 0, "sustain": 2.2, "release": 0.6,
                         "fx": [{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.7}]}
    GL = [S.track(f"Lギター（クリーン）{i + 1}弦め", "guitar", **CSP(vol, -0.55)) for i in range(6)]
    GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(vol, 0.55)) for i in range(6)]
    return GL, GR

def piano(S):
    KR = [S.track(f"ピアノ{i + 1}", "piano", volume=0.04, pan=0.0, reverb=0.35) for i in range(3)]
    KL = S.track("ピアノ（左手）", "piano", volume=0.04, pan=0.0, reverb=0.35)
    return KL, KR

def pad(S, lp=4200):
    return [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadNeverending", volume=0.012, pan=0.0, reverb=0.4,
                    fx=[{"type": "filter", "kind": "lowpass", "freq": lp, "q": 0.6}]) for i in range(3)]

# ===== 2026-12-14 人間「今後、参考の1から11を使う場合はギターサウンドにカッティング、チョーキング、スライドを入れたバージョンも作ってみて欲しい」 =====
#   見本の1〜11番のギターを使う曲は、TECH=1 で「テクニック版」も作る:
#   ・カッティング: サビの右のギターを16分で振り、左手を浮かせた「チャッ」（ブラッシング）を混ぜる（見本の2つめのような詰めすぎた刻みにしない＝間をあける）
#   ・チョーキング: 句の終わりの小節に、リードギターがのばす音を全音ゆっくり上げて、上げたまま止める（すぐ戻さない。人間「上がって落ちる感じは気になる」）
#   ・スライド: 和音の音へ下から2〜3半音すべりこむ。ビブラートは使わない（人間「ゴムが伸びている音」は嫌い）。高い所は少し低め（〜E5）
CUT = ("D-x-X--uD-x-X--u", "D-xuX-xuD-x-X-Du")
def tech_lead(S, sample, gainDb=-9, drive=None, fx=None, vol=0.085, pan=0.0):   # 真ん中（左右のギターと同じ置き方にして、15 チャンネルをこえないように）
    return S.track(f"リードギター（見本{sample}・チョーキングとスライド）", "distGuitar", volume=vol, pan=pan, **GT_SPEC[sample], chorus=0, humanPitch=0,
                   noScoop=True, gainDb=gainDb, **({"ampDrive": drive} if drive is not None else {}), **({"fx": fx} if fx is not None else {}))
def lick(S, b, scale_pcs, k, voice_fn, nm_fn, lo=62, hi=76):
    """1小節のリードギターのフレーズ（スライドで入り、のばす音をチョーキングで上げたまま止める）。k で形を変える"""
    ct = sorted({lo + ((x - lo) % 12) for x in voice_fn(S.chords[b], 60, 4)} | {lo + 12 + ((x - lo) % 12) for x in voice_fn(S.chords[b], 60, 4)})
    ct = [x for x in ct if lo <= x <= hi - 0] or [lo + 7]
    def bendable(c): return (c - 2) % 12 in scale_pcs
    tops = [c for c in ct if bendable(c)] or ct
    c2 = tops[min(len(tops) - 1, (k * 2 + 1) % len(tops))]; c1 = ct[max(0, ct.index(min(ct, key=lambda x: abs(x - (c2 - 4)))))]
    s0 = c1 - 2 if (c1 - 2) % 12 in scale_pcs else c1 - 3; N_ = nm_fn
    forms = [f"R:1 {N_(s0)}:0.5>{N_(c1)} {N_(c1)}:0.5 {N_(c2 - 2)}:2^^@0.6",
             f"R:2 {N_(c1)}:0.25 {N_(c1)}:0.25 {N_(c2 - 2)}:1.5^^@0.5",
             f"R:1.5 {N_(s0)}:0.5>{N_(c1)} {N_(c2 - 2)}:1^^@0.5 {N_(c1)}:1",
             f"R:2.5 {N_(c2 - 2)}:1.5^^@0.4"]
    return forms[k % len(forms)]
