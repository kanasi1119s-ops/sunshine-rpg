"""cc_mv.py の曲ごとの設定（CC03〜CC12）。2026-12-03
人間「最新の10曲も全部動画にしようか。画像は同じので。他は全部部分部分変えて。」
→ 曲ごとに、配置・色・地紋・物語の計器・記録/巻き紙/楽器の強さ/下の段の種類・窓の効果・窓の色・切りかえ・言葉 を変える"""
VB = "/mnt/user-data/outputs/vbq/"
def mp3(code, title): return f"/tmp/{code} {title}（下書きの音・仮）.mp3"
def clock(h, m, speed=6):
    def f(t):
        s = h * 3600 + m * 60 + t * speed; return f"{int(s // 3600) % 24:02d}:{int(s % 3600 // 60):02d}"
    return f

SONGS = {}

SONGS["CC03"] = dict(
    mp3=mp3("CC03", "シャボン玉の通学路"), json=VB + "cc-03-shabon-d1.json", title_en="SOAP BUBBLE WAY TO SCHOOL", title_jp="シャボン玉の通学路",
    tech="CUTECORE × KAWAII FUTURE BASS  ·  128 BPM  ·  E MAJOR  ·  ROUND SYNTH / DX E.PIANO  ·  NO VOCALS",
    main=("まるい音のシンセ",), ans=("こたえる",), sp=("効果音2",), mainname="SYNTH",
    en={"泡のソロ": "BUBBLE SOLO", "家を出る": "LEAVING HOME", "虹色": "RAINBOW", "ふーっ": "BLOW", "曲がり角": "THE CORNER", "泡のフック": "BUBBLE HOOK", "風に乗る": "ON THE WIND",
        "ストローのソロ": "STRAW SOLO", "はじける": "POP", "信号": "RED LIGHT", "公園のベンチ": "PARK BENCH", "見つけた": "FOUND IT", "シャボン玉": "SOAP BUBBLES", "坂道": "THE SLOPE",
        "時計を見る": "CHECK THE CLOCK", "遅刻寸前": "ALMOST LATE", "すべりこみ": "SLIDE IN"},
    word={"泡のソロ": "pop pop", "家を出る": "see you\nmom", "虹色": "rainbow", "ふーっ": "fuuu—", "曲がり角": "turn\nleft", "泡のフック": "@ぷかぷか", "風に乗る": "float\naway",
          "ストローのソロ": "straw", "はじける": "@ぱちん", "信号": "wait...", "公園のベンチ": "a little\nbreak", "見つけた": "there!", "シャボン玉": "bubbles\neverywhere",
          "坂道": "run\nuphill", "時計を見る": "8:29!?", "遅刻寸前": "@遅刻", "すべりこみ": "safe!"},
    fxsec={"泡のソロ": 0.5, "家を出る": 0.4, "虹色": 0.6, "ふーっ": 0.8, "曲がり角": 0.5, "泡のフック": 0.9, "風に乗る": 0.7, "ストローのソロ": 0.6, "はじける": 1.0,
           "信号": 0.2, "公園のベンチ": 0.35, "見つけた": 0.6, "シャボン玉": 1.0, "坂道": 0.7, "時計を見る": 0.4, "遅刻寸前": 1.0, "すべりこみ": 0.3},
    warmsec={"家を出る": 0.4, "虹色": 0.5, "すべりこみ": 0.5},
    pal=dict(page=(248, 250, 253), acc=(90, 150, 220), hot=(240, 110, 170), ans=(80, 190, 200), soft=(220, 236, 255), flash=(255, 220, 90)),
    layout="C", labels=dict(WIN="WINDOW / BUBBLE CAM", G1="SOAP BUBBLES", G2="TIME TO SCHOOL", G3="TRAFFIC LIGHT", LOG="BUBBLE LOG / WHOLE SONG", ROLL="SYNTH / ANSWER", BOT="SPECTRUM / ARC"),
    gadgets=("soapwand", "schoolclock", "signal"),
    gp=dict(late=("時計を見る", "遅刻寸前", "すべりこみ"), sig={"信号": "r", "曲がり角": "y", "時計を見る": "y", "遅刻寸前": "y"}),
    srcw=dict(scene=3, line=1, print=2, sticker=2), seed=303, first={"泡のソロ": ("sticker", "fit"), "信号": ("print", "frame"), "すべりこみ": ("scene", "all")},
    slow=("公園のベンチ", "信号"), tint=((40, 60, 120), (255, 220, 240)), tintname="BUBBLE", wfx="bubbles", log="dots", roll="scatter", mix="cols", bot="radial", trans="iris",
    bgpat="dots", box="round", label="fill", wordfont="sans", wordpos=0.62, wclock=clock(7, 58, 7), monop=0.18, mosp=0.16, tintp=0.4)

SONGS["CC04"] = dict(
    mp3=mp3("CC04", "ぬいぐるみの夜会"), json=VB + "cc-04-nuigurumi-d1.json", title_en="THE PLUSH MIDNIGHT BALL", title_jp="ぬいぐるみの夜会",
    tech="CUTECORE × KAWAII FUTURE BASS  ·  12/8  ·  DOTTED QUARTER 96  ·  G MAJOR  ·  FM E.PIANO / MUSIC BOX  ·  NO VOCALS",
    main=("FM の電子ピアノ（右手",), ans=("オルゴール",), sp=("ねじまき",), mainname="FM EP",
    en={"0時": "MIDNIGHT", "舞踏会": "THE BALL", "ひそひそ": "WHISPERS", "おどり明かす": "DANCE ALL NIGHT", "舞踏会2": "THE BALL II", "まどろみ": "DROWSY", "ウサギのソロ": "RABBIT SOLO",
        "ねじが切れる": "RUN DOWN", "くるくる": "SPIN SPIN", "最後のワルツ": "LAST WALTZ", "舞踏会3": "THE BALL III", "ゆっくり踊る": "SLOW DANCE", "クマの影": "BEAR SHADOW",
        "窓の月": "MOON AT THE WINDOW", "ネコのソロ": "CAT SOLO", "にせ": "FAKE END", "空が白む": "FIRST LIGHT", "元の棚へ": "BACK TO THE SHELF"},
    word={"0時": "@零時", "舞踏会": "shall\nwe dance", "ひそひそ": "psst...", "おどり明かす": "all\nnight", "舞踏会2": "one more", "まどろみ": "sleepy", "ウサギのソロ": "hop hop",
          "ねじが切れる": "@ねじ", "くるくる": "spin", "最後のワルツ": "last\nwaltz", "舞踏会3": "twirl", "ゆっくり踊る": "slowly", "クマの影": "who's\nthere?", "窓の月": "moon",
          "ネコのソロ": "meow", "にせ": "...?", "空が白む": "dawn", "元の棚へ": "@おやすみ"},
    fxsec={"0時": 0.3, "舞踏会": 0.8, "ひそひそ": 0.4, "おどり明かす": 0.9, "舞踏会2": 0.8, "まどろみ": 0.3, "ウサギのソロ": 0.6, "ねじが切れる": 1.0, "くるくる": 0.8, "最後のワルツ": 0.7,
           "舞踏会3": 0.9, "ゆっくり踊る": 0.5, "クマの影": 0.3, "窓の月": 0.35, "ネコのソロ": 0.6, "にせ": 0.2, "空が白む": 0.4, "元の棚へ": 0.2},
    warmsec={"空が白む": 0.7, "元の棚へ": 0.4},
    pal=dict(page=(247, 245, 250), acc=(120, 90, 170), hot=(230, 120, 110), ans=(220, 170, 70), soft=(232, 224, 245), flash=(255, 235, 190)),
    layout="E", labels=dict(WIN="WINDOW / TOY SHELF", G1="WIND-UP KEY", G2="6/8 STEPS", G3="MIDNIGHT → DAWN", LOG="DANCE LOG / WHOLE SONG", ROLL="FM EP / MUSIC BOX", BOT="SPECTRUM / MIRROR"),
    gadgets=("windkey", "waltz6", "nightsky"), gp=dict(stop=("ねじが切れる",)),
    srcw=dict(scene=2, line=2, print=3, sticker=1), seed=404, first={"0時": ("line", "all"), "ねじが切れる": ("line", "face"), "元の棚へ": ("print", "frame")},
    slow=("まどろみ", "窓の月", "空が白む", "元の棚へ"), tint=((40, 30, 70), (250, 225, 200)), tintname="CANDLE", wfx="dust", log="line", roll="roll", mix="radar", bot="mirror",
    trans="fade", bgpat="diag", box="cut", label="outline", wordfont="serif", wordpos=0.6, wclock=clock(0, 0, 4), monop=0.2, mosp=0.14, tintp=0.45, flashbg=(255, 240, 220))

SONGS["CC05"] = dict(
    mp3=mp3("CC05", "いちごミルク・ハイパー"), json=VB + "cc-05-ichigo-d2.json", title_en="STRAWBERRY MILK HYPER", title_jp="いちごミルク・ハイパー",
    tech="CUTECORE × KAWAII FUTURE BASS  ·  2-BEAT 162 BPM  ·  F MAJOR ↑ HALF STEPS  ·  DX CUT / BRIGHT BELL  ·  NO VOCALS",
    main=("明るいベル",), ans=("矩形波の点滅",), sp=("効果音2",), mainname="BELL",
    en={"ストロー": "STRAW", "いきなり": "SUDDENLY", "一口め": "FIRST SIP", "ひと息": "BREATHE", "爆発1": "BURST 1", "甘さ1": "SWEET 1", "ストローのソロ": "STRAW SOLO", "止まらない": "CAN'T STOP",
        "しゃべる": "CHATTER", "止まる": "FREEZE", "二口め": "SECOND SIP", "爆発2": "BURST 2", "甘さ2": "SWEET 2", "ゆらゆら": "WOBBLE", "止まらない2": "CAN'T STOP II", "あまあま": "SO SWEET",
        "ちがう甘さ": "ANOTHER SWEET", "にせ": "FAKE END", "電池がへる": "LOW BATTERY", "止まらない3": "CAN'T STOP III", "最後のストロー": "LAST STRAW", "爆発3": "BURST 3", "甘さMAX": "SWEET MAX"},
    word={"ストロー": "slurp", "いきなり": "!!!", "一口め": "sip", "ひと息": "phew", "爆発1": "@ドン", "甘さ1": "sweeeet", "ストローのソロ": "bubble\nbubble", "止まらない": "can't\nstop",
          "しゃべる": "blah\nblah", "止まる": "...", "二口め": "sip sip", "爆発2": "@ドドン", "甘さ2": "sweeter", "ゆらゆら": "wobble", "止まらない2": "faster", "あまあま": "@あまあま",
          "ちがう甘さ": "new\nflavor", "にせ": "the end?", "電池がへる": "low\nbattery", "止まらない3": "MORE", "最後のストロー": "last one", "爆発3": "@ドドドン", "甘さMAX": "MAX"},
    fxsec={"ストロー": 0.4, "いきなり": 0.9, "一口め": 0.6, "ひと息": 0.3, "爆発1": 1.0, "甘さ1": 0.9, "ストローのソロ": 0.6, "止まらない": 0.9, "しゃべる": 0.6, "止まる": 0.1,
           "二口め": 0.7, "爆発2": 1.0, "甘さ2": 1.0, "ゆらゆら": 0.4, "止まらない2": 1.0, "あまあま": 1.0, "ちがう甘さ": 0.7, "にせ": 0.2, "電池がへる": 0.3, "止まらない3": 1.0,
           "最後のストロー": 0.6, "爆発3": 1.0, "甘さMAX": 1.0},
    pal=dict(page=(255, 248, 250), acc=(230, 90, 140), hot=(255, 70, 110), ans=(255, 170, 60), soft=(255, 225, 235), flash=(255, 120, 170)),
    layout="A", mirror=True, labels=dict(WIN="WINDOW / SUGAR CAM", G1="STRAWBERRY MILK x3", G2="SWEETNESS", G3="BATTERY", LOG="SUGAR LOG / WHOLE SONG", ROLL="BELL / BLINK", BOT="SPECTRUM / DOTS"),
    gadgets=("milk", "sweet", "battery"),
    gp=dict(drink=((3.0, 93.3), (94.8, 192.6), (195.6, 240.0)), low=("電池がへる",),
            keys={"一口め": "F", "甘さ1": "F", "二口め": "F#", "甘さ2": "G", "あまあま": "G#", "甘さMAX": "A", "止まらない": "F", "止まらない2": "G", "止まらない3": "G#"}),
    srcw=dict(scene=2, line=2, print=1, sticker=3), seed=505, first={"いきなり": ("sticker", "fit"), "止まる": ("line", "face"), "甘さMAX": ("sticker", "fit")},
    slow=("ひと息", "ゆらゆら", "電池がへる"), tint=((120, 20, 60), (255, 215, 230)), tintname="STRAWBERRY", wfx="halftone", log="bars", roll="scatter", mix="seg", bot="dots", trans="slice",
    bgpat="grid", box="square", label="fill", wordfont="sans", wordpos=0.5, jpside="right", wclock=clock(15, 0, 3), monop=0.12, mosp=0.26, tintp=0.5, flashbg=(255, 200, 225))

SONGS["CC06"] = dict(
    mp3=mp3("CC06", "雨の日の金魚"), json=VB + "cc-06-kingyo-d1.json", title_en="RAINY DAY GOLDFISH", title_jp="雨の日の金魚",
    tech="CUTECORE × KAWAII FUTURE BASS  ·  110 BPM  ·  Ab MAJOR  ·  FM / DX E.PIANO  ·  NO VOCALS",
    main=("FM の電子ピアノ（右手",), ans=("こたえる",), sp=("水の輪",), mainname="CALL",
    en={"ぽつぽつ": "DRIP DROP", "金魚鉢": "GOLDFISH BOWL", "窓辺": "BY THE WINDOW", "水の輪ドロップ": "RIPPLE DROP", "ゆっくり泳ぐ": "SWIM SLOWLY", "金魚鉢2": "BOWL II",
        "エレピのソロ": "E.PIANO SOLO", "雷の水の輪": "THUNDER RIPPLE", "雨の音": "RAIN SOUND", "どしゃぶり": "DOWNPOUR", "くもり空": "GRAY SKY", "雨がやむ": "RAIN STOPS",
        "日が差す": "SUNLIGHT", "晴れ": "CLEAR"},
    word={"ぽつぽつ": "drip,\ndrop", "金魚鉢": "goldfish\nbowl", "窓辺": "by the\nwindow", "水の輪ドロップ": "ripple", "ゆっくり泳ぐ": "swim\nslowly", "金魚鉢2": "round\nand round",
          "エレピのソロ": "solo", "雷の水の輪": "@雷", "雨の音": "listen", "どしゃぶり": "@どしゃぶり", "くもり空": "gray sky", "雨がやむ": "it\nstopped", "日が差す": "light", "晴れ": "@晴れ"},
    fxsec={"ぽつぽつ": 0.28, "金魚鉢": 0.5, "窓辺": 0.55, "水の輪ドロップ": 0.8, "ゆっくり泳ぐ": 0.5, "金魚鉢2": 0.62, "エレピのソロ": 0.55, "雷の水の輪": 0.9, "雨の音": 0.62,
           "どしゃぶり": 1.0, "くもり空": 0.26, "雨がやむ": 0.08, "日が差す": 0.0, "晴れ": 0.0},
    warmsec={"日が差す": 0.55, "晴れ": 1.0},
    pal=dict(page=(246, 248, 250), acc=(58, 110, 170), hot=(240, 112, 52), ans=(70, 150, 205), soft=(196, 222, 240), flash=(255, 206, 40)),
    layout="A", labels=dict(WIN="WINDOW / RAIN ON GLASS", G1="GOLDFISH BOWL", G2="RAIN GAUGE", G3="SKY / FORECAST", LOG="RAIN LOG / WHOLE SONG", ROLL="CALL / ANSWER ROLL", BOT="PUDDLE / SPECTRUM"),
    gadgets=("bowl", "gauge", "forecast"),
    gp=dict(wx={"ぽつぽつ": "drizzle", "雷の水の輪": "thunder", "どしゃぶり": "heavy", "くもり空": "cloud", "雨がやむ": "cloud", "日が差す": "sun_cloud", "晴れ": "sun"}),
    srcw=dict(scene=4, line=1, print=2, sticker=1), seed=6060,
    first={"ぽつぽつ": ("line", "all"), "金魚鉢": ("scene", "all"), "窓辺": ("print", "frame"), "水の輪ドロップ": ("sticker", "fit"), "ゆっくり泳ぐ": ("scene", "girl"), "金魚鉢2": ("sticker", "fit"),
           "エレピのソロ": ("print", "girl"), "雷の水の輪": ("line", "all"), "雨の音": ("scene", "street"), "どしゃぶり": ("scene", "face"), "くもり空": ("print", "frame"),
           "雨がやむ": ("scene", "all"), "日が差す": ("print", "girl"), "晴れ": ("print", "frame")},
    slow=("ゆっくり泳ぐ", "雨がやむ", "日が差す", "晴れ", "くもり空"), tint=((30, 50, 80), (220, 235, 245)), tintname="RAIN BLUE", wfx="rain", log="bars", roll="roll", mix="seg", bot="puddle",
    trans="mosaic", bgpat="v", box="cut", label="fill", wordfont="sans", wordpos=0.58, wclock=clock(16, 12, 6), monop=0.22, mosp=0.2, tintp=0.25)

SONGS["CC07"] = dict(
    mp3=mp3("CC07", "キャンディの歯車"), json=VB + "cc-07-haguruma-d1.json", title_en="CANDY GEARS", title_jp="キャンディの歯車",
    tech="CUTECORE × KAWAII FUTURE BASS  ·  7/4  ·  150 BPM  ·  Bb MAJOR  ·  BLINK / ROUND SYNTH  ·  NO VOCALS",
    main=("まるい音のシンセ",), ans=("こたえる",), sp=("矩形波の点滅",), mainname="SYNTH",
    en={"始業ベル": "START BELL", "歯車のフック": "GEAR HOOK", "工場のひみつ": "FACTORY SECRET", "ぜんまい": "MAINSPRING", "カチン": "CLINK", "ひそひそ": "WHISPERS", "ゆっくり回る": "SLOW TURN",
        "ベルトコンベア": "CONVEYOR", "カチン2": "CLINK II", "飴の歯車": "CANDY GEAR", "ひそひそ2": "WHISPERS II", "夜の作業場": "NIGHT SHIFT", "ゆっくり回る2": "SLOW TURN II",
        "カチン3": "CLINK III", "飴の歯車2": "CANDY GEAR II", "にせ": "FAKE END", "冷えるまで": "COOLING DOWN", "こわれる": "BREAKDOWN"},
    word={"始業ベル": "@始業", "歯車のフック": "tick\ntock", "工場のひみつ": "top\nsecret", "ぜんまい": "wind\nit up", "カチン": "CLINK!", "ひそひそ": "shh", "ゆっくり回る": "round\nand round",
          "ベルトコンベア": "next!", "カチン2": "CLINK!!", "飴の歯車": "sweet\ngear", "ひそひそ2": "shhh", "夜の作業場": "night\nshift", "ゆっくり回る2": "slowly",
          "カチン3": "CLINK!!!", "飴の歯車2": "one\ntooth\nmissing", "にせ": "...", "冷えるまで": "cool\ndown", "こわれる": "@こわれる"},
    fxsec={"始業ベル": 0.5, "歯車のフック": 0.9, "工場のひみつ": 0.5, "ぜんまい": 0.6, "カチン": 1.0, "ひそひそ": 0.3, "ゆっくり回る": 0.4, "ベルトコンベア": 0.8, "カチン2": 1.0,
           "飴の歯車": 0.9, "ひそひそ2": 0.3, "夜の作業場": 0.5, "ゆっくり回る2": 0.4, "カチン3": 1.0, "飴の歯車2": 0.9, "にせ": 0.2, "冷えるまで": 0.4, "こわれる": 0.7},
    warmsec={"冷えるまで": 0.5},
    pal=dict(page=(250, 247, 242), acc=(180, 110, 60), hot=(230, 80, 120), ans=(90, 160, 150), soft=(245, 228, 210), flash=(255, 200, 80)),
    layout="D", labels=dict(WIN="WINDOW / FACTORY", G1="CANDY GEAR / 7 TEETH", G2="CONVEYOR", G3="7/4 LAMPS", LOG="SHIFT LOG / WHOLE SONG", ROLL="SYNTH / FM EP ROLL", BOT="WATERFALL"),
    gadgets=("gear7", "conveyor", "lamps"), gp=dict(heads=(0, 2, 4), meter="7/4 = 2 + 2 + 3"),
    srcw=dict(scene=3, line=2, print=2, sticker=1), seed=707, first={"始業ベル": ("print", "frame"), "こわれる": ("line", "all"), "夜の作業場": ("line", "face")},
    slow=("ゆっくり回る", "ゆっくり回る2", "冷えるまで", "ひそひそ", "ひそひそ2"), tint=((60, 30, 20), (255, 225, 180)), tintname="CARAMEL", wfx="gears", log="blocks", roll="roll", bot="waterfall",
    trans="wipe", bgpat="h", box="square", label="outline", wordfont="mono", wordpos=0.55, wclock=clock(21, 0, 8), monop=0.2, mosp=0.2, tintp=0.4)

SONGS["CC08"] = dict(
    mp3=mp3("CC08", "ひみつの交換日記"), json=VB + "cc-08-koukan-d1.json", title_en="OUR SECRET DIARY", title_jp="ひみつの交換日記",
    tech="CUTECORE × KAWAII FUTURE BASS  ·  FUNK 16THS  ·  118 BPM  ·  D MAJOR  ·  CLEAN L/R/LEAD GUITAR / FM E.PIANO  ·  NO VOCALS",
    main=("リードギター",), ans=("FM の電子ピアノ（右手",), sp=("効果音2",), mainname="GUITAR",
    en={"ギターのソロ": "GUITAR SOLO", "きのうのこと": "YESTERDAY", "にせ": "FAKE", "ないしょ": "HUSH", "交換日記": "THE DIARY", "ないしょの話": "SECRET TALK", "ばれそう": "ALMOST CAUGHT",
        "どきどき": "HEARTBEAT", "返事がきた": "A REPLY", "返事を待つ": "WAITING", "交換日記2": "THE DIARY II", "にせ2": "FAKE II", "しーっ": "SHH", "夜": "NIGHT",
        "見せたくない": "DON'T LOOK", "返事がきた2": "A REPLY II", "明日へ": "TO TOMORROW", "最後のページ": "LAST PAGE", "交換日記3": "THE DIARY III"},
    word={"ギターのソロ": "dear...", "きのうのこと": "yesterday", "にせ": "not that", "ないしょ": "@ないしょ", "交換日記": "your turn", "ないしょの話": "just\nbetween us",
          "ばれそう": "uh oh", "どきどき": "@どきどき", "返事がきた": "you\nwrote back", "返事を待つ": "waiting...", "交換日記2": "my turn", "にせ2": "nope", "しーっ": "shh!",
          "夜": "good\nnight", "見せたくない": "don't\nlook", "返事がきた2": "again!", "明日へ": "see you\ntomorrow", "最後のページ": "last\npage", "交換日記3": "*snap*"},
    fxsec={"ギターのソロ": 0.4, "きのうのこと": 0.5, "にせ": 0.3, "ないしょ": 0.4, "交換日記": 0.8, "ないしょの話": 0.6, "ばれそう": 1.0, "どきどき": 0.9, "返事がきた": 0.8,
           "返事を待つ": 0.3, "交換日記2": 0.8, "にせ2": 0.3, "しーっ": 0.1, "夜": 0.35, "見せたくない": 0.6, "返事がきた2": 0.85, "明日へ": 0.6, "最後のページ": 0.5, "交換日記3": 0.9},
    warmsec={"明日へ": 0.5, "返事がきた": 0.3},
    pal=dict(page=(251, 250, 245), acc=(60, 90, 160), hot=(220, 90, 90), ans=(90, 170, 130), soft=(240, 236, 220), flash=(255, 250, 225)),
    layout="E", mirror=True, labels=dict(WIN="WINDOW / BETWEEN PAGES", G1="DIARY PAGE", G2="HEARTBEAT", G3="REPLY", LOG="PAGE LOG / WHOLE SONG", ROLL="GUITAR / E.PIANO", BOT="SCOPE / WAVE"),
    gadgets=("diary", "ecg", "mailbox"), gp=dict(secret=("ないしょ", "ないしょの話", "見せたくない"), doki=("どきどき", "ばれそう"), reply=("返事がきた", "返事がきた2")),
    srcw=dict(scene=2, line=2, print=3, sticker=1), seed=808, first={"ギターのソロ": ("print", "girl"), "しーっ": ("line", "face"), "夜": ("scene", "all")},
    slow=("返事を待つ", "夜", "しーっ"), tint=((40, 40, 70), (250, 240, 215)), tintname="INK", wfx="paper", log="line", roll="scatter", mix="seg", bot="scope", trans="wipe",
    bgpat="h", box="round", label="outline", wordfont="serif", wordpos=0.62, wclock=clock(21, 30, 4), monop=0.24, mosp=0.12, tintp=0.4)

SONGS["CC09"] = dict(
    mp3=mp3("CC09", "わたあめ流星群"), json=VB + "cc-09-wataame-d1.json", title_en="COTTON CANDY METEOR SHOWER", title_jp="わたあめ流星群",
    tech="CUTECORE × KAWAII FUTURE BASS  ·  2-STEP 140 BPM  ·  A MAJOR  ·  ROUND SYNTH / GLOCKENSPIEL  ·  NO VOCALS",
    main=("まるい音のシンセ",), ans=("こたえる",), sp=("グロッケン（星が降る",), mainname="SYNTH",
    en={"わたあめのフック": "COTTON CANDY HOOK", "夜店": "NIGHT STALLS", "流れ星ドロップ": "METEOR DROP", "流れ星": "SHOOTING STARS", "しずかな丘": "QUIET HILL", "星くずドロップ": "STARDUST DROP",
        "ひそひそ": "WHISPERS", "雲の上": "ABOVE THE CLOUDS", "わたあめのフック2": "COTTON HOOK II", "願いごと": "A WISH", "夜明け前": "BEFORE DAWN", "星が近づく": "STARS COME CLOSER",
        "大流星": "THE BIG ONE", "見上げる": "LOOK UP", "帰り道": "WAY HOME", "流れ星2": "SHOOTING STARS II"},
    word={"わたあめのフック": "fluffy", "夜店": "festival", "流れ星ドロップ": "@流れ星", "流れ星": "make a\nwish", "しずかな丘": "quiet", "星くずドロップ": "stardust",
          "ひそひそ": "did you\nsee it?", "雲の上": "so high", "わたあめのフック2": "sweet\nsky", "願いごと": "@願いごと", "夜明け前": "almost\nmorning", "星が近づく": "closer",
          "大流星": "WOW", "見上げる": "look up", "帰り道": "way home", "流れ星2": "one\nmore"},
    fxsec={"わたあめのフック": 0.8, "夜店": 0.5, "流れ星ドロップ": 1.0, "流れ星": 0.8, "しずかな丘": 0.3, "星くずドロップ": 1.0, "ひそひそ": 0.3, "雲の上": 0.6, "わたあめのフック2": 0.8,
           "願いごと": 0.5, "夜明け前": 0.4, "星が近づく": 0.8, "大流星": 1.0, "見上げる": 0.4, "帰り道": 0.4, "流れ星2": 0.7},
    warmsec={"夜明け前": 0.3, "帰り道": 0.4},
    pal=dict(page=(245, 245, 252), acc=(110, 90, 200), hot=(255, 110, 175), ans=(90, 200, 230), soft=(225, 220, 250), flash=(255, 240, 170)),
    layout="C", mirror=True, labels=dict(WIN="WINDOW / NIGHT SKY", G1="SHOOTING STARS", G2="WISH COUNT", G3="STAR MAP", LOG="STAR LOG / WHOLE SONG", ROLL="SYNTH / GLOCKEN", BOT="WATERFALL / SKY"),
    gadgets=("meteors", "wishes", "constellation"), gp=dict(big=("大流星",)),
    srcw=dict(scene=3, line=2, print=2, sticker=2), seed=909, first={"大流星": ("line", "all"), "見上げる": ("scene", "wires"), "願いごと": ("print", "face")},
    slow=("しずかな丘", "ひそひそ", "見上げる", "帰り道"), tint=((20, 20, 60), (255, 200, 230)), tintname="NIGHT", wfx="stars", log="dots", roll="roll", mix="radar", bot="waterfall",
    trans="fade", bgpat="dots", box="round", label="fill", wordfont="sans", wordpos=0.64, jpside="right", wclock=clock(20, 30, 5), monop=0.16, mosp=0.14, tintp=0.55)

SONGS["CC10"] = dict(
    mp3=mp3("CC10", "ペンギンの非常ベル"), json=VB + "cc-10-penguin-d1.json", title_en="THE PENGUIN'S ALARM BELL", title_jp="ペンギンの非常ベル",
    tech="CUTECORE × KAWAII FUTURE BASS  ·  3-3-2  ·  134 BPM  ·  C MAJOR  ·  DX E.PIANO / FORMANT SIREN  ·  NO VOCALS",
    main=("DX の電子ピアノ（旋律",), ans=("こたえる",), sp=("サイレン",), mainname="DX EP",
    en={"水族館の夜": "AQUARIUM NIGHT", "よちよち": "WADDLE", "ぴーぽー": "PEE-POH", "みんなで行進": "MARCH", "非常ベル": "ALARM!", "大さわぎ": "CHAOS", "氷の上": "ON THE ICE",
        "ぴーぽーフック": "PEE-POH HOOK", "水の中": "UNDERWATER", "飼育員さん": "THE KEEPER", "ぴーぽー2": "PEE-POH II", "こわれたサイレン": "BROKEN SIREN", "ひそひそ": "WHISPERS",
        "ぴーぽーMAX": "PEE-POH MAX", "どうしよう": "WHAT NOW", "すべって転ぶ": "SLIP!", "ゆっくり": "SLOWLY", "ベルを止める": "STOP THE BELL"},
    word={"水族館の夜": "shh...", "よちよち": "waddle\nwaddle", "ぴーぽー": "@ぴーぽー", "みんなで行進": "march!", "非常ベル": "@非常ベル", "大さわぎ": "chaos", "氷の上": "slippery",
          "ぴーぽーフック": "pee\npoh", "水の中": "splash", "飼育員さん": "uh oh", "ぴーぽー2": "again!?", "こわれたサイレン": "brrzzt", "ひそひそ": "hide",
          "ぴーぽーMAX": "MAX", "どうしよう": "what\nnow?", "すべって転ぶ": "oops", "ゆっくり": "slowly...", "ベルを止める": "@ぴたっ"},
    fxsec={"水族館の夜": 0.2, "よちよち": 0.4, "ぴーぽー": 0.8, "みんなで行進": 0.7, "非常ベル": 1.0, "大さわぎ": 1.0, "氷の上": 0.4, "ぴーぽーフック": 0.9, "水の中": 0.4,
           "飼育員さん": 0.5, "ぴーぽー2": 0.9, "こわれたサイレン": 1.0, "ひそひそ": 0.2, "ぴーぽーMAX": 1.0, "どうしよう": 0.4, "すべって転ぶ": 0.7, "ゆっくり": 0.3, "ベルを止める": 0.5},
    pal=dict(page=(246, 250, 252), acc=(40, 120, 190), hot=(230, 60, 60), ans=(60, 180, 170), soft=(210, 235, 250), flash=(255, 80, 80)),
    layout="E", labels=dict(WIN="WINDOW / AQUARIUM CAM", G1="ALARM BELL", G2="PENGUIN MARCH", G3="SIREN PITCH", LOG="ALARM LOG / WHOLE SONG", ROLL="DX EP / FORMANT", BOT="SPECTRUM"),
    gadgets=("bell", "penguins", "sirenwave"), gp=dict(ring=("非常ベル", "大さわぎ", "ぴーぽーMAX", "こわれたサイレン"), quiet=("水族館の夜", "ひそひそ", "ゆっくり"), fall=("すべって転ぶ",), broken=("こわれたサイレン",)),
    srcw=dict(scene=3, line=1, print=1, sticker=3), seed=1010, first={"非常ベル": ("sticker", "fit"), "水族館の夜": ("scene", "all"), "ベルを止める": ("print", "frame")},
    slow=("水族館の夜", "ひそひそ", "ゆっくり"), tint=((10, 40, 80), (200, 240, 255)), tintname="AQUA", wfx="siren", log="blocks", roll="roll", mix="cols", bot="bars", trans="slice",
    bgpat="grid", box="cut", label="fill", wordfont="mono", wordpos=0.56, wclock=clock(2, 10, 5), monop=0.2, mosp=0.22, tintp=0.45, flashbg=(255, 210, 210), crushinv=True)

SONGS["CC11"] = dict(
    mp3=mp3("CC11", "楽譜から逃げた音符"), json=VB + "cc-11-onpu-d1.json", title_en="THE NOTES THAT RAN AWAY", title_jp="楽譜から逃げた音符",
    tech="CUTECORE × KAWAII FUTURE BASS × PIANO  ·  148 BPM  ·  Eb MAJOR  ·  PIANO / FM E.PIANO  ·  NO VOCALS",
    main=("ピアノ右手（旋律",), ans=("ピアノ左手",), sp=("逃げる音符",), mainname="PIANO",
    en={"練習曲": "ETUDE", "そわそわ": "FIDGETY", "気づく": "NOTICED", "追いかけっこ": "CHASE", "譜面台の下": "UNDER THE STAND", "かくれんぼ": "HIDE & SEEK", "追いかけっこ2": "CHASE II",
        "逃げた音符": "RUNAWAY NOTES", "ピアノの裏": "BEHIND THE PIANO", "にせ": "FAKE", "言いわけ": "EXCUSES", "ピアノのソロ": "PIANO SOLO", "つかまえた？": "GOT YOU?",
        "逃げた！": "ESCAPED!", "追いかけっこ3": "CHASE III", "しーっ": "SHH", "見失う": "LOST", "ならびなおす": "LINE UP", "前よりいい曲": "BETTER SONG", "楽譜にもどる": "BACK TO THE PAGE"},
    word={"練習曲": "etude\nno.1", "そわそわ": "?", "気づく": "!", "追いかけっこ": "@待て", "譜面台の下": "under\nhere?", "かくれんぼ": "hide", "追いかけっこ2": "run!",
          "逃げた音符": "♪ gone", "ピアノの裏": "behind?", "にせ": "nope", "言いわけ": "but...", "ピアノのソロ": "solo", "つかまえた？": "got\nyou?", "逃げた！": "@逃げた",
          "追いかけっこ3": "faster", "しーっ": "shh", "見失う": "where?", "ならびなおす": "line\nup", "前よりいい曲": "better\nthan\nbefore", "楽譜にもどる": "fine."},
    fxsec={"練習曲": 0.3, "そわそわ": 0.4, "気づく": 0.6, "追いかけっこ": 0.9, "譜面台の下": 0.4, "かくれんぼ": 0.4, "追いかけっこ2": 0.9, "逃げた音符": 1.0, "ピアノの裏": 0.4,
           "にせ": 0.2, "言いわけ": 0.5, "ピアノのソロ": 0.6, "つかまえた？": 0.8, "逃げた！": 1.0, "追いかけっこ3": 1.0, "しーっ": 0.05, "見失う": 0.3, "ならびなおす": 0.5,
           "前よりいい曲": 0.8, "楽譜にもどる": 0.4},
    warmsec={"前よりいい曲": 0.4, "楽譜にもどる": 0.3},
    pal=dict(page=(250, 250, 248), acc=(40, 40, 50), hot=(230, 90, 60), ans=(60, 140, 220), soft=(232, 232, 236), flash=(255, 210, 70)),
    layout="D", mirror=True, labels=dict(WIN="WINDOW / MUSIC ROOM", G1="ESCAPED NOTES", G2="KEYBOARD", G3="HIDE & SEEK RADAR", LOG="CHASE LOG / WHOLE SONG", ROLL="STAFF / PIANO + RUNAWAY", BOT="DOT METER"),
    gadgets=("escapestaff", "keyboard", "hideseek"), gp=dict(),
    srcw=dict(scene=2, line=3, print=2, sticker=2), seed=1111, first={"練習曲": ("line", "all"), "しーっ": ("line", "face"), "楽譜にもどる": ("print", "frame")},
    slow=("練習曲", "譜面台の下", "かくれんぼ", "見失う"), tint=((20, 20, 25), (245, 240, 225)), tintname="SHEET", wfx="notes", log="bars", roll="staff", bot="dots", trans="mosaic",
    bgpat="h", box="square", label="outline", wordfont="serif", wordpos=0.6, wclock=clock(19, 45, 5), monop=0.3, mosp=0.16, tintp=0.35)

SONGS["CC12"] = dict(
    mp3=mp3("CC12", "おやすみの手前"), json=VB + "cc-12-oyasumi-d1.json", title_en="JUST BEFORE GOODNIGHT", title_jp="おやすみの手前",
    tech="CUTECORE × KAWAII FUTURE BASS  ·  LAID-BACK HALF TIME  ·  98 BPM  ·  Db MAJOR  ·  FM E.PIANO / SINE  ·  NO VOCALS",
    main=("FM の電子ピアノ（右手",), ans=("こたえる",), sp=("ほどけて落ちた",), mainname="LULLABY",
    en={"こわれたオルゴール": "BROKEN MUSIC BOX", "子守歌": "LULLABY", "まぶたが重い": "HEAVY EYES", "子守歌2": "LULLABY II", "羊を数える": "COUNTING SHEEP", "夢の入口": "DREAM GATE",
        "しずかな部屋": "QUIET ROOM", "悪夢": "NIGHTMARE", "夢のソロ": "DREAM SOLO", "目がさめかける": "ALMOST AWAKE", "子守歌3": "LULLABY III", "まぶたが重い2": "HEAVY EYES II", "おやすみ": "GOODNIGHT"},
    word={"こわれたオルゴール": "click...", "子守歌": "lullaby", "まぶたが重い": "so\nsleepy", "子守歌2": "hush", "羊を数える": "1, 2, 3", "夢の入口": "drifting", "しずかな部屋": "...",
          "悪夢": "@悪夢", "夢のソロ": "dream", "目がさめかける": "not yet", "子守歌3": "close\nyour eyes", "まぶたが重い2": "zzz", "おやすみ": "@おやすみ"},
    fxsec={"こわれたオルゴール": 0.6, "子守歌": 0.7, "まぶたが重い": 0.55, "子守歌2": 0.6, "羊を数える": 0.5, "夢の入口": 0.4, "しずかな部屋": 0.25, "悪夢": 1.0, "夢のソロ": 0.5,
           "目がさめかける": 0.7, "子守歌3": 0.45, "まぶたが重い2": 0.25, "おやすみ": 0.1},
    pal=dict(page=(242, 243, 250), acc=(90, 100, 160), hot=(200, 120, 160), ans=(130, 170, 210), soft=(225, 228, 245), flash=(150, 40, 70)),
    layout="A", labels=dict(WIN="WINDOW / UNDER THE BLANKET", G1="COUNTING SHEEP", G2="MOON PHASE", G3="SLEEP DEPTH", LOG="SLEEP LOG / WHOLE SONG", ROLL="LULLABY / SINE", BOT="SPECTRUM / MIRROR"),
    gadgets=("sheep", "moonphase", "sleepdepth"), gp=dict(sheep_from="羊を数える", nightmare=("悪夢",)),
    srcw=dict(scene=2, line=2, print=3, sticker=1), seed=1212, first={"こわれたオルゴール": ("print", "frame"), "悪夢": ("line", "face"), "おやすみ": ("print", "face")},
    slow=("しずかな部屋", "まぶたが重い", "まぶたが重い2", "おやすみ", "夢の入口"), tint=((25, 25, 55), (220, 215, 240)), tintname="DREAM", wfx="sleep", log="line", roll="scatter", mix="radar",
    bot="mirror", trans="fade", bgpat="diag", box="round", label="outline", wordfont="serif", wordpos=0.66, jpside="right", wclock=clock(22, 40, 3), monop=0.2, mosp=0.1, tintp=0.5,
    flashbg=(60, 10, 40), crf=26)

# 2026-12-03 人間「下書きのままにのインスタ用動画を作成して」→ SC01（シティポップ × ファンク・エレクトロ）。
#   物語（夜、送れないメッセージを書いては消す）に合わせて、下書き・送信ボタン・打つ速さの計器を新しく作った
SONGS["SC01"] = dict(
    mp3="/mnt/user-data/outputs/vt3/all/SC01 下書きのまま（BGM・仮）v1.mp3", json=VB + "sc-01-shitagaki-v1.json", title_en="SAVED AS DRAFT", title_jp="下書きのまま",
    tech="CITY POP × FUNK ELECTRO  ·  105 BPM  ·  B MAJOR (E ⇄ G#m)  ·  FM E.PIANO / ROUND SYNTH  ·  NO VOCALS",
    main=("まるい音のシンセ",), ans=("電子ピアノ（右手・主題）1",), sp=("カーソルの点滅",), mainname="SYNTH",
    en={"点滅": "CURSOR BLINK", "書き出し": "FIRST WORDS", "フック": "HOOK", "書きたいこと": "WHAT I WANT TO SAY", "ドロップ1": "DROP 1", "消す1": "DELETE", "ほんとうの一行": "THE TRUE LINE",
        "迷い": "HESITATION", "送信ボタン": "SEND BUTTON", "ドロップ2": "DROP 2", "やめる": "NEVER MIND", "それでも": "STILL", "保存": "SAVE"},
    word={"点滅": "|", "書き出し": "hey...", "フック": "@元気？", "書きたいこと": "so much\nto say", "ドロップ1": "type\ntype", "消す1": "delete", "ほんとうの一行": "the\ntruth",
          "迷い": "should I?", "送信ボタン": "@送信", "ドロップ2": "almost", "やめる": "never\nmind", "それでも": "still...", "保存": "@下書き"},
    fxsec={"点滅": 0.3, "書き出し": 0.5, "フック": 0.8, "書きたいこと": 0.6, "ドロップ1": 0.9, "消す1": 0.4, "ほんとうの一行": 0.7, "迷い": 0.3, "送信ボタン": 0.8, "ドロップ2": 1.0,
           "やめる": 0.3, "それでも": 0.7, "保存": 0.2},
    warmsec={"それでも": 0.5, "保存": 0.4},
    pal=dict(page=(244, 245, 250), acc=(70, 90, 180), hot=(235, 95, 130), ans=(70, 175, 190), soft=(222, 228, 248), flash=(255, 236, 245)),
    layout="C", mirror=True, labels=dict(WIN="WINDOW / LATE NIGHT", G1="DRAFT", G2="SEND?", G3="TYPING SPEED", LOG="DRAFT LOG / WHOLE SONG", ROLL="SYNTH / E.PIANO", BOT="SPECTRUM / WATERFALL"),
    gadgets=("draftbox", "sendbtn", "typespeed"),
    gp=dict(type=("書き出し", "書きたいこと", "ほんとうの一行", "それでも"), erase=("消す1", "やめる"), saved=("保存",), near=("送信ボタン",), back=("やめる",)),
    srcw=dict(scene=2, line=2, print=2, sticker=2), seed=6101, first={"点滅": ("line", "face"), "送信ボタン": ("print", "frame"), "保存": ("scene", "all")},
    slow=("点滅", "迷い", "やめる", "保存"), tint=((25, 30, 70), (240, 225, 250)), tintname="SCREEN", wfx="dust", log="blocks", roll="roll", mix="radar", bot="waterfall", trans="fade",
    bgpat="v", box="cut", label="fill", wordfont="sans", wordpos=0.56, wclock=clock(1, 12, 3), monop=0.16, mosp=0.12, tintp=0.45, flashbg=(250, 235, 245))

# 2026-12-03 人間「午前1時の冷蔵庫のインスタ動画と情報ください」→ MN01（テトのウィスパーのボカロ・ローファイハウス）。
#   歌の曲なので、主旋律はテトの歌から読む（vocal_main）。物語の計器は新しく作った: 冷蔵庫の扉と灯り・コップの氷・冷蔵庫のうなりの波
SONGS["MN01"] = dict(
    mp3="/mnt/user-data/outputs/vt3/all/MN01 午前1時の冷蔵庫（歌：重音テト・仮）v3.mp3", json=VB + "mn-01-reizouko-v3vo.json", title_en="THE FRIDGE LIGHT AT 1 A.M.", title_jp="午前1時の冷蔵庫",
    tech="LO-FI HOUSE  ·  118 BPM  ·  G MINOR (CHORUS IN B♭)  ·  GLASS E.PIANO  ·  VOCAL: KASANE TETO (WHISPER)", vocal_main=True, kind_jp="歌：重音テト",
    main=("歌（重音テト）",), ans=("エレピのソロ",), sp=("氷の「カラン」",), mainname="TETO",
    en={"灯り": "FRIDGE LIGHT", "A1": "TYPE & DELETE", "サビ1": "STILL AWAKE", "止まる": "THE HUM STOPS", "間奏": "ICE", "A2": "NO READ RECEIPT", "サビ2": "STILL AWAKE 2",
        "ソロ": "E.PIANO SOLO", "Cメロ": "SEND", "サビ3": "A REPLY", "おわり": "CLOSE THE DOOR"},
    word={"灯り": "1:00 a.m.", "A1": "typing...", "サビ1": "still\nawake", "止まる": "...", "間奏": "clink", "A2": "unread", "サビ2": "still\nawake", "ソロ": "♪",
          "Cメロ": "@送信", "サビ3": "@おきてるよ", "おわり": "good\nnight"},
    fxsec={"灯り": 0.25, "A1": 0.4, "サビ1": 0.7, "止まる": 0.1, "間奏": 0.3, "A2": 0.4, "サビ2": 0.75, "ソロ": 0.6, "Cメロ": 0.25, "サビ3": 0.85, "おわり": 0.2},
    warmsec={"サビ3": 0.6, "おわり": 0.4},
    pal=dict(page=(238, 243, 247), acc=(55, 110, 150), hot=(232, 140, 70), ans=(95, 175, 205), soft=(220, 234, 244), flash=(255, 246, 228)),
    layout="D", mirror=False, labels=dict(WIN="WINDOW / KITCHEN, 1 A.M.", G1="FRIDGE", G2="ICE", G3="HUM", LOG="NIGHT LOG / WHOLE SONG", ROLL="TETO / E.PIANO", BOT="HUM SCOPE"),
    gadgets=("fridge", "icecubes", "humwave"),
    gp=dict(stop=("止まる",), close_t=240.97),
    srcw=dict(scene=3, line=1, print=2, sticker=1), seed=7101, first={"灯り": ("scene", "all"), "止まる": ("line", "face"), "サビ3": ("print", "frame")},
    slow=("灯り", "止まる", "Cメロ", "おわり"), tint=((20, 34, 52), (232, 244, 252)), tintname="FRIDGE", wfx="dust", log="line", roll="staff", mix="seg", bot="scope", trans="iris",
    bgpat="grid", box="cut", label="fill", wordfont="sans", wordpos=0.6, wclock=clock(1, 0, 3), monop=0.12, mosp=0.08, tintp=0.5, flashbg=(252, 244, 230))

# 2026-12-05 人間「（ソドムのリンゴの）映像も作って」→ PO04（近未来的な Kawaii future bass・インスト）。
#   物語（ネオンの街で完璧に光るリンゴ → かじると灰と煙）に合わせて、リンゴ・ネオンの看板・甘い匂いの計器を新しく作った
SONGS["PO04"] = dict(
    mp3="/mnt/user-data/outputs/vt3/all/PO04 ソドムのリンゴ（仮）v2.mp3", json=VB + "po-04-ringo-v2.json", title_en="APPLE OF SODOM", title_jp="ソドムのリンゴ",
    tech="FUTURISTIC KAWAII FUTURE BASS  ·  144 BPM  ·  G# MINOR (i ⇄ ♭II)  ·  BELL STACK / BENDING SAW  ·  NO VOCALS",
    main=("主役（曲がるのこぎり波）",), ans=("電子ピアノ（右手・主題）1",), sp=("リンゴの艶1",), mainname="SAW",
    en={"爆発": "EXPLOSION", "艶": "THE SHINE", "見つける": "FOUND IT", "フック": "HOOK", "甘い匂い": "SWEET SCENT", "ドロップ1": "DROP 1", "かじる": "THE BITE",
        "ほんとうの味": "TRUE TASTE", "迷い": "DOUBT", "もう一口": "ONE MORE BITE", "ドロップ2": "DROP 2", "手放す": "LET GO", "それでも美しい": "STILL BEAUTIFUL", "煙": "SMOKE"},
    word={"爆発": "BANG", "艶": "shine", "見つける": "@みつけた", "フック": "@きれい", "甘い匂い": "sweet", "ドロップ1": "glow", "かじる": "@ひと口", "ほんとうの味": "ash",
          "迷い": "...", "もう一口": "one\nmore", "ドロップ2": "smoke", "手放す": "let go", "それでも美しい": "@それでも", "煙": "fade"},
    fxsec={"爆発": 1.0, "艶": 0.4, "見つける": 0.5, "フック": 0.8, "甘い匂い": 0.6, "ドロップ1": 0.9, "かじる": 0.5, "ほんとうの味": 0.8, "迷い": 0.3, "もう一口": 0.6,
           "ドロップ2": 1.0, "手放す": 0.4, "それでも美しい": 0.7, "煙": 0.2},
    warmsec={"それでも美しい": 0.5},
    pal=dict(page=(246, 242, 248), acc=(200, 40, 120), hot=(225, 40, 70), ans=(60, 170, 200), soft=(244, 222, 236), flash=(255, 232, 244)),
    layout="A", mirror=False, labels=dict(WIN="WINDOW / NEON CITY", G1="THE APPLE", G2="NEON SIGN", G3="SWEET SCENT", LOG="NIGHT LOG / WHOLE SONG", ROLL="SAW / E.PIANO", BOT="SPECTRUM / MIRROR"),
    gadgets=("sodom_apple", "sodom_neon", "sodom_scent"),
    gp=dict(bite="かじる"),
    srcw=dict(scene=3, line=1, print=2, sticker=2), seed=4401, first={"爆発": ("scene", "all"), "かじる": ("print", "frame"), "煙": ("line", "face")},
    slow=("艶", "迷い", "手放す", "煙"), tint=((40, 10, 40), (250, 220, 240)), tintname="NEON", wfx="stars", log="bars", roll="scatter", mix="cols", bot="mirror", trans="slice",
    bgpat="diag", box="cut", label="fill", wordfont="sans", wordpos=0.58, wclock=clock(23, 47, 2), monop=0.12, mosp=0.1, tintp=0.5, flashbg=(255, 232, 244))

# ===== 2026-12-05 人間「0.5秒の一目惚れをインスタ動画で作って」「叫んでしまえばもインスタ動画」「半分だけ（＝半音だけの迷い）のインスタ動画」 =====
SONGS["PO10"] = dict(
    mp3="/mnt/user-data/outputs/0.5秒の一目ぼれ（仮）30秒.mp3", json=VB + "po-10-hitomebore-v2.json", title_en="LOVE AT 0.5 SEC", title_jp="0.5秒の一目ぼれ",
    tech="KAWAII FUTURE BASS  ·  160 BPM  ·  F# MINOR (m9 · maj9 · maj7#11)  ·  HARDCORE LEAD / TAPE STOP  ·  NO VOCALS",
    main=("主役（ハードコアのシンセ）",), ans=("矩形波のプラック（16分の連打）",), sp=("テープが止まる和音1",), mainname="LEAD",
    en={"目が合う": "EYES MEET", "はねる": "HEART JUMPS", "止まる": "TIME STOPS", "落ちる": "FALLING", "息をのむ": "BREATHLESS", "もう一度": "ONE MORE LOOK"},
    word={"目が合う": "@あ", "はねる": "jump", "止まる": "stop", "落ちる": "@すき", "息をのむ": "...", "もう一度": "@もう一回"},
    fxsec={"目が合う": 0.9, "はねる": 0.8, "止まる": 0.3, "落ちる": 1.0, "息をのむ": 0.4, "もう一度": 0.9},
    warmsec={"落ちる": 0.5},
    pal=dict(page=(250, 244, 246), acc=(235, 90, 150), hot=(250, 60, 110), ans=(90, 150, 240), soft=(252, 226, 236), flash=(255, 236, 244)),
    layout="C", mirror=False, labels=dict(WIN="WINDOW / 0.5 SEC", G1="THE EYE", G2="STOPWATCH", G3="HEARTBEAT", LOG="LOOK LOG / 30 SEC", ROLL="LEAD / PLUCK", BOT="SCOPE / HEART"),
    gadgets=("hito_eye", "hito_watch", "hito_heart"),
    gp={}, srcw=dict(scene=2, line=2, print=2, sticker=2), seed=1001, first={"目が合う": ("scene", "face"), "止まる": ("line", "face"), "落ちる": ("print", "all")},
    slow=("止まる", "息をのむ"), tint=((60, 20, 50), (255, 225, 235)), tintname="BLUSH", wfx="halftone", log="dots", roll="staff", mix="radar", bot="scope", trans="iris",
    bgpat="dots", box="square", label="outline", wordfont="mono", wordpos=0.55, wclock=clock(16, 5, 1), monop=0.12, mosp=0.1, tintp=0.5, flashbg=(255, 236, 244))

SONGS["PO09"] = dict(
    mp3="/mnt/user-data/outputs/叫んでしまえば（仮）v12・流れる旋律×キュートコア.mp3", json=VB + "po-09-sakebu-v12.json", title_en="IF I JUST SHOUT IT", title_jp="叫んでしまえば",
    tech="KAWAII FUTURE BASS × CUTECORE  ·  145 BPM (HALF-TIME)  ·  B♭ MAJOR  ·  TOY PIANO / MUSIC BOX / MEGAPHONE SYNTH  ·  NO VOCALS",
    main=("主役（ヴァース・声のようなシンセ）", "主役（サビ・夢のシンセ）"), ans=("トイピアノ（キュートコア）",), sp=("叫び声のシンセ（メガホン）",), mainname="VOICE",
    en={"トイピアノ": "TOY PIANO", "見ているだけ": "JUST WATCHING", "近づく": "CLOSER", "好きだ": "I LIKE YOU", "駆けまわる": "RUNNING", "言えなかった日々": "UNSAID DAYS",
        "もう一度": "ONCE MORE", "叫ぶ": "SHOUT", "本音": "TRUE FEELINGS", "届く": "IT REACHES", "静けさ": "QUIET"},
    word={"トイピアノ": "toy", "見ているだけ": "@みてるだけ", "近づく": "closer", "好きだ": "@すきだ", "駆けまわる": "run", "言えなかった日々": "...",
          "もう一度": "again", "叫ぶ": "@さけぶ", "本音": "true", "届く": "@とどいた", "静けさ": "shh"},
    fxsec={"トイピアノ": 0.5, "見ているだけ": 0.4, "近づく": 0.6, "好きだ": 1.0, "駆けまわる": 0.8, "言えなかった日々": 0.3, "もう一度": 0.6, "叫ぶ": 1.0, "本音": 0.7, "届く": 0.9, "静けさ": 0.2},
    warmsec={"届く": 0.5},
    pal=dict(page=(246, 246, 252), acc=(120, 90, 230), hot=(255, 90, 160), ans=(255, 190, 60), soft=(232, 228, 252), flash=(250, 240, 255)),
    layout="E", mirror=True, labels=dict(WIN="WINDOW / SCHOOL ROOF", G1="MEGAPHONE", G2="VOICE LEVEL", G3="THE WORDS", LOG="SHOUT LOG / WHOLE SONG", ROLL="VOICE / TOY PIANO", BOT="LEVEL BARS"),
    gadgets=("sakebu_mega", "sakebu_meter", "sakebu_type"),
    gp={}, srcw=dict(scene=2, line=2, print=1, sticker=3), seed=909, first={"トイピアノ": ("sticker", "all"), "見ているだけ": ("line", "face"), "好きだ": ("scene", "all")},
    slow=("トイピアノ", "言えなかった日々", "静けさ"), tint=((30, 20, 60), (240, 232, 255)), tintname="MEGAPHONE", wfx="siren", log="line", roll="roll", mix="seg", bot="bars", trans="wipe",
    bgpat="grid", box="round", label="fill", wordfont="sans", wordpos=0.6, wclock=clock(15, 40, 2), monop=0.1, mosp=0.1, tintp=0.45, flashbg=(250, 240, 255))

SONGS["PO08"] = dict(
    mp3="/mnt/user-data/outputs/半音だけの迷い（仮）v7.mp3", json=VB + "po-08-hanon-v7.json", title_en="JUST A SEMITONE OF DOUBT", title_jp="半音だけの迷い",
    tech="KAWAII FUTURE BASS  ·  150 BPM  ·  E ⇄ E♭ (ONE SEMITONE)  ·  WHISTLE-BORN MELODY / DOUBT BELL  ·  NO VOCALS",
    main=("主役（口笛の録音から・声のようなシンセ）",), ans=("DX のプラック（連打）",), sp=("迷いのベル（ミ⇄ミ♭・ミ⇄レ♯）",), mainname="WHISTLE",
    en={"ひとりで想う": "ALONE, THINKING", "言えない": "CAN'T SAY IT", "高く跳ぶ": "JUMP HIGH", "近づく": "CLOSER", "好き": "I LIKE YOU", "ふたりで歩く": "WALKING AS TWO",
        "もう一度": "ONCE MORE", "伝わる": "IT GETS THROUGH", "迷い": "DOUBT", "本当の気持ち": "TRUE FEELINGS", "愛になる": "IT BECOMES LOVE", "ふたりの静けさ": "QUIET FOR TWO"},
    word={"ひとりで想う": "@ひとり", "言えない": "...", "高く跳ぶ": "jump", "近づく": "closer", "好き": "@すき", "ふたりで歩く": "@ふたり", "もう一度": "again",
          "伝わる": "@つたわる", "迷い": "E / E♭", "本当の気持ち": "true", "愛になる": "@あい", "ふたりの静けさ": "hush"},
    fxsec={"ひとりで想う": 0.3, "言えない": 0.5, "高く跳ぶ": 0.9, "近づく": 0.6, "好き": 1.0, "ふたりで歩く": 0.7, "もう一度": 0.6, "伝わる": 0.9, "迷い": 0.4, "本当の気持ち": 0.6,
           "愛になる": 1.0, "ふたりの静けさ": 0.2},
    warmsec={"愛になる": 0.5, "ふたりで歩く": 0.3},
    pal=dict(page=(248, 246, 240), acc=(70, 150, 140), hot=(230, 100, 80), ans=(200, 160, 60), soft=(232, 242, 238), flash=(250, 248, 236)),
    layout="D", mirror=True, labels=dict(WIN="WINDOW / CROSSWALK", G1="E OR E♭", G2="THE SCALE", G3="FOOTSTEPS", LOG="DOUBT LOG / WHOLE SONG", ROLL="WHISTLE / DX PLUCK", BOT="PUDDLE"),
    gadgets=("hanon_keys", "hanon_scale", "hanon_steps"),
    gp={}, srcw=dict(scene=3, line=1, print=2, sticker=1), seed=808, first={"ひとりで想う": ("line", "face"), "高く跳ぶ": ("scene", "all"), "迷い": ("print", "frame")},
    slow=("ひとりで想う", "迷い", "ふたりの静けさ"), tint=((20, 50, 50), (236, 248, 242)), tintname="SEMITONE", wfx="paper", log="blocks", roll="scatter", mix="cols", bot="puddle", trans="fade",
    bgpat="h", box="cut", label="outline", wordfont="serif", wordpos=0.57, wclock=clock(7, 50, 2), monop=0.1, mosp=0.1, tintp=0.45, flashbg=(250, 248, 236))

# ===== 2026-12-05 人間「海図にない大陸もインスタ動画」 =====
SONGS["PO11"] = dict(
    mp3="/mnt/user-data/outputs/海図にない大陸へ（仮）v1.mp3", json=VB + "po-11-atlantis-v1.json", title_en="TO A CONTINENT NOT ON ANY MAP", title_jp="海図にない大陸へ",
    tech="KAWAII FUTURE BASS  ·  140 BPM  ·  D MINOR → F MAJOR  ·  22 SOUNDS / SONAR PING / GLASS BELL  ·  NO VOCALS",
    main=("主役（夢のシンセ）",), ans=("ガラスのベル（石板）",), sp=("ソナーの「ピン」（この曲だけの音）",), mainname="DREAM",
    en={"海の底": "SEA FLOOR", "光る石板": "GLOWING TABLET", "出航": "SET SAIL", "渦": "WHIRLPOOL", "大陸が浮かぶ": "THE LAND RISES", "遺跡の回廊": "RUIN CORRIDOR",
        "守り神": "GUARDIAN", "大陸が浮かぶ2": "THE LAND RISES II", "沈んだ王国": "SUNKEN KINGDOM", "冒険が始まる": "THE ADVENTURE BEGINS", "水平線": "HORIZON"},
    word={"海の底": "deep", "光る石板": "@ひかる", "出航": "@しゅっこう", "渦": "spin", "大陸が浮かぶ": "@あらわれた", "遺跡の回廊": "ruins", "守り神": "guard",
          "大陸が浮かぶ2": "land", "沈んだ王国": "...", "冒険が始まる": "@ぼうけん", "水平線": "far"},
    fxsec={"海の底": 0.3, "光る石板": 0.5, "出航": 0.8, "渦": 0.7, "大陸が浮かぶ": 1.0, "遺跡の回廊": 0.5, "守り神": 0.8, "大陸が浮かぶ2": 1.0, "沈んだ王国": 0.3, "冒険が始まる": 1.0, "水平線": 0.3},
    warmsec={"大陸が浮かぶ": 0.5, "冒険が始まる": 0.5},
    pal=dict(page=(240, 246, 248), acc=(30, 140, 150), hot=(230, 150, 40), ans=(90, 200, 220), soft=(222, 238, 242), flash=(236, 250, 252)),
    layout="B" if False else "C", mirror=True, labels=dict(WIN="WINDOW / DEEP SEA", G1="SONAR", G2="DEPTH", G3="THE TABLET", LOG="VOYAGE LOG / WHOLE SONG", ROLL="DREAM / GLASS BELL", BOT="WAVE / RADAR"),
    gadgets=("atl_sonar", "atl_depth", "atl_tablet"),
    gp={}, srcw=dict(scene=3, line=1, print=2, sticker=1), seed=1111, first={"海の底": ("scene", "all"), "光る石板": ("print", "frame"), "出航": ("line", "face")},
    slow=("海の底", "沈んだ王国", "水平線"), tint=((10, 40, 50), (225, 245, 248)), tintname="DEEP SEA", wfx="bubbles", log="blocks", roll="roll", mix="radar", bot="waterfall", trans="fade",
    bgpat="v", box="round", label="fill", wordfont="sans", wordpos=0.56, wclock=clock(4, 30, 3), monop=0.1, mosp=0.1, tintp=0.5, flashbg=(236, 250, 252))

# ===== 2026-12-06 人間「れいかのインスタ用動画を作成しましょう」（零下のきらめき・キュートコア版 c5）=====
SONGS["PO14"] = dict(
    mp3="/mnt/user-data/outputs/零下のきらめき（仮）キュートコア版・30秒.mp3", json=VB + "po14c-reika-c5.json", title_en="SPARKLE BELOW ZERO", title_jp="零下のきらめき",
    tech="KAWAII FUTURE BASS × CUTECORE  ·  152 BPM (HALF-TIME)  ·  A♭ MAJOR (maj9 · maj7#11 · ♭VII)  ·  TOY PIANO / BITCRUSH / 808  ·  NO VOCALS",
    main=("主役（かわいい矩形波のリード）",), ans=("声のチョップ（主役への答え）",), sp=("つぶれたスネア（ビットクラッシュ）",), mainname="SQUARE",
    en={"沈む": "SINKING", "きらめく街": "GLITTER TOWN", "凍る": "FREEZE", "ひび割れる": "CRACK", "雪けむり": "SNOW SMOKE", "着地": "LANDING"},
    word={"沈む": "@しずむ", "きらめく街": "@きらきら", "凍る": "-20°", "ひび割れる": "crack", "雪けむり": "@ゆき", "着地": "@ただいま"},
    fxsec={"沈む": 0.6, "きらめく街": 0.8, "凍る": 0.3, "ひび割れる": 1.0, "雪けむり": 1.0, "着地": 0.5},
    warmsec={"雪けむり": 0.5},
    pal=dict(page=(242, 247, 253), acc=(70, 140, 220), hot=(240, 100, 170), ans=(150, 130, 230), soft=(224, 236, 250), flash=(240, 248, 255)),
    layout="D", mirror=False, labels=dict(WIN="WINDOW / BELOW ZERO", G1="THERMOMETER", G2="SNOW CRYSTAL", G3="ICE SHEET", LOG="FROST LOG / 30 SEC", ROLL="SQUARE / VOICE CHOP", BOT="SCOPE / SNOW"),
    gadgets=("reika_thermo", "reika_flake", "reika_ice"),
    gp={}, srcw=dict(scene=2, line=2, print=1, sticker=2), seed=1414, first={"沈む": ("scene", "all"), "凍る": ("line", "face"), "雪けむり": ("sticker", "all")},
    slow=("凍る",), tint=((20, 34, 70), (232, 242, 255)), tintname="FROST", wfx="snow", log="bars", roll="scatter", mix="cols", bot="radial", trans="slice",
    bgpat="diag", box="cut", label="fill", wordfont="sans", wordpos=0.57, wclock=clock(22, 14, 0), monop=0.1, mosp=0.1, tintp=0.5, flashbg=(240, 248, 255))

# ===== 2026-12-09 人間「1130に曲名つけてインスト用インスタ用動画を作りましょう」（1130_0516 キュートコア版 c5 → 曲名「カチッとノイズの子」）=====
SONGS["U08C"] = dict(
    mp3="/mnt/user-data/outputs/カチッとノイズの子（仮）30秒.mp3", json=VB + "u15-08c-0516-v5.json", title_en="CLICK! NOISE KID", title_jp="カチッとノイズの子",
    tech="CUTECORE × KAWAII FUTURE BASS × BREAKCORE  ·  170 BPM  ·  A MINOR  ·  CUTE LEAD ⇄ CRUSHED LEAD  ·  MUSIC BOX / FM EP / BITCRUSH  ·  NO VOCALS",
    main=("主役（かわいい音",), ans=("ノイズの子",), sp=("主役（つぶれた音",), mainname="CUTE LEAD",
    en={"カチッ": "CLICK", "飛び出す": "POP OUT", "にせの立ち上げ": "FAKE START", "B1": "MUSIC BOX"},
    word={"カチッ": "click!", "飛び出す": "@ぴょん", "にせの立ち上げ": "@まだだよ", "B1": "05:16"},
    fxsec={"カチッ": 1.0, "飛び出す": 0.9, "にせの立ち上げ": 0.5, "B1": 0.4},
    warmsec={"B1": 0.4},
    pal=dict(page=(252, 245, 250), acc=(120, 90, 220), hot=(250, 70, 140), ans=(80, 200, 210), soft=(240, 228, 248), flash=(255, 236, 246)),
    layout="A", mirror=True, labels=dict(WIN="WINDOW / LIVE HOUSE 5:16", G1="EFFECT PEDAL", G2="NOISE KID", G3="MUSIC BOX CLOCK", LOG="CLICK LOG / 30 SEC", ROLL="CUTE LEAD / NOISE KID", BOT="SCOPE / PEDAL OUT"),
    gadgets=("kachi_pedal", "kachi_kid", "kachi_clock"),
    gp={}, srcw=dict(scene=2, line=1, print=1, sticker=3), seed=1608, first={"カチッ": ("sticker", "all"), "飛び出す": ("scene", "all"), "にせの立ち上げ": ("line", "face")},
    slow=("にせの立ち上げ",), tint=((40, 20, 60), (255, 225, 240)), tintname="PEDAL ON", wfx="glitch", log="dots", roll="staff", mix="seg", bot="scope", trans="wipe",
    bgpat="grid", box="square", label="outline", wordfont="mono", wordpos=0.55, wclock=clock(5, 16, 1), monop=0.1, mosp=0.15, tintp=0.5, flashbg=(255, 236, 246))

# ===== 2026-12-18 人間「インスタ用BGM動画を作ってください」「インスタ用動画は以前グラフとか色々載せたやつ」（U17-07「最初で最後」BGM・ピアノだけ）=====
SONGS["MN07B"] = dict(
    mp3="/mnt/user-data/outputs/最初で最後（BGM）30秒.mp3", json="/tmp/vp25/out/u17-07-marian-first-last-bgm.json", title_en="FIRST AND LAST", title_jp="最初で最後",
    tech="PIANO SOLO  ·  140 BPM  ·  B♭ MINOR → D♭ MAJOR  ·  3-3-2 LEFT HAND / 16TH ARPEGGIO  ·  SALAMANDER GRAND  ·  NO VOCALS",
    main=("ピアノ（右手の旋律）",), ans=("ピアノ（右手の分散",), sp=("ピアノ（左手",), mainname="RIGHT HAND",
    en={"静か1": "WHITE BANDAGE", "サビ別": "WARM KNOT", "ドロップ": "FIRST NAME", "静か2": "RED EYES", "にせ1": "FADING", "静か3": "FORGOTTEN", "A1": "WHITE ROOM",
        "にせ2": "RISING", "A2": "ONE FLOWER", "A倍": "NO RUNNING", "新しい歌": "BLACK MOON", "サビ": "UNTIL WE MEET", "終わり": "I AM HERE"},
    word={"静か1": "@ほどけないで", "サビ別": "warm", "ドロップ": "@なまえ", "静か2": "@ありがとう", "にせ1": "fade", "静か3": "@わすれない", "A1": "hello", "にせ2": "rise",
          "A2": "@はな", "A倍": "no fear", "新しい歌": "@くろいつき", "サビ": "@またね", "終わり": "@ここにいる"},
    fxsec={"静か1": 0.3, "サビ別": 0.6, "ドロップ": 0.9, "静か2": 0.3, "にせ1": 0.6, "静か3": 0.2, "A1": 0.4, "にせ2": 0.7, "A2": 0.5, "A倍": 0.8, "新しい歌": 0.6, "サビ": 1.0, "終わり": 0.3},
    warmsec={"サビ別": 0.4, "サビ": 0.5},
    pal=dict(page=(246, 244, 250), acc=(110, 80, 160), hot=(220, 90, 120), ans=(150, 170, 220), soft=(232, 228, 244), flash=(250, 246, 255)),
    layout="C", mirror=False, labels=dict(WIN="WINDOW / WHITE ROOM", G1="88 KEYS", G2="BLACK MOON", G3="SHOOTING STARS", LOG="PIANO LOG / 30 SEC", ROLL="RIGHT HAND / ARPEGGIO", BOT="SCOPE / RESONANCE"),
    gadgets=("keyboard", "moonphase", "meteors"),
    gp={}, srcw=dict(scene=2, line=2, print=2, sticker=1), seed=707, first={"静か1": ("line", "face"), "サビ別": ("scene", "all")},
    slow=("静か1",), tint=((30, 20, 50), (245, 238, 255)), tintname="MOONLIGHT", wfx="stars", log="bars", roll="staff", mix="cols", bot="radial", trans="iris",
    bgpat="dots", box="round", label="fill", wordfont="sans", wordpos=0.58, wclock=clock(23, 59, 0), monop=0.15, mosp=0.1, tintp=0.45, flashbg=(250, 246, 255))
