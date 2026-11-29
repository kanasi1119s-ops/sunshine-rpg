import numpy as np, cv2, json, math, sys
from PIL import Image, ImageDraw
src='assets-src/loop-video/aishiteru-bed/source.jpg'
im=np.array(Image.open(src).convert('RGB'))
H,W,_=im.shape
# 1) 色を減らす（k-means 120色）
K=120
Z=im.reshape(-1,3).astype(np.float32)
cv2.setRNGSeed(7)
_,lab,cen=cv2.kmeans(Z,K,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,40,0.2),4,cv2.KMEANS_PP_CENTERS)
P=np.clip(np.round(cen),0,255).astype(np.uint8)
Q=lab.reshape(H,W)
def nearest(rgb):
    d=((P[None,None,:,:].astype(int)-rgb[:,:,None,:].astype(int))**2).sum(-1)
    return d.argmin(-1)
def poly(pts):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(pts,fill=1); return np.array(m).astype(bool)
yy,xx=np.mgrid[0:H,0:W]

yy,xx=np.mgrid[0:H,0:W]
imf=im.astype(float); L=imf.sum(-1)
rng=np.random.default_rng(11)
N=48
# ---- 壁の電球（ストリングライト）: 明るい点を見つける ----
def peaks(region, thr, rad):
    x0,y0,x1,y1=region
    sub=L[y0:y1,x0:x1]
    mx=cv2.dilate(sub.astype(np.float32),np.ones((2*rad+1,2*rad+1),np.uint8))
    ys,xs=np.nonzero((sub>=mx)&(sub>thr))
    return [(x+x0,y+y0) for y,x in zip(ys,xs)]
bulbs=peaks((214,130,286,248),520,3)
# ---- 窓の外: 星と、ビルの窓の明かり ----
loc=cv2.medianBlur(im,7).astype(float).sum(-1)
win=(xx>=37)&(xx<=160)&(yy>=150)&(yy<=258)
spark=win&(L-loc>45)
ys,xs=np.nonzero(spark)
n,lab=cv2.connectedComponents(spark.astype(np.uint8),connectivity=8)
groups=[g for g in (np.argwhere(lab==i) for i in range(1,n)) if len(g)<=6 and np.ptp(g[:,0])<=1 and np.ptp(g[:,1])<=3]
print('電球',len(bulbs),'窓の外の明かり',len(groups))
bulb_ph=rng.uniform(0,2*np.pi,len(bulbs)); bulb_m=rng.choice([1,2],len(bulbs))
g_ph=rng.uniform(0,2*np.pi,len(groups)); g_m=rng.choice([1,2,3],len(groups))
g_kind=rng.uniform(0,1,len(groups))
def frame_rgb(f):
    out=P[Q].astype(float)
    t=2*np.pi*f/N
    # 電球: ふわっと明るく・暗く（まわりの光も少し）
    glow=np.array([255,175,200],float)
    for (bx,by),ph,m in zip(bulbs,bulb_ph,bulb_m):
        a=0.5+0.5*math.sin(m*t+ph)          # 0〜1
        k=(a-0.4)*1.0                       # -0.4〜+0.5
        for y in range(by-4,by+5):
            for x in range(bx-4,bx+5):
                if not(0<=x<W and 0<=y<H): continue
                r=math.hypot(x-bx,y-by)
                w=max(0,1-r/4.5)
                if w<=0: continue
                if k>=0: out[y,x]=out[y,x]+(glow-out[y,x])*k*w*0.55
                else: out[y,x]=out[y,x]*(1+k*w*0.45)
    # 窓の外: ゆっくり またたく
    for g,ph,m,kd in zip(groups,g_ph,g_m,g_kind):
        a=0.5+0.5*math.sin(m*t+ph)
        if kd<0.55:   # きらっと光る
            k=max(0,a-0.6)/0.4
            for y,x in g: out[y,x]=out[y,x]+(np.array([255,235,240])-out[y,x])*k*0.8
        else:         # ふっと暗くなる
            k=max(0,0.35-a)/0.35
            for y,x in g: out[y,x]=out[y,x]*(1-0.55*k)+loc[y,x]/3*0.55*k*0
    return out
# 3) まばたき: 上まぶた（まつ毛の列）が、元の形のまま下へ降りてきて、上は肌（まぶた）でおおう
tot=im.astype(int).sum(-1)
def pal_near(rgb): return int(((P.astype(int)-np.array(rgb))**2).sum(1).argmin())
EYES=[dict(x0=107,x1=115,y0=282,ybot=287,cheek=289,outer=107,skinx=117),
      dict(x0=125,x1=137,y0=279,ybot=286,cheek=288,outer=137,skinx=122)]
def eyes(k):
    d={}
    if k<=0: return d
    for e in EYES:
        for x in range(e['x0'],e['x1']+1):
            col=[y for y in range(e['y0'],e['ybot']+1) if tot[y,x]<260]
            if not col: continue
            yt=col[0]
            th=1+(yt+1<=e['ybot'] and tot[yt+1,x]<200)      # まつ毛の太さ（1〜2ドット）
            lash=[Q[yt+i,x] for i in range(th)]
            ybot=e['ybot']
            yl=int(round(yt+k*(ybot-th+1-yt)))
            up=P[Q[yt-1,x]].astype(float); dn=P[Q[ybot+1,x]].astype(float)
            if up.sum()<380: up=BASE*0.97
            if dn.sum()<330: dn=BASE
            skin_at=lambda y,up=up,dn=dn,yt=yt,ybot=ybot: (up+(dn-up)*min(1,max(0,(y-yt+1)/(ybot-yt+2))))*0.98
            for y in range(yt,yl): d[(y,x)]=pal_near(skin_at(y)*0.98)
            for i,v in enumerate(lash):
                if yl+i<=ybot+1: d[(yl+i,x)]=v
            if k>=0.99:
                # 閉じた目: まつ毛の下は肌、上に うすい二重の線（まぶたのふくらみ）
                for y in range(yl+len(lash),ybot+1): d[(y,x)]=pal_near(skin_at(y))
                if yl-1>=yt and e['x0']<x<e['x1']: d[(yl-1,x)]=pal_near(skin_at(yl-1)*0.92)  # まぶたの下の かげ
        if k>=0.99:
            # 目じりのまつ毛を1ドット下へ（閉じた目らしく）
            ox=e['outer']; dx=-1 if ox==e['x0'] else 1
            d[(e['ybot']+1,ox+dx)]=lash_c
    return d
lash_c=pal_near((28,10,26))
_r=im[282:288,116:122].reshape(-1,3).astype(float)
_ok=(_r[:,0]-_r[:,2]>40)&(_r.sum(1)>380)
BASE=np.median(_r[_ok],0)

lv_tab={33:0.35,34:0.7,35:1.0,36:1.0,37:0.6,38:0.25}
rgbs=[]
for f in range(N):
    o=frame_rgb(f)
    lv=lv_tab.get(f,0)
    for (y,x),v in eyes(lv).items(): o[y,x]=P[v]
    rgbs.append(np.clip(np.round(o),0,255).astype(np.uint8))
# 新しく出てきた色を、色の数を足して表す（全部で254色まで）
base=P[Q]
new=np.concatenate([r[(r!=base).any(-1)] for r in rgbs]).astype(np.float32)
uniq=np.unique(new,axis=0)
extra=min(108,len(uniq))
if len(uniq)>extra:
    _,_,cen2=cv2.kmeans(uniq,extra,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,30,0.5),3,cv2.KMEANS_PP_CENTERS)
    cen2=np.clip(np.round(cen2),0,255).astype(np.uint8)
else: cen2=uniq.astype(np.uint8)
P2=np.concatenate([P,cen2])
frames=[]; outs=[]
for r in rgbs:
    top=np.full((H,W),-1,int)
    m=(r!=base).any(-1)
    ys,xs=np.nonzero(m)
    c=r[m].astype(int)
    idx=((P2[None].astype(int)-c[:,None])**2).sum(-1).argmin(1)
    top[ys,xs]=idx
    same=idx==Q[ys,xs]; top[ys[same],xs[same]]=-1
    frames.append(top)
    o=P2[Q].copy(); mm=top>=0; o[mm]=P2[top[mm]]; outs.append(o)
json.dump({'palette':['#%02x%02x%02x'%tuple(c) for c in P2],'bg':Q.tolist(),'frames':[t.tolist() for t in frames],'dur':100,'names':['動かない所','光とまばたき']},open('/tmp/lp/g2/anim.json','w'))
for i,o in enumerate(outs): Image.fromarray(o).save(f'/tmp/lp/g2/f{i:02d}.png')
print('色',len(P2))
