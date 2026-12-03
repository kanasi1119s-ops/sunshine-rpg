"""CC03〜CC12 の計器の画面の動画の「情報」（YouTube のタイトル・説明文と、Instagram のキャプション）。2026-12-03
人間「情報もください」→「インスタ用の動画情報ください」「#に曲名いらないのと、MIDIを追加して」。決まり: 和名と英名を必ず付ける／Instagram のハッシュタグは5個まで／#VOCALOID・#ボカロ はインストなので使わない
使い方: python3 cc_mv_info.py  → /mnt/user-data/outputs/「CCxx 曲名 動画情報.txt」を10個書く"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc_mv_songs import SONGS

INFO = {
 "SC01": dict(genre="City Pop × Funk Electro", bpm="105 BPM",
   story=("夜、送れないメッセージを書いては消す。「元気？」と打ちはじめ、思い出があふれ、消して打ち直し、送信ボタンに指をのせて——やめる。それでも好きだった。最後は下書きに保存して、画面を閉じる。",
          "Late at night, she writes a message she can't send. \"How are you?\" — memories pour out, she deletes, retypes, rests a finger on the send button... and stops. Still, she cared. In the end it's saved as a draft, and the screen goes dark."),
   visual=("下の計器は、主旋律の音1つで1文字ずつ増える下書き（カーソルは曲の高い刻みの音で点滅）、指が近づくと輪が縮む送信ボタン、打つ速さ。",
           "Below: a draft that grows one character per melody note (the cursor blinks with the high synth stabs), a send button whose rings tighten as the finger gets close, and the typing speed."),
   tags_ig="#オリジナル曲 #instrumental #citypop #funk #MIDI",
   tags_yt="オリジナル曲, MIDI, インスト, instrumental, City Pop, シティポップ, Funk, 下書き, saved as draft"),
 "CC03": dict(genre="Kawaii Future Bass × Cutecore", bpm="128 BPM",
   story=("登校の朝、ストローから飛んだシャボン玉を追いかけて、寄り道ばかり。信号で止まって、公園で見つけて、時計を見たら8時29分。最後は校門にすべりこむ。",
          "On the way to school, she chases soap bubbles blown from a straw — the corner, a red light, a park bench. Then the clock says 8:29, and she slides through the gate just in time."),
   visual=("窓にはシャボン玉が浮かび、スネアではじけます。下の計器はストローの泡（旋律の音1つで泡1つ）、8時30分へ進む登校の時計、場面で変わる信号。",
           "Bubbles float over the window and pop on the snare. Below: a straw that blows one bubble per melody note, a school clock ticking toward 8:30, and a traffic light that changes with each scene."),
   tags_ig="#オリジナル曲 #instrumental #kawaiifuturebass #cutecore #MIDI",
   tags_yt="オリジナル曲, MIDI, インスト, instrumental, Kawaii Future Bass, Cutecore, シャボン玉, soap bubbles, 通学路"),
 "CC04": dict(genre="Kawaii Future Bass × Cutecore (12/8)", bpm="12/8 · ♩.=96",
   story=("夜中の0時、棚のぬいぐるみたちの舞踏会がはじまる。ウサギとネコがソロをおどり、途中でねじが切れて止まり、ねじを巻いてまた動き出す。空が白むころ、みんな元の棚へ。",
          "At midnight the plush toys on the shelf hold a ball. The rabbit and the cat dance their solos, a wind-up key runs down and everything stops — then it's wound again. At first light, everyone goes back to the shelf."),
   visual=("窓にはほこりの光がただよい、ろうそくの色に染まります。計器は、ねじまきの音で回るねじ、8分の6の足あと、0時から夜明けまでの空。",
           "Dust glitters in candlelight over the window. Gauges: a wind-up key that turns with the winding sound, six footsteps of the 6/8 waltz, and the sky from midnight to dawn."),
   tags_ig="#オリジナル曲 #instrumental #kawaiifuturebass #waltz #MIDI",
   tags_yt="オリジナル曲, MIDI, インスト, instrumental, Kawaii Future Bass, Cutecore, 12/8, ワルツ, waltz, ぬいぐるみ"),
 "CC05": dict(genre="Kawaii Future Bass × Cutecore × Breakcore", bpm="162 BPM",
   story=("いちごミルクを3本飲んで、甘さで止まらなくなる。ドロップのたびに刻みが速くなり、調が半音ずつ上がっていく。電池がへっても、最後のストローまで。",
          "Three bottles of strawberry milk, and the sugar won't let her stop. Every drop gets faster and the key climbs a half step. The battery runs low — but not before the last straw."),
   visual=("窓にはいちご色の網点。計器は、3本のいちごミルク（飲むほど減る）、甘さのドーナツ、へっていく電池。爆発の所は画面がピンクに光ります。",
           "Strawberry halftone dots over the window. Gauges: three bottles of milk that empty as she drinks, a sweetness donut, and a battery running down. The screen flashes pink on every burst."),
   tags_ig="#オリジナル曲 #instrumental #kawaiifuturebass #breakcore #MIDI",
   tags_yt="オリジナル曲, MIDI, インスト, instrumental, Kawaii Future Bass, Cutecore, Breakcore, いちごミルク, strawberry milk"),
 "CC06": dict(genre="Kawaii Future Bass × Cutecore", bpm="110 BPM",
   story=("雨の日、窓辺の金魚鉢をながめている。電子ピアノの旋律にガラスの音がこたえ、1音が3つの水の輪になって広がる。雷、どしゃぶり、くもり空。雨がやんで、日が差す。",
          "A rainy day by the window, watching a goldfish bowl. The e.piano calls, a glassy tone answers, and each note spreads into three ripples. Thunder, a downpour, a gray sky — then the rain stops and the sun comes out."),
   visual=("窓ガラスに雨すじとしずく。計器は、旋律の高さで泳ぐ金魚、ハイハットでたまる雨量計、場面ごとの空もよう。雷で画面が光り、最後は晴れて額の絵になります。",
           "Rain streaks and droplets on the glass. Gauges: a goldfish that swims at the height of the melody, a rain gauge filled by the hi-hats, and a forecast for every scene. Thunder flashes the screen, and it ends on the framed picture in the sun."),
   tags_ig="#オリジナル曲 #instrumental #kawaiifuturebass #cutecore #MIDI",
   tags_yt="オリジナル曲, MIDI, インスト, instrumental, Kawaii Future Bass, Cutecore, 雨, rainy day, 金魚, goldfish"),
 "CC07": dict(genre="Kawaii Future Bass × Cutecore (7/4)", bpm="7/4 · 150 BPM",
   story=("夜のお菓子工場で、歯が1本欠けた飴の歯車が回っている。7拍めには歯がなくて「カチン」。ベルトコンベアが流れ、夜の作業場が冷えるころ、歯車はこわれて止まる。",
          "In a candy factory at night, a candy gear with one missing tooth keeps turning. On beat seven there's no tooth — CLINK. The conveyor rolls on, and as the night shift cools down, the gear breaks and slows to a stop."),
   visual=("窓のすみで歯車が回ります。計器は、7つの歯の飴の歯車（1拍で1/7回る）、飴が流れるベルトコンベア、2・2・3で光る7拍のランプ。",
           "Gears turn in the corners of the window. Gauges: a seven-tooth candy gear that moves one tooth per beat, a conveyor of candies, and seven lamps lit in 2+2+3."),
   tags_ig="#オリジナル曲 #instrumental #kawaiifuturebass #oddtime #MIDI",
   tags_yt="オリジナル曲, MIDI, インスト, instrumental, Kawaii Future Bass, Cutecore, 7/4, 変拍子, odd time, キャンディ, candy"),
 "CC08": dict(genre="Kawaii Future Bass × Cutecore × Funk", bpm="118 BPM",
   story=("ふたりだけの交換日記。リードギターと電子ピアノが1小節ずつ交代で旋律を書いていく。ばれそうになって、どきどきして、返事を待って、また返事がきて。最後のページで「パタン」と閉じる。",
          "A secret diary shared by two. The lead guitar and the e.piano take turns writing the melody, one bar each. Almost caught, heart racing, waiting for a reply — and another one comes. On the last page, it snaps shut."),
   visual=("窓には日記の罫線。計器は、旋律の音で文字が書かれていく日記のページ（赤がギター、緑が電子ピアノ）、キックで打つ心電図、返事の封筒。",
           "Ruled diary lines over the window. Gauges: a diary page written note by note (red is the guitar, green the e.piano), a heartbeat monitor driven by the kick, and an envelope for each reply."),
   tags_ig="#オリジナル曲 #instrumental #kawaiifuturebass #guitar #MIDI",
   tags_yt="オリジナル曲, MIDI, インスト, instrumental, Kawaii Future Bass, Cutecore, Funk, ギター, guitar, 交換日記, diary"),
 "CC09": dict(genre="Kawaii Future Bass × Cutecore (2-step)", bpm="140 BPM",
   story=("夏祭りの帰り道、わたあめの雲から流れ星が降ってくる。夜店、しずかな丘、雲の上。願いごとをして、夜明け前に大きな流れ星がひとつ。",
          "Walking home from a summer festival, shooting stars fall from cotton-candy clouds. Night stalls, a quiet hill, above the clouds. A wish — and just before dawn, one big meteor."),
   visual=("窓に星がまたたき、グロッケンの音で流れ星が走ります。計器は、わたあめの雲から降る流れ星、星3つで1つかなう願いごと、旋律でつながる星図。",
           "Stars twinkle over the window and a meteor streaks with every glockenspiel note. Gauges: meteors falling from cotton-candy clouds, a wish counter (three stars make one wish), and a star map drawn by the melody."),
   tags_ig="#オリジナル曲 #instrumental #kawaiifuturebass #2step #MIDI",
   tags_yt="オリジナル曲, MIDI, インスト, instrumental, Kawaii Future Bass, Cutecore, 2-step, 流れ星, shooting star, わたあめ, cotton candy"),
 "CC10": dict(genre="Kawaii Future Bass × Cutecore × Breakcore", bpm="134 BPM",
   story=("夜の水族館で、ペンギンが非常ベルを押してしまう。ぴーぽー、大さわぎ、氷の上ですべって、飼育員さんが来て、サイレンはこわれて。最後はみんなで1打してベルを止める。",
          "At the aquarium at night, a penguin presses the alarm bell. Pee-poh, chaos, slipping on the ice, here comes the keeper, and the siren breaks. In the end, everyone hits once together and the bell stops."),
   visual=("サイレンの所で窓が赤と青に光ります。計器は、鳴るとゆれる非常ベル、拍で歩くペンギンの行進（転ぶ場面も）、サイレンの高さの線。",
           "The window flashes red and blue with the siren. Gauges: an alarm bell that shakes when it rings, a penguin march in step with the beat (someone slips), and a line tracing the siren's pitch."),
   tags_ig="#オリジナル曲 #instrumental #kawaiifuturebass #breakcore #MIDI",
   tags_yt="オリジナル曲, MIDI, インスト, instrumental, Kawaii Future Bass, Cutecore, Breakcore, ペンギン, penguin, 水族館"),
 "CC11": dict(genre="Kawaii Future Bass × Cutecore × Piano", bpm="148 BPM",
   story=("夜の音楽室で、練習曲から音符たちが逃げ出す。追いかけっこ、かくれんぼ、ピアノの裏。つかまえたと思ったら、また逃げた。ならびなおしたら、前よりいい曲になっていた。",
          "In the music room at night, the notes run away from an etude. A chase, hide-and-seek, behind the piano. Got you? — gone again. When they finally line up, the song is better than before."),
   visual=("逃げる音符が窓から飛び出します。計器は、五線から飛び出す音符、鳴っている鍵が光る鍵盤、逃げた音符を探すレーダー。巻き紙も五線になっています。",
           "Runaway notes leap off the window. Gauges: notes jumping off the staff, a keyboard that lights the keys being played, and a radar searching for escapees. The melody roll is a staff, too."),
   tags_ig="#オリジナル曲 #instrumental #kawaiifuturebass #piano #MIDI",
   tags_yt="オリジナル曲, MIDI, インスト, instrumental, Kawaii Future Bass, Cutecore, Piano, ピアノ, 音符, music notes"),
 "CC12": dict(genre="Kawaii Future Bass × Cutecore (half time)", bpm="98 BPM",
   story=("寝る前、ふとんの中で眠りに落ちるまで。子守歌は出てくるたびに音が抜けてほどけていく。羊を数えて、夢の入口、まん中に悪夢の2小節。最後はパッドだけ残って消える。",
          "In bed, just before falling asleep. Every time the lullaby returns, a few notes come loose and fall away. Counting sheep, the gate to a dream, two bars of nightmare in the middle — and at the end only the pad remains, then fades."),
   visual=("窓はねむけで暗くなり、まぶたが閉じかけます。計器は、小節ごとにさくをとぶ羊、欠けていく月、眠りの深さ。悪夢の所は線画が反転します。",
           "The window grows drowsy and the eyelids start to close. Gauges: a sheep jumping the fence every bar, a waning moon, and the depth of sleep. In the nightmare, the line art turns negative."),
   tags_ig="#オリジナル曲 #instrumental #kawaiifuturebass #lullaby #MIDI",
   tags_yt="オリジナル曲, MIDI, インスト, instrumental, Kawaii Future Bass, Cutecore, 子守歌, lullaby, おやすみ, sleep"),
}
COMMON_V = ("曲の音から作った白い計器の画面です。窓の絵は1枚ずつ、寄ったり流れたり、モノクロやモザイクになったりします。",
            "A white instrument-panel screen built from the sound of the song itself. The pictures in the window drift, zoom, and turn mono or mosaic as the music moves.")

def build(code):
    S = SONGS[code]; I = INFO[code]; jp = S["title_jp"]; en = S["title_en"].title() if code != "CC10" else "The Penguin's Alarm Bell"
    if code == "CC03": en = "Soap Bubble Way to School"
    if code == "CC04": en = "The Plush Midnight Ball"
    yt_title = f"{jp} / {en}【オリジナル曲・インスト】"
    body = f"""♪ {jp}（{en}）
インスト / Instrumental — {I['genre']}
{I['bpm']}

■ 世界観 / Story
{I['story'][0]}
{I['story'][1]}

■ 映像 / Visual
{COMMON_V[0]}{I['visual'][0]}
{COMMON_V[1]} {I['visual'][1]}

■ 制作 / Credits
作曲・編曲・映像: ARK_songs
オリジナル曲です。 / This is an original track."""
    return f"""━━━━━━━━━━ YouTube ━━━━━━━━━━
【タイトル】
{yt_title}

【説明文】
{body}

【タグ】
{I['tags_yt']}

━━━━━━━━━━ Instagram（30秒）━━━━━━━━━━
Original instrumental「{en}」

{body}

{I['tags_ig']}
"""

if __name__ == "__main__":
    import sys as _s
    for code in (_s.argv[1:] or INFO):
        for tg in INFO[code]["tags_ig"].split(): pass
        assert len(INFO[code]["tags_ig"].split()) <= 5, code
        p = f"/mnt/user-data/outputs/{code} {SONGS[code]['title_jp']} 動画情報.txt"
        txt_ = build(code); open(p, "w").write(txt_); print(p)
        ig = txt_.split("━━━━━━━━━━ Instagram（30秒）━━━━━━━━━━\n", 1)[1]
        open(f"/mnt/user-data/outputs/{code} {SONGS[code]['title_jp']} Instagramキャプション.txt", "w").write(ig)
