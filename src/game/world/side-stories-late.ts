import { onceFlag, say, type SideStory } from "./side-story";

/**
 * サブストーリー（第5章〜終章後）。`side-stories.ts` の続き。形式は `side-story.ts`。
 * 「静滅教団」（S-029〜S-032）と「浮嶼の渡り職人ヴィオン」（S-033）は、本編の黒幕とは無関係の、独立したオリジナルの寄り道。
 */
export const SIDE_STORIES_LATE: SideStory[] = [
  // ===== 第5章（霧断崖）=====
  {
    id: "S-015",
    key: "s015",
    title: "カセン支部長への手紙",
    unlockFlags: ["chapter5_record_found"],
    giver: { mapId: "kiri-town", tileX: 9, tileY: 3, color: "#8a9ab0" },
    locked: [say("郵便係", "霧が濃い日は、手紙も遅れがちでして……。")],
    offer: [
      say("郵便係", "灯りの相談所の方ですね。灯里のカセン支部長へ、手紙を出されますか？"),
      say("郵便係", "書きあげたら、こちらで預かります。返事も、きっと届きますよ。"),
    ],
    offerPrompt: "カセンへ手紙を書きますか？",
    acceptLabel: "書く",
    hint: [say("郵便係", "返事は、まだ届いていないようです。宿屋の前の、ポストも見てみてください。")],
    steps: [
      {
        mapId: "kiri-town", tileX: 15, tileY: 6, color: "#b0a080", appearance: "post",
        commands: [
          say(undefined, "ポストの中に、灯里の消印の封筒が届いている。カセンの、いつもの角ばった字だ。"),
          ...onceFlag(
            "chapter9_cleared",
            [say("カセン", "……手紙、読んだよ。ソウイチが帰って、支部は急ににぎやかになった。足りなかった言葉は、毎日少しずつ話しているよ。")],
            [say("カセン", "……手紙、読んだよ。君たちが、ここまで調べてくれたとはね。私は、言葉が足りなかった。帰ったら、ゆっくり話そう。")],
          ),
        ],
      },
    ],
    complete: [
      say("郵便係", "無事に、お返事が届いたようですね。よかった。"),
      ...onceFlag(
        "chapter9_cleared",
        [say("ユーリ", "カセンさんの字、なんだか明るくなった気がする。")],
        [say("ユーリ", "カセンさん、少しだけ、話しやすくなった気がする。")],
      ),
    ],
    reward: "カセン支部長との関係が、少し良くなった。",
    after: [say("郵便係", "手紙は、離れた人をつなぐ、細い橋のようなものです。")],
  },
  {
    id: "S-016",
    key: "s016",
    title: "巡礼儀礼の手伝い",
    unlockFlags: ["chapter5_intro_seen"],
    giver: { mapId: "kiri-town", tileX: 12, tileY: 3, color: "#c0b090" },
    locked: [say("見習い巫女", "今日は、静かな日です。")],
    offer: [
      say("見習い巫女", "この町では、年に一度、環の祠へ灯りを捧げる巡礼があります。手伝っていただけませんか？"),
      say("見習い巫女", "灯りの芯を三つ、祠に並べるだけです。順番は、どれからでも構いません。"),
    ],
    offerPrompt: "巡礼を手伝いますか？",
    acceptLabel: "手伝う",
    hint: [say("見習い巫女", "祠は、町のあちこちにあります。灯りの芯は、わたしが渡しておきました。")],
    steps: [
      { mapId: "kiri-town", tileX: 4, tileY: 5, color: "#d0c8a8", appearance: "shrine", commands: [say(undefined, "小さな祠に、灯りの芯をひとつ置いた。ふっと、やわらかな光がともる。")] },
      { mapId: "kiri-town", tileX: 21, tileY: 6, color: "#d0c8a8", appearance: "shrine", commands: [say(undefined, "崖ぎわの祠に、ふたつ目の灯りをともした。霧の向こうまで、光が滲んでいく。")] },
      { mapId: "kiri-town", tileX: 8, tileY: 7, color: "#d0c8a8", appearance: "shrine", commands: [say(undefined, "最後の祠に、三つ目の灯りを置いた。三つの光が、ゆっくり揺れて、ひとつにまとまった。")] },
    ],
    complete: [
      say("見習い巫女", "ありがとうございます。三つの灯りがそろうと、光が一つに見えるんです。不思議でしょう？"),
      say("見習い巫女", "この町のしきたりは、誰かを縛るためではなく、想いを重ねるためのものなんです。"),
    ],
    itemId: "side-s016",
    after: [say("見習い巫女", "巡礼の夜には、町じゅうに灯りがともります。ぜひ、また見にいらしてください。")],
  },
  {
    id: "S-017",
    key: "s017",
    title: "改ざんされた記録の余白",
    unlockFlags: ["chapter5_record_found"],
    giver: { mapId: "kiri-archive", tileX: 6, tileY: 3, color: "#a09080" },
    locked: [say("記録係", "記録は、静かに読むものですよ。")],
    offer: [
      say("記録係", "書き換えられた記録の、余白に、細い字でメモが残っていると聞きました。決定的ではないでしょうが、気になりませんか？"),
      say("記録係", "余白は、古い写本の棚の、上から二段目にあるはずです。"),
    ],
    offerPrompt: "余白を調べますか？",
    acceptLabel: "調べる",
    hint: [say("記録係", "余白のメモは、古い写本の棚の、二段目ですよ。")],
    steps: [
      {
        mapId: "kiri-archive", tileX: 12, tileY: 3, color: "#b0a078", appearance: "books",
        commands: [
          say(undefined, "書き換えられた頁の余白に、消え入りそうな字で、こう書かれている。「これは、わたしの書いた文ではない」。"),
          say("レト", "……この頁を、もともと書いた人の字だな。誰かが、あとから中身を変えた。その証拠のひとつだ。"),
        ],
      },
    ],
    complete: [
      say("記録係", "そうでしたか。誰かが書き換えたことを、書いた人本人が、ちゃんと残していたのですね。"),
      say("記録係", "決定的な証拠にはなりません。でも、こういう小さな声が、真実をつなぐこともあります。"),
    ],
    after: [say("記録係", "小さなメモも、捨てずに残しておいてよかった。")],
  },
  {
    id: "S-029",
    key: "s029",
    title: "灯を失った村（前編）",
    unlockFlags: ["chapter5_intro_seen", "side_s016_done"],
    giver: { mapId: "kiri-town", tileX: 18, tileY: 3, color: "#8a8a98" },
    locked: [say("旅の商人", "寒村へ行く道は、霧が深くて危ないよ。")],
    offer: [
      say("旅の商人", "町の近くに、寒村があってね。物資を届けに行ったんだが、村人がみんな、虚ろな目で同じ言葉ばかり繰り返してるんだ。"),
      say("旅の商人", "「灯りは、手放すもの」……何度聞いても、それだけ。教会の人に聞いてみてくれないか。"),
    ],
    offerPrompt: "寒村の様子を調べますか？",
    acceptLabel: "調べる",
    hint: [say("旅の商人", "寒村の様子と、教会の人の話。両方、聞いてみてくれ。")],
    steps: [
      {
        mapId: "kiri-town", tileX: 10, tileY: 5, color: "#9a9aa8", appearance: "person",
        afterCommands: onceFlag("side_s030_done", [say("寒村の村人", "……ずっと、霧の中にいたみたいです。今は、自分の畑のことが、気になってしかたないんです。")], [say(undefined, "（話は、もう聞かせてもらった。）")]),
        commands: [
          say("寒村の村人", "灯りは、手放すもの……。個は、重い……。手放せば、楽になる……。"),
          say("ユーリ", "同じ言葉ばかり。目に、力がない。……何かが、おかしい。"),
        ],
      },
      {
        mapId: "kiri-town", tileX: 13, tileY: 5, color: "#c0b8a0", appearance: "person",
        commands: [
          say("教会の司祭見習い", "環信仰から分かれた一派、「静滅教団」が、あの村に出入りしていました。教祖は、澄影と名乗る人物だと聞いています。"),
          say("教会の司祭見習い", "「個を手放せば苦しみは消える」と説き、村人の心を少しずつ、集めていったようです。"),
        ],
      },
    ],
    complete: [
      say("旅の商人", "静滅教団か……。村を出る前に、あの人たち、少し笑ってたんだ。それが、いちばん気味が悪くてね。"),
      say("旅の商人", "この先の調べは、また頼む。あんたたちにしか、頼めそうにない。"),
    ],
    reward: "手帳に「静滅教団」の名が記録された。",
    after: onceFlag("side_s030_done", [say("旅の商人", "村の人たちが、戻ってきたそうだね。また、ちゃんと目を見て商いの話ができるよ。")], [say("旅の商人", "村の様子は、まだ変わらないらしい。後編を、頼むよ。")]),
  },
  {
    id: "S-030",
    key: "s030",
    title: "静滅教団の教え（後編）",
    unlockFlags: ["side_s029_done"],
    giver: { mapId: "kiri-town", tileX: 5, tileY: 7, color: "#8a8098" },
    locked: [say("見張りの兵", "この先の谷は、立入り禁止だ。")],
    offer: [
      say("見張りの兵", "寒村の裏の谷に、教団の隠れ拠点があるという情報がある。案内はできんが、場所は分かっている。"),
      say("見張りの兵", "危険だ。だが、村人を救えるのは、おそらくあんたたちだけだ。"),
    ],
    offerPrompt: "隠れ拠点へ向かいますか？",
    acceptLabel: "向かう",
    hint: [say("見張りの兵", "谷の奥に、教団の拠点がある。気をつけてくれ。")],
    steps: [
      {
        mapId: "kiri-archive", tileX: 9, tileY: 6, color: "#807890", appearance: "person",
        leaves: { after: "step", trace: "footprint" },
        afterCommands: [say(undefined, "白い衣の人は、もういない。足あとだけが、谷の奥へ続いている。")],
        commands: [
          say(undefined, "谷の奥の隠れ拠点に、白い衣の人物が静かに立っている。教祖・澄影だ。"),
          say("澄影", "……個を手放せば、苦しみは消えます。あなた方も、疲れているのでは？"),
          say("ユーリ", "苦しみを消すために、人の心まで消してしまっては、意味がない。"),
          say("澄影", "……そうですか。合一の秘技は、人を救うためのものだったのですが。村人は、お返ししましょう。"),
          say("澄影", "まだ救える人が、いるはず。わたしは、そちらへ行きます。"),
          say(undefined, "澄影は静かに姿を消した。拠点に集まっていた村人たちの目に、少しずつ、光が戻り始める。"),
        ],
      },
    ],
    complete: [
      say("見張りの兵", "村人たちが、戻ってきたそうだ。目に、力が戻っていたと。……よくやってくれた。"),
      say("見張りの兵", "澄影は、姿を消したままだ。教えは、まだどこかに残っているかもしれん。"),
    ],
    itemId: "side-s030",
    reward: "手帳に「合一の秘技」が記録された。",
    after: [say("見張りの兵", "村では、みんなが少しずつ、自分の言葉で話し始めているらしい。")],
  },
  // ===== 第6章（霜原）=====
  {
    id: "S-018",
    key: "s018",
    title: "アヤメの観察日記",
    unlockFlags: ["chapter6_ayame_joined"],
    giver: { mapId: "shimohara-town", tileX: 9, tileY: 3, color: "#7a8a9a" },
    locked: [say("宿の女将", "雪の日は、火の番が大切なのよ。")],
    offer: [
      say("宿の女将", "アヤメちゃんね、毎晩、小さな手帳に何かを書いてるのよ。あなたたちのこと、かしら。"),
      say("宿の女将", "そっと見てみたら？ ……ううん、本人に、こっそり声をかけてみるのが、いいかもね。"),
    ],
    offerPrompt: "アヤメの様子を見に行きますか？",
    acceptLabel: "様子を見る",
    hint: [say("宿の女将", "アヤメちゃんは、宿の裏の、火のそばにいたわよ。")],
    steps: [
      {
        mapId: "shimohara-town", tileX: 15, tileY: 6, color: "#8aa0b8", appearance: "person", spriteName: "アヤメ",
        // 話し終えたら、仲間のところへ戻る（町にもう一人立ったままにしない）。
        leaves: { after: "step", trace: "firewood" },
        afterCommands: [say(undefined, "焚き火だけが、静かに燃えている。アヤメは、もう一緒に歩いている。")],
        commands: [
          say(undefined, "アヤメは、焚き火のそばで、小さな手帳に何かを書いている。ふと顔を上げて、目が合った。"),
          say("アヤメ", "……！ 見ないでください。これは、ただの、観察の記録です。"),
          say("ユーリ", "ごめんなさい。でも、書いてもらえるのは、ちょっとうれしいです。"),
          say("アヤメ", "……別に。あなたたちが、どんな人か、知りたかっただけです。それだけです。"),
        ],
      },
    ],
    complete: [
      say("宿の女将", "アヤメちゃん、耳が赤かったでしょう。あの子、本当は、寂しがりやなのよ。"),
      say("宿の女将", "これからも、そっと、そばにいてあげてね。"),
    ],
    reward: "アヤメとの絆が深まった。",
    after: onceFlag("side_s027_step5", [say("宿の女将", "アヤメちゃん、手帳を見せてくれたんですってね。……あの子、いい顔をするようになったわ。")], [say("宿の女将", "アヤメちゃんの手帳、いつか、あなたたちにも見せてくれる日が来るといいわね。")]),
  },
  {
    id: "S-019",
    key: "s019",
    title: "大乱期の戦跡めぐり",
    unlockFlags: ["chapter6_intro_seen"],
    giver: { mapId: "shimohara-town", tileX: 12, tileY: 3, color: "#a0a0a8" },
    locked: [say("古物商", "雪の下には、いろいろ眠っているものさ。")],
    offer: [
      say("古物商", "大乱期の兵士の遺品が、戦跡に埋もれていてね。三つ拾ってきて、遺族に返したいんだ。"),
      say("古物商", "危険な場所ではないが、雪の下だから、足元に気をつけてくれよ。"),
    ],
    offerPrompt: "遺品を拾ってきますか？",
    acceptLabel: "拾いに行く",
    hint: [say("古物商", "遺品は、戦跡の三か所だ。雪が、深いところにあるよ。")],
    steps: [
      { mapId: "shimohara-facility", tileX: 6, tileY: 3, color: "#c8c8d0", appearance: "helmet", commands: [say(undefined, "雪の下から、錆びた兜が出てきた。内側に、名前が刻まれている。「ロウ」。")] },
      { mapId: "shimohara-facility", tileX: 12, tileY: 3, color: "#c8c8d0", appearance: "sword", commands: [say(undefined, "折れた剣の柄が、雪に埋もれている。柄には、小さな灯り石が嵌まっていた。")] },
      { mapId: "shimohara-facility", tileX: 10, tileY: 5, color: "#c8c8d0", appearance: "cloth", commands: [say(undefined, "色あせた布切れに、家族に宛てた、短い手紙が縫いこまれている。「生きて帰る」。")] },
    ],
    complete: [
      say("古物商", "そうか、三つとも見つけてくれたか。……大乱期は、遠い昔の話じゃない。まだ、痛みを抱えた人がいる。"),
      say("古物商", "灯り石を、軍事に使おうとした形跡もあるらしい。……なあ、この土地の傷は、深いんだ。"),
    ],
    reward: "手帳に大乱期の記録が加わった。",
    after: [say("古物商", "遺品は、明日、ちゃんと遺族のもとへ届けるよ。ありがとう。")],
  },
  {
    id: "S-020",
    key: "s020",
    title: "雪原の遭難者",
    unlockFlags: ["chapter6_intro_seen"],
    giver: { mapId: "shimohara-town", tileX: 17, tileY: 7, color: "#98a8b8" },
    locked: [say("番小屋の兵", "今日は吹雪が強い。外へは、出ないほうがいい。")],
    offer: [
      say("番小屋の兵", "吹雪の中に、旅人が取り残されたらしい。番所は、人手が足りなくてな。"),
      say("番小屋の兵", "施設のそばの、風よけの岩のあたりにいるはずだ。頼んでいいか？"),
    ],
    offerPrompt: "旅人を救助しますか？",
    acceptLabel: "救助に向かう",
    hint: [say("番小屋の兵", "風よけの岩のあたりだ。急いでくれ。")],
    steps: [
      {
        mapId: "shimohara-facility", tileX: 13, tileY: 5, color: "#b8c0d0", appearance: "person",
        leaves: { after: "done", trace: "footprint" },
        commands: [
          say(undefined, "風よけの岩の陰に、旅人がうずくまっている。唇が紫色だ。"),
          say("ユーリ", "しっかりしてください！ この上着を着て。もうすぐ、町ですから。"),
          say("旅人", "……ありがとう。もう、だめかと思った。"),
        ],
      },
    ],
    complete: [
      say("番小屋の兵", "旅人は、無事に温まっているよ。ありがとう。あんたたちがいなければ、危なかった。"),
      say("番小屋の兵", "雪は、静かで、綺麗だが、容赦がない。あんたたちも、気をつけてな。"),
    ],
    itemId: "side-s020",
    after: [say("番小屋の兵", "旅人は、翌朝、元気に次の町へ向かったよ。")],
  },
  // ===== 第7章（浮嶼）=====
  {
    id: "S-021",
    key: "s021",
    title: "浮島の測量士",
    unlockFlags: ["chapter7_airship_obtained"],
    giver: { mapId: "fushima-town", tileX: 12, tileY: 3, color: "#8aa0a8" },
    locked: [say("測量士", "浮島の地図を作っているんだが、まだ足りない。")],
    offer: [
      say("測量士", "空の乗り物を持っているなら、頼みたい。行き方の分からない小島へ、足がかりを作りたいんだ。"),
      say("測量士", "島の端に、目印の旗を立ててきてくれないか。町の外れの、西と北東と東の三か所だ。"),
    ],
    offerPrompt: "目印の旗を立てに行きますか？",
    acceptLabel: "立てに行く",
    hint: [say("測量士", "町の外れの三か所に、旗を立てるだけだ。ロープに気をつけて。")],
    steps: [
      { mapId: "fushima-town", tileX: 3, tileY: 6, color: "#d0b878", appearance: "flag", commands: [say(undefined, "西の角に、目印の旗を立てた。雲海から吹き上げる風で、旗がぱたぱたと鳴る。")] },
      { mapId: "fushima-town", tileX: 21, tileY: 3, color: "#d0b878", appearance: "flag", commands: [say(undefined, "北東の角にも旗を立てた。ここからは、雲の切れ間に、別の小島が見える。")] },
      { mapId: "fushima-town", tileX: 20, tileY: 7, color: "#d0b878", appearance: "flag", commands: [say(undefined, "東の角の旗を立てた。遠くに、渡り鳥の群れが横切っていく。")] },
    ],
    complete: [
      say("測量士", "旗がそろったな。これで、島と島の位置関係が、はっきり分かる。ありがとう。"),
      say("測量士", "空の地図は、まだ真っ白な場所がたくさんある。君たちのおかげで、少し埋まった。"),
    ],
    after: [say("測量士", "地図が完成したら、真っ先に君たちに見せるよ。")],
  },
  {
    id: "S-022",
    key: "s022",
    title: "ドルンの過去を知る老技術者",
    unlockFlags: ["chapter7_intro_seen"],
    giver: { mapId: "fushima-town", tileX: 9, tileY: 3, color: "#9a8a78" },
    locked: [say("老人", "昔のことは、もう忘れたよ。")],
    offer: [
      say("老人", "……ドルン、と言ったか。その名は、覚えておる。わしが、灯り石の技を教えた小僧じゃ。"),
      say("老人", "あの子の話を、聞きたいのか？ ならば、わしの小屋の棚の、古い日誌を見るといい。"),
    ],
    offerPrompt: "日誌を見せてもらいますか？",
    acceptLabel: "見せてもらう",
    hint: [say("老人", "日誌は、小屋の棚の奥じゃ。埃を払ってな。")],
    steps: [
      {
        mapId: "fushima-town", tileX: 15, tileY: 6, color: "#b0a080", appearance: "books",
        commands: [
          say(undefined, "古い日誌に、こう書かれている。「ドルン、十四歳。灯り石の扱いが、誰よりも上手い。だが、孤独な目をしている」。"),
          say(undefined, "「彼を拾ったのは、灯芯都の役人だという。『才能を、平和のために使わせたい』と言ったそうだ」。"),
          say("ユーリ", "……ドルンも、最初は、平和のために使うと言われていたのか。"),
        ],
      },
    ],
    complete: [
      say("老人", "あの子は、根はやさしい子じゃった。……道を、間違えたのだとしても、それは、あの子ひとりのせいではない。"),
      ...onceFlag(
        "chapter9_cleared",
        [say("老人", "裁きの場で、自分の口で話すと聞いた。伝えてくれ。「日誌は、まだ残しておる」とな。")],
        [say("老人", "もし、会えたら、伝えてくれ。「日誌は、まだ残しておる」とな。")],
      ),
    ],
    after: [say("老人", "あの子の顔を、もう一度、見たいものじゃ。")],
  },
  {
    id: "S-023",
    key: "s023",
    title: "浮島の避難民",
    unlockFlags: ["chapter7_ledger_found"],
    giver: { mapId: "fushima-town", tileX: 15, tileY: 3, color: "#8a9a88" },
    locked: [say("避難民の女性", "……ここの暮らしも、少しずつ、落ち着いてきました。")],
    offer: [
      say("避難民の女性", "北の拠点が見つかったと聞きました。あの浮島から、逃げてきた者たちが、ここにも暮らしています。"),
      say("避難民の女性", "薪と水が足りないんです。少し、集めるのを、手伝っていただけませんか？"),
    ],
    offerPrompt: "手伝いますか？",
    acceptLabel: "手伝う",
    hint: [say("避難民の女性", "薪は、港の木箱のそばに、水は、井戸端にあります。")],
    steps: [
      { mapId: "fushima-town", tileX: 16, tileY: 5, color: "#b0a080", appearance: "firewood", commands: [say(undefined, "木箱のそばに積まれた薪を、一抱え運んだ。少し湿っているが、よく燃えそうだ。")] },
      { mapId: "fushima-town", tileX: 10, tileY: 5, color: "#8ab0c8", appearance: "well", commands: [say(undefined, "井戸から、冷たい水を汲んで運んだ。桶に映った空が、揺れている。")] },
    ],
    complete: [
      say("避難民の女性", "ありがとうございます。……家を失っても、こうして、誰かが助けてくれる。それだけで、また明日を迎えられます。"),
      say("ユーリ", "エドレアのしたことは、こんなふうに、暮らしの奥まで、届いていたんだ。"),
    ],
    after: [say("避難民の女性", "島の子どもたちが、あなたたちの話をせがんでいますよ。")],
  },
  {
    id: "S-031",
    key: "s031",
    title: "教団の残り火",
    unlockFlags: ["chapter7_intro_seen", "side_s030_done"],
    giver: { mapId: "fushima-town", tileX: 4, tileY: 5, color: "#8a8090" },
    locked: [say("避難民の男", "……静かなところですね、ここは。")],
    offer: [
      say("避難民の男", "知っていますか？ 各地の事件で、家族や日常を失った人の間に、「静滅教団」の教えが、静かに広まっているそうです。"),
      say("避難民の男", "この島にも、入信した人がいます。……止めたい気もするが、その人の悲しみも、分かる気がして。"),
    ],
    offerPrompt: "入信した人を訪ねますか？",
    acceptLabel: "訪ねる",
    hint: [say("避難民の男", "その人は、島の北の、小さな空き家にいます。")],
    steps: [
      {
        mapId: "fushima-base", tileX: 6, tileY: 3, color: "#807890", appearance: "person",
        afterCommands: onceFlag("side_s032_done", [say("入信した女性", "ひとりで祈るのは、まだ心細いです。でも今朝は、自分で決めて、薪を割りました。")], [say(undefined, "（話は、もう聞かせてもらった。）")]),
        commands: [
          say("入信した女性", "……家族を失って、何もかもが、重かったんです。個を手放せば、楽になれると、教えてもらいました。"),
          say(undefined, "奥から、白い衣の人物が、静かに現れた。澄影だ。ユーリたちには、気づいていない様子で、静かに祈っている。"),
          say("ユーリ", "……あの人は、考えを変えていない。むしろ、ますます、強くなっている。"),
        ],
      },
    ],
    complete: [
      say("避難民の男", "……そうですか。あの人は、まだ、あの教えを。"),
      say("避難民の男", "気をつけてください。あなたたちが、もう一度会うことがあるなら、きっと、そのときが、最後になるでしょう。"),
    ],
    after: onceFlag("side_s032_done", [say("避難民の男", "あの教えは、もう消えたそうですね。……悲しい話は、これからは、隣の人に聞いてもらいます。")], [say("避難民の男", "教えに頼りたくなる気持ちも、わたしには、わかるんです。")]),
  },
  {
    id: "S-033",
    key: "s033",
    title: "奪われた空の記憶",
    unlockFlags: ["chapter7_intro_seen"],
    giver: { mapId: "fushima-town", tileX: 14, tileY: 7, color: "#907868" },
    locked: [say("渡り職人", "……仕事の邪魔だ。")],
    offer: [
      say("渡り職人", "……ああ、旅の人か。わしはヴィオン。渡し板を直す、ただの職人だ。"),
      say("ヴィオン", "……ただ、近ごろ、島の荷を運ぶ舟を、こっそり止めようとしている者がいると聞く。"),
      say("ヴィオン", "心当たりがあるか？ ……いや、いい。話したくなったら、また来い。"),
    ],
    offerPrompt: "ヴィオンの様子を探りますか？",
    acceptLabel: "探る",
    hint: [say("ヴィオン", "……島の外れの、古い桟橋に、来てみるか。話くらいは、聞いてやる。")],
    steps: [
      {
        mapId: "fushima-town", tileX: 17, tileY: 7, color: "#907868", appearance: "person",
        commands: [
          say("ヴィオン", "……二十七年前、この島は、灯合に奪われた。わしの妻、イスカは、その戦で、命を落とした。"),
          say("ヴィオン", "国そのものを、許せなかった。だから、荷を止めて、灯合に打撃を与えようと、考えていた。"),
          {
            type: "choice",
            text: "どう答えますか？",
            options: [
              { label: "計画を止めるよう伝える", commands: [say("ユーリ", "それをしても、イスカさんは戻りません。荷が止まれば、この島の人たちが、いちばん困ります。"), { type: "setFlag", flag: "side_s033_stopped", value: true }] },
              { label: "悲しみにただ寄り添う", commands: [say("ユーリ", "……おつらかったですね。話してくれて、ありがとうございます。"), { type: "setFlag", flag: "side_s033_listened", value: true }] },
            ],
          },
          say("ヴィオン", "……そうか。これ以上、誰かを傷つけても、イスカは、笑ってくれんな。……舟を止めるのは、やめよう。"),
        ],
      },
    ],
    complete: [
      say("ヴィオン", "礼を言う。あの日から、ずっと、胸の奥に、氷が詰まっていた。今日、少し溶けた気がする。"),
      say("ヴィオン", "この木彫りは、イスカが好きだった、空鳥だ。持っていけ。"),
    ],
    itemId: "side-s033",
    after: [say("ヴィオン", "渡し板を直しながら、島の人たちの暮らしを見ておく。……それが、わしの、これからの仕事だ。")],
  },
  // ===== 第8章（灯芯都）=====
  {
    id: "S-024",
    key: "s024",
    title: "合議会の下働きの証言",
    unlockFlags: ["chapter8_intro_seen"],
    giver: { mapId: "toushin-town", tileX: 6, tileY: 3, color: "#8a8a98" },
    locked: [say("下働き", "お、お仕事の邪魔でしたら、すみません……！")],
    offer: [
      say("下働き", "わたし、合議会堂で、エドレア代表の身の回りのお世話を、していました。……話しても、いいでしょうか。"),
      say("下働き", "あの方の、ふだんの様子を、知っているのは、きっと、わたしたちだけです。"),
    ],
    offerPrompt: "証言を聞きますか？",
    acceptLabel: "聞く",
    hint: [say("下働き", "ほかの下働きの人たちにも、話を聞いてみてください。")],
    steps: [
      {
        mapId: "toushin-town", tileX: 4, tileY: 5, color: "#9a9aa8", appearance: "person",
        commands: [say("庭師", "代表は、いつも、同じ時刻に庭を歩かれました。……古い記録の棚から、何か大きな箱を持ち出しては、夜遅くまで書斎にこもってらっしゃいましたよ。")],
      },
      {
        mapId: "toushin-town", tileX: 22, tileY: 5, color: "#9a9aa8", appearance: "person",
        commands: [say("厨房係", "代表は、お食事を、ほとんど召し上がりませんでした。いつも、遠くを見ておられて。……あの方は、何か、重いものを背負っておいででした。")],
      },
    ],
    complete: [
      say("下働き", "……決定的なことは、何もお話しできません。でも、あの方が、悪い人にだけは、見えなかったんです。"),
      say("ユーリ", "平和のために、と言っていた。……その気持ちだけは、嘘じゃなかったのかもしれない。"),
    ],
    after: onceFlag("chapter9_cleared", [say("下働き", "あの方は、公正な場で裁きを受けると聞きました。……私も、知っていることを、きちんとお話しするつもりです。")], [say("下働き", "……あの方が、どうなってしまうのか、それだけが、心配です。")]),
  },
  {
    id: "S-025",
    key: "s025",
    title: "灯里からの手紙",
    unlockFlags: ["chapter8_intro_seen"],
    giver: { mapId: "toushin-town", tileX: 21, tileY: 3, color: "#8a9ab0" },
    locked: [say("配達人", "灯里への便りなら、明日発ちますよ。")],
    offer: [
      say("配達人", "灯里のカセン支部長から、お手紙が届いています。ずいぶん、分厚い封筒ですよ。"),
      say("配達人", "大事なお手紙なので、宿屋の前のポストに、鍵をかけて入れておきました。"),
    ],
    offerPrompt: "手紙を受け取りますか？",
    acceptLabel: "受け取る",
    hint: [say("配達人", "手紙は、宿屋の前のポストです。")],
    steps: [
      {
        mapId: "toushin-town", tileX: 7, tileY: 5, color: "#b0a080", appearance: "post",
        commands: [
          say("カセン", "ユーリ、元気にしているかい。……君のおじいさん、ソウイチは、私のいちばん近くにいた同僚だった。"),
          say("カセン", "静まりの年、私は、何もできなかった。言葉を濁していたのは、そのせいだ。……許しておくれ。"),
          ...onceFlag(
            "chapter9_cleared",
            [say("ユーリ", "おじいちゃんが帰る前に、書いてくれた手紙だ。……今ごろは、二人でお茶を飲んでいるかな。")],
            [say("ユーリ", "……カセンさん。ずっと、ひとりで、抱えてたんだ。")],
          ),
        ],
      },
    ],
    complete: [
      say("配達人", "いい手紙でしたか？ ……送った人の想いが、封筒の厚みにも表れる気がします。"),
      ...onceFlag(
        "chapter9_cleared",
        [say("ユーリ", "灯里に寄って、カセンさんに、ちゃんと、お礼を言おう。")],
        [say("ユーリ", "帰ったら、カセンさんに、ちゃんと、お礼を言おう。")],
      ),
    ],
    after: [say("配達人", "返事は、いつでも、お預かりしますよ。")],
  },
  {
    id: "S-026",
    key: "s026",
    title: "祖父の同僚だった老人",
    unlockFlags: ["chapter8_intro_seen"],
    giver: { mapId: "toushin-hall", tileX: 15, tileY: 3, color: "#a09080" },
    locked: [say("老人", "……昔の話は、あまりしたくないんじゃ。")],
    offer: [
      say("老人", "……ソウイチの、孫か。面影が、あるな。あやつとは、若いころ、同じ部屋で仕事をした。"),
      say("老人", "話を、聞きたいか？ 議場の脇の、古い椅子で、ゆっくり話そう。"),
    ],
    offerPrompt: "祖父の話を聞きますか？",
    acceptLabel: "聞く",
    hint: [say("老人", "議場の脇の椅子で、待っておる。")],
    steps: [
      {
        mapId: "toushin-hall", tileX: 5, tileY: 4, color: "#b0a080", appearance: "person",
        commands: [
          say("老人", "ソウイチは、頑固で、誰よりも、人の話を聞く男じゃった。会議で、いつも最後に、いちばん短く、いちばん大事なことを言う。"),
          say("老人", "あの年、あやつは、笑って言うたんじゃ。「もし、俺が来なくなったら、孫に、この腕輪を頼む」とな。"),
          say("ユーリ", "……この腕輪。おじいちゃんが、ぼくに。"),
        ],
      },
    ],
    complete: [
      ...onceFlag(
        "chapter9_cleared",
        [
          say("老人", "あやつが帰ってきたと聞いた。……どこかで生きておる気が、ずっとしておったんじゃ。"),
          say("老人", "伝えてくれ。「約束の酒は、まだ残してある。早う飲みに来い」とな。"),
        ],
        [
          say("老人", "あやつが、どこかで生きておる気が、ずっとしておる。……理由はない。ただ、そう思うんじゃ。"),
          say("老人", "もし、会えたら、伝えてくれ。「約束の酒は、まだ残してある」とな。"),
        ],
      ),
    ],
    after: onceFlag("chapter9_cleared", [say("老人", "あやつが、帰ってきたそうじゃな。……ありがとうよ。約束の酒を、やっと開けられるわい。")], [say("老人", "お前さんの目は、あやつによく似ておる。頼んだぞ。")]),
  },
  {
    id: "S-032",
    key: "s032",
    title: "静滅教団の終わり",
    unlockFlags: ["chapter8_intro_seen", "side_s031_done"],
    giver: { mapId: "toushin-town", tileX: 10, tileY: 5, color: "#8a8098" },
    locked: [say("旅の男", "……静かな町だ。人も、灯りも、多いのに。")],
    offer: [
      say("旅の男", "白い衣の人が、路地の奥で、ひとりで座り込んでいるんだ。声をかけても、返事がない。"),
      say("旅の男", "知っている顔か？ ……そうか。会ってやってくれ。"),
    ],
    offerPrompt: "その人に会いに行きますか？",
    acceptLabel: "会いに行く",
    hint: [say("旅の男", "路地の奥だ。足元に気をつけて。")],
    steps: [
      {
        mapId: "toushin-town", tileX: 19, tileY: 5, color: "#e8e4d8", appearance: "person",
        leaves: { after: "step", trace: "rock" },
        afterCommands: [say(undefined, "小さな白い灯り石が、静かに残っている。")],
        commands: [
          say("澄影", "……ああ、あなた方、ですか。わたしは、もう、輪郭が……保てなくて。"),
          say("ユーリ", "自分の心を、何度も手放したんですね。……戻ってきて。誰かが、あなたの名前を呼んでいる。"),
          say("澄影", "……名前……ああ、そうだ。わたしは……。……ありがとう。少しだけ、思い出せた。"),
          say(undefined, "澄影は静かに微笑むと、光に溶けるように姿を消した。……あとには、小さな白い灯り石だけが残った。"),
        ],
      },
    ],
    complete: [
      say("旅の男", "白い衣の人は、いなくなったのか。……不思議だ、町の空気が、少し軽くなった気がする。"),
      say("旅の男", "信者だった人たちも、少しずつ、自分の言葉を取り戻しているそうだ。"),
    ],
    reward: "手帳に「静滅教団」の顛末が記録された。",
    after: [say("旅の男", "教えは消えても、悲しみを分けあう場所は、必要なんだろうな。")],
  },
  // ===== エンディング後 =====
  {
    id: "S-027",
    key: "s027",
    title: "仲間たちのその後",
    unlockFlags: ["chapter9_cleared"],
    giver: { mapId: "touri-branch", tileX: 4, tileY: 2, color: "#9a8ab0" },
    locked: [say("支部の職員", "みなさん、お疲れさまです。")],
    offer: [
      say("支部の職員", "本当に、お疲れさまでした。……仲間のみなさんが、それぞれの町で、話したいことがあるそうですよ。"),
      say("支部の職員", "会いに行ってみては、どうですか？ 短い話ですが、大切な話です。"),
    ],
    offerPrompt: "仲間たちに会いに行きますか？",
    acceptLabel: "会いに行く",
    hint: [say("支部の職員", "レト、ミナ、ガイド、オルカ、アヤメ。それぞれの町で、待っています。")],
    steps: [
      { mapId: "touri-town", tileX: 4, tileY: 2, color: "#a0b0d0", appearance: "person", spriteName: "レト", commands: [say("レト", "調べたいことが、また増えたよ。静まりの年の記録を、ちゃんと本にまとめようと思ってる。手伝ってくれる？")] },
      { mapId: "mugikano-village", tileX: 10, tileY: 5, color: "#a0c0d0", appearance: "person", spriteName: "ミナ", commands: [say("ミナ", "幼なじみと、手紙を書き合っているんです。歪みがこわくて近づけなかった水路も、ちゃんと見回れるようになりました。")] },
      { mapId: "garasuko-town", tileX: 10, tileY: 5, color: "#d0c0a0", appearance: "person", spriteName: "ガイド", commands: [say("ガイド", "従兄と、ちゃんと話せたよ。商会を継ぐのは、まだ先だけど、いつか、みんなの町へ、荷を届けたいんだ。")] },
      { mapId: "tetsukusari-town", tileX: 7, tileY: 5, color: "#a09080", appearance: "person", spriteName: "オルカ", commands: [say("オルカ", "組合の仕事は忙しい。……だが、今は笑って立っていられる。それが、いちばんの報告だ。")] },
      { mapId: "shimohara-town", tileX: 12, tileY: 6, color: "#a0b0c0", appearance: "person", spriteName: "アヤメ", commands: [say("アヤメ", "……手帳、お見せします。あなたたちのことが、いちばんたくさん書いてあるんです。……だから、旅は、まだ続けたくて。")] },
    ],
    complete: [
      say("支部の職員", "みなさん、それぞれの道を、歩いておられるのですね。……ユーリさんたちの旅が、たくさんの人に、光を灯しました。"),
      say("ユーリ", "うん。……旅は、まだ、終わらない気がする。"),
    ],
    reward: "みんなとの思い出が、ひとつ増えた。",
    after: [say("支部の職員", "またいつでも、お立ち寄りください。支部は、いつも、あなたたちの家です。")],
  },
  {
    id: "S-028",
    key: "s028",
    title: "虚灯宮の奥へ続く道",
    unlockFlags: ["chapter9_cleared", "side_s027_done"],
    giver: { mapId: "kyotoukyu-court", tileX: 7, tileY: 5, color: "#c8d8e8" },
    locked: [say("灯守り", "宮の奥は、まだ、静かに眠っています。")],
    offer: [
      say("灯守り", "……ソウイチ殿は、こう言い残されたそうですね。「まだ何かが眠っておる」と。"),
      say("灯守り", "わたしは、この宮の灯守り。奥の間の、さらに奥へ続く道の、鍵を預かっています。"),
      say("灯守り", "行けば、戻れないかもしれません。それでも、ご覧になりますか？"),
    ],
    offerPrompt: "宮の奥へ続く道を見ますか？",
    acceptLabel: "見る",
    hint: [say("灯守り", "奥の間の、祭壇の裏です。……覚悟が決まったら、お進みください。")],
    steps: [
      {
        mapId: "kyotoukyu-sanctum", tileX: 13, tileY: 5, color: "#a8d4e8", appearance: "stairs",
        commands: [
          say(undefined, "祭壇の裏の床に、ぽっかりと、下へ続く階段が口を開けた。冷たい光が、下から、ゆっくり昇ってくる。"),
          say("アヤメ", "……深いですね。この先は、二十年前の事件よりも、ずっと古い時代につながっている気がします。"),
          say("ユーリ", "行こう。みんなで、確かめよう。"),
        ],
      },
    ],
    complete: [
      say("灯守り", "扉は、開かれました。……この先で、何を見ても、どうか、灯りを、絶やさないでください。"),
    ],
    reward: "「虚灯宮・深部」への道が開いた。",
    after: onceFlag("deep_yugami_defeated", [say("灯守り", "深部の奥の気配が、静まりました。……灯りを絶やさず、よくぞ戻られました。")], [say("灯守り", "深部への道は、開いています。どうか、お気をつけて。あなたたちの旅は、まだ続いています。")]),
  },
];
