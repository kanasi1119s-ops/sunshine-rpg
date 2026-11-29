# ドット絵のループ（エディタで作ったフレーム）に曲名を重ねて、YouTube用（1920×1080）・Instagram用（1080×1920）の1ループ分の絵と、サムネイルを作る。
# 使い方: python3 loop_song_video.py yt|ig|thumb <出力フォルダ>（フレームは /tmp/lp/ed4/png/00〜47.png。曲名は TJ・TE）
# そのあと: ffmpeg -framerate 10 で1ループの動画にし、-stream_loop -1 と -t <曲の長さ> で曲と合わせる（-shortest は -c copy と合わせると止まらないので使わない）
import numpy as np, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FR=[Image.open(f'/tmp/lp/ed4/png/{i:02d}.png').convert('RGB') for i in range(48)]
FJ="/home/claude/wt-mix/tools/mv/fonts/DotGothic16-Regular.ttf"; FE="/home/claude/wt-mix/tools/mv/fonts/Orbitron.ttf"
SERIF="/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc"
TJ="愛してるゲーム"; TE="I Love You, Your Move"
def text(d,xy,t,f,fill,stroke=0,sf=(12,6,18)):
    d.text(xy,t,font=f,fill=fill,stroke_width=stroke,stroke_fill=sf)
def glowtext(im,xy,t,f,fill,glow,rad=10,stroke=0):
    g=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(g).text(xy,t,font=f,fill=glow,stroke_width=stroke+3,stroke_fill=glow)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(rad)))
    ImageDraw.Draw(im).text(xy,t,font=f,fill=fill,stroke_width=stroke,stroke_fill=(20,8,24))
def pill(im,xy,t,f,fg,bg,bd):
    d=ImageDraw.Draw(im); x,y=xy; b=f.getbbox(t); w=b[2]+40; h=b[3]+22
    d.rounded_rectangle((x,y,x+w,y+h),radius=h//2,fill=bg,outline=bd,width=2); d.text((x+20,y+9),t,font=f,fill=fg)
# ---- YouTube（1920×1080）----
def yt_static():
    bg=FR[0].resize((1920,int(512*1920/286)),Image.BILINEAR)
    y0=(bg.height-1080)//2+120; bg=bg.crop((0,y0,1920,y0+1080)).filter(ImageFilter.GaussianBlur(28))
    a=np.asarray(bg).astype(float)*0.42+np.array([20,8,30])*0.25
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
    # 左の文字
    X=140
    pill(im,(X,250),"Original Song  |  Kawaii Future Bass",ImageFont.truetype(FE,24),(255,205,225),(60,20,50,200),(255,150,190))
    glowtext(im,(X,320),TJ,ImageFont.truetype(FJ,132),(255,240,246),(255,120,170,200),14,stroke=3)
    glowtext(im,(X+4,500),TE,ImageFont.truetype(FE,44),(255,200,220),(255,110,160,150),8)
    d=ImageDraw.Draw(im)
    d.text((X+4,585),"feat. 重音テト / Kasane Teto",font=ImageFont.truetype(FJ,46),fill=(235,225,245))
    d.text((X+4,660),"150 BPM  ·  よるの通話の、照れたら負けのゲーム",font=ImageFont.truetype(FJ,32),fill=(200,180,215))
    d.text((X+4,960),"Sunshine Pixel Sound",font=ImageFont.truetype(FE,30),fill=(230,200,220))
    # 絵のわく
    AX,AY=1920-572-150,28
    d.rectangle((AX-6,AY-6,AX+572+5,AY+1024+5),outline=(255,160,200),width=2)
    return im,(AX,AY)
def yt_frame(st,pos,f):
    im=st.copy(); im.paste(FR[f].resize((572,1024),Image.NEAREST),pos); return im.convert('RGB')
# ---- Instagram（1080×1920）----
def ig_frame(f, label=True):
    im=Image.new('RGBA',(1080,1920),(28,20,38,255))
    im.paste(FR[f].resize((1072,1920),Image.NEAREST),(4,0))
    if label:
        sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rectangle((0,0,1080,330),fill=(10,4,18,90))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)))
        glowtext(im,(70,110),TJ,ImageFont.truetype(FJ,96),(255,240,246),(255,120,170,190),12,stroke=3)
        glowtext(im,(74,240),TE,ImageFont.truetype(FE,34),(255,205,225),(255,110,160,140),7)
        ImageDraw.Draw(im).text((74,296),"feat. 重音テト / Kasane Teto",font=ImageFont.truetype(FJ,34),fill=(240,230,248))
    return im.convert('RGB')
mode=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
if mode=='yt':
    st,pos=yt_static()
    for f in range(48): yt_frame(st,pos,f).save(f'{out}/{f:02d}.png')
elif mode=='ig':
    for f in range(48): ig_frame(f).save(f'{out}/{f:02d}.png')
elif mode=='thumb':
    st,pos=yt_static(); im=st.copy()
    # サムネは文字を大きく: 作り直す
    bg=FR[0].resize((1920,int(512*1920/286)),Image.BILINEAR); y0=(bg.height-1080)//2+120
    bg=bg.crop((0,y0,1920,y0+1080)).filter(ImageFilter.GaussianBlur(24))
    a=np.asarray(bg).astype(float)*0.45+np.array([20,8,30])*0.25
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
    AX,AY=1920-640-90,-150
    im.paste(FR[0].crop((0,0,286,512)).resize((640,1145),Image.NEAREST),(AX,AY))
    X=110
    glowtext(im,(X,250),TJ,ImageFont.truetype(SERIF,146),(255,255,255),(255,90,150,220),16,stroke=4)
    glowtext(im,(X+6,480),TE,ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc",64),(255,232,240),(255,90,150,150),8,stroke=2)
    ImageDraw.Draw(im).text((X+6,585),"feat. 重音テト　ボカロ曲",font=ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc",56),fill=(255,240,246),stroke_width=2,stroke_fill=(20,8,24))
    pill(im,(X+6,690),"Original Song · Kawaii Future Bass",ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc",40),(255,225,235),(50,15,45,220),(255,150,190))
    ImageDraw.Draw(im).text((1920-90-470,1000),"Sunshine Pixel Sound",font=ImageFont.truetype(FE,40),fill=(255,230,240),stroke_width=2,stroke_fill=(20,8,24))
    im.convert('RGB').resize((1280,720),Image.LANCZOS).save(out+'/thumb.jpg',quality=93)
