# UG 曲の書き出しの手順書き（2026-11-29）
作業場所が新しくなると `/tmp/vp25/tools/` が消えるので、ここに写しを置く。使う前に `mkdir -p /tmp/vp25/tools /tmp/vp25/cl /tmp/vp25/out /tmp/vp25/raw && cp tools/vt3/pipeline/*.sh tools/vt3/pipeline/*.py /tmp/vp25/tools/`。
- テトの音源は `/home/claude/voicebanks/teto/`（公式 https://kasaneteto.jp/utau/ の3つの zip。**リポジトリに入れない**）。
- 点数の道具は `pip install audiobox_aesthetics librosa pyworld`、中身は最初の採点で `HF_HOME=/tmp/hf` に入る。WAV の書き出しは `npm install`（Playwright）。
- `v3_render.sh <JSON名> <曲名>` … 書き出し → 仕上げ（v3_finish.sh）→ mp3。`v3_both.sh` … 歌入りと BGM を続けて。`v3_check.py` … 場面ごとの大きさと雑音。
