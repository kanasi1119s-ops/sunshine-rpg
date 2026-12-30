# 大きな1ファイルのHTMLを Artifact に載せる（2026-10-16）

> **作曲ソフトは、2026-12-30 から別のやり方です。** 下の `split.py` は、BGMプレイヤー・SE ラボ・ドット絵エディタだけに使います。
>
> ```bash
> node tools/composer/build.mjs --web 出力/web                    # ページ版（index.html・app.js・worklet・sf/音源）
> node tools/composer/web-shrink.mjs 出力/web 出力/small   # 上限に入る大きさにする（はじめは12分くらい。2回目からは、変わった音源だけ）
> ```
>
> - 1つの Artifact は、ぜんぶで **256MiB まで**。1回に送れるのは 64MiB・256ファイルまで、1ファイル 32MiB まで。
> - 送る順番: 1回目は `replace`（index.html・app.js・worklet・はじめの音源）。2回目からは `patch` で残りの音源。
> - `index.html` と `app.js` は、いつも**いっしょに**入れかえる（音源の番号の表が `index.html` に入っている）。
> - ファイルは、本物の写しにする（ハードリンクは断られる）。
> - `replace` で消えたファイルを、すぐあとの `patch` で入れ直すと、「だれかが消した」と断られる（20こずつ）。`list_files` で、ほかの人が変えていないことを見てから、同じものをもう一度送ると通る。少しだけ変える時は、`replace` を使わず、変わったファイルだけを `patch` で送る。
> - 保存（WAV・MIDI・JSON）は、Artifact の「ダウンロード」の機能で動く。WAV・MIDI は zip に入る。

作曲ソフト（約300MB）・BGMプレイヤー（約21MB）は、音源を data:URL で1ファイルに埋め込んでいるので、そのままでは Artifact（ページ16MBまで・1ファイル15MBまで）に載らない。
`split.py` で、大きな埋め込み（約200KB以上）を `sf/NNN.wasm`（音源。Artifact が配れる形の拡張子にしている）・`sf/NNN.js`（ワークレット）に出し、14MB をこえるものは `sf/NNN.pK.wasm` に分ける。
ページの先頭に `shim.html` を入れ、`fetch`（分割したものをつなぐ）と `atob`（作曲ソフトが埋め込みを atob で取り出すところで、`sf/…` のファイルをその場で読む）を差しかえる。

```bash
node tools/composer/build.mjs 出力/full.html          # 作曲ソフト（と sfx-lab.html）
python3 tools/artifact-pack/split.py 出力/full.html 出力/site
node tools/bgm-player/build.mjs 出力/bgm.html
python3 tools/artifact-pack/split.py 出力/bgm.html 出力/bgm-site   # BGMプレイヤーは先頭に <meta charset="utf-8"> を足す
```

公開: 1回の publish は64MBまで（ページも毎回送る）なので、ファイルを45MBずつに分けて、同じ Artifact に何回かに分けて載せる。
- 作曲ソフト: https://claude.ai/artifact/NeHH2jVJnHYiaHM1bjjtZM
- BGMプレイヤー: https://claude.ai/artifact/ExgpkG5gvg9HXf7avEwtnL
- SE ラボ: https://claude.ai/artifact/8fpr6dSbPtfg3hXupXycsj
- ドット絵エディタ: https://claude.ai/artifact/Xo7VKZU9cHJk15BnvVmxdp

`split.py` で載せたページの中では、ファイルの保存（ダウンロード）と、AI への問い合わせは動かない。
