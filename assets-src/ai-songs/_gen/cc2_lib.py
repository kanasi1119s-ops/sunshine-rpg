# キュートコア × Kawaii future bass の10曲（CC03〜CC12 の作り直し・2026-12-02）で使う「音を書く道具」だけ。
#   人間「キュートコアっぽさまったくないね。kawaiifutureベースでキュートコア一から作り直して」
#   曲の中身（形・和音・旋律・刻み・音色・どの道具を使うか）は曲ごとの台本に書く。全曲に同じ処理を入れない。
# 調べたこと（docs/sound/kawaii-future-bass-100.md と、2026-12-02 に調べたキュートコア／ハイパーポップ）:
#   明るいスーパーソウ・甘い旋律・グリッチの打楽器・声を高くした切り貼り（同じ音節を不安定にくり返す）・テープストップ・きらめき。
#   KFB 側: キックで凹む和音（ポンプ）・半分の速さ・3・3・2 で刻む和音・ピロピロのプラック・かわいい効果音。
import copy, json
from kp10_lib import *
from vp25_lib import midi
from vocalo_lib import wide9, glitch, tape_stop, stutter_chop

TEMPLATE_VOCAL = "/mnt/user-data/outputs/vbq/kfb-01-atari-v9vo.json"          # 声の設定の土台（音は使わない。設定だけ写す）


def pump_chords(S, tracks, b, pat, lo=60):
    """KFB の和音（wide9 の積み方）を、トラックの数の声に分けて pat（16マス）で鳴らす"""
    v = wide9(S.chords[b].split("|")[0], lo, len(tracks))
    for j, t in enumerate(tracks): t.bar(b, grid(pat, lambda i, j=j: v[j % len(v)]))


def pirorin(track, S, b, lo=72, hi=96, start=0, n=8, at=0.0, k=0):
    """ピロピロピロピーン: 和音の音を16分で n 個かけ上がり、最後の音をのばす（こだまはパートの fx で）"""
    pcs = {x % 12 for x in voice(S.chords[b], 60, 4)}; ts = [m for m in range(lo, hi + 1) if m % 12 in pcs]
    st = min(k % 3, max(0, len(ts) - n)); seq = ts[st:st + n]; out = []
    if at: out.append(f"R:{at:g}")
    out += [f"{N(m)}:0.25" for m in seq[:-1]]; rest = 4 - at - 0.25 * (len(seq) - 1)
    out.append(f"{N(seq[-1])}:{rest:g}")
    track.bar(b, " ".join(out))


def glitch_bar(track, pitch, b, beats=4, shape=(4, 8, 16)): track.bar(b, glitch(pitch, beats, shape))


def stop_bar(track, pitch, b, lead=2.0, beats=2.0, down=12):
    """テープストップ: lead 拍は休み、そのあと beats 拍で down 半音落ちる"""
    track.bar(b, (f"R:{lead:g} " if lead else "") + tape_stop(pitch, beats, down) + (f" R:{4 - lead - beats:g}" if 4 - lead - beats > 1e-6 else ""))


def chop_voice(path, S, bars, voice="cute", vol=0.32, pan=0.18, tweak=None, shift=0):
    """テトの声のチョップだけを、この曲の歌（vocals）として入れる（インストの曲用。歌詞の意味はない）。
    bars: {小節: "E5:0.25:ぷ R:0.25 ..."}。声は1曲1種類（人間「1曲は1種類の声で通す」）"""
    from vt3x_lib import TETO_VOICES, load, save, chops
    js = load(path)
    if not js.get("vocals"):
        tv = json.load(open(TEMPLATE_VOCAL))["vocals"][0]; base = copy.deepcopy(tv)
        for k in ("vibratoMap", "dynamics"): base[k] = []
        base["notes"] = " ".join(["R:4"] * S.nb); js["vocals"] = [base]; save(path, js); made = True
    else: made = False
    chops(path, S, bars, vol=vol, pan=pan, shift=shift)
    js = load(path)
    if made: js["vocals"] = js["vocals"][1:]
    v = js["vocals"][-1]; v.update(copy.deepcopy(TETO_VOICES[voice])); v.update(tweak or {})
    v.update({"volume": vol, "pan": pan, "vibrato": 0, "vibratoMap": [], "dynamics": [], "breaths": 0.0, "auto": 0, "scoop": 0, "debreath": 0.5, "softCons": 0.0})
    save(path, js)


# KFB のドラム（16マス）。半分の速さが土台。場面の終わりはブレイクコアの細かい崩し
def kfb_half(D, b, k=0, cr=False, roll=False, ghost=True):
    K = ("x.........x.....", "x.....x...x.....", "x.........x..x..", "x..x......x.....")[k % 4]
    Sn = "........X......." if not ghost else ("........X.....o.", "........X..o....", "....o...X.......", "........X...o..o")[k % 4]
    H = ("x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.x.", "x...x.x.x...x.x.", "x.x.x.x.x.xxx.x.")[k % 4]
    if roll: H = H[:12] + "xxxx"
    put_bar(D, b, {"k": K, "s": Sn, "h": H, "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def break_crumble(D, b, k=0):
    """場面の終わりの1小節: 後ろ半分をブレイクコアの細かい刻みで崩す（スネアの連打・キックのつまずき）"""
    D.K[b] = D.K[b][:8] + ("x..x..x.", "x.x...xx", "xx..x.x.")[k % 3]
    D.S[b] = D.S[b][:8] + ("oXoXXoXX", "XXoXoXXX", "XoXXXXoX")[k % 3]
    D.H[b] = D.H[b][:8] + "........"
def four_kfb(D, b, cr=False): put_bar(D, b, {"k": "x...x...x...x...", "s": "....X.......X...", "h": "..x...x...x...x.", "t": "." * 16, "c": ("c" if cr else ".") + "." * 15})
def snare_build(D, b, step):
    """立ち上げ: スネアを 4分 → 8分 → 16分 → 最後の1拍を空ける（KFB の使い方 83）"""
    s = ("x...x...x...x...", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxxxxxx", "xxxxxxxxxxxx....")[min(3, step)]
    D.set(b, "x...x...x...x..." if step < 3 else "x...x...x.......", s, "." * 16)

FXK.update({"kyu": "E4", "pyon": "F4", "laser": "A5", "awa": "C4", "up": "F#4"})            # かわいい効果音（kawaiiFx の鍵盤）の名前を足す
