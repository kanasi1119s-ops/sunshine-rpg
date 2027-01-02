import { onceFlag, buildSideStoryNpcs, say, type SideStory } from "./side-story";
import { SIDE_STORIES_LATE } from "./side-stories-late";
import type { Npc } from "../npc";

/**
 * サブストーリー（`docs/story/side-stories.md` の骨子を実装したもの。形式は `side-story.ts`）。
 * ごほうびは灯貨と飾り。信頼度のしくみは無い（思い出として一文を出す）。仮: セリフは簡易。
 */
export const SIDE_STORIES: SideStory[] = [
  ...SIDE_STORIES_LATE,
  // ===== 序章（灯里）=====
  {
    id: "S-001",
    key: "s001",
    title: "迷子の「灯り貂」",
    unlockFlags: ["chapter0_yugami_defeated"],
    giver: { mapId: "touri-town", tileX: 9, tileY: 3, color: "#e0a060" },
    locked: [say("子ども", "……あっ、ううん、なんでもない。")],
    offer: [
      say("子ども", "ねえ、お兄ちゃん、お姉ちゃん。ぼくの灯り貂の「ルル」がいなくなっちゃったんだ。"),
      say("子ども", "灯り貂は、灯り石のそばで、ぽっと光るふわふわの生き物だよ。町のどこかにいるはずなんだ。"),
    ],
    offerPrompt: "ルルを捜しますか？",
    acceptLabel: "捜してみる",
    hint: [say("子ども", "ルル、まだ見つからないの……？ 市場の近くかな。倉庫のほうも見てほしいな。")],
    steps: [
      {
        mapId: "touri-town", tileX: 2, tileY: 7, color: "#c8a878", appearance: "footprint",
        commands: [say(undefined, "市場の売り場のうしろに、小さな足あとが残っている。干し魚のかけらが、ちょっとかじられていた。")],
      },
      {
        mapId: "touri-town", tileX: 17, tileY: 7, color: "#c8a878", appearance: "marten",
        commands: [
          say(undefined, "倉庫の裏の木箱の上で、ふわふわの小さな生き物が丸くなっている。ぽっと、やさしく光った。"),
          say("ユーリ", "見つけた。市場の匂いに誘われて、迷いこんでいたんだな。"),
        ],
      },
    ],
    complete: [
      say("子ども", "ルルだ！ よかった、ありがとう！ 干し魚を食べすぎて、動けなくなってたんだね。"),
      say("子ども", "お礼に、おかあさんが作った灯り草の匂い袋をあげる。いい匂いで、元気が出るんだよ。"),
    ],
    itemId: "side-s001",
    after: [say("子ども", "ルルは、いまぼくのひざの上でぐっすり寝てるよ。ありがとう！")],
  },
  {
    id: "S-002",
    key: "s002",
    title: "レトの忘れ物",
    unlockFlags: ["chapter0_reto_joined"],
    giver: { mapId: "touri-branch", tileX: 6, tileY: 3, color: "#8a9ab8" },
    locked: [say("資料室の係", "資料室は、灯りの相談所の調査員のための部屋です。")],
    offer: [
      say("資料室の係", "レトさんが、資料室の古い棚に、封筒を預けたままなんです。取りに行くのを、手伝っていただけませんか？"),
      say("資料室の係", "棚の奥の、一番下です。わたしは腰が痛くて……。"),
    ],
    offerPrompt: "封筒を取りに行きますか？",
    acceptLabel: "取りに行く",
    hint: [say("資料室の係", "封筒は、棚の奥の、一番下です。埃をかぶっているので、お気をつけて。")],
    steps: [
      {
        mapId: "touri-branch", tileX: 2, tileY: 4, color: "#a08a6a", appearance: "letter",
        commands: [
          say(undefined, "棚の一番下に、古い封筒が挟まっている。表には、几帳面な字で「静まりの年 覚え書き」と書かれていた。"),
          ...onceFlag(
            "chapter9_cleared",
            [say("レト", "……あ、それ。静まりの年を本にまとめる前に、取りに来ないとって思ってたんだ。ありがとう。")],
            [say("レト", "……あ、それ。ありがとう。中身は、まだ見せられないんだ。ごめん。")],
          ),
        ],
      },
    ],
    complete: [
      say("資料室の係", "ああ、レトさんの手に戻ったんですね。よかった。ありがとうございます。"),
      say("資料室の係", "お礼に、この資料室は、いつでも自由にお使いください。"),
    ],
    reward: "灯里支部の資料室を、使わせてもらえることになった。",
    after: [say("資料室の係", "資料室は、いつでもどうぞ。棚の整理を、ときどき手伝ってくれるとうれしいですけどね。")],
  },
  // ===== 第1章（麦香野）=====
  {
    id: "S-003",
    key: "s003",
    title: "水車小屋の修理",
    unlockFlags: ["chapter1_reported_to_elder"],
    giver: { mapId: "mugikano-village", tileX: 5, tileY: 7, color: "#b09070" },
    locked: [say("水車小屋の老人", "水が戻るのは、いつになることやら……。")],
    offer: [
      say("水車小屋の老人", "水は戻ったが、水車の羽根が折れたままでな。わし一人じゃ、直せん。"),
      say("水車小屋の老人", "板と縄を、集めてきてくれんか。村の物置と、水路のそばに転がっとるはずじゃ。"),
    ],
    offerPrompt: "水車を直すのを手伝いますか？",
    acceptLabel: "手伝う",
    hint: [say("水車小屋の老人", "板は物置に、縄は水路のそばじゃ。頼んだぞ。")],
    steps: [
      { mapId: "mugikano-village", tileX: 13, tileY: 5, color: "#a08a6a", appearance: "planks", commands: [say(undefined, "物置の隅に、まだ使えそうな丈夫な板が積んである。かついで持っていくことにした。")] },
      { mapId: "mugikano-village", tileX: 11, tileY: 11, color: "#a08a6a", appearance: "rope", commands: [say(undefined, "水路のそばに、太い縄が束ねて置いてある。水を吸って重いが、しっかりしている。")] },
    ],
    complete: [
      say("水車小屋の老人", "うむ、これで直せる。……ほれ、ぎいっと回った。ひさしぶりの音じゃ。"),
      say("水車小屋の老人", "歪みが去ったあとの暮らしは、こうやって少しずつ戻っていくんじゃな。ありがとうよ。"),
    ],
    reward: "麦香野の特産・麦のクッキーをもらって、みんなで分けて食べた。",
    after: [say("水車小屋の老人", "水車がまわると、小屋じゅうが小麦の匂いになる。いい村じゃろう？")],
  },
  {
    id: "S-004",
    key: "s004",
    title: "ミナの幼なじみを探して（前編）",
    unlockFlags: ["chapter1_mina_joined"],
    giver: { mapId: "mugikano-village", tileX: 16, tileY: 8, color: "#9a7a8a" },
    locked: [say("洗濯おばさん", "今日はいい天気ねえ。洗濯物がよく乾くわ。")],
    offer: [
      say("洗濯おばさん", "ミナちゃんの、あの子のことかい？ 幼なじみの男の子ね。最後に見たのは、水源の古い橋のあたりだったよ。"),
      say("ミナ", "……ユーリさん。調べるの、つきあってもらえませんか？ 一人だと、怖くて。"),
    ],
    offerPrompt: "幼なじみの手がかりを探しますか？",
    acceptLabel: "つきあう",
    hint: [
      say("洗濯おばさん", "井戸端と、水源の古い橋で聞いてみるといいよ。橋の西の小道を下ると、古い舟小屋もある。"),
    ],
    steps: [
      {
        mapId: "mugikano-village", tileX: 8, tileY: 4, color: "#b0a070", appearance: "person",
        commands: [
          say("井戸端の少年", "その子なら、歪みが出た日の前の晩、水源のほうへ走っていくのを見たよ。手に、青い石を持ってた。"),
          say("ミナ", "青い石……。あの子が宝物にしていた、水色の灯り石です。"),
        ],
      },
      {
        mapId: "mugikano-water-source", tileX: 6, tileY: 6, color: "#8aa8b8", appearance: "trace",
        commands: [
          say(undefined, "古い橋のたもとに、小さな足あとの跡が乾いて残っている。その先に、水色の欠片がひとつ落ちていた。"),
          say("ミナ", "……これ、あの子の石の欠片です。お願い、無事でいて。"),
          say("ミナ", "足あとは、西の沢のほうへ続いています。"),
        ],
      },
      {
        mapId: "mugikano-brook", tileX: 5, tileY: 4, color: "#a08a6a", appearance: "firewood",
        commands: [
          say(undefined, "舟小屋の軒下に、小さなたき火の跡がある。木の皮の器に、食べ残しの木の実が入っていた。"),
          say("レト", "子どもがひとりで組んだ火だな。一晩じゃない。何日か、ここにいた跡だ。"),
          say("ミナ", "教えたの、わたしです。雨の日は、下に石を敷くんだよって……。"),
        ],
      },
      {
        mapId: "mugikano-brook", tileX: 4, tileY: 11, color: "#8a7a5a", appearance: "footprint",
        commands: [
          say(undefined, "ぬかるんだ荷車道に、深い轍が残っている。轍のそばで、小さな足あとがぷつりと消えていた。"),
          {
            type: "choice",
            text: "小さな足あとは、どうして消えたのだろう？",
            options: [
              { label: "沢に落ちた", commands: [say("レト", "いや、沢は反対側だ。足あとは、車輪の跡のすぐわきで終わっている。")] },
              { label: "荷車に乗せてもらった", commands: [say("ユーリ", "足あとが車輪のわきで消えています。だれかが、荷車に乗せてくれたのではないでしょうか。")] },
              { label: "引き返した", commands: [say("レト", "戻った足あとが無い。ここから先は、歩いていないんだ。")] },
            ],
          },
          say(undefined, "轍は、東の山のほうへ向かっている。"),
          say("ミナ", "……拾ってくれた人がいるんですね。きっと、生きていてくれます。"),
        ],
      },
    ],
    complete: [
      say("ミナ", "手がかりは見つかりましたけど、本人にはまだ会えませんでしたね。でも、ひとりじゃなかったから、最後まで調べられました。ありがとうございます、ユーリさん。"),
      say("洗濯おばさん", "ミナちゃんの顔が、少し明るくなったねえ。あの子の続きは、また遠くで見つかるかもしれないよ。"),
    ],
    reward: "ミナとの絆が深まった。",
    after: onceFlag("side_s010_step1", [say("洗濯おばさん", "聞いたよ、あの子が見つかったんだってね！ ミナちゃんの晴れた顔を見て、こっちまで泣けてきたよ。")], [say("洗濯おばさん", "きっと、どこかで元気にしてるよ。信じて待つのも、大事なことさ。")]),
  },
  {
    id: "S-005",
    key: "s005",
    title: "水争いの後始末",
    unlockFlags: ["chapter1_reported_to_elder"],
    giver: { mapId: "mugikano-village", tileX: 19, tileY: 5, color: "#8a9a70" },
    locked: [say("農夫", "水が枯れてから、ほかの田の連中と、口もきいとらん。")],
    offer: [
      say("農夫", "水争いのとき、わしは隣の田のやつに、ひどいことを言ってしもうた。謝りたいんじゃが、きっかけがなくてな。"),
      say("農夫", "この、麦の束を、隣の田のあいつに届けてくれんか。わしからだとは、言わんでもええ。"),
    ],
    offerPrompt: "麦の束を届けますか？",
    acceptLabel: "届ける",
    hint: [say("農夫", "隣の田のやつは、水路の向こうにおる。麦の束、頼んだぞ。")],
    steps: [
      {
        mapId: "mugikano-village", tileX: 8, tileY: 12, color: "#8a9a70", appearance: "person",
        commands: [
          say("隣の田の農夫", "……この麦、あいつの田のものだな。まったく、素直じゃないんだから。"),
          say("隣の田の農夫", "俺も言いすぎたんだ。今度の収穫祭には、こっちから声をかけるよ、と伝えてくれ。"),
        ],
      },
    ],
    complete: [
      say("農夫", "……そうか。あいつも、そう言うたか。やれやれ、ええ年をして、意地を張りおって。"),
      say("農夫", "歪みとちがって、人の争いは、話せばおさまるもんじゃな。ありがとう。"),
    ],
    itemId: "side-s005",
    after: [say("農夫", "収穫祭には、あいつと二人で酒を酌み交わすつもりじゃ。")],
  },
  // ===== 第2章（硝子湖）=====
  {
    id: "S-006",
    key: "s006",
    title: "湖上市場の値切り合戦",
    unlockFlags: ["chapter2_intro_seen"],
    giver: { mapId: "garasuko-town", tileX: 8, tileY: 4, color: "#d0a050" },
    locked: [say("商人の少女", "いらっしゃい！ 今日もいい品がそろってるよ！")],
    offer: [
      say("商人の少女", "お兄さん、お姉さん、旅の人でしょ？ あたしと勝負しない？ この干し果物、一番安く買えた人の勝ちね。"),
      say("商人の少女", "市場の三軒を回って、いちばん安い値をつけた店を見つけてきなよ。あたしは、もう見つけたけどね！"),
    ],
    offerPrompt: "値切り勝負を受けますか？",
    acceptLabel: "受けて立つ",
    hint: [say("商人の少女", "三軒とも回った？ 値切るときは、笑顔が大事なんだよ。")],
    steps: [
      { mapId: "garasuko-town", tileX: 3, tileY: 6, color: "#c0a878", appearance: "person", commands: [say("魚屋", "その干し果物？ 百二十灯貨だね。まけて、百だ！")] },
      { mapId: "garasuko-town", tileX: 12, tileY: 3, color: "#c0a878", appearance: "person", commands: [say("布屋", "干し果物なら、うちは九十五灯貨。あなたの笑顔に免じて、九十！")] },
      { mapId: "garasuko-town", tileX: 18, tileY: 6, color: "#c0a878", appearance: "person", commands: [say("香辛料屋", "うちは八十五灯貨さ。旅の人には、特別に八十にしとくよ。")] },
    ],
    complete: [
      say("商人の少女", "へえ、八十灯貨か！ やるじゃない、あたしの負け。あたしは八十五までしか、まけさせられなかった。"),
      say("商人の少女", "お礼に、勝った人へのほうびをあげる。今度は、負けないからね！"),
    ],
    after: [say("商人の少女", "また勝負しようね！ ……ところで、あたし、いつか大きな商会を持つのが夢なの。")],
  },
  {
    id: "S-007",
    key: "s007",
    title: "ガイドの従兄の噂",
    unlockFlags: ["chapter2_guide_joined"],
    giver: { mapId: "garasuko-town", tileX: 16, tileY: 5, color: "#8a8aa8" },
    locked: [say("船乗り", "港は今日も、風向きが悪いな。")],
    offer: onceFlag(
      "chapter4_reported",
      [
        say("船乗り", "密輸の元締めがガイドの従兄だって噂があったろ。違ったって話だが、まだ本気にしてるやつがいるんだ。"),
        say("船乗り", "どんな噂だったのか、港と市場で聞いてみるか？ ただし、本人の前では言わないほうがいい。"),
      ],
      [
        say("船乗り", "密輸の元締めがガイドの従兄だって噂、聞いたか？ 町じゅうの噂だぜ。"),
        say("船乗り", "確かめたいなら、港と市場で聞いてみな。ただし、本人の前では言わないほうがいい。"),
      ],
    ),
    offerPrompt: "噂を聞き込みますか？",
    acceptLabel: "聞き込む",
    hint: [say("船乗り", "港の桟橋と、市場の裏で、口の軽いやつが話してるはずだ。")],
    steps: [
      { mapId: "garasuko-town", tileX: 2, tileY: 4, color: "#a09080", appearance: "person", commands: [say("桟橋の男", "ああ、あの一家か。従兄は、あちこちの港に顔がきくらしい。金回りが、妙にいいんだ。")] },
      { mapId: "garasuko-town", tileX: 14, tileY: 8, color: "#a09080", appearance: "person", commands: [say("市場の女", "ガイドちゃん、いい子なんだけどねえ。あの従兄が来ると、いつも青い顔をしてたわ。")] },
    ],
    complete: [
      ...onceFlag(
        "chapter4_reported",
        [
          say("船乗り", "まあ、この噂はもう片がついたんだってな。従兄は、名前を使われてただけだと聞いたぜ。"),
          say("ユーリ", "はい。噂だけで決めつけなくて、よかったです。"),
        ],
        [
          say("船乗り", "な、疑わしい話ばかりだろ。……まあ、ガイドが何も知らないって保証は、俺にはできねえがな。"),
          say("ユーリ", "うーん……。本人が話してくれるまで、待ったほうがよさそうだ。"),
        ],
      ),
    ],
    after: onceFlag("chapter4_reported", [say("船乗り", "ガイドの従兄は、名前を使われただけだったんだってな。……噂を真に受けて、悪いことをしたよ。")], [say("船乗り", "噂は噂だ。あんたたちの目で、確かめるのがいい。")]),
  },
  {
    id: "S-008",
    key: "s008",
    title: "湖の渡し守の昔語り",
    unlockFlags: ["chapter2_intro_seen"],
    giver: { mapId: "garasuko-town", tileX: 19, tileY: 2, color: "#7a9aa8" },
    locked: [say("渡し守", "湖の上は、今日も静かだ。")],
    offer: [say("渡し守", "湖の話を、聞いていくかい？ 灯り石の交易が始まった頃の、古い話だよ。")],
    offerPrompt: "昔語りを聞きますか？",
    acceptLabel: "聞く",
    hint: [],
    steps: [],
    complete: [
      say("渡し守", "昔、この湖は、ただの澄んだ水たまりだった。灯り石を運ぶ小舟が、一艘、また一艘と増えて、いまの町になったんだ。"),
      say("渡し守", "石は人を豊かにしたが、争いのタネにもなった。それでも人は、石を運ぶのをやめなかった。……人ってのは、そういうもんさ。"),
    ],
    after: [say("渡し守", "湖は、何もかも見てきた。あんたたちの旅も、きっと覚えているよ。")],
  },
  // ===== 第3章（鉄鏈鉱山）=====
  {
    id: "S-009",
    key: "s009",
    title: "組合の書類整理",
    unlockFlags: ["chapter3_intro_seen"],
    giver: { mapId: "tetsukusari-town", tileX: 9, tileY: 3, color: "#8a8aa0" },
    locked: [say("組合の事務員", "書類の山が、崩れそうです……。")],
    offer: [
      say("組合の事務員", "労働争議で、組合の書類がぐちゃぐちゃなんです。日付順に並べ直すのを、手伝っていただけませんか？"),
      say("組合の事務員", "床に散らばった分と、棚から落ちた分の、二か所です。"),
    ],
    offerPrompt: "書類の整理を手伝いますか？",
    acceptLabel: "手伝う",
    hint: [say("組合の事務員", "床の分と、棚の分。どちらも、日付順にお願いします。")],
    steps: [
      { mapId: "tetsukusari-town", tileX: 6, tileY: 6, color: "#b8b0a0", appearance: "papers", commands: [say(undefined, "床いっぱいの書類を拾い集め、日付を確かめながら、一枚ずつそろえていく。")] },
      { mapId: "tetsukusari-town", tileX: 15, tileY: 6, color: "#b8b0a0", appearance: "books", commands: [say(undefined, "棚から落ちた帳簿は、背表紙の番号がバラバラだ。番号順に、きれいに戻していく。")] },
    ],
    complete: [
      say("組合の事務員", "おかげで、書類が全部そろいました。ありがとうございます！"),
      say("組合の事務員", "そういえば、うちの代表のオルカさんは、書類仕事だけは、いつも後回しにするんですよ。"),
    ],
    after: [say("組合の事務員", "書類がそろうと、気持ちまでそろう気がします。またお願いするかもしれません。")],
  },
  {
    id: "S-010",
    key: "s010",
    title: "ミナの幼なじみを探して（後編）",
    unlockFlags: ["chapter3_orca_joined", "side_s004_done"],
    giver: { mapId: "tetsukusari-town", tileX: 3, tileY: 8, color: "#9a7a8a" },
    locked: [say("旅の女", "……なんでもないの、ただの旅の者よ。")],
    offer: [
      say("旅の女", "あなたたち、麦香野から人を捜しに来たんでしょう？ 水色の灯り石を持った男の子なら、知ってるわ。"),
      say("旅の女", "その子は、鉱山の町のはずれで、静かに暮らしてる。会ってみる？"),
      say("ミナ", "……ユーリさん、お願いします。一緒に行ってください。"),
    ],
    offerPrompt: "その人に会いに行きますか？",
    acceptLabel: "会いに行く",
    hint: [say("旅の女", "町のはずれの、古い石の家よ。落ち着いて、ゆっくり話してね。")],
    steps: [
      {
        mapId: "tetsukusari-town", tileX: 19, tileY: 8, color: "#a0a8c0", appearance: "person",
        commands: [
          say("幼なじみ", "……ミナ？ ミナなのか？"),
          say("ミナ", "うん。ずっと、探してた。無事でよかった……。"),
          say("幼なじみ", "あの日、歪みに巻きこまれて、記憶が曖昧になって、家に戻れなかったんだ。心配かけて、ごめん。"),
          say("ミナ", "ううん、いいの。生きていてくれれば。……ユーリさん、みなさん、ありがとうございます。"),
        ],
      },
    ],
    complete: [
      say("旅の女", "会えたのね。よかった。あの子、ずっと誰かを待っているような顔をしてたの。"),
      say("ミナ", "歪みが怖くて、ずっと目をそらしていました。でも、向き合ってよかったです。これからも、みなさんと戦えます。"),
    ],
    reward: "ミナがさらに頼もしくなった。",
    after: [say("旅の女", "あの二人、これからは時々、手紙のやり取りをするそうよ。")],
  },
  {
    id: "S-011",
    key: "s011",
    title: "事故の記憶",
    unlockFlags: ["chapter3_orca_joined"],
    giver: { mapId: "tetsukusari-town", tileX: 12, tileY: 6, color: "#8a7a6a" },
    locked: [say("年配の鉱夫", "坑道の奥は、まだ通れんよ。")],
    offer: [
      say("年配の鉱夫", "……あんたたち、オルカの仲間だな。あの子は、昔の落盤で、仲間を助けられんかったことを、今も背負っておる。"),
      say("年配の鉱夫", "事故のあった坑口に、花を供えに行く日じゃ。ついていってやってくれんか。"),
    ],
    offerPrompt: "オルカに付き添いますか？",
    acceptLabel: "付き添う",
    hint: [say("年配の鉱夫", "坑口は、町の北の、古い入口じゃ。花は、もう供えてある。")],
    steps: [
      {
        mapId: "tetsukusari-mine", tileX: 8, tileY: 7, color: "#9a9aa8", appearance: "flowers",
        commands: [
          say(undefined, "古い坑口の前に、花束が供えられている。オルカは、黙ってそこに立っていた。"),
          say("オルカ", "……あの日、私が、もう少し早く気づいていれば。"),
          say("ユーリ", "オルカさん。あなたのせいじゃありません。みんな、それを分かっています。"),
          say("オルカ", "……そうか。ありがとう。そう言ってもらえると、少し、肩が軽くなる。"),
        ],
      },
    ],
    complete: [
      say("年配の鉱夫", "あの子が、誰かに背中を見せたのは、初めてじゃ。ありがとうよ。"),
      say("年配の鉱夫", "岩はな、崩れることもあるが、積み直すこともできる。あの子も、きっと、そうなれる。"),
    ],
    reward: "オルカとの絆が深まった。",
    after: [say("年配の鉱夫", "オルカが、前より笑うようになった。それだけで、わしは十分じゃ。")],
  },
  // ===== 第4章（砂音）=====
  {
    id: "S-012",
    key: "s012",
    title: "隊商の道案内",
    unlockFlags: ["chapter4_intro_seen"],
    giver: { mapId: "sanone-town", tileX: 8, tileY: 3, color: "#c0a060" },
    locked: [say("隊商の若者", "砂は、今日も風で動いてるな。")],
    offer: [
      say("隊商の若者", "砂の上は、道が毎日変わるんだ。隊商を安全な経路へ、先導してもらえないか。"),
      say("隊商の若者", "目印は、風に削られた三本の岩さ。順番に、確かめてきてほしい。"),
    ],
    offerPrompt: "隊商の先導を引き受けますか？",
    acceptLabel: "引き受ける",
    hint: [say("隊商の若者", "三本の岩は、町の外れに向かって並んでる。順番に、頼むよ。")],
    steps: [
      { mapId: "sanone-camp", tileX: 5, tileY: 4, color: "#b8a078", appearance: "rock", commands: [say(undefined, "一本目の岩には、風が削った、矢印のような模様がある。東を指している。")] },
      { mapId: "sanone-camp", tileX: 11, tileY: 4, color: "#b8a078", appearance: "rock", commands: [say(undefined, "二本目の岩の根元の砂は、しっかり固まっている。ここなら、荷馬車も沈まない。")] },
      { mapId: "sanone-camp", tileX: 17, tileY: 5, color: "#b8a078", appearance: "rock", commands: [say(undefined, "三本目の岩の向こうに、緑の見える窪地が広がっている。ここが目的地だ。")] },
    ],
    complete: [
      say("隊商の若者", "さすがだ、砂を読むのが上手いな。これで、隊商も安全に着ける。"),
      say("隊商の若者", "ついでに教えよう。風をつかまえるコツは、帆を欲張らないことだ。"),
    ],
    reward: "風の読み方のこつを教わった。",
    after: [say("隊商の若者", "砂の上の旅は、ひとりじゃできない。あんたたちがいると、心強いよ。")],
  },
  {
    id: "S-013",
    key: "s013",
    title: "隊商の掟破り",
    unlockFlags: ["chapter4_intro_seen"],
    giver: { mapId: "sanone-town", tileX: 20, tileY: 4, color: "#a08060" },
    locked: [say("隊商の見張り", "この先の抜け道は、通行止めだ。")],
    offer: [
      say("隊商の見張り", "うちの若いのが、掟を破って、危ない抜け道を通ろうとしている。止めてくれないか。"),
      say("隊商の見張り", "……いや、事情があるのかもしれん。話だけでも、聞いてやってくれ。"),
    ],
    offerPrompt: "若者に会いに行きますか？",
    acceptLabel: "会いに行く",
    hint: [say("隊商の見張り", "若いのは、野営地の、東の外れにおるはずだ。")],
    steps: [
      {
        mapId: "sanone-camp", tileX: 14, tileY: 7, color: "#b09070", appearance: "person",
        leaves: { after: "step", trace: "footprint" },
        afterCommands: [say(undefined, "若い隊商員は、もう出発した。足あとが、東の道へ続いている。")],
        commands: [
          say("若い隊商員", "……わかってる、掟破りだって。でも、病気の妹に、遠い町の薬を早く届けたいんだ。"),
          {
            type: "choice",
            text: "どうしますか？",
            options: [
              { label: "掟を守るよう説得する", commands: [say("ユーリ", "掟は、みんなの命を守るためのものだ。遠回りでも、確かな道を行こう。"), say("若い隊商員", "……そうだな。俺が倒れたら、薬も届かない。安全な道で行くよ。"), { type: "setFlag", flag: "side_s013_kept_rule", value: true }] },
              { label: "事情を汲んで見逃す", commands: [say("ユーリ", "気をつけて。危ないと思ったら、すぐ引き返すんだ。"), say("若い隊商員", "ありがとう！ 必ず、無事に届けてみせる。"), { type: "setFlag", flag: "side_s013_let_go", value: true }] },
            ],
          },
        ],
      },
    ],
    complete: [
      {
        type: "if",
        flag: "side_s013_kept_rule",
        equals: true,
        then: [say("隊商の見張り", "そうか、説得してくれたか。遠回りでも、生きて届ければ、薬は間に合う。ご苦労だったな。")],
        else: [say("隊商の見張り", "そうか、行かせたか。……事情を聞いたうえでのことだ。無事を祈ろう。ご苦労だったな。")],
      },
      say("隊商の見張り", "掟は、人を縛るためじゃない。守るためにある。それを分かってくれる者がいて、安心した。"),
    ],
    after: [say("隊商の見張り", "あの若者の妹は、無事に薬を飲めたそうだ。……よかった。")],
  },
];

/** サブストーリーの灯貨（章が進むほど多い）。 */
const GOLD_BY_ID: Record<string, number> = {
  "S-001": 60, "S-002": 60, "S-003": 120, "S-004": 120, "S-005": 120, "S-006": 300, "S-007": 200, "S-008": 200,
  "S-009": 320, "S-010": 320, "S-011": 320, "S-012": 480, "S-013": 480,
  "S-015": 700, "S-016": 700, "S-017": 700, "S-029": 700, "S-030": 900,
  "S-018": 1000, "S-019": 1000, "S-020": 1000,
  "S-021": 1400, "S-022": 1400, "S-023": 1400, "S-031": 1500, "S-033": 1600,
  "S-024": 1900, "S-025": 1900, "S-026": 1900, "S-032": 2200,
  "S-027": 2500,
};
for (const story of SIDE_STORIES) {
  story.gold = GOLD_BY_ID[story.id];
}

export const SIDE_STORY_NPCS: Record<string, Npc[]> = buildSideStoryNpcs(SIDE_STORIES);
