#!/usr/bin/env python3
"""SPS PLAYER（iPhone でオフライン再生できる曲プレイヤー）を組み立てる（2026-12-21）。
  python3 apps/sunshine-player/tools/build.py
  → apps/sunshine-player/dist/ に index.html・manifest.webmanifest・sw.js・アイコン
  src/body.html が本体（見た目と動き）。ここでは、ホーム画面に追加したときの設定と、電波なしで開くための sw.js を足す。"""
import os, json, math
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); DIST = os.path.join(ROOT, "dist"); os.makedirs(DIST, exist_ok=True)
VER = "sps-v1"
body = open(os.path.join(ROOT, "src", "body.html"), encoding="utf-8").read()
head = """<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="SPS Player">
<meta name="theme-color" content="#05060d"><link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="icon" href="icon-192.png">
<style>:root{padding-top:0;padding-bottom:0}body{margin:0}[hidden]{display:none!important}img{max-width:100%}</style>
"""
open(os.path.join(DIST, "index.html"), "w", encoding="utf-8").write(head + body.replace("<canvas id=\"bgfx\">", "</head><body><canvas id=\"bgfx\">", 1) + "\n</body></html>\n")
json.dump({"name": "SPS Player", "short_name": "SPS Player", "start_url": "./", "scope": "./", "display": "standalone", "orientation": "portrait",
           "background_color": "#05060d", "theme_color": "#05060d", "lang": "ja",
           "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
          open(os.path.join(DIST, "manifest.webmanifest"), "w"), ensure_ascii=False, indent=1)
sw = """// SPS PLAYER の service worker: 画面のファイルをしまって、電波がなくても開けるようにする（曲は IndexedDB にある）
const V="%s",SHELL=["./","index.html","manifest.webmanifest","icon-192.png","icon-512.png","apple-touch-icon.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V&&k!==V+"-font").map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(e.request.method!=="GET")return;
  if(/fonts\\.(googleapis|gstatic)\\.com$/.test(u.host)){e.respondWith(caches.open(V+"-font").then(c=>c.match(e.request).then(hit=>{const net=fetch(e.request).then(r=>{c.put(e.request,r.clone());return r}).catch(()=>hit);return hit||net})));return}
  if(u.origin!==location.origin)return;
  if(e.request.mode==="navigate"){e.respondWith(fetch(e.request).then(r=>{caches.open(V).then(c=>c.put("index.html",r.clone()));return r}).catch(()=>caches.match("index.html")));return}
  e.respondWith(caches.match(e.request).then(hit=>hit||fetch(e.request)));
});
""" % VER
open(os.path.join(DIST, "sw.js"), "w").write(sw)
def icon(sz):
    S = sz * 4; im = Image.new("RGB", (S, S), (5, 6, 13)); d = ImageDraw.Draw(im); c = S / 2
    for i in range(0, S, 12): d.line([(0, i), (S, i)], fill=(10, 12, 26))
    glow = Image.new("RGB", (S, S), (0, 0, 0)); g = ImageDraw.Draw(glow)
    for i in range(48):
        a = i / 48 * 2 * math.pi - math.pi / 2; L = S * (0.07 + 0.09 * (0.5 + 0.5 * math.sin(i * 1.7) * math.sin(i * 0.6)))
        r0 = S * 0.27; col = (63, 247, 255) if i % 2 else (255, 63, 210)
        g.line([(c + math.cos(a) * r0, c + math.sin(a) * r0), (c + math.cos(a) * (r0 + L), c + math.sin(a) * (r0 + L))], fill=col, width=int(S * 0.018))
    g.ellipse([c - S * .42, c - S * .42, c + S * .42, c + S * .42], outline=(255, 63, 210), width=int(S * .02))
    tri = [(c - S * .07, c - S * .11), (c - S * .07, c + S * .11), (c + S * .12, c)]; g.polygon(tri, fill=(63, 247, 255))
    im = Image.composite(im, im, Image.new("L", (S, S), 255)); blur = glow.filter(ImageFilter.GaussianBlur(S * .02))
    from PIL import ImageChops
    im = ImageChops.add(ImageChops.add(im, blur), glow)
    return im.resize((sz, sz), Image.LANCZOS)
icon(192).save(os.path.join(DIST, "icon-192.png")); icon(512).save(os.path.join(DIST, "icon-512.png")); icon(180).save(os.path.join(DIST, "apple-touch-icon.png"))
print("○ できた:", DIST, sorted(os.listdir(DIST)))
