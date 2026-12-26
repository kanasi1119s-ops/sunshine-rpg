#!/usr/bin/env python3
"""もう出来ている曲を「プロ音源版」として別に混ぜるための準備: もとの曲のステムの表を写し、新しい音のある楽器だけを差しかえる（もとの曲のファイルには、さわらない）。
使い方: python3 tools/prosound/swap_stems.py <もとの曲 例 u17-52-loveall> <render_band.py の出力の置き場>
できる名前は <もとの曲>-pro。台本は _gen/<もとの曲>_pro.py を別に書く（見本: u17_52_loveall_pro.py）。
気をつけること（2026-12-27 に、ぜんぶ1回ずつ失敗した）:
- 効果音の道具（out/<曲>.fx.py）の中に、もとの曲の台本の名前が書いてある。直さないと、混ぜ方も EQ もギターも、もとの曲のものになる
- 伴奏だけの版で歌のかわりに鳴る音（<曲>-inst の neon-lead）も写す。忘れると、伴奏だけの版から旋律が消える
- ミックスのときの曲名（T=）を変える。同じ名前のままだと、もう送った mp3 を上書きする"""
import json, os, shutil, glob, sys
S = os.environ.get("STEMS", "/tmp/vp25/stems") + "/"; OUT = os.environ.get("SONGOUT", "/tmp/vp25/out") + "/"
N, NEW = sys.argv[1], sys.argv[2].rstrip("/") + "/"; M = N + "-pro"; R, R2, G2, I2 = f"{S}{N}-raw/", f"{S}{M}-raw/", f"{S}{M}-gtr/", f"{S}{M}-inst/"; use = []
for d in (R2, G2, I2): os.makedirs(d, exist_ok=True)
def ln(a, b):
    if os.path.lexists(b): os.remove(b)
    os.link(a, b)
j = json.load(open(f"{R}{N}.stems.json"))
for s in j["stems"]:
    k = s["key"]; f = f"{R2}{M}-stem-{k}.flac"; q = k.split("-")[0]; n = NEW + (k if os.path.exists(NEW + k + ".flac") else q) + ".flac"; ok = os.path.exists(n) and (q == k or q == "piano"); ln(n if ok else s["wav"], f); s["wav"] = f
    if ok: use.append(k)
f = f"{R2}{M}-stem-vocal.wav"; ln(j["vocal"]["wav"], f); j["vocal"]["wav"] = f; shutil.copy(j["vocal"]["song"], f"{R2}{M}.vocals.json"); j["vocal"]["song"] = f"{R2}{M}.vocals.json"
j["name"] = M; j["song"] = f"{OUT}{M}.json"; json.dump(j, open(f"{R2}{M}.stems.json", "w"), ensure_ascii=False, indent=1)
for f in glob.glob(f"{S}{N}-gtr/*.flac"):
    k = f.rsplit("-", 1)[1][:-5]; ok = os.path.exists(NEW + k + ".flac"); ln(NEW + k + ".flac" if ok else f, f"{G2}{M}-gtr-stem-{f.split('-stem-')[1]}")
    if ok: use.append(k)
for f in glob.glob(f"{S}{N}-inst/*neon-lead.flac"): ln(f, I2 + os.path.basename(f).replace(N, M))
for a in ("json", "json.flags", "json.secs", "fx.py", "roles.json"):
    if os.path.exists(f"{OUT}{N}.{a}"): shutil.copy(f"{OUT}{N}.{a}", f"{OUT}{M}.{a}")
p = f"{OUT}{M}.fx.py"
if os.path.exists(p): t = open(p).read(); open(p, "w").write(t.replace(N, M).replace(N.replace("-", "_"), M.replace("-", "_")))
print("差しかえた:", use)
