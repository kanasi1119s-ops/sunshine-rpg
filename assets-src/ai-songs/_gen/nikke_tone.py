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

GT_SAMPLE = {3: "melodic-punk", 11: "electro-rock"}   # ギターの音の見本（tools/vt3/guitar_tone_gallery.py の番号）
def guitars(S, vol=0.075, sample=None, gainDb=-11, drive=None, fx=None):
    """sample=None: 辞書のクリーン（crystal）。sample=3/11: 見本の歪み（distGuitar・録音のギター emily を通す。曲の js に diGuitar="emily" を書くこと）"""
    if sample:
        T = lambda v, pn: {"volume": v * 0.8, "pan": pn, "guitarTone": GT_SAMPLE[sample], "ampGate": 0.5, "chorus": 0, "humanPitch": 0, "noScoop": True, "gainDb": gainDb,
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
