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
def leg_pixels(mask_, foot, ank, kneeAng, piv, footAng):
    # まず足首から先を回し、そのあと、ひざから下（すね）ごと回す
    img={}
    shin=mask_&~foot
    for (y,x) in zip(*np.nonzero(shin)): img[(y,x)]=Q[y,x]
    for k,v in rot_pts(foot,footAng,ank).items():
        if k not in img: img[k]=v
    m=np.zeros((H,W),bool); ex={}
    for (y,x),v in img.items(): m[y,x]=True; ex[(y,x)]=v
    return rot_pts(m,kneeAng,piv,ex)
# 3) まばたき
skinL=Q[289,108:120].copy(); skinR=Q[288,123:139].copy()
lash=int(nearest(np.array([[[30,12,28]]],np.uint8))[0,0])
def eyes(level):
    """level 0=開く 1=半分 2=閉じる。変える画素の辞書"""
    d={}
    if level==0: return d
    boxes=[(108,119,281,287,[(110,284),(111,285),(112,285),(113,285),(114,285),(115,285),(116,285),(117,284)],[(109,283)]),
           (123,138,280,286,[(125,283),(126,284),(127,284),(128,284),(129,284),(130,284),(131,284),(132,284),(133,284),(134,284),(135,283),(136,283)],[(137,282)])]
    for i,(x0,x1,y0,y1,line,tip) in enumerate(boxes):
        sk=Q[y1+2,x0:x1+1]
        ytop=y0 if level==2 else y0
        ybot=y1 if level==2 else (y0+y1)//2
        for y in range(ytop,ybot+1):
            for x in range(x0,x1+1): d[(y,x)]=int(sk[x-x0])
        if level==2:
            for p in line+tip: d[(p[1],p[0])]=lash
        else:
            for (x,y) in line: d[(ybot,x)]=lash
            for (x,y) in tip: d[(ybot-1,x)]=lash
    return d
N=48; T=24
frames=[]
for f in range(N):
    ph=2*math.pi*f/T
    ka=4.5*math.sin(ph); kb=4.5*math.sin(ph+math.pi)
    fa=9*math.sin(ph+math.pi/2); fb=9*math.sin(ph+math.pi*1.5)
    top=np.full((H,W),-1,int)
    for k,v in leg_pixels(B,footB,(257,291),kb,(251,324),fb).items(): top[k]=v
    for k,v in leg_pixels(A,footA,(245,289),ka,(246,325),fa).items(): top[k]=v
    lv={34:1,35:2,36:2,37:2,38:1}.get(f,0)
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
