# 電子ドラムの短いフレーズ（自作）。拍で書く
import numpy as np
def seq(s,i,v,bar=0,sw=0.0,R=np.random.default_rng(3)):
    """16分の並び。o＝強い x＝ふつう .＝休み -＝弱い"""
    o=[]
    for k,c in enumerate(s.replace(" ","")):
        if c==".": continue
        t=k/4+(sw/4 if k%2 else 0)+bar*4; o.append((t+R.normal(0,.006),i,int(np.clip(dict(o=v,x=v*.82,**{"-":v*.5})[c]+R.normal(0,3),1,127))))
    return o
def roll(t,n,d,i,v0,v1): return [(t+d*k/n,i,int(v0+(v1-v0)*k/max(1,n-1))) for k in range(n)]
def house():
    e=[]
    for b in range(4):
        e+=seq("o...o...o...o..." if b<3 else "o...o...o.......","Kick",118,b)+seq("....x.......x..." ,"Snare",96,b)+seq("..o...o...o...o.","HatOpen",96,b)+seq("x-.-x-.-x-.-x-.-","HatTight",74,b,.08)+(seq("...-......-..-..","SideStick",80,b,.08) if b%2 else seq(".......-..-.....","SideStick",80,b,.08))
    e+=roll(15,4,.5,"Snare",60,92)+[(15.5,"Snare",108),(15.75,"Kick",112)]; return e,122,4
def trap():
    e=seq("o......x..o.....","Kick",118,0)+seq("..x....x..o..x..","Kick",116,1)+seq("........o.......","Snare",116,0)+seq("........o.....-.","Snare",116,1)
    for b in range(2):
        for k in range(16):
            if (b,k) in((0,6),(0,14),(1,7),(1,12)): e+=roll(b*4+k/4,3 if k!=14 else 4,.25,"HatTight",92,62)
            else: e.append((b*4+k/4,"HatTight",100 if k%4==0 else 78 if k%2==0 else 58))
    e+=[(3.5,"HatOpen",92),(6.75,"SideStick",88),(2.75,"SideStick",74)]; return e,72,2
def future():
    e=seq("o.....x...o.....","Kick",118,0)+seq("o..x..x...o...x.","Kick",116,1)+seq("........o.......","Snare",118,0)+seq("........o......-","Snare",118,1)+seq("x.-.x.--x.-.x.-.","HatTight",84,0,.05)+seq("x.-.x.-.x.--x-xx","HatTight",84,1,.05)+[(1.5,"HatOpen",80),(5.5,"HatOpen",84),(3.75,"SideStick",80)]+roll(7.5,4,.5,"Snare",60,104); return e,75,2
def hybrid():
    e=[(0,"Crash1",112)]
    for b in range(4):
        e+=seq(["o..o..o...o.....","o..o..o..x..o...","o..o..o...o..x..","o..o..o........."][b],"Kick",118,b)+seq("....o.......o..." if b<3 else "....o...........","Snare",118,b)+seq("x.x.x.x.x.x.x.x." if b<3 else "x.x.x.x.........","HatHalf",96,b)
    e+=[(14,"Snare",104),(14.25,"Snare",96),(14.5,"Tom1",112),(14.75,"Tom1",102),(15,"Tom2",112),(15.25,"Kick",112),(15.5,"Tom4",118),(15.75,"Kick",116)]; return e,132,4
def chill():
    e=seq("o......x..x.....","Kick",104,0,.12)+seq("o......x.-x..x..","Kick",104,1,.12)
    for b in range(2): e+=seq("....o..-....o..." if b==0 else "....o..-.-..o.-.","Snare",98,b,.12)+seq("x-x-x-x-x-x-x-x-","HatTight",82,b,.14)
    e+=[(3.5,"HatOpen",70),(6.5,"SideStick",70),(7.5,"SideStick",62)]; return e,82,2
P=dict(house=house,trap=trap,future=future,hybrid=hybrid,chill=chill)
