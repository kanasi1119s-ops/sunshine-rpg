import type { EventCommand } from "../event/types";
import type { Npc } from "../npc";
import { say } from "./side-story";

/**
 * 町の人たち（各町に3人）。1人目は「道案内」で、いまの進み具合（依頼の前・調査中・報告前・報告後）に合わせて次の行き先を教える。
 * 2人目・3人目は、その町の暮らしや、この世界の言い伝えを話す（サブストーリーの依頼人とは別）。
 * 2人目・3人目は、章の報告を終えると `after`、本編クリア後は `ending` のひとことに変わる。
 * 仮: セリフは簡易。
 */
interface TownAmbient {
  mapId: string;
  /** 依頼を出す人（道案内のセリフに出る）。 */
  giver: string;
  /** やること（道案内がそのまま話す文。文末の「。」は付けない）。 */
  place: string;
  /** 次の行き先。 */
  next: string;
  /** 章のフラグ。 */
  accepted: string;
  defeated: string;
  reported: string;
  guide: { name: string; tileX: number; tileY: number };
  locals: { name: string; tileX: number; tileY: number; lines: string[]; after: string; ending: string; color: string }[];
}

const TOWNS: TownAmbient[] = [
  {
    mapId: "touri-town", giver: "灯りの相談所の支部長カセン", place: "町外れの、歪みが出た場所を調べるんだ", next: "東の街道の先の、麦香野の村",
    accepted: "chapter0_quest_accepted", defeated: "chapter0_yugami_defeated", reported: "chapter0_reported_to_kasen",
    guide: { name: "港の案内人", tileX: 4, tileY: 8 },
    locals: [
      { name: "漁師", tileX: 14, tileY: 4, color: "#7a9ab0", lines: ["今朝は、いい潮だったよ。灯里の魚は、灯り石の光を浴びて育つから、夜でもほんのり光るんだ。", "町の外れに、変な靄が出るようになってね。船を出すのも、少し気味が悪いよ。"], after: "靄が晴れて、また遠くの沖まで船を出せるようになったよ。ありがとうな。", ending: "大きな旅から帰ったんだって？ 顔つきが、すっかり船乗りみたいになったなあ。" },
      { name: "パン屋", tileX: 7, tileY: 2, color: "#c8a070", lines: ["焼きたてのパンは、灯り石のかまどで焼くんだよ。ふわっと、いい香りがするだろう？", "相談所の新人さんかい？ 疲れたら、うちのパンを食べていきな。"], after: "町外れの騒ぎが片づいてから、朝のお客さんが戻ってきたんだ。今日は多めに焼くよ。", ending: "おかえり！ 長い旅だったんだろう？ まずは焼きたてを、ひとつお食べ。" },
    ],
  },
  {
    mapId: "mugikano-village", giver: "村長", place: "まずは村で聞きこみをして、言い争いを収める。そのあと、北の水源を調べるんだ", next: "東の街道の先の、硝子湖の町",
    accepted: "chapter1_quest_accepted", defeated: "chapter1_yugami_defeated", reported: "chapter1_reported_to_elder",
    guide: { name: "旅の行商人", tileX: 6, tileY: 6 },
    locals: [
      { name: "農婦", tileX: 15, tileY: 12, color: "#a0b070", lines: ["麦は、水と風の恵みだよ。水路が止まると、村じゅうが困ってしまうんだ。", "収穫祭では、麦の穂の飾りを、みんなで持ち寄るんだよ。"], after: "水路に水が戻ったよ。麦の葉が、ぴんと起きたのが分かるんだ。", ending: "今年の収穫祭には、あんたたちの分の麦の穂飾りも作っておくからね。" },
      { name: "水車小屋の子", tileX: 3, tileY: 3, color: "#e0c890", lines: ["水車の音を聞くとね、ぼく、落ち着くんだ。", "大きくなったら、水車を直す仕事がしたいな。"], after: "水車がまた回ってる！ 音を聞いてると、よく眠れるんだ。", ending: "ぼく、水車の直し方をひとつ覚えたよ。止まっても、もうあわてないんだ。" },
    ],
  },
  {
    mapId: "garasuko-town", giver: "ガイド", place: "まずは町で聞きこみをして、船頭の疑いを晴らす。そのあと、密輸倉庫を調べるんだ", next: "東の街道の先の、鉄鏈鉱山の町",
    accepted: "chapter2_quest_accepted", defeated: "chapter2_yugami_defeated", reported: "chapter2_reported_to_guide",
    guide: { name: "湖の水先案内人", tileX: 13, tileY: 5 },
    locals: [
      { name: "織り子", tileX: 9, tileY: 3, color: "#b080a0", lines: ["この町の布は、湖の光を織りこんであるんだよ。夕方に見ると、きらきらするのさ。", "船の帆も、うちで織るんだ。風をよくはらむ、いい布だろう？"], after: "倉庫の騒ぎが収まって、糸の荷がちゃんと届くようになったよ。機織りがはかどるねえ。", ending: "旅の無事を祝う布を織ったんだ。湖の光を、いつもより多めに織りこんでおいたよ。" },
      { name: "釣り人", tileX: 17, tileY: 3, color: "#809ab0", lines: ["湖の底には、昔の町が沈んでるって話だよ。真夜中に、鐘の音が聞こえることがあるんだ。", "今日は、ぜんぜん釣れないなあ。"], after: "ゆうべは大きいのがかかったんだ。……逃げられたけどね。", ending: "釣れない日もあるし、釣れる日もある。待っていれば、ちゃんと帰ってくるもんだな。" },
    ],
  },
  {
    mapId: "tetsukusari-town", giver: "組合代表のオルカ", place: "まずは町の事務員さん、坑夫さん、荷車引きに話を聞く。そのあと、北の坑道を調べるんだ", next: "東の街道の先の、砂音の町",
    accepted: "chapter3_quest_accepted", defeated: "chapter3_yugami_defeated", reported: "chapter3_reported_to_orca",
    guide: { name: "坑道の案内人", tileX: 4, tileY: 12 },
    locals: [
      { name: "鉱夫の妻", tileX: 6, tileY: 10, color: "#a08070", lines: ["うちの人は、毎朝、暗いうちに坑道へ入るの。無事に帰ってくるまで、気が気でなくてね。", "この町では、鉄鎖を「命綱」って呼ぶのよ。"], after: "坑道の奥の変な音が、やんだんですって。今朝は少し、安心して送り出せたわ。", ending: "うちの人、今日も元気に帰ってきたの。当たり前のことが、いちばんうれしいのよ。" },
      { name: "鍛冶屋の弟子", tileX: 16, tileY: 10, color: "#c08050", lines: ["親方が言うんだ。「鉄は、叩かれるほど強くなる」って。おれも、そうなりたいな。", "火の色を見れば、鉄の機嫌がわかるんだってさ。まだ、ぜんぜんわからないけど。"], after: "鉱山がまた動き出して、仕事が山ほど来たよ。親方、うれしそうに怒鳴ってる。", ending: "火の色、少しだけ分かるようになったんだ。親方には、まだ内緒だけどな。" },
    ],
  },
  {
    mapId: "sanone-town", giver: "隊商の組合長", place: "まずは町の商人、ラクダ番、水売りに話を聞く。そのあと、隊商の野営地を調べるんだ", next: "東の街道の先の、霧断崖の町",
    accepted: "chapter4_quest_accepted", defeated: "chapter4_yugami_defeated", reported: "chapter4_reported",
    guide: { name: "砂漠の道案内", tileX: 5, tileY: 7 },
    locals: [
      { name: "香辛料商人", tileX: 17, tileY: 7, color: "#d09050", lines: ["砂音の市場は、日が沈んでからが本番さ。灯りがともると、店がずらっと並ぶんだ。", "この赤い粉は、ひとつまみで、料理がぐっと引きしまるよ。"], after: "荷の騒ぎが片づいて、隊商が予定どおり着くようになったよ。今夜の市場は、にぎやかになるね。", ending: "遠い旅の土産話を聞かせておくれ。お代は、赤い粉をひと袋でどうだい？" },
      { name: "ラクダ番", tileX: 11, tileY: 7, color: "#b09060", lines: ["うちのラクダは、風の向きを読むのがうまいんだ。ひと吠えしたら、砂嵐が近いってことさ。", "ラクダは頑固だけど、いちど仲良くなれば、一生の相棒だよ。"], after: "嵐がおさまって、ラクダたちもよく眠ってるよ。", ending: "うちのラクダが、あんたの顔を覚えてたよ。めったにないことなんだ。" },
    ],
  },
  {
    mapId: "kiri-town", giver: "司祭", place: "まずは町の巡礼者、書記、鐘つきに話を聞く。そのあと、北の記録の間を調べるんだ", next: "東の街道の先の、霜原の町",
    accepted: "chapter5_quest_accepted", defeated: "chapter5_yugami_defeated", reported: "chapter5_reported",
    guide: { name: "巡礼の案内人", tileX: 3, tileY: 6 },
    locals: [
      { name: "鐘つき", tileX: 12, tileY: 6, color: "#a0a8c0", lines: ["朝と夕、鐘をつくのが、わたしの仕事。霧の日は、鐘の音を頼りに、旅の人が町へ戻ってくるんだよ。", "鐘の音がやんだら、それは、霧が濃すぎるっていう合図さ。"], after: "記録の間が静かになってね。鐘の音も、前より遠くまで届く気がするよ。", ending: "今朝の鐘は、旅を終えた人たちのために、ひとつ多くついておいたよ。" },
      { name: "巡礼の老婆", tileX: 15, tileY: 3, color: "#b0a0b0", lines: ["環の祠に、毎朝ひとつ、灯りをともすの。三十年、続けているのよ。", "灯りはね、誰かを照らすためだけじゃなく、自分の心を照らすためにもあるのよ。"], after: "碑のことで町がざわついていたけれど、やっと落ち着いたねえ。今朝の灯りは、よく燃えたよ。", ending: "あなたの灯りは、ちゃんと誰かを照らしたんだね。顔を見れば分かるよ。" },
    ],
  },
  {
    mapId: "shimohara-town", giver: "番所の守り", place: "北の雪の戦跡で扉を探して、奥の施設を調べるんだ", next: "空の乗り物で行く、浮嶼",
    accepted: "chapter6_quest_accepted", defeated: "chapter6_yugami_defeated", reported: "chapter6_reported",
    guide: { name: "雪原の道案内", tileX: 5, tileY: 6 },
    locals: [
      { name: "薪割りの少年", tileX: 14, tileY: 7, color: "#a0b0c8", lines: ["冬の間は、薪がいのちだよ。ぼく、毎日、百本割るんだ。", "雪が降ると、世界がしんと静かになるんだ。それが好きなんだよ。"], after: "雪原の奥が静かになったから、少し遠くの林まで、薪を取りに行けるよ。", ending: "ぼく、今日は百一本割ったんだ。一本は、おかえりの分だよ。" },
      { name: "織物の老人", tileX: 20, tileY: 7, color: "#a0a0b8", lines: ["霜原の毛織物は、暖かいことで有名じゃ。わしが若いころは、大乱期の兵隊さんの外套も織ったもんじゃよ。", "戦のあとの雪は、何もかもを、白く覆ってくれる。良いことも、悪いこともな。"], after: "戦の跡の騒ぎは、もう収まったそうじゃな。雪の下のものは、静かに眠らせてやるのがええ。", ending: "長生きはするもんじゃ。雪どけを待つ楽しみが、また増えたわい。" },
    ],
  },
  {
    mapId: "fushima-town", giver: "雲海衆の長老", place: "北の整備区画を調べるんだ。係留庫の灯りをともすと、奥へ進めるよ", next: "空の乗り物で行く、灯芯都",
    accepted: "chapter7_quest_accepted", defeated: "chapter7_yugami_defeated", reported: "chapter7_reported",
    guide: { name: "島の案内人", tileX: 5, tileY: 7 },
    locals: [
      { name: "凧職人", tileX: 12, tileY: 6, color: "#90b0d0", lines: ["この島の子どもたちは、凧を上げて遊ぶんだ。糸が切れたら、雲の海へ落ちていってしまうけどね。", "風の強い日は、いい凧が作れるんだよ。"], after: "整備区画の騒ぎが収まって、子どもたちも安心して凧を上げてるよ。", ending: "新しい凧ができたんだ。帰ってきた旅の人の形にしようと思ったけど、むずかしくてね。" },
      { name: "雲海衆の若者", tileX: 18, tileY: 7, color: "#8090b0", lines: ["おれたちの祖先は、空を渡っていた民なんだ。今は島に暮らしてるけど、風の匂いは、忘れないよ。", "雲の上から見る朝日は、世界でいちばんきれいだと思う。"], after: "長老の顔が明るくなった。おれたちの島も、これからは下の町と行き来が増えるかもな。", ending: "今度は、おれも空を渡ってみたい。祖先みたいに、知らない町の風をかぎにさ。" },
    ],
  },
  {
    mapId: "toushin-town", giver: "議事官", place: "北の旧通りを抜けて、合議会堂へ向かうんだ", next: "議長の許しが出たあとの、最果ての虚灯宮",
    accepted: "chapter8_quest_accepted", defeated: "chapter8_yugami_defeated", reported: "chapter8_reported",
    guide: { name: "都の案内人", tileX: 3, tileY: 10 },
    locals: [
      { name: "書記見習い", tileX: 20, tileY: 10, color: "#8a90b0", lines: ["合議会堂の書庫には、大陸じゅうの記録が眠っているんだ。全部読むには、百年かかるって言われてるよ。", "おれ、いつか、記録をまとめて、本にするのが夢なんだ。"], after: "合議会堂は大さわぎだよ。書き残すことが多すぎて、手が追いつかないんだ。", ending: "この旅のことも、いつか本にしたいな。そのときは、くわしく話を聞かせてよ。" },
      { name: "花売りの娘", tileX: 8, tileY: 14, color: "#d0a0b0", lines: ["噴水のそばの花は、毎朝、わたしが替えているのよ。灯芯都には、いつも、花が似合うでしょう？", "都は、とても大きくて、にぎやか。でも、ときどき、少しだけ、寂しい街に見えるの。"], after: "空いたままの代表席を見て、みんな不安そう。だから今日は、明るい色の花を選んだの。", ending: "今日の都は、前ほど寂しく見えないの。花も、長持ちしそうよ。" },
    ],
  },
];

/** 本編クリアの合図（`chapter9-world.ts`）。 */
const CLEARED_FLAG = "chapter9_cleared";

function localCommands(town: TownAmbient, local: TownAmbient["locals"][number]): EventCommand[] {
  return [
    {
      type: "if",
      flag: CLEARED_FLAG,
      equals: true,
      then: [say(local.name, local.ending)],
      else: [
        {
          type: "if",
          flag: town.reported,
          equals: true,
          then: [say(local.name, local.after)],
          else: local.lines.map((text) => say(local.name, text)),
        },
      ],
    },
  ];
}

function guideCommands(town: TownAmbient, name: string): EventCommand[] {
  const progress: EventCommand[] = [
    {
      type: "if",
      flag: town.reported,
      equals: true,
      then: [say(name, `${town.giver}への報告は、もう済んだね。次の目的地は、${town.next}だよ。準備ができたら、向かうといい。`)],
      else: [
        {
          type: "if",
          flag: town.defeated,
          equals: true,
          then: [say(name, `無事に片づけたんだね！ ${town.giver}のところへ戻って、報告しよう。`)],
          else: [
            {
              type: "if",
              flag: town.accepted,
              equals: true,
              then: [
                say(name, `${town.place}。敵に出会ったら、たたかってレベルを上げておくと、奥のボスも戦いやすくなる。`),
                say(name, "メニュー（Tabキー）で、みんなのつよさが見られるよ。"),
              ],
              else: [say(name, `まずは、${town.giver}に話を聞いてみるといい。依頼をこなして、この町の事件を解決しよう。`)],
            },
          ],
        },
      ],
    },
  ];
  return [
    {
      type: "if",
      flag: CLEARED_FLAG,
      equals: true,
      then: [say(name, "大きな旅を終えたんだね、おかえり。虚灯宮の奥には、まだ先へ続く道があるといううわさだよ。")],
      else: progress,
    },
  ];
}

export const AMBIENT_NPCS: Record<string, Npc[]> = Object.fromEntries(
  TOWNS.map((town) => [
    town.mapId,
    [
      {
        id: `ambient-${town.mapId}-guide`,
        tileX: town.guide.tileX,
        tileY: town.guide.tileY,
        color: "#e0e0a0",
        wander: true,
        commands: guideCommands(town, town.guide.name),
      },
      ...town.locals.map((local, i) => ({
        id: `ambient-${town.mapId}-local${i + 1}`,
        tileX: local.tileX,
        tileY: local.tileY,
        color: local.color,
        wander: true,
        commands: localCommands(town, local),
      })),
    ],
  ]),
);
