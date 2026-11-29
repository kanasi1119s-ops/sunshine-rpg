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
# 2) 脚の切り出し（前の脚A・うしろの脚B）。ひざより上だけ動かす
imi=im.astype(int); tot=imi.sum(-1)
skin=(imi[:,:,0]>130)&(imi[:,:,0]-imi[:,:,2]>15)
A=np.zeros((H,W),bool)
rngA={281:(242,249),282:(242,251),283:(241,254),284:(240,255),285:(240,255),286:(240,255),287:(240,253),288:(240,250)}
for y in range(289,295): rngA[y]=(240,250)
for y in range(295,304): rngA[y]=(241,250)
for y in range(304,311): rngA[y]=(241,251)
for y in range(311,323): rngA[y]=(241,252)
for y,(x0,x1) in rngA.items(): A[y,x0:x1+1]=True
# うしろの脚B: 肌の色のつながり（Aの外・右上）＋そのまわり1ドットの縁
cand=skin&~A&(xx>=250)&(yy<=310)&(yy>=276)
n,lb=cv2.connectedComponents(cand.astype(np.uint8),connectivity=4)
B=lb==lb[284,264]
for _ in range(1):
    ringB=(cv2.dilate(B.astype(np.uint8),np.ones((3,3),np.uint8))>0)&~B&~A&(tot<330)&(yy<=310)
    B=B|ringB
footA=A&(yy<=288); footB=B&(yy<=291)&(xx>=256)
legs=A|B
mask=cv2.dilate(legs.astype(np.uint8),np.ones((3,3),np.uint8))
near=cv2.dilate(legs.astype(np.uint8),np.ones((7,7),np.uint8))>0
dark=im.astype(int).sum(-1)<110
mask=(mask>0)|(near&dark&(yy<=323))
mask=mask.astype(np.uint8)
# 隠れていた所は、いちばん近い見えている画素の色でうめる（ぼかさずドット絵のまま）
_,labels=cv2.distanceTransformWithLabels(mask.astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
zy,zx=np.nonzero(mask==0)
lut=np.zeros(labels.max()+1,int); lut[labels[mask==0]]=Q[zy,zx]
bgQ=Q.copy(); bgQ[mask>0]=lut[labels[mask>0]]
def rot_pts(mask_, ang, piv, extra=None):
    """mask_ の画素を piv を中心に ang 度回す（最近傍）。戻り値: (y,x)->色番号 の辞書"""
    out={}
    a=math.radians(ang); ca,sa=math.cos(a),math.sin(a)
    ys,xs=np.nonzero(mask_)
    srcset=set(zip(ys.tolist(),xs.tolist()))
    # 逆写像で穴をなくす: 行き先の候補範囲を走査
    y0,y1,x0,x1=ys.min()-8,ys.max()+8,xs.min()-8,xs.max()+8
    for y in range(max(0,y0),min(H,y1)):
        for x in range(max(0,x0),min(W,x1)):
            dx,dy=x+0.5-piv[0],y+0.5-piv[1]
            sx=piv[0]+ca*dx+sa*dy; sy=piv[1]-sa*dx+ca*dy
            p=(int(math.floor(sy)),int(math.floor(sx)))
            if p in srcset: out[(y,x)]=extra[p] if extra is not None else Q[p]
    return out
def leg_pixels(mask_, ank, axis, kneeAng, piv, footAng):
    """ひざ・足首を、なめらかに曲げる（逆写像なので、すき間ができない）。
    ひざから離れるほど・足首から先ほど、回る角度が大きくなる"""
    out={}
    ys,xs=np.nonzero(mask_)
    ax=np.array(axis,float); ax/=np.linalg.norm(ax)
    def rot(px,py,ang,c):
        a=math.radians(ang); ca,sa=math.cos(a),math.sin(a)
        dx,dy=px-c[0],py-c[1]
        return c[0]+ca*dx+sa*dy, c[1]-sa*dx+ca*dy
    for y in range(ys.min()-8,ys.max()+3):
        for x in range(xs.min()-8,xs.max()+8):
            tx,ty=x+0.5,y+0.5
            wk=min(1,max(0,(piv[1]-2-ty)/10))
            sx,sy=rot(tx,ty,kneeAng*wk,piv)
            d=(sx-ank[0])*ax[0]+(sy-ank[1])*ax[1]
            wf=min(1,max(0,(d+1)/5))
            sx,sy=rot(sx,sy,footAng*wf,ank)
            p=(int(math.floor(sy)),int(math.floor(sx)))
            if 0<=p[0]<H and 0<=p[1]<W and mask_[p]: out[(y,x)]=Q[p]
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
N=48; T=24
frames=[]
for f in range(N):
    ph=2*math.pi*f/T
    ka=4.5*math.sin(ph); kb=4.5*math.sin(ph+math.pi)
    fa=9*math.sin(ph+math.pi/2); fb=9*math.sin(ph+math.pi*1.5)
    top=np.full((H,W),-1,int)
    for k,v in leg_pixels(B,(257,291),(11,-8),kb,(251,324),fb).items(): top[k]=v
    for k,v in leg_pixels(A,(245,289),(0.3,-1),ka,(246,325),fa).items(): top[k]=v
    lv={33:0.35,34:0.7,35:1.0,36:1.0,37:0.6,38:0.25}.get(f,0)
    for k,v in eyes(lv).items(): top[k]=v
    frames.append(top)
json.dump({'palette':['#%02x%02x%02x'%tuple(c) for c in P],'bg':bgQ.tolist(),'frames':[t.tolist() for t in frames],'dur':100},open('/tmp/lp/gen/anim.json','w'))
# 確認用の合成
outs=[]
for t in frames:
    c=P[bgQ].copy(); m=t>=0; c[m]=P[t[m]]; outs.append(c)
Image.fromarray(np.concatenate([outs[0],outs[6],outs[18],outs[36]],1)).save('/tmp/lp/gen/check.png')
for i,c in enumerate(outs): Image.fromarray(c).save(f'/tmp/lp/gen/f{i:02d}.png')
Image.fromarray(P[bgQ]).save('/tmp/lp/gen/bg.png')
print(len(P))
