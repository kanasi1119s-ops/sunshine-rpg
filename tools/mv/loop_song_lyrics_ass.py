# 愛してるゲーム（UG10 v11）の歌詞を、歌の音の時刻（.json.kana）に合わせて ASS 字幕にする（日本語＋英訳）。
# 使い方: python3 loop_song_lyrics_ass.py yt|ig <曲の始まりからのずらし秒> <長さ秒> <出力.ass>  →  ffmpeg -vf "ass=出力.ass:fontsdir=tools/mv/fonts"
import json,re,sys
k=json.load(open('/mnt/user-data/outputs/vbq/ug-10-game-v11vo.json.kana'))
BEAT=60/150
s=open('/home/claude/wt-mix/assets-src/ai-songs/_gen/ug_10_game.py').read()
segs=[x.strip().strip('"') for m in re.finditer(r'put\("([^"]+)",.*?\[(.*?)\]\)', s, re.S) for x in m.group(2).split(',')]
# 各フレーズの最初と最後の音の時刻
times=[]; i=0; buf=''
for sg in segs:
    st=None; got=''
    while len(got)<len(sg):
        t,c=k[i]; i+=1
        if st is None: st=t
        got+=c; last=t
    assert got==sg,(got,sg)
    times.append((st*BEAT,last*BEAT))
U=[(2,"今夜もね　通話ごし","Tonight again, on the call"),
(2,"画面の向こう　きみがいる","you're there, beyond the screen"),
(2,"じゃあ やろう　「愛してる」","\"Okay, let's play: I love you\""),
(2,"目をそらしたら　負けになるんだって","Look away, and you lose"),
(2,"笑ったほうも　負けなんだってさ","laugh, and you lose too"),
(2,"かんたんなはずが　なぜかドキドキ","It should be easy, but my heart is racing"),
(2,"ことばの裏で　心が鳴る","behind the words, my heart rings"),
(2,"ねえ きみも　照れてる","Hey, you're blushing too"),
(2,"「愛してる」って言う　たびに負けそうで","Every time I say \"I love you\", I almost lose"),
(2,"顔が熱くなる　ずるいよ きみの目","my face burns. Your eyes aren't fair"),
(2,"ほんとはね　負けたいの","Truth is, I want to lose"),
(2,"何度でも　言わせたい","I want you to say it again and again"),
(2,"「好きだよ」って返す　声が裏返る","\"I like you,\" I answer, and my voice cracks"),
(2,"目はそらさないよ　負けず嫌いだし","I won't look away. I hate to lose"),
(2,"いつのまにか　本気になって","Before I knew it, I meant it"),
(2,"この遊びは　もう終わらない","and this game will never end"),
(2,"ていうかさ きみ ずるくない？\\Nその笑顔ひとつで ぼくは","I mean, isn't that unfair?\\NWith just that smile of yours"),
(2,"かんたんに負けちゃうんだよ\\Nずっと前から気づいてたよ","I lose so easily\\NI've known it for so long"),
(2,"でも言わない これは秘密\\Nバレたら全部おしまいだ","But I won't say it. It's a secret\\Nif you find out, it's all over"),
(2,"だから今日も 負けたふりを\\Nほっぺたが赤いのは なぜか","So again today, I pretend to lose\\Nwhy are my cheeks so red?"),
(2,"きみの声がほしくて\\N夜明けまで続けたい","I want your voice\\NI want to keep going till dawn"),
(2,"こんどは きみが　言ってみてよ ほら","Now it's your turn. Go on, say it"),
(2,"小さな声でも　ちゃんと聞くから","even in a whisper, I'll hear it"),
(3,"数えきれない「愛してる」の\\Nほんとは ひとつだけでいいの　きみだけ","Of all the countless \"I love you\"s\\NI only need one. Just yours"),
(2,"愛してる　ほんとうに","I love you. I really do"),
(2,"負けでいい　ずっとこのまま","I'll take the loss. Stay like this forever"),
(2,"照れた顔　見せあおう","let's show each other our blushing faces"),
(2,"負けたのは　ふたりとも","we both lost"),
(2,"負けていいよ　あしたも言ってね","You can lose. Say it again tomorrow")]
assert sum(u[0] for u in U)==len(segs),(sum(u[0] for u in U),len(segs))
ev=[]; j=0
for n,jp,en in U:
    a=times[j][0]; b=times[j+n-1][1]; j+=n; ev.append([a,b,jp,en])
for x,nx in zip(ev,ev[1:]+[None]):
    x[0]-=0.25; x[1]=min(x[1]+2.2, (nx[0]-0.3) if nx else x[1]+2.2)
def ts(t):
    t=max(0,t); h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h}:{m:02d}:{s:05.2f}"
mode,off,dur,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
if mode=='yt':
    W,H=1920,1080
    sty=["Style: JP,DotGothic16,50,&H00F6F0FF,&H000000FF,&H00180818,&H96000000,0,0,0,0,100,100,1,0,1,3,2,7,0,0,0,1",
         "Style: EN,Orbitron,24,&H00DCC8FF,&H000000FF,&H00180818,&H96000000,0,0,0,0,100,100,1,0,1,2,1,7,0,0,0,1"]
    def place(jp,en):
        two='\\N' in jp; fs=44 if two else 50
        return [f"{{\\pos(144,748)\\fs{fs}\\fad(200,200)}}{jp}", f"{{\\pos(148,{748+(fs+8)*(2 if two else 1)+6})\\fad(200,200)}}{en}"]
else:
    W,H=1080,1920
    sty=["Style: JP,DotGothic16,56,&H00F6F0FF,&H000000FF,&H00180818,&H96000000,0,0,0,0,100,100,1,0,1,4,2,2,40,40,0,1",
         "Style: EN,Orbitron,26,&H00DCC8FF,&H000000FF,&H00180818,&H96000000,0,0,0,0,100,100,1,0,1,3,2,2,40,40,0,1"]
    def place(jp,en):
        two='\\N' in jp; fs=48 if two else 56
        return [f"{{\\an2\\pos(540,{1640 if two else 1700})\\fs{fs}\\fad(200,200)}}{jp}", f"{{\\an2\\pos(540,{1760 if two else 1760})\\fad(200,200)}}{en}"]
lines=[]
for a,b,jp,en in ev:
    a-=off; b-=off
    if b<=0 or a>=dur: continue
    a=max(a,0); b=min(b,dur)
    p=place(jp,en)
    lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},JP,,0,0,0,,{p[0]}")
    lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},EN,,0,0,0,,{p[1]}")
open(out,'w').write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{chr(10).join(sty)}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
{chr(10).join(lines)}
""")
print(out,len(lines)//2,'行')
for e in ev[:3]: print(round(e[0],2),round(e[1],2),e[2])
