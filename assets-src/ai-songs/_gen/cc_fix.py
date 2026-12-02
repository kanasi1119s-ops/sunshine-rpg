# 3連（0.333333）を並べた小節の端数で、書き出しに「R:0」（長さ0の休み）ができてしまうのを消す（2026-12-02 CC03・04・06・08 の書き出しで「拍が読めません」）
import json, re, sys
def fix(path):
    js = json.load(open(path)); n = 0
    for p in js["parts"]:
        if p["notes"].startswith("g:"): continue
        new = re.sub(r'(?:(?<=\s)|^)R:0(?=\s|$)\s?', "", p["notes"]).strip(); n += p["notes"] != new; p["notes"] = new
    json.dump(js, open(path, "w"), ensure_ascii=False); return n
if __name__ == "__main__": print(fix(sys.argv[1]))
