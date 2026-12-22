/**
 * 地図ごとに分けた「描いた絵のおぼえ」（キャッシュ）。
 *
 * となりのマスを見て描く絵（木の壁と芝のさかい・山のつながりなど）は、同じ座標でも、地図がちがえば絵がちがう。
 * 以前は、おぼえの名前を「地図の広さ＋座標」で付けていたので、広さが同じ地図（灯里の森1と森2、町どうし）で名前がぶつかり、
 * 先に見た地図の絵が、あとの地図に出てしまった（2026-12-23、人間の報告「最初の森の2マップ目直ってなかった」。
 * 森1を歩いてから森2に入ると、森1の壁の絵が森2に描かれ、見えている壁と通れる所が合わなかった）。
 *
 * ここでは、地図のデータ（`TileMapData` の入れもの）そのものを目印にして、地図ごとに別のおぼえを渡す。
 * 持っておくのは、新しく使った順に limit 個の地図ぶんだけ（古い地図のおぼえは捨てる。もどってきたら、描き直すだけ）。
 */
export function perMapCache<V>(limit = 3): (owner: object) => Map<string, V> {
  const caches = new Map<object, Map<string, V>>();
  // 1コマの間に、同じ地図で何千回も呼ばれる（マスごと）。直前と同じ地図なら、すぐ返す
  let lastOwner: object | null = null;
  let lastCache: Map<string, V> | null = null;
  return (owner) => {
    if (owner === lastOwner && lastCache) return lastCache;
    let cache = caches.get(owner);
    if (cache) {
      // 使った順にならべ直す（Map は、入れた順をおぼえている）
      caches.delete(owner);
      caches.set(owner, cache);
    } else {
      cache = new Map<string, V>();
      caches.set(owner, cache);
      while (caches.size > Math.max(1, limit)) {
        const oldest = caches.keys().next().value;
        if (oldest === undefined) break;
        caches.delete(oldest);
      }
    }
    lastOwner = owner;
    lastCache = cache;
    return cache;
  };
}
