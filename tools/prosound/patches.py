"""プロ音源の一覧（番号・名前・使い方）。番号は、試聴ページ「プロ音源 見本帳」と同じ。いちど付けた番号は変えない（増やすときは、うしろに足す）
get("arena") や get(2) で、1つ分の設定が返る。鳴らし方は play.py"""
P = []
def add(cat, id, name, desc, engine, **k): P.append(dict(no=len(P) + 1, cat=cat, id=id, name=name, desc=desc, engine=engine, **k))
def get(x, cat=None):
    """番号か名前で1つ選ぶ。同じ名前が2つあるもの（deep・lofi・upright）は、番号で書くか、cat（種類）を付ける"""
    L = [p for p in P if (p["no"] == x or p["id"] == x) and (cat is None or p["cat"] == cat)]
    if len(L) != 1: raise KeyError(f"「{x}」は、見本帳にありません" if not L else f"「{x}」は " + "・".join(f"{p['no']}番（{p['cat']}）" for p in L) + " の2つあります。番号で書いてください")
    return L[0]
D = "ドラム"
add(D, "studio", "スタジオ・ポップ", "くせのない、まっすぐな音。どんな曲にも合わせやすい", "kit", src="DRSKit")
add(D, "arena", "アリーナ・ロック", "大きな会場のひびき。スネアが太くて、サビで広がる", "kit", src="MuldjordKit")
add(D, "metal", "メタル・タイト", "短くて鋭い。速いキックでも、つぶれずに聞こえる", "kit", src="MuldjordKit")
add(D, "jazz", "ジャズ・スティック", "上から録った音が中心。ライドが長くのびる", "kit", src="Virtuosity Drums")
add(D, "brush", "ジャズ・ブラシ", "ブラシでこする、やわらかいドラム", "kit", src="Big Rusty Drums")
add(D, "vintage", "ビッグ・ヴィンテージ", "24インチの大きなキック。70年代ロックの、太くてあたたかい音", "kit", src="Big Rusty Drums")
add(D, "garage", "ガレージ", "せまい部屋でおもいきりたたいた、荒くて元気な音", "kit", src="Unruly Drums")
add(D, "funk", "ファンク・ドライ", "ひびきを止めて、短くはじける音。こまかいリズム向き", "kit", src="SM Drums")
add(D, "dead70", "ソウル・ミュート", "太鼓に布をかけたような、かわいた音。ソウルや大人っぽいポップに", "kit", src="Gogodze Phu Vol II")
add(D, "indie", "インディー・ルーム", "小さな部屋のひびきと、ドンと鳴る大きなキック", "kit", src="Swirly Drums")
add(D, "piccolo", "ピッコロ・スネア", "高くて細いスネアが、カンと抜ける", "kit", src="DRSKit・Frankensnare")
add(D, "deep", "ディープ・スネア", "低くて重いスネア。ゆっくりした曲に", "kit", src="DRSKit・Frankensnare")
add(D, "bigsnare", "巨大スネア", "20インチの大きなスネア。ズドンと落ちる", "kit", src="Big Rusty Drums・Frankensnare")
add(D, "lofi", "ローファイ・テープ", "テープを通した、まるくて少しゆれる音", "kit", src="SM Drums")
add(D, "break", "ブレイクビーツ", "高さを上げて、ぎゅっとつぶした音。速い曲のくり返しに", "kit", src="SM Drums")
add(D, "ballad", "バラード・ホール", "スネアのひびきが長く残る。歌を大きく見せたいときに", "kit", src="MuldjordKit")
add(D, "house", "ハウス", "まっすぐなキックと、明るいハット。踊れる四つ打ち", "ekit", src="計算の音・SM Drums・MuldjordKit")
add(D, "trap", "トラップ", "短いキックと、細かく転がるハット", "ekit", src="計算の音・DRSKit・Frankensnare・SM Drums・MuldjordKit")
add(D, "future", "フューチャーベース", "大きくはじけるスネア。キラキラした曲のサビに", "ekit", src="計算の音・MuldjordKit・SM Drums")
add(D, "hybrid", "ハイブリッド・ロック", "生のドラムに、電子の低い音と雑音を重ねた、今のロック", "ekit", src="計算の音・MuldjordKit")
add(D, "chill", "チルアウト", "やわらかい電子ドラム。夜っぽい、ゆったりした曲に", "ekit", src="計算の音・Gogodze Phu Vol II・Big Rusty Drums・SM Drums")
B = "ベース"
add(B, "jbass", "ジャズベース・クリア", "指で弾いた、明るくてはっきりした音。迷ったらこれ", "bass", src="Growlybass")
add(B, "jbassamp", "ジャズベース・アンプ", "少しだけ歪ませた、前に出る音。ロックに", "bass", src="Growlybass")
add(B, "funkstac", "ファンク・ショート", "短く切って弾く、歯切れのいい音", "bass", src="Growlybass")
add(B, "flat", "ソウル・フラット弦", "まるくて太い。むかしのソウルのような、あたたかい音", "bass", src="Swagbass")
add(B, "flatpick", "ピック・ドライブ", "ピックで弾く、芯のある音。速い8ビートに", "bass", src="Pastabass")
add(B, "mutepick", "ミュート・ピック", "弦を手でおさえた、短くてまるい音", "bass", src="Pastabass")
add(B, "six", "6弦ベース", "ギターに近い高さまで出る。ゆっくりしたメロディに", "bass", src="Pastabass")
add(B, "neck", "やわらか指弾き", "角のない、あたたかい音。歌のうしろに", "bass", src="Pastabass")
add(B, "deep", "ディープ・ベース", "体にひびく低さ。すき間の多い、ゆったりした曲に", "bass", src="Fashionbass")
add(B, "hollow", "ホロウ・ボディ", "木の箱が鳴る、素朴な音。アコギと合う", "bass", src="Big Little Bass")
add(B, "loud", "ラウド5弦", "明るくゴリッとした、指弾きの重い音", "bass", src="Black And Blue Basses")
add(B, "upright", "ウッドベース・太い", "木の鳴りがしっかり聞こえる、ジャズの歩くベース", "bass", src="Meatbass")
add(B, "upsoft", "ウッドベース・やわらか", "そっと弾いた、包むような音", "bass", src="Meatbass")
add(B, "upold", "ウッドベース・渋め", "まん中の高さが強い、昔の録音のような音", "bass", src="Double Bass（D. Smolken）")
add(B, "sub", "シンセ・サブ", "いちばん低い所をささえる、まっすぐな低音", "bass", src="計算の音")
add(B, "b808", "808ロング", "長くのびて、音から音へすべる低音。トラップに", "bass", src="計算の音")
add(B, "reese", "うねるベース", "太くて、ゆっくり動く音。速いドラムと", "bass", src="計算の音")
add(B, "fmbass", "FMベース", "はじける、かたい芯のある音。四つ打ちに", "bass", src="計算の音")
add(B, "analog", "ブン・ベース", "ブンと鳴って、すぐ閉じる。踊れる曲に", "bass", src="計算の音")
add(B, "growl", "グロウル・ベース", "うなるように動く音。曲の山場に", "bass", src="計算の音")
G = "ギター"
add(G, "sparkle", "きらめきクリーン", "すきとおった音。1音ずつばらして弾く伴奏に", "guitar", src="Black And Green Guitars")
add(G, "jazzbox", "ジャズ・まろやか", "まるくて落ちついた、ジャズの和音", "guitar", src="Shinyguitar")
add(G, "cutting", "ファンク・カッティング", "短く切る、軽い和音。踊れる曲に", "guitar", src="Emilyguitar・Shinyguitar")
add(G, "britcrunch", "クランチ・コード", "強く弾くと、少しだけ歪む。バンドの和音に", "guitar", src="Black And Green Guitars")
add(G, "modernwall", "歪みの壁", "左右から包む、厚い歪み。サビの後ろに", "guitar", src="Black And Green Guitars")
add(G, "loudriff", "ラウド・リフ", "重くて明るい歪み。くり返しのフレーズで押す", "guitar", src="Black And Green Guitars")
add(G, "singlead", "歌うリード", "長くのびる音。チョーキングが気持ちいい", "guitar", src="Black And Green Guitars")
add(G, "twinlead", "ツイン・リード", "2本のギターが、ハモりながら動く", "guitar", src="Black And Green Guitars")
add(G, "fuzz", "ファズ", "ざらっとした、つぶれた歪み。くせの強い曲に", "guitar", src="Emilyguitar・Black And Green Guitars")
add(G, "slide", "スライドギター", "音から音へすべる。広い空のような音", "guitar", src="Shinyguitar")
add(G, "octave", "オクターブ奏法", "2つの高さを同時に弾く、大人っぽいメロディ", "guitar", src="Shinyguitar")
add(G, "ambient", "アンビエント", "はじく音が消えて、ふわっとふくらむ。長いひびきつき", "guitar", src="Black And Green Guitars・Shinyguitar")
add(G, "tremolo", "トレモロ・クリーン", "音の大きさが、ゆらゆら波打つ", "guitar", src="Black And Green Guitars")
add(G, "acostrum", "アコギ・ストローク", "左右2本でかき鳴らす、明るいアコギ", "guitar", src="Shinyguitar")
add(G, "acofinger", "アコギ・指弾き", "1音ずつ、ていねいに弾くアコギ。歌の近くに", "guitar", src="Shinyguitar")
add(G, "archtop", "アーチトップ生音", "アンプを通さない、木の箱の音。はねるリズムに", "guitar", src="Shinyguitar")
add(G, "nylon", "ナイロン弦", "やわらかい弦のギター。ボサノバや静かな曲に", "guitar", src="Spanish Classical Guitar")
add(G, "twelve", "12弦アコギ", "弦が2本ずつ鳴る、きらきらしたアコギ", "guitar", src="Shinyguitar")
add(G, "blues", "ブルース・リード", "少しだけ歪ませた、しゃべるような音", "guitar", src="Emilyguitar")
add(G, "tapping", "タッピング", "指で弦をたたいて、高い音を速くならべる", "guitar", src="Black And Green Guitars")
K = "鍵盤"
add(K, "grandpop", "グランドピアノ・ポップ", "明るくて前に出る。バンドの中でも埋もれない", "keys", src="Salamander Grand Piano")
add(K, "grandsoft", "グランドピアノ・しずか", "そっと触れた、やわらかい音。バラードに", "keys", src="Salamander Grand Piano")
add(K, "steinway", "コンサートピアノ", "広い場所で弾いた、大きなグランドピアノ", "keys", src="Splendid Grand Piano")
add(K, "c3close", "ロックピアノ", "弦のすぐ近くで録った、かたくて元気な音", "keys", src="Headroom Piano")
add(K, "c3room", "ジャズピアノ", "少しはなれて録った、部屋の空気が入る音", "keys", src="Headroom Piano")
add(K, "felt", "フェルト・ピアノ", "布をはさんで弾いたような、近くてこもった音", "keys", src="VCSL")
add(K, "upright", "アップライトピアノ", "家や学校にあるピアノ。はねる曲が似合う", "keys", src="VCSL")
add(K, "lofi", "ローファイ・ピアノ", "テープを通した、ゆらゆらするピアノ", "keys", src="VCSL")
add(K, "cp80", "エレクトリック・グランド", "弦の音を電気で拾うピアノ。金属っぽくて、よくのびる", "keys", src="Greg Sullivan E-Pianos")
add(K, "wurli", "ウーリッツァー", "少しざらっとした、ソウルのエレピ", "keys", src="Greg Sullivan E-Pianos")
add(K, "wurlidrive", "ウーリッツァー・歪み", "アンプで歪ませた、太いエレピ", "keys", src="Greg Sullivan E-Pianos")
add(K, "pianet", "ピアネット", "短くてかわいい音のエレピ。こまかいリズムに", "keys", src="Greg Sullivan E-Pianos")
add(K, "rhodes", "まろやかエレピ", "鈴のような出だしと、まるいのび。左右にゆれる", "keys", src="計算の音")
add(K, "rockorgan", "ロック・オルガン", "回るスピーカーで、うなるオルガン。後半で回転が速くなる", "keys", src="計算の音")
add(K, "softorgan", "やわらかオルガン", "ゆっくり回る、あたたかいオルガン", "keys", src="計算の音")
add(K, "transistor", "トランジスタ・オルガン", "明るくて軽いオルガン。はずむ曲に", "keys", src="Caveman Cosmonaut")
add(K, "dream", "ドリーム・ピアノ", "ピアノのうしろに、光るようなひびきがひろがる", "keys", src="Salamander Grand Piano・計算の音")
Y = "シンセ"
add(Y, "supersaw", "ワイド・スーパーソー", "左右いっぱいに広がる、今の電子音楽の和音", "synth", src="計算の音")
add(Y, "futurechord", "ふくらむ和音", "ふわっとふくらんで、こまかくゆれる和音", "synth", src="計算の音")
add(Y, "glasspluck", "ガラスのプラック", "ガラスを軽くたたいたような、すきとおった音", "synth", src="計算の音")
add(Y, "softpluck", "まるいプラック", "角のない、やさしくはじける音", "synth", src="計算の音")
add(Y, "bell", "きらめきベル", "光るように長くのびる、鐘の音", "synth", src="計算の音")
add(Y, "airpad", "空気のパッド", "息がまざったような、うすくて広い和音", "synth", src="計算の音")
add(Y, "deeppad", "深いパッド", "低くてあたたかい。夜の曲の下じきに", "synth", src="計算の音")
add(Y, "choirpad", "声のようなパッド", "「あー」「おー」と、口の形が変わる和音", "synth", src="計算の音")
add(Y, "vocalchop", "ボーカルチョップ", "声をこまかく切ったようなメロディ。本物の声は使っていない", "synth", src="計算の音")
add(Y, "voicelead", "声のリード", "歌うようにつながる、声に近いメロディ", "synth", src="計算の音")
add(Y, "silklead", "なめらかリード", "すべるようにつながる、まるいメロディ", "synth", src="計算の音")
add(Y, "sawlead", "太いリード", "バンドの中でも負けない、力強いメロディ", "synth", src="計算の音")
add(Y, "octjump", "オクターブ・ジャンプ", "1〜2オクターブを、16分で飛びまわる音", "synth", src="計算の音")
add(Y, "gatepad", "刻むパッド", "のびる和音を、リズムに合わせて切った音", "synth", src="計算の音")
add(Y, "digikey", "デジタル・キー", "かたい出だしと、しずかなのび。すっきりした伴奏に", "synth", src="計算の音")
add(Y, "tapekeys", "テープ・キー", "音程が少しゆれる、ざらっとした鍵盤。ゆったりした曲に", "synth", src="計算の音")
add(Y, "stab", "ハウス・スタブ", "短く切った和音。四つ打ちの上ではねる", "synth", src="計算の音")
add(Y, "grain", "つぶつぶパッド", "音をこまかいつぶにして、空中にまいた音", "synth", src="計算の音")
add(Y, "seq", "うごくシーケンス", "明るさが動き続ける、16分のくり返し", "synth", src="計算の音")
add(Y, "hyper", "ハイパー・リード", "つぶして前に出した、速いメロディ", "synth", src="計算の音")
add(Y, "wire", "はじく弦", "細い金属の弦を、計算ではじいた音", "synth", src="計算の音")
add(Y, "warmkeys", "あたたかいキー", "まるくて厚い和音。歌のうしろに置きやすい", "synth", src="計算の音")
add(Y, "arpglow", "光の点", "長いひびきの中で、ぽつぽつ光る高い音", "synth", src="計算の音")
F = "効果音"
add(F, "subdrop", "サブドロップ", "体の下へ、ずーんと落ちていく低音。サビの頭に", "fx", src="計算の音・MuldjordKit")
add(F, "impact", "インパクト", "大きな太鼓を重ねた「ドーン」。長いひびきつき", "fx", src="Big Rusty Drums・Frankensnare・計算の音")
add(F, "metalhit", "金属のインパクト", "大きな鉄の板をたたいたような音", "fx", src="Big Rusty Drums・MuldjordKit・計算の音")
add(F, "downer", "落ちていく音", "上から下へ、すーっと下がる。場面のかわり目に", "fx", src="計算の音")
add(F, "vinyl", "レコードのノイズ", "プチプチ、サーという音。曲のはじまりに", "fx", src="計算の音")
add(F, "tapestop", "テープが止まる音", "鳴っていた和音が、ぐにゃっと下がって止まる", "fx", src="Salamander Grand Piano")
add(F, "air", "ひびく空気", "かすかに音程のある、風のような音。静かな出だしに", "fx", src="計算の音")
add(F, "glitch", "グリッチ", "太鼓をこまかく切って、ばらばらにした音", "fx", src="SM Drums・MuldjordKit")
add(F, "sparkle_fall", "降りてくる光", "キラキラした音が、上からぱらぱら降りてくる", "fx", src="計算の音")
# 2026-12-27 に足した「学校の音」（曲「予鈴」のために作った）
add(F, "chalk", "黒板のチョーク", "チョークで書く音。トン・カッ・シャーで、リズムも刻める", "foley", src="drawing with chalk（sinny、CC0）・計算の音")
add(F, "slidedoor", "教室の引き戸", "ガラッと開く、教室のドア", "foley", src="計算の音")
add(F, "chime", "放送のチャイム", "学校の放送のような、すんだ鐘の音。音の高さを選んで鳴らせる", "foley", src="計算の音")
add(Y, "glasslead", "ガラスのリード", "すきとおった、のびるメロディ。長い音は、あとからゆっくりゆれる", "synth", src="計算の音")
add(Y, "popchord", "はじける和音", "当たった瞬間だけ明るくて、すぐにやわらかくなる和音。はずむ和音に", "synth", src="計算の音")
# 2026-12-27 に足した「透過率100%（最新版）」の音
add("ベース", "fretless", "フレットレス", "音から音へ、なめらかにすべる。長い音は、歌うようにゆれる", "bass", src="Pastabass・計算の音")
add(F, "drop", "雨のしずく", "ピチョンと落ちる、水の音。高さを選べるので、しずくで旋律を鳴らせる", "foley", src="計算の音")
add(F, "windchime", "ウインドチャイム", "細い金属の棒が、シャララと鳴る。曲に合う高さだけで鳴らせる", "foley", src="計算の音")
add(F, "revcym", "逆回しのシンバル", "シンバルを逆から鳴らした音。次の場面の頭へ、吸いこまれるように", "fx", src="MuldjordKit")
# 2026-12-27 に足した「愛してるゲーム（最新版）」の音
add(Y, "talk", "しゃべるシンセ", "口の形を計算して、かなを言うシンセ。「あいしてる」「もしもし」などと、音の高さをつけたまま話す", "foley", src="計算の音")
add(F, "heart", "心臓の音", "ドクン、と2つで1回。小さなスピーカーでも聞こえるようにしてある", "foley", src="計算の音")
add(F, "phone", "電話の音", "プルルルという呼び出し音（高さを選べる）と、つながる音・切れる音", "foley", src="計算の音")
# 2026-12-27 に足した「眠れない辞書（ポップロック版）」の音
add(F, "clock", "柱時計", "カチ・コチと進む針の音と、時を打つ「ボーン」。打つ音は、高さを選べる", "foley", src="計算の音")
# 2026-12-28 に足した「ラウド系」（人間「ラウド系のプロ用音源を20ぐらい作りましょう」）。試聴ページでは、「ラウド系」にまとめて出る
L = "ラウド系"
add(D, "core", "メタルコア・ドラム", "短くて重いキックに、いつも同じ「カチッ」を重ねた音。リフと合わせてたたく曲に", "kit", src="CrocellKit・MuldjordKit・計算の音", grp=L)
add(D, "djent", "かわいたメタル・ドラム", "ひびきをほとんど消した、かたい音。ずれたリズムでも、1打ずつ聞こえる", "kit", src="CrocellKit・計算の音", grp=L)
add(D, "loudarena", "ラウド・アリーナ", "大きな会場のひびき。ゆっくりしたサビや、最後の山に", "kit", src="CrocellKit・計算の音", grp=L)
add(D, "numetal", "はねるラウド・ドラム", "高く「カンッ」と鳴るスネア。体がゆれるリズムに", "kit", src="CrocellKit・Frankensnare・計算の音", grp=L)
add(D, "industrial", "インダストリアル", "歪ませた電子の太鼓に、鉄をたたく音を重ねた。機械のようなリズムに", "ekit", src="計算の音・CrocellKit", grp=L)
add(B, "dropgrit", "重低音グリット", "低い所はきれいなまま、上だけゴリッと歪む。いちばん低い弦まで使える", "bass", src="Black And Blue Basses", grp=L)
add(B, "clank", "金属弦", "弦が「ガキッ」と鳴る、明るい音。速い曲でも1音ずつ聞こえる", "bass", src="Growlybass", grp=L)
add(B, "fuzzbass", "ファズ・ベース", "ざらざらにつぶした、太い音。重くてゆっくりしたリフに", "bass", src="Black And Blue Basses", grp=L)
add(B, "fusebass", "シンセ合体ベース", "本物のベースに、同じ音のシンセを重ねた。電子音とまざるラウドに", "bass", src="Black And Blue Basses・計算の音", grp=L)
add(G, "dropriff", "ドロップ・リフ", "弦を低く下げた歪み。左右で別のアンプを通した。休みと一撃で押すリフに", "guitar", src="Black And Green Guitars", grp=L)
add(G, "darkwall", "暗い壁", "左右いっぱいの、暗くて厚い歪み。大きな和音をのばすサビに", "guitar", src="Black And Green Guitars", grp=L)
add(G, "glosswall", "つやのある壁", "歪んでいても、和音の1音ずつが聞こえる。走る曲のサビに", "guitar", src="Black And Green Guitars", grp=L)
add(G, "octlead", "オクターブ・リード", "1オクターブはなれた2つの音で弾く、大きな旋律。やまびこつき", "guitar", src="Black And Green Guitars", grp=L)
add(G, "panic", "不協和の一撃", "半音でぶつかる高い音を、短くたたきつける。場面をこわしたいときに", "guitar", src="Black And Green Guitars", grp=L)
add(G, "loudclean", "嵐の前のクリーン", "澄んだ音を、長いひびきの中で1音ずつ。静かな場面に", "guitar", src="Shinyguitar・Black And Green Guitars", grp=L)
add(Y, "hardsaw", "攻めるスーパーソー", "深く歪ませて、前に押し出す和音。ギターと同時に鳴っても負けない", "synth", src="計算の音", grp=L)
add(Y, "glimmer", "壁のうしろの光", "歪んだギターのうしろで、広くまたたく和音。サビを明るくする", "synth", src="計算の音", grp=L)
add(Y, "wobble", "うなる低音", "拍に合わせて、口をあけしめするようにうなる。いちばん重い場面に", "synth", src="計算の音", grp=L)
add(F, "onehit", "全員の一撃", "ギター・ベース・ドラム・落ちる低音を、1つの大きな音にまとめた", "fx", src="計算の音", also=("core", "dropriff", "dropgrit"), grp=L)
add(F, "pickscrape", "ピック・スクレイプ", "ピックで弦をこすり下ろす「ギャーッ」という音。一撃の前に", "fx", src="EG-IPT Dataset", cr="darkdays-ss darkdays/", grp=L)
# 2026-12-28 に足した、和風の音（「九十九夜」用）
add(K, "koto", "箏（こと）", "16本の弦を、つめではじく琴。和風の曲の主役に。録音は、同じ仲間の楽器ダン・チャイン", "keys", src="VCSL")
# ── クレジット: 曲に使ったら、書かなければいけないもの（くわしくは docs/assets-credits.md「プロ音源 見本帳」）。ここに無い録音（Karoryfer Samples・VCSL・Virtuosity Drums は CC0、SM Drums・Splendid Grand Piano はパブリックドメイン、FreePats のナイロン弦は CC0）は、書かなくてよい
CREDIT = {
    "DRSKit": "Drum samples: DRSKit by the DrumGizmo team (Lars Muldjord, Bent Bisballe Nyeng) and Jes Eiler (DRSDrums), SFZ by kinwie (CC BY 4.0), edited",
    "MuldjordKit": "Drum samples: MuldjordKit by Lars Muldjord / DrumGizmo, SFZ by kinwie (CC BY 4.0), edited",
    "CrocellKit": "Drum samples: CrocellKit by DrumGizmo.org (Lars Muldjord / JBOSound), CC BY 4.0, edited",
    "Headroom Piano": "Piano samples: Headroom Piano by Bengt Nilsson, SFZ by kinwie (CC BY 4.0), edited",
    "Greg Sullivan E-Pianos": "Electric piano samples: Greg Sullivan's E-Pianos, SFZ by kinwie (CC BY 3.0), edited",
    "Salamander Grand Piano": "Piano samples: Salamander Grand Piano V3 by Alexander Holm (CC BY 3.0), edited",
    "marshall-jvm": "Amp model trained on the Marshall JVM 410H Dataset by Š. Miklánek, A. Wright, V. Välimäki, J. Schimmel (CC BY 4.0), doi:10.5281/zenodo.7970723",
    "darkdays-ss": "Amp capture by Dark Days — https://darkdays.net (CC BY 4.0)",
    "darkdays/": "Cabinet IRs by Dark Days — https://darkdays.net (CC BY 4.0)",
    "EG-IPT": "Guitar pick scrape samples: EG-IPT Dataset by M. Fiorini, N. Brochec, J. Borg, R. Pasini (CC BY 4.0), doi:10.5281/zenodo.15205644, edited",
    "egipt/": "Cabinet IR derived from the EG-IPT Dataset by M. Fiorini, N. Brochec, J. Borg, R. Pasini (CC BY 4.0), doi:10.5281/zenodo.15205644",
    "adventure-kid/": "Cabinet impulse responses by Kristoffer Ekstrand / Adventure Kid Research & Technology — https://www.adventurekid.se/ (CC BY 4.0)",
}
def credits(ids):
    """使った音源（番号か名前の並び）→ 書かなければいけないクレジットの行"""
    t = ""; ids = list(ids)
    for x in ids:
        p = get(x); t += " " + p["src"] + " " + p.get("cr", ""); ids += [q for q in p.get("also", ()) if q not in ids]
        if p["engine"] == "guitar": import guitars; t += " " + str(guitars.CH[p["id"]])
        if p["engine"] == "bass": import basses; t += " " + str(basses.STYLE.get(p["id"], ""))
        if p["engine"] == "keys": import keys; t += " " + str(keys.STYLE[p["id"]])
    return [v for k, v in CREDIT.items() if k in t]
