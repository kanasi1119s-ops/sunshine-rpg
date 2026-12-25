import type { EquipmentItemData } from "../items/types";

/**
 * 隠しダンジョンの小島の宝箱・8神のごほうび・芯環塔と環奥の宝箱で手に入る装備。お店では売っていない。
 * 手に入る頃の店の装備より、少しだけ強い。数値は仮（自動シミュレーションはまだ）。
 * 受け取り方は `shop.ts` の `receiveTreasure`（同じ部位の今の装備より強いときだけ、その場で装備する）。
 */
export const TREASURE_ITEMS: EquipmentItemData[] = [
  { id: "treasure-1", name: "月影の護り", category: "accessory", price: 0, statBonus: { maxHp: 70 } },
  { id: "treasure-2", name: "火宿りの鎧", category: "armor", price: 0, statBonus: { defense: 40 } },
  { id: "treasure-3", name: "灯室の外套", category: "armor", price: 0, statBonus: { defense: 50 } },
  { id: "treasure-4", name: "風駆けの刃", category: "weapon", price: 0, statBonus: { attack: 90 } },
  { id: "treasure-5", name: "潮読みの腕輪", category: "accessory", price: 0, statBonus: { maxHp: 120 } },
  { id: "treasure-6", name: "紅炎の剣", category: "weapon", price: 0, statBonus: { attack: 98 } },
  // 8神のごほうび（無神・武神・異神・冥神）
  { id: "god-4", name: "名なし歌の護り", category: "accessory", price: 0, statBonus: { maxHp: 110, maxMp: 30 } },
  { id: "god-6", name: "不敗の折れ刃", category: "weapon", price: 0, statBonus: { attack: 108 } },
  { id: "god-7", name: "境なしの羽衣", category: "armor", price: 0, statBonus: { defense: 62, speed: 6 } },
  { id: "god-8", name: "鳴らずの鐘守り", category: "accessory", price: 0, statBonus: { maxHp: 135, speed: 10 } },
  // 芯環塔・環奥の宝箱
  { id: "tower-1", name: "根青の胸当て", category: "armor", price: 0, statBonus: { defense: 60 } },
  { id: "tower-2", name: "雲綿の羽飾り", category: "accessory", price: 0, statBonus: { maxHp: 110, speed: 14 } },
  { id: "tower-3", name: "環紋の剣", category: "weapon", price: 0, statBonus: { attack: 115 } },
  { id: "kanou-2", name: "静寂の衣", category: "armor", price: 0, statBonus: { defense: 66, maxHp: 20 } },
  { id: "kanou-3", name: "境庭の花冠", category: "accessory", price: 0, statBonus: { maxHp: 160, maxMp: 30 } },
];

/**
 * サブストーリーのごほうびの飾り（roadmap 7-20）。もらう頃の町の店の飾りより、少しだけ強い。数値は仮。
 */
export const SIDE_REWARD_ITEMS: EquipmentItemData[] = [
  { id: "side-s001", name: "灯り草の匂い袋", category: "accessory", price: 0, statBonus: { maxHp: 12 } },
  { id: "side-s005", name: "麦の穂の飾り", category: "accessory", price: 0, statBonus: { maxHp: 18, speed: 2 } },
  { id: "side-s016", name: "ひかりの小石", category: "accessory", price: 0, statBonus: { maxHp: 60, maxMp: 8 } },
  { id: "side-s030", name: "澄んだ灯り石", category: "accessory", price: 0, statBonus: { maxHp: 70, maxMp: 14 } },
  { id: "side-s020", name: "霜原の肩掛け毛布", category: "accessory", price: 0, statBonus: { maxHp: 82 } },
  { id: "side-s033", name: "空鳥の木彫り", category: "accessory", price: 0, statBonus: { maxHp: 96, speed: 6 } },
];

export const TREASURE_ITEMS_BY_ID: Record<string, EquipmentItemData> = Object.fromEntries(
  [...TREASURE_ITEMS, ...SIDE_REWARD_ITEMS].map((item) => [item.id, item]),
);
