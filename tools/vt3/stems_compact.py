# 2026-12-01 ディスクの空きが少ないので、ステムを小さくする。
#   歌のある曲: 伴奏を1本（backing）にまとめ、歌（vocal）と2本だけ FLAC で残す（歌の大きさの直しはできる。楽器ごとの直しは書き出し直し）
#   歌のない曲: 楽器ごとのステムを FLAC にする（大きさは半分ほど）
import sys, json, os, soundfile as sf, numpy as np
man_f = sys.argv[1]; man = json.load(open(man_f)); d = os.path.dirname(man_f)
# 2026-12-14 人間「ミックスダウンしてる？」「曲作りする時必ずやってくださいね」: 伴奏を1本にまとめる前に、パートごとのミックスダウンが済んでいるかを確かめる
#   （まとめたあとでは、楽器ごとに測れない）。記録（outputs/vt3/mixdown/<名前>.txt）がステムより古い・無いときは、まとめずに止める
rec = f"/mnt/user-data/outputs/vt3/mixdown/{man['name']}.txt"
if man.get("vocal") and len(man["stems"]) > 1 and os.environ.get("NO_MIXDOWN_OK") != "1":
    if not os.path.exists(rec) or os.path.getmtime(rec) < os.path.getmtime(man_f):
        sys.exit(f"× まだミックスダウンをしていません。先に tools/vt3/mixdown.py {man_f} --apply ... を行ってから、ステムをまとめてください")
if man.get("vocal"):
    acc = None
    for s in man["stems"]:
        x, sr = sf.read(s["wav"], dtype="float32", always_2d=True)
        acc = x if acc is None else acc[:len(x)] + x[:len(acc)] if len(x) != len(acc) else acc + x
        os.remove(s["wav"])
    bf = os.path.join(d, man["name"] + "-stem-backing.flac"); sf.write(bf, acc, sr, subtype="PCM_24")
    man["stems"] = [{"key": "backing", "names": ["伴奏（全部の楽器）"], "wav": bf}]
    v, sr = sf.read(man["vocal"]["wav"], dtype="float32", always_2d=True); os.remove(man["vocal"]["wav"])
    vf = man["vocal"]["wav"].replace(".wav", ".flac"); sf.write(vf, np.clip(v, -1, 1), sr, subtype="PCM_24"); man["vocal"]["wav"] = vf
else:
    for s in man["stems"]:
        x, sr = sf.read(s["wav"], dtype="float32", always_2d=True); os.remove(s["wav"])
        s["wav"] = s["wav"].replace(".wav", ".flac"); sf.write(s["wav"], np.clip(x, -1, 1), sr, subtype="PCM_24")
if os.path.exists(man.get("mix", "")): os.remove(man["mix"])
json.dump(man, open(man_f, "w"), ensure_ascii=False, indent=1)
print("ステムを小さくした:", man_f, sum(os.path.getsize(s["wav"]) for s in man["stems"]) // 1000000, "MB")
