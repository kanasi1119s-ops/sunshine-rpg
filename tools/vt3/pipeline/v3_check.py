"""書き出した曲の場面ごとの大きさ（LUFS）と雑音の点検。使い方: python3 v3_check.py <名前（ug-07-yuki）> <版（v3）> "<曲名>"
2026-11-29: 作業場所が新しくなって /tmp の手順書きが消えたので作り直してリポジトリに入れた"""
import sys, json, subprocess, re, os
slug, ver, name = sys.argv[1:4]; Q = "/mnt/user-data/outputs/vbq"; A = "/mnt/user-data/outputs/vt3/all"
for tag, j, f in (("歌", f"{slug}-{ver}vo", f"{name}（歌：重音テト・仮）{ver}.mp3"), ("BGM", f"{slug}-{ver}", f"{name}（BGM・仮）{ver}.mp3")):
    mp = os.path.join(A, f)
    if not os.path.exists(mp): print(tag, "なし"); continue
    secs = json.load(open(f"{Q}/{j}.json.secs")); out = []
    for a, b in zip(secs, secs[1:]):
        if b["t"] - a["t"] < 2: continue
        r = subprocess.run(["ffmpeg", "-nostdin", "-ss", str(a["t"]), "-to", str(b["t"]), "-i", mp, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        out.append(f"{a['name']}{re.findall(r'I:\s+(-?[0-9.]+) LUFS', r)[-1]}")
    print(tag, "場面の大きさ:", " ".join(out))
    w = f"/tmp/chk-{j}.wav"; subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", mp, w])
    r = subprocess.run(["python3", "tools/audio-check/noise_scan.py", w], capture_output=True, text=True).stdout.strip().splitlines()
    print("   雑音:", r[0] if r else "（点検できず）"); os.remove(w)
