#!/usr/bin/env python3
# 曲の JSON に音がある小節で、ステムが鳴っていない所を探す（音が書き出しで落ちていないかの確かめ。2026-12-17）
# 使い方: python3 stem_vs_notes.py <曲.json> <ステムのフォルダ> <bpm>
import json, numpy as np, soundfile as sf, re, sys, glob, os
j=json.load(open(sys.argv[1])); d=sys.argv[2]; bar=240/float(sys.argv[3])
groups={}
for p in j['parts']:
    k=p['instrument']+('-'+p['patch'] if p.get('patch') else ''); t=0; ok=True
    for tk in p['notes'].split():
        m=re.match(r"[^:]+:(\d+(?:\.\d+)?)(?![\d.])",tk)
        if not m: ok=False; break
        L=float(m.group(1))
        if not tk.startswith("R") and L>=0.2: groups.setdefault(k,set()).add(int((t+1e-6)//4))
        t+=L
files={os.path.basename(f).split('-stem-')[1].rsplit('.',1)[0]:f for f in glob.glob(d+'/*-stem-*.*')}
bad=0
for k,bars in sorted(groups.items()):
    f=files.get(k)
    if not f: continue
    x,sr=sf.read(f,always_2d=True); miss=[]
    for b in sorted(bars):
        s=x[int(b*bar*sr):int((b+1.25)*bar*sr)]
        if len(s)==0 or np.abs(s).max()<1e-4: miss.append(b)
    bad+=len(miss); print(f"{k:26s} 音のある小節 {len(bars):3d} / 鳴っていない小節 {miss}")
print("鳴っていない小節の合計", bad)
