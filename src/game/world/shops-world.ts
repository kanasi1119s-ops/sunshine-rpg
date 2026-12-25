import type { Npc } from "../npc";
import { say } from "./side-story";

/**
 * 町の武具屋（灯貨で装備を買う）。町の順に1段ずつ強い装備を売る（`src/game/economy/shop.ts`）。
 * 仮: 店の人のセリフは短め（町ごとに言い方を変えている）。
 */
const SHOP_TOWNS: { mapId: string; tier: number; tileX: number; tileY: number; keeper: string; greet: string; bye: string }[] = [
  { mapId: "touri-town", tier: 1, tileX: 11, tileY: 4, keeper: "灯里の武具屋" , greet: "いらっしゃい。出かけるなら、装備を見ていきな。", bye: "気をつけて行ってきな。いつでも寄っておくれ。" },
  { mapId: "mugikano-village", tier: 2, tileX: 11, tileY: 4, keeper: "麦香野の行商人" , greet: "旅の荷を広げたところだよ。よかったら、見ていっておくれ。", bye: "また村に寄ることがあったら、声をかけておくれ。" },
  { mapId: "garasuko-town", tier: 3, tileX: 11, tileY: 4, keeper: "湖上市場の武具屋" , greet: "いらっしゃい！ 船で届いたばかりの品もあるよ。", bye: "またのお越しを。桟橋の足元に気をつけてね。" },
  { mapId: "tetsukusari-town", tier: 4, tileX: 11, tileY: 4, keeper: "鉱山の鍛冶屋" , greet: "おう、いらっしゃい。山で使うなら、丈夫なのを選びな。", bye: "おう。刃こぼれしたら、また来な。" },
  { mapId: "sanone-town", tier: 5, tileX: 11, tileY: 4, keeper: "砂音の武具商" , greet: "ようこそ。砂の道を行くなら、支度は念入りに。", bye: "良い風が吹きますように。" },
  { mapId: "kiri-town", tier: 6, tileX: 11, tileY: 4, keeper: "霧断崖の武具屋" , greet: "いらっしゃいませ。霧の道には、確かな装備を。", bye: "どうぞ、足元の見える明るいうちにお出かけください。" },
  { mapId: "shimohara-town", tier: 7, tileX: 11, tileY: 4, keeper: "霜原の武具屋" , greet: "いらっしゃい。寒いだろう、戸を閉めて、ゆっくり見ていきな。", bye: "体を冷やすなよ。また来てくれ。" },
  { mapId: "fushima-town", tier: 8, tileX: 11, tileY: 4, keeper: "浮嶼の職人" , greet: "やあ、いらっしゃい。風に飛ばされない、いい品があるよ。", bye: "またおいで。帰り道は、風に気をつけて。" },
  { mapId: "toushin-town", tier: 9, tileX: 11, tileY: 4, keeper: "灯芯都の名工" , greet: "ようこそお越しくださいました。手をかけた品を、ごらんください。", bye: "またのご来店を、お待ちしております。" },
];

export const SHOP_NPCS: Record<string, Npc[]> = Object.fromEntries(
  SHOP_TOWNS.map((town) => [
    town.mapId,
    [
      {
        id: `shop-${town.tier}`,
        tileX: town.tileX,
        tileY: town.tileY,
        color: "#d0a050",
        commands: [
          say(town.keeper, town.greet),
          {
            type: "choice" as const,
            text: "買い物をしますか？",
            options: [
              { label: "買い物をする", commands: [{ type: "shop" as const, shopId: `tier-${town.tier}` }] },
              { label: "やめておく", commands: [say(town.keeper, town.bye)] },
            ],
          },
        ],
      },
    ],
  ]),
);
