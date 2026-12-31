import { WORLD_TOWNS } from "./game/map/world/world-map.generated";
import "./style.css";
import { GAME_TITLE } from "./core/status";
import { backTitle, confirmTitle, createTitleState, moveTitleCursor } from "./game/title/title-menu";
import { renderTitle } from "./render/title-renderer";
import { battleSeFor } from "./game/battle/battle-se";
import { drawBattleIntro } from "./render/battle-fx";
import { battleEffectFor, type BattleEffect } from "./game/battle/battle-effect";
import { createStaffRollState, skipStaffRoll, startStaffRoll, updateStaffRoll } from "./game/title/staff-roll";
import { renderStaffRoll } from "./render/staff-roll-renderer";
import { addGold, computeVictoryGold } from "./game/economy/gold";
import { ALL_ITEMS_BY_ID, buyItem, receiveTreasure } from "./game/economy/shop";
import { closeShopMenu, createShopMenuState, moveShopCursor, openShopMenu, withShopMessage } from "./game/economy/shop-menu";
import { renderShop } from "./render/shop-renderer";
import { backPauseMenu, confirmPauseMenu, createPauseMenuState, movePauseCursor, openPauseMenu } from "./game/menu/pause-menu";
import { renderPauseMenu, type StatusRow } from "./render/pause-menu-renderer";
import { expToNextLevel } from "./game/growth/exp-curve";
import { createGameLoop } from "./core/game-loop";
import { createGameCanvas, LOGICAL_WIDTH, LOGICAL_HEIGHT } from "./render/canvas";
import { createCamera, centerCameraOn } from "./render/camera";
import { renderTileMap } from "./render/tile-map-renderer";
import { renderPlayer } from "./render/player-renderer";
import { npcFeetY, renderNpcs } from "./render/npc-renderer";
import { faceNpc, opposite, updateWander } from "./game/npc-wander";
import { PartyTrail } from "./game/party-trail";
import { worldEntryProblems } from "./game/world/world-map-world";
import { buildVehicleCollision, canLandOn, groundIdAt, OCEAN, closeVortexChannel, openVortexChannel, ridesSailcart, SAILCART_SPEED, VEHICLE_SPEED, type Vehicle } from "./game/vehicle";
import { WORLD_AIRSHIP_START, WORLD_SHIP_START } from "./game/map/world/world-map.generated";
import { renderSaveNotice, renderVehicleNotice, SAVE_NOTICES, VEHICLE_NOTICES } from "./render/field-notice";
import { drawShadowedText } from "./render/hud-text";
import { drawAirship, drawSailcartBack, drawSailcartFront, drawShip } from "./render/vehicle-renderer";
import { renderStorm, renderVortex } from "./render/vortex-renderer";
import { setLitBeacons, setLitLamps } from "./render/object-markers";
import { renderWorldOverview } from "./render/world-overview";
import { renderFollowers } from "./render/follower-renderer";
import { spriteSpecFromPortrait } from "./game/sprite/character-specs";
import { PORTRAITS } from "./game/portrait/portraits";
import { propFeetY, renderProps } from "./render/prop-renderer";
import { renderDialogue } from "./render/dialogue-renderer";
import { createTileMap, exitProblems, findExitAt } from "./game/map/tile-map";
import { createPlayer, pushBack, updatePlayer } from "./game/player";
import { findNpcToTalk, visibleNpcs } from "./game/npc";
import { DialogueController } from "./game/dialogue/dialogue-controller";
import type { Flags } from "./game/event/types";
import { InputState } from "./input/input-state";
import { CursorRepeat } from "./input/cursor-repeat";
import { ActionButton } from "./input/action-button";
import { attachKeyboard } from "./input/keyboard";
import { createTouchControls } from "./input/touch-controls";
import { computeBattleInsets } from "./input/battle-insets";
import {
  canOpenJobMenu,
  canOpenPauseMenu,
  canOpenWorldOverview,
  showsJobButton,
  showsMapButton,
  showsMenuButton,
  type ScreenScene,
} from "./input/screen-rules";
import { verticalStep } from "./input/direction";
import { CHAPTER0_OPENING_COMMANDS, CHAPTER0_START } from "./game/world/chapter0-world";
import { CHAPTER1_OPENING_COMMANDS } from "./game/world/chapter1-world";
import { CHAPTER2_OPENING_COMMANDS } from "./game/world/chapter2-world";
import { CHAPTER3_OPENING_COMMANDS } from "./game/world/chapter3-world";
import { CHAPTER4_OPENING_COMMANDS } from "./game/world/chapter4-world";
import { CHAPTER5_OPENING_COMMANDS } from "./game/world/chapter5-world";
import { WORLD_MAPS, WORLD_NPCS } from "./game/world/world";
import { BattleController } from "./game/battle/battle-controller";
import { masteryExpForStar } from "./game/job/mastery";
import { awardVictoryMastery, changeJob, isJobSystemUnlocked, battleSkillsOf, withJobBonus } from "./game/job/party-job";
import { renderBattle, renderVictoryMessage, setBattleBiome } from "./render/battle-renderer";
import { biomeForMap, type Biome } from "./render/battle-backdrop";
import {
  createInitialEquipment,
  createInitialHeroStats,
  createSampleEnemies,
  SAMPLE_GROWTH,
  SAMPLE_ITEM,
  SAMPLE_SKILL,
} from "./game/battle/sample-battle";
import { CHAPTER0_ITEM, CHAPTER0_SKILL, CHAPTER0_STARTING_ITEM_COUNT, createChapter0Party, createYugamiBoss } from "./game/battle/chapter0-enemies";
import { createMugikanoYugami } from "./game/battle/chapter1-enemies";
import { createGarasukoYugami } from "./game/battle/chapter2-enemies";
import { createTetsukusariYugami } from "./game/battle/chapter3-enemies";
import { createSanoneSunaarashiYugami } from "./game/battle/chapter4-enemies";
import { createKiriYogenYugami } from "./game/battle/chapter5-enemies";
import { createShimoharaShisakukiYugami } from "./game/battle/chapter6-enemies";
import { CHAPTER6_OPENING_COMMANDS } from "./game/world/chapter6-world";
import { createFushimaKanshitakuYugami } from "./game/battle/chapter7-enemies";
import { CHAPTER7_OPENING_COMMANDS } from "./game/world/chapter7-world";
import { createToushinBanninYugami } from "./game/battle/chapter8-enemies";
import { CHAPTER8_OPENING_COMMANDS } from "./game/world/chapter8-world";
import { createKyotoukyuEdreaYugami } from "./game/battle/chapter9-enemies";
import { CHAPTER9_OPENING_COMMANDS } from "./game/world/chapter9-world";
import { createDeepEchoYugami, createShogenYugami } from "./game/battle/chapter10-enemies";
import { DEEP_ENTRY } from "./game/map/chapter10/deep-maps";
import { createGodYugami, GODS } from "./game/battle/chapter11-enemies";
import { createDungeonEnemy, DUNGEON_ENEMIES } from "./game/battle/chapter12-enemies";
import type { EventCommand } from "./game/event/types";
import { lateJoinCommands } from "./game/world/late-join";
import { createEncounterEnemies, createEncounterState, ENCOUNTER_ZONES, stepEncounter, WORLD_ENCOUNTER_ZONES, worldZoneIdAt, type EncounterState } from "./game/encounter/encounter";
import { KYOTOUKYU_CORRIDOR_ENTRY, KYOTOUKYU_COURT_ENTRY, KYOTOUKYU_SANCTUM_ENTRY } from "./game/map/chapter9/kyotoukyu-maps";
import { AYAME, COMPANIONS, createCompanionCombatant, GUIDE, MINA, ORCA, RETO } from "./game/battle/companions";
import type { Combatant, Skill } from "./game/battle/types";
import type { LeveledStats } from "./game/growth/types";
import { TOURI_TOWN_SPAWN } from "./game/map/chapter0/touri-town";
import { TOURI_BRANCH_ENTRY } from "./game/map/chapter0/touri-branch";
import { TOURI_OUTSKIRTS_ENTRY } from "./game/map/chapter0/touri-outskirts";
import { MUGIKANO_VILLAGE_ENTRY } from "./game/map/chapter1/mugikano-village";
import { MUGIKANO_WATER_SOURCE_ENTRY } from "./game/map/chapter1/mugikano-water-source";
import { MUGIKANO_PIT_ENTRY } from "./game/map/chapter1/mugikano-pit";
import { MUGIKANO_DEPTHS_ENTRY } from "./game/map/chapter1/mugikano-depths";
import { MUGIKANO_BROOK_ENTRY } from "./game/map/chapter1/mugikano-brook";
import { ROAD_MUGIKANO_ENTRY } from "./game/map/road/road-mugikano";
import { ROAD_TOUGE_ENTRY } from "./game/map/road/road-touge";
import { ROAD_SUNAJI_ENTRY } from "./game/map/road/road-sunaji";
import { ROAD_NOBORI_ENTRY } from "./game/map/road/road-nobori";
import { ROAD_YUKIMI_ENTRY } from "./game/map/road/road-yukimi";
import { ROAD_TSURI_ENTRY } from "./game/map/road/road-tsuri";
import { GARASUKO_TOWN_ENTRY } from "./game/map/chapter2/garasuko-town";
import { GARASUKO_WAREHOUSE_ENTRY } from "./game/map/chapter2/garasuko-warehouse";
import { GARASUKO_CELLAR_ENTRY } from "./game/map/chapter2/garasuko-cellar";
import { GARASUKO_LOCKYARD_ENTRY } from "./game/map/chapter2/garasuko-lockyard";
import { TETSUKUSARI_DEEP_ENTRY } from "./game/map/chapter3/tetsukusari-deep";
import { TETSUKUSARI_FURNACE_ENTRY } from "./game/map/chapter3/tetsukusari-furnace";
import { TETSUKUSARI_TOWN_ENTRY } from "./game/map/chapter3/tetsukusari-town";
import { SANONE_TOWN_ENTRY } from "./game/map/chapter4/sanone-town";
import { SANONE_CAMP_ENTRY } from "./game/map/chapter4/sanone-camp";
import { SANONE_CHANNEL_ENTRY } from "./game/map/chapter4/sanone-channel";
import { SANONE_CISTERN_ENTRY } from "./game/map/chapter4/sanone-cistern";
import { KIRI_VAULT_ENTRY } from "./game/map/chapter5/kiri-vault";
import { KIRI_STELE_ENTRY } from "./game/map/chapter5/kiri-stele";
import { KIRI_TOWN_ENTRY } from "./game/map/chapter5/kiri-town";
import { KIRI_ARCHIVE_ENTRY } from "./game/map/chapter5/kiri-archive";
import { SHIMOHARA_TOWN_ENTRY } from "./game/map/chapter6/shimohara-town";
import { SHIMOHARA_FIELD_ENTRY } from "./game/map/chapter6/shimohara-field";
import { SHIMOHARA_FACILITY_ENTRY } from "./game/map/chapter6/shimohara-facility";
import { SHIMOHARA_CORE_ENTRY } from "./game/map/chapter6/shimohara-core";
import { FUSHIMA_TOWN_ENTRY } from "./game/map/chapter7/fushima-town";
import { FUSHIMA_DOCK_ENTRY } from "./game/map/chapter7/fushima-dock";
import { FUSHIMA_BASE_ENTRY } from "./game/map/chapter7/fushima-base";
import { FUSHIMA_ENGINE_ENTRY } from "./game/map/chapter7/fushima-engine";
import { TOUSHIN_UNDER_ENTRY } from "./game/map/chapter8/toushin-under";
import { TOUSHIN_TOWN_ENTRY } from "./game/map/chapter8/toushin-town";
import { TOUSHIN_HALL_ENTRY } from "./game/map/chapter8/toushin-hall";
import { TOUSHIN_LANE_ENTRY } from "./game/map/chapter8/toushin-lane";
import { KYOTOUKYU_UNDER_ENTRY } from "./game/map/chapter9/kyotoukyu-under";
import { KYOTOUKYU_SLEEP_ENTRY } from "./game/map/chapter9/kyotoukyu-sleep";
import { TETSUKUSARI_MINE_ENTRY } from "./game/map/chapter3/tetsukusari-mine";
import { createRng } from "./game/random";
import { computeVictoryExp } from "./game/battle/battle-engine";
import { gainExp, statsAtLevel } from "./game/growth/level-up";
import { applyStatBonus, computeEquipmentBonus, type EquipmentSlots } from "./game/items/equipment";
import { createInventory, type Inventory } from "./game/items/inventory";
import type { JobId, JobState } from "./game/job/types";
import { availableJobs } from "./game/job/jobs";
import { createJobState, starsOf } from "./game/job/mastery";
import { SAVE_VERSION, type SaveData } from "./game/save/types";
import { loadFromSlot, saveToSlot } from "./game/save/storage";
import { downloadSaveFile, readSaveFile } from "./io/save-file";
import { AudioEngine } from "./audio/audio-engine";
import { getTrackEdition, type Edition } from "./audio/catalog";
import "./audio/user-songs";
import { SE_LIBRARY } from "./audio/se-library";
import type { Score } from "./audio/score";
import { createDebugMenuState, moveMenuCursor, toggleMenu } from "./game/debug/debug-menu";
import { cancelJobMenu, confirmJobMenu, createJobMenuState, moveJobMenu, openJobMenu } from "./game/job/job-menu";
import { renderJobMenu } from "./render/job-menu-renderer";
import { renderDebugMenu, type DebugMenuRow } from "./render/debug-menu-renderer";
import { expRequiredForLevel } from "./game/growth/exp-curve";

/**
 * BGMの版。既定は現代的な音（modern）。`?edition=ps2`（PS2世代のサウンド版）や `?edition=real`（実際のバンド・オーケストラ・楽器の音色の版）をつけて開くと、その版で鳴る。
 */
const EDITION_PARAM = new URLSearchParams(window.location.search).get("edition");
const BGM_EDITION: Edition = EDITION_PARAM === "ps2" ? "ps2" : EDITION_PARAM === "real" ? "real" : "modern";
function getTrack(id: string): Score {
  return getTrackEdition(id, BGM_EDITION);
}

/** 効果音ライブラリ（`src/audio/se-library.ts`）から、IDで効果音を取り出す。 */
function seOf(id: string): Score {
  const entry = SE_LIBRARY.find((e) => e.id === id);
  if (!entry) {
    throw new Error(`効果音がありません: ${id}`);
  }
  return entry.score;
}

const app = document.querySelector<HTMLDivElement>("#app");
if (!app) {
  throw new Error("#app が見つかりません");
}
app.innerHTML = "";

const { ctx, resize } = createGameCanvas(app);
resize();
window.addEventListener("resize", resize);

const flags: Flags = {};
const camera = createCamera(LOGICAL_WIDTH, LOGICAL_HEIGHT);

let currentMapId = CHAPTER0_START.mapId;
let map = createTileMap(WORLD_MAPS[currentMapId]);
let npcs = WORLD_NPCS[currentMapId] ?? [];
let player = createPlayer(
  CHAPTER0_START.tileX * map.data.tileWidth,
  CHAPTER0_START.tileY * map.data.tileHeight,
);
let renderCamera = camera;

const partyTrail = new PartyTrail();

// ===== 乗り物（船・飛空艇）。世界地図だけ。 =====
let vehicle: Vehicle = "foot";
/** 停泊中の船（海のマス）・着陸中の飛空艇（陸のマス）の位置。 */
let shipPos = { x: WORLD_SHIP_START.x, y: WORLD_SHIP_START.y };
let airshipPos = { x: WORLD_AIRSHIP_START.x, y: WORLD_AIRSHIP_START.y };
let lastOceanTile = { x: WORLD_SHIP_START.x, y: WORLD_SHIP_START.y };
let prevWorldTile = { x: -1, y: -1 };
let vehicleMaps: { ship: ReturnType<typeof createTileMap>; air: ReturnType<typeof createTileMap> } | null = null;
let channelOpened = false;
let parkedShipIndex = -1;
let vehicleHint: { text: string; ms: number } | null = null;

function worldMapData() {
  return WORLD_MAPS["world-map"];
}

/** 乗り物の通行判定の地図（航路が開いたら作り直す）。 */
function getVehicleMaps() {
  const data = worldMapData();
  if (!vehicleMaps) {
    vehicleMaps = {
      ship: createTileMap({ ...data, collision: buildVehicleCollision(data, "ship") }),
      air: createTileMap({ ...data, collision: buildVehicleCollision(data, "air") }),
    };
  }
  return vehicleMaps;
}

/** 世界地図の状態をフラグにそろえる: 航路が開いたら渦の切れ目を海にし、停泊中の船のマスは、歩いて乗れるよう通れるようにする。 */
function syncWorldState(): void {
  const data = worldMapData();
  if (flags["vortex_route_open"] && !channelOpened) {
    channelOpened = true;
    if (openVortexChannel(data)) {
      vehicleMaps = null;
    }
  } else if (!flags["vortex_route_open"] && channelOpened) {
    // 「はじめから」やロードで、航路が開く前の状態に戻った
    channelOpened = false;
    if (closeVortexChannel(data)) {
      vehicleMaps = null;
    }
  }
  const want = flags["has_ship"] && vehicle !== "ship" ? shipPos.y * data.width + shipPos.x : -1;
  if (want !== parkedShipIndex) {
    if (parkedShipIndex >= 0 && data.collision) {
      data.collision[parkedShipIndex] = 1;
    }
    if (want >= 0 && data.collision) {
      data.collision[want] = 0;
    }
    parkedShipIndex = want;
  }
}

/** いま帆走車で走っているか（世界地図で、帆を張れる地形にいるとき）。 */
function onSailcart(): boolean {
  if (currentMapId !== "world-map") {
    return false;
  }
  const x = Math.floor((player.x + player.width / 2) / map.data.tileWidth);
  const y = Math.floor((player.y + player.height / 2) / map.data.tileHeight);
  return ridesSailcart(Boolean(flags["chapter4_sailcar_obtained"]), vehicle, groundIdAt(worldMapData(), x, y));
}

/** 歩いたあとの乗り降り。決定ボタンを使ったら true。 */
function updateVehicleAfterMove(tile: { x: number; y: number }, actionPressed: boolean): boolean {
  const data = worldMapData();
  const ground = groundIdAt(data, tile.x, tile.y);
  const entering = prevWorldTile.x !== tile.x || prevWorldTile.y !== tile.y;
  let usedAction = false;
  if (vehicle === "foot") {
    if (entering && flags["has_ship"] && tile.x === shipPos.x && tile.y === shipPos.y) {
      vehicle = "ship";
      lastOceanTile = { x: tile.x, y: tile.y };
      vehicleHint = { ...VEHICLE_NOTICES.boardShip };
      if (audioStarted) audio.playSe(seOf("door"));
    } else if (entering && flags["has_airship"] && tile.x === airshipPos.x && tile.y === airshipPos.y) {
      vehicle = "air";
      vehicleHint = { ...VEHICLE_NOTICES.boardAirship };
      if (audioStarted) audio.playSe(seOf("door"));
    }
  } else if (vehicle === "ship") {
    if (ground === OCEAN) {
      lastOceanTile = { x: tile.x, y: tile.y };
    } else {
      vehicle = "foot";
      shipPos = { ...lastOceanTile };
      vehicleHint = { ...VEHICLE_NOTICES.leaveShip };
    }
  } else if (vehicle === "air" && actionPressed) {
    usedAction = true;
    if (canLandOn(ground) && !findExitAt(map, tile.x, tile.y)) {
      vehicle = "foot";
      airshipPos = { x: tile.x, y: tile.y };
      vehicleHint = { ...VEHICLE_NOTICES.landed };
    } else {
      vehicleHint = { ...VEHICLE_NOTICES.cannotLand };
    }
  }
  prevWorldTile = { x: tile.x, y: tile.y };
  return usedAction;
}

/** ついてくる仲間（加入済みの仲間）の、マップ用の絵の設計。加入した順。 */
function followerSpecs(): ReturnType<typeof spriteSpecFromPortrait>[] {
  const specs: ReturnType<typeof spriteSpecFromPortrait>[] = [];
  for (const id of Object.keys(companionStats)) {
    const name = COMPANIONS[id]?.name;
    const portrait = name ? PORTRAITS[name] : undefined;
    if (name && portrait) {
      specs.push(spriteSpecFromPortrait(portrait, name));
    }
  }
  return specs;
}

/** 章の町に初めて着いたときの、場面つなぎ。 */
const CHAPTER_OPENINGS: Record<string, { seenFlag: string; commands: EventCommand[] }> = {
  "mugikano-village": { seenFlag: "chapter1_intro_seen", commands: CHAPTER1_OPENING_COMMANDS },
  "garasuko-town": { seenFlag: "chapter2_intro_seen", commands: CHAPTER2_OPENING_COMMANDS },
  "tetsukusari-town": { seenFlag: "chapter3_intro_seen", commands: CHAPTER3_OPENING_COMMANDS },
  "sanone-town": { seenFlag: "chapter4_intro_seen", commands: CHAPTER4_OPENING_COMMANDS },
  "kiri-town": { seenFlag: "chapter5_intro_seen", commands: CHAPTER5_OPENING_COMMANDS },
  "shimohara-town": { seenFlag: "chapter6_intro_seen", commands: CHAPTER6_OPENING_COMMANDS },
  "fushima-town": { seenFlag: "chapter7_intro_seen", commands: CHAPTER7_OPENING_COMMANDS },
  "toushin-town": { seenFlag: "chapter8_intro_seen", commands: CHAPTER8_OPENING_COMMANDS },
  "kyotoukyu-court": { seenFlag: "chapter9_intro_seen", commands: CHAPTER9_OPENING_COMMANDS },
};

function switchMap(mapId: string, tileX: number, tileY: number): void {
  const data = WORLD_MAPS[mapId];
  if (!data) {
    return;
  }
  currentMapId = mapId;
  map = createTileMap(data);
  npcs = WORLD_NPCS[mapId] ?? [];
  player = { ...player, x: tileX * map.data.tileWidth, y: tileY * map.data.tileHeight };
  partyTrail.reset(player);
  vehicle = "foot";
  prevWorldTile = { x: -1, y: -1 };
  playMapBgm(mapId);
  if (audioStarted) {
    audio.playSe(seOf("door"));
  }
  const opening = CHAPTER_OPENINGS[mapId];
  const arrival = [...(opening && !flags[opening.seenFlag] ? opening.commands : []), ...lateJoinCommands(mapId, flags)];
  if (arrival.length > 0) {
    dialogue.start(arrival);
  }
}

/**
 * マップごとのBGM（`docs/sound/tracks.md`）。同じ曲がすでに鳴っていれば鳴らし直さない。
 */
const MAP_BGM_ID: Record<string, string> = {
  "touri-town": "town-touri",
  "touri-branch": "town-touri",
  "touri-outskirts": "outskirts",
  "world-map": "field",
  "road-mugikano": "field",
  "road-touge": "field",
  "road-sunaji": "field",
  "road-nobori": "field",
  "road-yukimi": "field",
  "road-tsuri": "field",
  "mugikano-village": "town-mugikano",
  "mugikano-water-source": "water-source",
  "mugikano-pit": "water-source",
  "mugikano-brook": "water-source",
  "mugikano-depths": "water-source",
  "garasuko-town": "town-garasuko",
  "garasuko-warehouse": "warehouse",
  "garasuko-cellar": "warehouse",
  "garasuko-lockyard": "warehouse",
  "tetsukusari-town": "town-tetsu",
  "tetsukusari-mine": "mine",
  "tetsukusari-deep": "mine",
  "tetsukusari-furnace": "mine",
  "sanone-town": "town-sanone",
  "sanone-camp": "camp",
  "sanone-channel": "camp",
  "sanone-cistern": "camp",
  "kiri-town": "town-kiri",
  "kiri-archive": "archive",
  "kiri-vault": "archive",
  "kiri-stele": "archive",
  "shimohara-town": "town-shimo",
  "shimohara-field": "facility",
  "shimohara-facility": "facility",
  "shimohara-core": "facility",
  "fushima-town": "town-ukishima",
  "fushima-dock": "town-ukishima",
  "fushima-base": "ruins-ukishima",
  "fushima-engine": "ruins-ukishima",
  "toushin-town": "town-toushin",
  "toushin-lane": "town-toushin",
  "toushin-hall": "hall-gikai",
  "toushin-under": "hall-gikai",
  "kyotoukyu-court": "kyoto-road",
  "kyotoukyu-under": "unease",
  "kyotoukyu-corridor": "kyoto-road",
  "kyotoukyu-sleep": "unease",
  "kyotoukyu-sanctum": "unease",
  "deep-1": "kyoto-deep",
  "deep-2": "kyoto-deep",
  "deep-3": "kyoto-deep",
  "deep-4": "kyoto-deep",
  ...Object.fromEntries(GODS.map((god) => [`god-shrine-${god.no}`, "kyoto-deep"])),
  "tower-1": "ruins",
  "tower-2": "ruins",
  "tower-3": "ruins",
  "kanou-1": "unease",
  "kanou-2": "unease",
  "kanou-3": "unease",
  "kanou-4": "unease",
};
function mapBgmFor(mapId: string): Score {
  return getTrack(MAP_BGM_ID[mapId] ?? "town-touri");
}

let currentBgmTrack: Score | null = null;
function playMapBgm(mapId: string): void {
  if (!audioStarted) {
    return;
  }
  const track = mapBgmFor(mapId);
  if (track === currentBgmTrack) {
    return;
  }
  currentBgmTrack = track;
  audio.playBgm(track);
}

let pendingVictoryFlag: string | null = null;

const dialogue = new DialogueController(flags, {
  onWarp: (warp) => switchMap(warp.mapId, warp.tileX, warp.tileY),
  onStartBattle: (battleId) => startStoryBattle(battleId),
  onGiveGold: (amount) => {
    gold = addGold(gold, amount);
    if (audioStarted) {
      audio.playSe(seOf("item-get"));
    }
  },
  onGiveEquipment: (itemId) => {
    const result = receiveTreasure(itemId, heroEquipment);
    heroEquipment = result.equipment;
    if (audioStarted) {
      audio.playSe(seOf("item-get"));
    }
  },
  onOpenShop: (shopId) => {
    shopMenu = openShopMenu(shopId);
  },
  onStaffRoll: () => {
    staffRoll = startStaffRoll();
    currentBgmTrack = getTrack("staff-roll");
    audio.playBgm(currentBgmTrack);
  },
});
/** エンディングのスタッフロール。 */
let staffRoll = createStaffRollState();

/** イベントの`startBattle`コマンドが指すボス戦のデータ（章が増えるたびここに追加する）。 */
interface StoryBattleDef {
  createEnemy: () => Combatant;
  victoryFlag: string;
  bgmId: string;
}

const STORY_BATTLES: Record<string, StoryBattleDef> = {
  "chapter0-yugami": {
    createEnemy: createYugamiBoss,
    victoryFlag: "chapter0_yugami_defeated",
    bgmId: "boss-touri",
  },
  "mugikano-yugami": {
    createEnemy: createMugikanoYugami,
    victoryFlag: "chapter1_yugami_defeated",
    bgmId: "boss-mugikano",
  },
  "garasuko-yugami": {
    createEnemy: createGarasukoYugami,
    victoryFlag: "chapter2_yugami_defeated",
    bgmId: "boss-garasuko",
  },
  "tetsukusari-yugami": {
    createEnemy: createTetsukusariYugami,
    victoryFlag: "chapter3_yugami_defeated",
    bgmId: "boss-tetsu",
  },
  "sanone-yugami": {
    createEnemy: createSanoneSunaarashiYugami,
    victoryFlag: "chapter4_yugami_defeated",
    bgmId: "boss-sanone",
  },
  "kiri-yugami": {
    createEnemy: createKiriYogenYugami,
    victoryFlag: "chapter5_yugami_defeated",
    bgmId: "boss-kiri",
  },
  "shimohara-yugami": {
    createEnemy: createShimoharaShisakukiYugami,
    victoryFlag: "chapter6_yugami_defeated",
    bgmId: "boss-shimo",
  },
  "fushima-yugami": {
    createEnemy: createFushimaKanshitakuYugami,
    victoryFlag: "chapter7_yugami_defeated",
    bgmId: "boss-ukishima",
  },
  "toushin-yugami": {
    createEnemy: createToushinBanninYugami,
    victoryFlag: "chapter8_yugami_defeated",
    bgmId: "boss-toushin",
  },
  "kyotoukyu-yugami": {
    createEnemy: createKyotoukyuEdreaYugami,
    victoryFlag: "chapter9_yugami_defeated",
    bgmId: "boss-final",
  },
  "deep3-yugami": {
    createEnemy: createDeepEchoYugami,
    victoryFlag: "deep3_yugami_defeated",
    bgmId: "elite",
  },
  "deep-yugami": {
    createEnemy: createShogenYugami,
    victoryFlag: "deep_yugami_defeated",
    bgmId: "secret-boss",
  },
  // 芯環塔・環奥（roadmap 6-8〜6-11）。ラスト裏ボス「全環」は特別曲。
  ...Object.fromEntries(
    DUNGEON_ENEMIES.map((enemy) => [
      enemy.id,
      {
        createEnemy: () => createDungeonEnemy(enemy),
        victoryFlag: enemy.id === "zenkan" ? "zenkan_defeated" : `${enemy.id.replace("-guard", "")}_guard_defeated`,
        bgmId: enemy.id === "zenkan" ? "secret-boss-2" : "elite",
      },
    ]),
  ),
  // 8神（roadmap 6-4〜6-7）。
  ...Object.fromEntries(
    GODS.map((god) => [god.id, { createEnemy: () => createGodYugami(god), victoryFlag: `god${god.no}_defeated`, bgmId: "eight-gods" }]),
  ),
};

/** ランダムエンカウント（歩数のカウント）。地図を移ると数え直す。 */
let encounterState: EncounterState = createEncounterState(Math.random);
let lastStepTile: { x: number; y: number; mapId: string } | null = null;

/** 世界地図で、いま立っている地形の戦闘の背景。 */
let worldBattleBiome: Biome = "grass";

function startRandomBattle(enemies: Combatant[]): void {
  if (battle) {
    return;
  }
  setBattleBiome(currentMapId === "world-map" ? worldBattleBiome : biomeForMap(currentMapId));
  victoryExpApplied = false;
  victoryMessage = null;
  pendingVictoryFlag = null;
  const equipmentBonus = computeEquipmentBonus(heroEquipment, ALL_ITEMS_BY_ID);
  const effectiveStats = applyStatBonus(heroStats, equipmentBonus);
  const party = buildActiveParty(effectiveStats);
  if (debugInvincible) {
    for (const member of party) {
      member.maxHp = 99999;
      member.hp = 99999;
      member.defense = 999;
    }
  }
  battle = new BattleController(
    party,
    enemies,
    createRng(Date.now()),
    { skills: buildSkillsMap(CHAPTER0_SKILL), item: CHAPTER0_ITEM, itemStock: CHAPTER0_STARTING_ITEM_COUNT, extraSkills: buildExtraSkillsMap() },
  );
  currentBgmTrack = getTrack("battle");
  if (audioStarted) {
    audio.playSe(seOf("encounter"));
  }
  audio.playBgm(currentBgmTrack);
}

function startStoryBattle(battleId: string): void {
  setBattleBiome(biomeForMap(currentMapId));
  const def = STORY_BATTLES[battleId];
  if (!def || battle) {
    return;
  }
  victoryExpApplied = false;
  victoryMessage = null;
  pendingVictoryFlag = def.victoryFlag;
  const equipmentBonus = computeEquipmentBonus(heroEquipment, ALL_ITEMS_BY_ID);
  const effectiveStats = applyStatBonus(heroStats, equipmentBonus);
  const party = buildActiveParty(effectiveStats);
  if (debugInvincible) {
    for (const member of party) {
      member.maxHp = 99999;
      member.hp = 99999;
      member.defense = 999;
    }
  }
  battle = new BattleController(
    party,
    [def.createEnemy()],
    createRng(Date.now()),
    { skills: buildSkillsMap(CHAPTER0_SKILL), item: CHAPTER0_ITEM, itemStock: CHAPTER0_STARTING_ITEM_COUNT, extraSkills: buildExtraSkillsMap() },
  );
  currentBgmTrack = getTrack(def.bgmId);
  if (audioStarted) {
    audio.playSe(seOf("battle-start"));
  }
  audio.playBgm(currentBgmTrack);
}

if (import.meta.env.DEV) {
  // 開発用: ブラウザの自動確認（全地図の見た目・エラーの点検）から、地図を切り替えるための入口。
  (window as unknown as { __sunshine: unknown }).__sunshine = {
    mapIds: Object.keys(WORLD_MAPS),
    warp: (mapId: string, tileX: number, tileY: number) => switchMap(mapId, tileX, tileY),
    startNew: () => {
      title = { ...title, open: false };
    },
    startBattle: (battleId: string) => startStoryBattle(battleId),
    /** 開発用: スタッフロールを流す（画面の確認用）。 */
    showStaffRoll: () => {
      staffRoll = startStaffRoll();
    },
    /** 開発用: 進み具合の印（フラグ）を立てる・読む。場面を再現して確かめるのに使う。 */
    setFlags: (values: Record<string, boolean>) => Object.assign(flags, values),
    getFlags: () => ({ ...flags }),
    currentMapId: () => currentMapId,
    isTalking: () => dialogue.isActive(),
    /** 開発用: いまの画面とカーソルの位置（操作の通し点検用）。 */
    screenState: () => ({
      screen: cursorScreenName(),
      title: title.open,
      pause: pauseMenu.open,
      shop: shopMenu.open,
      job: jobMenu.open,
      battle: !!battle,
      battlePhase: battle?.getUiState().kind ?? null,
      battleUi: battle?.getUiState() ?? null,
      overview: worldOverviewOpen,
      talking: dialogue.isActive(),
      cursor: title.open
        ? title.cursor
        : pauseMenu.open
          ? pauseMenu.cursor
          : shopMenu.open
            ? shopMenu.cursor
            : jobMenu.open
              ? (jobMenu.stage === "member" ? jobMenu.memberCursor : jobMenu.jobCursor)
              : null,
    }),
    /** 開発用: 立っている地図・マス・向きと、乗り物の状態（操作の通し点検用）。 */
    placeState: () => ({
      mapId: currentMapId,
      x: Math.floor((player.x + player.width / 2) / map.data.tileWidth),
      y: Math.floor((player.y + player.height / 2) / map.data.tileHeight),
      direction: player.direction,
      vehicle,
      sailing: onSailcart(),
      ship: { ...shipPos },
      airship: { ...airshipPos },
    }),
    /** 開発用: いまの地図にいる人・物と、世界地図のマスの地形。 */
    visibleNpcs: () => visibleNpcs(npcs, flags).map(({ id, tileX, tileY, wander }) => ({ id, tileX, tileY, wander: !!wander })),
    worldGround: (x: number, y: number) => groundIdAt(worldMapData(), x, y),
    /** 開発用: ランダムエンカウントを止める。 */
    setNoEncounter: (on: boolean) => {
      debugNoEncounter = on;
    },
    inBattle: () => !!battle,
    /** 開発用: いまの状態を保存データにして、すぐ読み込み直す（乗り物の保存の確認用）。保存した乗り物の情報を返す。 */
    saveLoadRoundtrip: () => {
      const saved = buildSaveData();
      applySaveData(JSON.parse(JSON.stringify(saved)) as SaveData);
      return { saved: saved.vehicles, mode: vehicle };
    },
    /** 開発用: 世界地図の全体を、実際のタイルの絵・飾りで1枚に描いて、PNGのデータURLで返す（確認用）。 */
    renderWorldFull: () => {
      const full = createTileMap(WORLD_MAPS["world-map"]);
      const canvas = document.createElement("canvas");
      canvas.width = full.widthPx;
      canvas.height = full.heightPx;
      const c = canvas.getContext("2d")!;
      const cam = { x: 0, y: 0, viewportWidth: canvas.width, viewportHeight: canvas.height };
      renderTileMap(c, full, cam);
      renderProps(c, full.data, cam, () => true);
      return canvas.toDataURL("image/png");
    },
    /** 開発用: 仲間の加入フラグを立てて、隊列（後ろをついてくる姿）を確かめる。 */
    /** 開発用: 船と飛空艇を手に入れた状態にする。 */
    giveVehicles: () => {
      flags["has_ship"] = true;
      flags["has_airship"] = true;
    },
    /** 開発用: 帆走車を借りた状態にする。 */
    giveSailcart: () => {
      flags["chapter4_sailcar_obtained"] = true;
    },
    /** 開発用: 全員が「かばう」「びっくり箱」を使える状態にする。 */
    learnCoverAndSurprise: () => learnCoverAndSurprise(),
    /** 開発用: 店の画面を開く（画面の確認用）。 */
    openShop: (shopId: string) => {
      shopMenu = openShopMenu(shopId);
    },
    joinAll: () => {
      for (const { flag } of COMPANION_JOIN_FLAGS) {
        flags[flag] = true;
      }
      syncCompanionsFromFlags();
    },
    /** 開発用: 話者の顔グラフィックを会話欄で見る（絵の確認用）。 */
    /** 開発用: 選択肢が count 個の会話を開く（画面の確認用）。 */
    startTestChoice: (count: number) =>
      dialogue.start([
        {
          type: "choice",
          text: "どの町へ降りますか？",
          options: Array.from({ length: count }, (_, i) => ({ label: `行き先の町 その${i + 1}`, commands: [] })),
        },
      ]),
    startTestDialogue: (speaker: string) => dialogue.start([{ type: "message", speaker, text: "顔グラフィックの確認です。" }]),
    /** 開発用: 指定した地図のランダムエンカウントの敵と戦う（敵の絵の確認用）。 */
    startEncounter: (mapId: string) => {
      const zone = ENCOUNTER_ZONES[mapId] ?? WORLD_ENCOUNTER_ZONES[mapId];
      if (zone) {
        startRandomBattle(createEncounterEnemies(mapId, zone, Math.random, Object.keys(companionStats).length === 0));
      }
    },
  };
}

const input = new InputState();
const cursorRepeat = new CursorRepeat();
const actionButton = new ActionButton();
attachKeyboard(input, actionButton);
const touchDpad = createTouchControls(app, input, actionButton);
const touchActionButton = app.querySelector<HTMLElement>(".touch-action-button")!;
/** 戦闘で、画面上のボタンが絵にかぶる分（敵と味方を内側へ寄せて描く）。 */
function battleInsets() {
  return computeBattleInsets(
    ctx.canvas.getBoundingClientRect(),
    touchDpad.getBoundingClientRect(),
    touchActionButton.getBoundingClientRect(),
    LOGICAL_WIDTH,
  );
}
/** スマホ用: ジョブ画面を開く／閉じるボタン（キーボードの C／X と同じ動き）。 */
const jobButton = document.createElement("button");
jobButton.type = "button";
jobButton.className = "touch-job-button";
jobButton.textContent = "ジョブ";
jobButton.addEventListener("pointerdown", (event) => {
  event.preventDefault();
  window.dispatchEvent(new KeyboardEvent("keydown", { key: jobMenu.open ? "x" : "c" }));
});
app.appendChild(jobButton);
/** スマホ用: ゲーム中のメニュー（つよさ・セーブ・タイトルへ）を開くボタン（キーボードの Tab と同じ動き）。 */
const menuButton = document.createElement("button");
menuButton.type = "button";
menuButton.className = "touch-menu-button";
menuButton.textContent = "メニュー";
menuButton.addEventListener("pointerdown", (event) => {
  event.preventDefault();
  window.dispatchEvent(new KeyboardEvent("keydown", { key: pauseMenu.open || shopMenu.open || battle ? "x" : "Tab" }));
});
app.appendChild(menuButton);
/** スマホ用: 世界地図の全体図を開く／閉じるボタン（キーボードの V と同じ動き）。 */
const mapButton = document.createElement("button");
mapButton.type = "button";
mapButton.className = "touch-map-button";
mapButton.textContent = "地図";
mapButton.addEventListener("pointerdown", (event) => {
  event.preventDefault();
  window.dispatchEvent(new KeyboardEvent("keydown", { key: "v" }));
});
app.appendChild(mapButton);

/**
 * 画面上の「ジョブ」「メニュー」ボタンは、使える場面だけ出す。
 * 開いている画面があるときは、閉じるためのボタンだけを残して、名前を「もどる」「出る」に変える。
 */
function updateTouchMenuButtons(): void {
  const scene = screenScene();
  jobButton.hidden = !showsJobButton(scene);
  menuButton.hidden = !showsMenuButton(scene);
  mapButton.hidden = !showsMapButton(scene);
  setText(mapButton, worldOverviewOpen ? "とじる" : "地図");
  setText(jobButton, jobMenu.open ? "もどる" : "ジョブ");
  setText(menuButton, shopMenu.open ? "出る" : pauseMenu.open || battle ? "もどる" : "メニュー");
}

function setText(element: HTMLElement, text: string): void {
  if (element.textContent !== text) {
    element.textContent = text;
  }
}

const audio = new AudioEngine();
let audioStarted = false;
function startAudioOnFirstInteraction(): void {
  if (audioStarted) {
    return;
  }
  audioStarted = true;
  if (title.open) {
    currentBgmTrack = getTrack("title");
    audio.playBgm(currentBgmTrack);
    return;
  }
  playMapBgm(currentMapId);
}

/** タイトル画面（起動時に開く）。自動セーブがあれば「つづきから」が選べる。 */
function hasAutosave(): boolean {
  try {
    return loadFromSlot(window.localStorage, "autosave") !== null;
  } catch {
    return false;
  }
}
let title = createTitleState(hasAutosave());

/** ゲーム中のメニュー（Tab／Escape、スマホは「メニュー」ボタン）。 */
let pauseMenu = createPauseMenuState();
let pauseMessage: string | null = null;
let pauseMessageTimer = 0;
let jobMenuWasOpen = false;
window.addEventListener("keydown", () => { jobMenuWasOpen = jobMenu.open; }, true);
window.addEventListener("keydown", (event) => {
  // Tab はいつもメニュー用のキー。止めないと、PCでは操作がアドレス欄などへ移り、キーが効かなくなる。
  if (event.key === "Tab") {
    event.preventDefault();
  }
  if (pauseMenu.open) {
    if (event.key === "x" || event.key === "Escape") {
      pauseMenu = backPauseMenu(pauseMenu);
    }
    return;
  }
  if ((event.key === "Tab" || event.key === "Escape") && !jobMenuWasOpen) {
    event.preventDefault();
    if (canOpenPauseMenu(screenScene())) {
      pauseMenu = openPauseMenu();
      pauseMessage = null;
      if (audioStarted) {
        audio.playSe(seOf("menu-open"));
      }
    }
  }
});

/** つよさ画面に出す、ユーリ＋仲間の現在の能力値（装備ボーナス込み）。 */
function statusRows(): StatusRow[] {
  const equipmentBonus = computeEquipmentBonus(heroEquipment, ALL_ITEMS_BY_ID);
  const rows: StatusRow[] = [];
  const add = (name: string, stats: LeveledStats): void => {
    rows.push({
      name, level: stats.level, hp: stats.hp, maxHp: stats.maxHp, mp: stats.mp, maxMp: stats.maxMp,
      attack: stats.attack, defense: stats.defense, speed: stats.speed, expToNext: expToNextLevel(stats.exp),
    });
  };
  add("ユーリ", applyStatBonus(heroStats, equipmentBonus));
  for (const [id, stats] of Object.entries(companionStats)) {
    add(COMPANIONS[id].name, stats);
  }
  return rows;
}
window.addEventListener("keydown", (event) => {
  if ((event.key === "x" || event.key === "Escape") && title.open) {
    title = backTitle(title);
  }
});
window.addEventListener("keydown", startAudioOnFirstInteraction, { once: true });
window.addEventListener("pointerdown", startAudioOnFirstInteraction, { once: true });
window.addEventListener("keydown", (event) => {
  if (event.key === "m") {
    audio.setMuted(!audio.isMuted());
  }
});
/** 世界地図の全体図（Vキー）。世界地図にいて、会話・戦闘・メニューなどを開いていないときだけ。 */
let worldOverviewOpen = false;
/** キーと画面上のボタンが使えるかを決めるための、いまの場面（決まりは screen-rules.ts）。 */
function screenScene(): ScreenScene {
  return {
    title: title.open,
    staffRoll: staffRoll.open,
    battle: battle !== null,
    battleCanGoBack: battle?.canCancel() ?? false,
    dialogue: dialogue.isActive(),
    pauseMenu: !pauseMenu.open ? "closed" : pauseMenu.screen === "status" ? "status" : "open",
    shopMenu: shopMenu.open,
    jobMenu: jobMenu.open,
    debugMenu: debugMenu.open,
    worldOverview: worldOverviewOpen,
    onWorldMap: currentMapId === "world-map",
  };
}
window.addEventListener("keydown", (event) => {
  if (worldOverviewOpen && (event.key === "v" || event.key === "x" || event.key === "Escape" || event.key === "Enter" || event.key === " " || event.key === "z")) {
    worldOverviewOpen = false;
    event.preventDefault();
    // 閉じるのに使ったキーが、下の地図（着陸・話しかけ・メニュー）にも伝わらないようにする。
    event.stopImmediatePropagation();
    return;
  }
  if (event.key === "v" && canOpenWorldOverview(screenScene())) {
    worldOverviewOpen = true;
  }
}, true);

/** 直前に効果音を鳴らした戦闘メッセージ（同じメッセージで2度鳴らさない）。 */
let battleEffect: { effect: BattleEffect; startedAt: number } | null = null;
let lastBattleMessage: string | null = null;
/** 始まりの画面切り替えを出した戦闘と、その開始時刻。 */
let introBattle: BattleController | null = null;
let introStartedAt = 0;
let battle: BattleController | null = null;
let heroStats = createInitialHeroStats();
let heroEquipment: EquipmentSlots = createInitialEquipment();
/** 仲間に加わったキャラクターのステータス（キャラクターIDをキーにする）。 */
let companionStats: Record<string, LeveledStats> = {};
let inventory: Inventory = createInventory();
/** 所持している灯貨（お金）。 */
let gold = 0;
/** お店の画面（町の武具屋で開く）。 */
let shopMenu = createShopMenuState();
window.addEventListener("keydown", (event) => {
  if ((event.key === "x" || event.key === "Escape") && shopMenu.open) {
    shopMenu = closeShopMenu(shopMenu);
  }
});

/** 加入フラグが立っているのに、まだパーティに反映していない仲間を反映する。 */
const COMPANION_JOIN_FLAGS: { flag: string; companionId: string }[] = [
  { flag: "chapter0_reto_joined", companionId: RETO.id },
  { flag: "chapter1_mina_joined", companionId: MINA.id },
  { flag: "chapter2_guide_joined", companionId: GUIDE.id },
  { flag: "chapter3_orca_joined", companionId: ORCA.id },
  { flag: "chapter6_ayame_joined", companionId: AYAME.id },
];

/** 開発用: 仲間を全員加えてジョブを解禁し、全員が「かばう」「びっくり箱」を使えるようにする（画面の確認用）。 */
function learnCoverAndSurprise(): void {
  for (const { flag } of COMPANION_JOIN_FLAGS) {
    flags[flag] = true;
  }
  syncCompanionsFromFlags();
  const exp = masteryExpForStar(5);
  for (const id of ["hero", ...Object.keys(companionStats)]) {
    jobStates = changeJob(jobStates, id, "earth-guard");
    jobStates[id] = { ...jobStates[id], mastery: { ...jobStates[id].mastery, "earth-guard": exp, wanderer: exp } };
  }
}

function syncCompanionsFromFlags(): void {
  for (const { flag, companionId } of COMPANION_JOIN_FLAGS) {
    if (flags[flag] && !(companionId in companionStats)) {
      // 途中加入の仲間は、ユーリのレベルより1つ下まで追いついた状態で加わる（Lv1のまま置いていかれないように）。
      companionStats[companionId] = statsAtLevel(
        COMPANIONS[companionId].createInitialStats(),
        COMPANIONS[companionId].growth,
        Math.max(1, heroStats.level - 1),
      );
    }
  }
}

/** 現在の実力（装備ボーナス込み）のユーリに、加入済みの仲間を加えた戦闘パーティ。 */
function buildActiveParty(effectiveHeroStats: LeveledStats): ReturnType<typeof createChapter0Party> {
  const unlocked = isJobSystemUnlocked(flags);
  const party = createChapter0Party(withJobBonus(effectiveHeroStats, jobStates.hero, unlocked));
  for (const [id, stats] of Object.entries(companionStats)) {
    party.push(createCompanionCombatant(COMPANIONS[id], withJobBonus(stats, jobStates[id], unlocked)));
  }
  return party;
}

/** ヒーローのとくぎ＋加入済み仲間のとくぎをまとめた、戦闘用のとくぎ一覧。 */
function buildSkillsMap(heroSkill: Skill): Record<string, Skill> {
  const skills: Record<string, Skill> = { hero: heroSkill };
  for (const id of Object.keys(companionStats)) {
    skills[id] = COMPANIONS[id].skill;
  }
  return skills;
}
/** ジョブで覚えた戦闘用の特技（ユーリと加入済みの仲間）。機能が解禁前なら空。 */
function buildExtraSkillsMap(): Record<string, Skill[]> {
  const unlocked = isJobSystemUnlocked(flags);
  const result: Record<string, Skill[]> = {};
  for (const id of ["hero", ...Object.keys(companionStats)]) {
    result[id] = battleSkillsOf(jobStates[id], unlocked);
  }
  return result;
}
let victoryExpApplied = false;
let victoryMessage: string | null = null;
let saveMessage: string | null = null;
let saveMessageTimer = 0;

/** ジョブの状態（キャラクターIDごと。主人公は "hero"）。ジョブ画面・戦闘への接続は今後の作業。 */
let jobStates: Record<string, JobState> = {};

function buildSaveData(): SaveData {
  return {
    version: SAVE_VERSION,
    savedAt: new Date().toISOString(),
    player: { mapId: currentMapId, tileX: player.x / map.data.tileWidth, tileY: player.y / map.data.tileHeight, direction: player.direction },
    hero: { stats: heroStats, equipment: heroEquipment },
    companions: Object.fromEntries(
      Object.entries(companionStats).map(([id, stats]) => [id, { stats }]),
    ),
    jobs: jobStates,
    inventory,
    gold,
    flags,
    vehicles: {
      mode: vehicle,
      // 船に乗っている間は、船は自分のいる場所にある
      ship: vehicle === "ship" ? { x: Math.floor((player.x + player.width / 2) / map.data.tileWidth), y: Math.floor((player.y + player.height / 2) / map.data.tileHeight) } : { ...shipPos },
      airship: { ...airshipPos },
    },
  };
}

function applySaveData(data: SaveData): void {
  heroStats = data.hero.stats;
  heroEquipment = data.hero.equipment;
  companionStats = Object.fromEntries(
    Object.entries(data.companions).map(([id, entry]) => [id, entry.stats]),
  );
  jobStates = data.jobs;
  inventory = data.inventory;
  gold = data.gold ?? 0;
  for (const key of Object.keys(flags)) {
    delete flags[key];
  }
  Object.assign(flags, data.flags);
  resetVehicles(data.vehicles);
  switchMap(data.player.mapId, data.player.tileX, data.player.tileY);
  player = { ...player, direction: data.player.direction };
  // 船・飛空艇に乗ったまま保存したときは、乗ったまま再開する（海の上で動けなくならないように）
  if (data.vehicles && data.vehicles.mode !== "foot" && data.player.mapId === "world-map") {
    vehicle = data.vehicles.mode;
    lastOceanTile = { x: data.player.tileX, y: data.player.tileY };
    prevWorldTile = { x: data.player.tileX, y: data.player.tileY };
  }
}

/** 船・飛空艇の置き場所を、セーブの内容（無ければ初期位置）にそろえる。 */
function resetVehicles(saved?: SaveData["vehicles"]): void {
  shipPos = saved ? { ...saved.ship } : { x: WORLD_SHIP_START.x, y: WORLD_SHIP_START.y };
  airshipPos = saved ? { ...saved.airship } : { x: WORLD_AIRSHIP_START.x, y: WORLD_AIRSHIP_START.y };
  lastOceanTile = { ...shipPos };
  vehicle = "foot";
}

/** 「はじめから」: これまでの進み具合を初期状態に戻し、序章の開始地点に立つ。 */
function resetToNewGame(): void {
  heroStats = createInitialHeroStats();
  heroEquipment = createInitialEquipment();
  companionStats = {};
  jobStates = {};
  inventory = createInventory();
  gold = 0;
  for (const key of Object.keys(flags)) {
    delete flags[key];
  }
  encounterState = createEncounterState(Math.random);
  resetVehicles();
  switchMap(CHAPTER0_START.mapId, CHAPTER0_START.tileX, CHAPTER0_START.tileY);
}

function autosave(): void {
  saveToSlot(window.localStorage, "autosave", buildSaveData());
}

const fileInput = document.createElement("input");
fileInput.type = "file";
fileInput.accept = "application/json";
fileInput.style.display = "none";
fileInput.addEventListener("change", () => {
  const file = fileInput.files?.[0];
  if (!file) {
    return;
  }
  readSaveFile(file)
    .then((data) => {
      applySaveData(data);
      saveMessage = SAVE_NOTICES.loaded;
      saveMessageTimer = 2000;
    })
    .catch(() => {
      saveMessage = SAVE_NOTICES.loadFailed;
      saveMessageTimer = 2000;
    })
    .finally(() => {
      fileInput.value = "";
    });
});
document.body.appendChild(fileInput);

if (import.meta.env.DEV) {
  window.addEventListener("keydown", (event) => {
    if (event.key === "b" && !battle && !dialogue.isActive() && !debugMenu.open && !debugNoEncounter) {
      victoryExpApplied = false;
      victoryMessage = null;
      const equipmentBonus = computeEquipmentBonus(heroEquipment, ALL_ITEMS_BY_ID);
      const effectiveStats = applyStatBonus(heroStats, equipmentBonus);
      const party = buildActiveParty(effectiveStats);
      if (debugInvincible) {
        for (const member of party) {
          member.maxHp = 99999;
          member.hp = 99999;
          member.defense = 999;
        }
      }
      battle = new BattleController(
        party,
        createSampleEnemies(),
        createRng(Date.now()),
        { skills: buildSkillsMap(SAMPLE_SKILL), item: SAMPLE_ITEM, itemStock: CHAPTER0_STARTING_ITEM_COUNT, extraSkills: buildExtraSkillsMap() },
      );
      currentBgmTrack = getTrack("battle");
      audio.playSe(seOf("encounter"));
      audio.playBgm(currentBgmTrack);
    } else if (event.key === "k" && !battle) {
      saveToSlot(window.localStorage, "slot1", buildSaveData());
      saveMessage = SAVE_NOTICES.slotSaved;
      saveMessageTimer = 2000;
    } else if (event.key === "l" && !battle) {
      const data = loadFromSlot(window.localStorage, "slot1");
      if (data) {
        applySaveData(data);
        saveMessage = SAVE_NOTICES.slotLoaded;
      } else {
        saveMessage = SAVE_NOTICES.slotEmpty;
      }
      saveMessageTimer = 2000;
    } else if (event.key === "j" && !battle) {
      downloadSaveFile(buildSaveData());
    } else if (event.key === "u" && !battle) {
      fileInput.click();
    }
  });
}

let debugMenu = createDebugMenuState();

/** ジョブ画面（Cキーで開く。アヤメが仲間に加わるまでは開けない）。 */
let jobMenu = createJobMenuState();
/** いま選ばれている仲間が、選べるジョブ（初期ジョブ8種＋育てて解放した上級ジョブ）。 */
function selectableJobIds(): JobId[] {
  const memberId = jobMenuMembers()[jobMenu.memberCursor]?.id;
  const state = (memberId && jobStates[memberId]) || createJobState();
  return availableJobs((id) => starsOf(state, id), flags, memberId).map((job) => job.id);
}
function jobMenuMembers(): { id: string; name: string }[] {
  return [
    { id: "hero", name: "ユーリ" },
    ...Object.keys(companionStats).map((id) => ({ id, name: COMPANIONS[id].name })),
  ];
}
window.addEventListener("keydown", (event) => {
  if (event.key === "c" && canOpenJobMenu(screenScene())) {
    if (isJobSystemUnlocked(flags)) {
      jobMenu = openJobMenu();
    } else {
      saveMessage = SAVE_NOTICES.jobLocked;
      saveMessageTimer = 2000;
    }
  } else if ((event.key === "x" || event.key === "Escape") && jobMenu.open) {
    jobMenu = cancelJobMenu(jobMenu);
  }
});
// 戦闘の選び直し（X・Escape、画面上の「もどる」）。
window.addEventListener("keydown", (event) => {
  if ((event.key === "x" || event.key === "Escape") && !event.repeat && battle?.cancel()) {
    audio.playSe(seOf("cursor"));
  }
});
let debugInvincible = false;
let debugNoEncounter = false;

interface DebugMenuRowWithAction extends DebugMenuRow {
  action: () => void;
}

// 開発サーバーだけで使う一覧。本番ビルドでは空になり、項目の文や処理は入らない。
const DEBUG_MENU_ROWS: DebugMenuRowWithAction[] = !import.meta.env.DEV ? [] : [
  {
    label: () => "マップ: 全体フィールド（灯里の近く） へワープ",
    action: () => switchMap("world-map", WORLD_TOWNS["touri-town"].x, WORLD_TOWNS["touri-town"].y + 1),
  },
  {
    label: () => "マップ: 灯里の町 へワープ",
    action: () => switchMap("touri-town", TOURI_TOWN_SPAWN.tileX, TOURI_TOWN_SPAWN.tileY),
  },
  {
    label: () => "マップ: 灯里支部（内部） へワープ",
    action: () => switchMap("touri-branch", TOURI_BRANCH_ENTRY.tileX, TOURI_BRANCH_ENTRY.tileY),
  },
  {
    label: () => "マップ: 町外れ・歪みの発生地点 へワープ",
    action: () => switchMap("touri-outskirts", TOURI_OUTSKIRTS_ENTRY.tileX, TOURI_OUTSKIRTS_ENTRY.tileY),
  },
  {
    label: () => "マップ: 麦香野の村 へワープ",
    action: () => switchMap("mugikano-village", MUGIKANO_VILLAGE_ENTRY.tileX, MUGIKANO_VILLAGE_ENTRY.tileY),
  },
  {
    label: () => "マップ: 麦香野・水源 へワープ",
    action: () =>
      switchMap("mugikano-water-source", MUGIKANO_WATER_SOURCE_ENTRY.tileX, MUGIKANO_WATER_SOURCE_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 麦香野の採掘跡の坑",
    action: () => switchMap("mugikano-pit", MUGIKANO_PIT_ENTRY.tileX, MUGIKANO_PIT_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 水源の下手",
    action: () => switchMap("mugikano-brook", MUGIKANO_BROOK_ENTRY.tileX, MUGIKANO_BROOK_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 麦香野の坑の底の掘り場",
    action: () => switchMap("mugikano-depths", MUGIKANO_DEPTHS_ENTRY.tileX, MUGIKANO_DEPTHS_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 麦香野の街道",
    action: () => switchMap("road-mugikano", ROAD_MUGIKANO_ENTRY.tileX, ROAD_MUGIKANO_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 硝子湖の峠道",
    action: () => switchMap("road-touge", ROAD_TOUGE_ENTRY.tileX, ROAD_TOUGE_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 砂音の乾いた道",
    action: () => switchMap("road-sunaji", ROAD_SUNAJI_ENTRY.tileX, ROAD_SUNAJI_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 霧断崖の上り道",
    action: () => switchMap("road-nobori", ROAD_NOBORI_ENTRY.tileX, ROAD_NOBORI_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 霜原への雪尾根",
    action: () => switchMap("road-yukimi", ROAD_YUKIMI_ENTRY.tileX, ROAD_YUKIMI_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 浮嶼への吊り道",
    action: () => switchMap("road-tsuri", ROAD_TSURI_ENTRY.tileX, ROAD_TSURI_ENTRY.tileY),
  },
  {
    label: () => "マップ: 硝子湖の町 へワープ",
    action: () => switchMap("garasuko-town", GARASUKO_TOWN_ENTRY.tileX, GARASUKO_TOWN_ENTRY.tileY),
  },
  {
    label: () => "マップ: 硝子湖・密輸倉庫 へワープ",
    action: () => switchMap("garasuko-warehouse", GARASUKO_WAREHOUSE_ENTRY.tileX, GARASUKO_WAREHOUSE_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 硝子湖の地下水路",
    action: () => switchMap("garasuko-cellar", GARASUKO_CELLAR_ENTRY.tileX, GARASUKO_CELLAR_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 硝子湖の水門蔵",
    action: () => switchMap("garasuko-lockyard", GARASUKO_LOCKYARD_ENTRY.tileX, GARASUKO_LOCKYARD_ENTRY.tileY),
  },
  {
    label: () => "マップ: 鉄鏈鉱山の町 へワープ",
    action: () => switchMap("tetsukusari-town", TETSUKUSARI_TOWN_ENTRY.tileX, TETSUKUSARI_TOWN_ENTRY.tileY),
  },
  {
    label: () => "マップ: 鉄鏈鉱山・坑内 へワープ",
    action: () => switchMap("tetsukusari-mine", TETSUKUSARI_MINE_ENTRY.tileX, TETSUKUSARI_MINE_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 鉄鏈鉱山の実験区画",
    action: () => switchMap("tetsukusari-deep", TETSUKUSARI_DEEP_ENTRY.tileX, TETSUKUSARI_DEEP_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 鉄鏈鉱山の地の底の炉室",
    action: () => switchMap("tetsukusari-furnace", TETSUKUSARI_FURNACE_ENTRY.tileX, TETSUKUSARI_FURNACE_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 砂音の地下水道",
    action: () => switchMap("sanone-channel", SANONE_CHANNEL_ENTRY.tileX, SANONE_CHANNEL_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 砂音の沈み蔵",
    action: () => switchMap("sanone-cistern", SANONE_CISTERN_ENTRY.tileX, SANONE_CISTERN_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 霧断崖の封じ書庫",
    action: () => switchMap("kiri-vault", KIRI_VAULT_ENTRY.tileX, KIRI_VAULT_ENTRY.tileY),
  },
  {
    label: () => "ワープ: 霧断崖の碑の間",
    action: () => switchMap("kiri-stele", KIRI_STELE_ENTRY.tileX, KIRI_STELE_ENTRY.tileY),
  },
  {
    label: () => "マップ: 砂音の町 へワープ",
    action: () => switchMap("sanone-town", SANONE_TOWN_ENTRY.tileX, SANONE_TOWN_ENTRY.tileY),
  },
  {
    label: () => "マップ: 砂音・隊商の野営地 へワープ",
    action: () => switchMap("sanone-camp", SANONE_CAMP_ENTRY.tileX, SANONE_CAMP_ENTRY.tileY),
  },
  {
    label: () => "マップ: 霧断崖の町 へワープ",
    action: () => switchMap("kiri-town", KIRI_TOWN_ENTRY.tileX, KIRI_TOWN_ENTRY.tileY),
  },
  {
    label: () => "マップ: 霧断崖・記録の間 へワープ",
    action: () => switchMap("kiri-archive", KIRI_ARCHIVE_ENTRY.tileX, KIRI_ARCHIVE_ENTRY.tileY),
  },
  {
    label: () => "マップ: 霜原の町 へワープ",
    action: () => switchMap("shimohara-town", SHIMOHARA_TOWN_ENTRY.tileX, SHIMOHARA_TOWN_ENTRY.tileY),
  },
  {
    label: () => "マップ: 霜原・雪の戦跡 へワープ",
    action: () => switchMap("shimohara-field", SHIMOHARA_FIELD_ENTRY.tileX, SHIMOHARA_FIELD_ENTRY.tileY),
  },
  {
    label: () => "マップ: 霜原・戦跡の施設 へワープ",
    action: () => switchMap("shimohara-facility", SHIMOHARA_FACILITY_ENTRY.tileX, SHIMOHARA_FACILITY_ENTRY.tileY),
  },
  {
    label: () => "マップ: 霜原・凍った動力室 へワープ",
    action: () => switchMap("shimohara-core", SHIMOHARA_CORE_ENTRY.tileX, SHIMOHARA_CORE_ENTRY.tileY),
  },
  {
    label: () => "マップ: 浮嶼の町 へワープ",
    action: () => switchMap("fushima-town", FUSHIMA_TOWN_ENTRY.tileX, FUSHIMA_TOWN_ENTRY.tileY),
  },
  {
    label: () => "マップ: 浮嶼・係留庫 へワープ",
    action: () => switchMap("fushima-dock", FUSHIMA_DOCK_ENTRY.tileX, FUSHIMA_DOCK_ENTRY.tileY),
  },
  {
    label: () => "マップ: 浮嶼・隠れ拠点 へワープ",
    action: () => switchMap("fushima-base", FUSHIMA_BASE_ENTRY.tileX, FUSHIMA_BASE_ENTRY.tileY),
  },
  {
    label: () => "マップ: 浮嶼・浮き橋の機関室 へワープ",
    action: () => switchMap("fushima-engine", FUSHIMA_ENGINE_ENTRY.tileX, FUSHIMA_ENGINE_ENTRY.tileY),
  },
  {
    label: () => "マップ: 灯芯都の町 へワープ",
    action: () => switchMap("toushin-town", TOUSHIN_TOWN_ENTRY.tileX, TOUSHIN_TOWN_ENTRY.tileY),
  },
  {
    label: () => "マップ: 灯芯都・議場裏の旧通り へワープ",
    action: () => switchMap("toushin-lane", TOUSHIN_LANE_ENTRY.tileX, TOUSHIN_LANE_ENTRY.tileY),
  },
  {
    label: () => "マップ: 灯芯都・合議会堂 へワープ",
    action: () => switchMap("toushin-hall", TOUSHIN_HALL_ENTRY.tileX, TOUSHIN_HALL_ENTRY.tileY),
  },
  {
    label: () => "マップ: 灯芯都・大灯の間 へワープ",
    action: () => switchMap("toushin-under", TOUSHIN_UNDER_ENTRY.tileX, TOUSHIN_UNDER_ENTRY.tileY),
  },
  {
    label: () => "マップ: 虚灯宮・外庭 へワープ",
    action: () => switchMap("kyotoukyu-court", KYOTOUKYU_COURT_ENTRY.tileX, KYOTOUKYU_COURT_ENTRY.tileY),
  },
  {
    label: () => "マップ: 虚灯宮・下道 へワープ",
    action: () => switchMap("kyotoukyu-under", KYOTOUKYU_UNDER_ENTRY.tileX, KYOTOUKYU_UNDER_ENTRY.tileY),
  },
  {
    label: () => "マップ: 虚灯宮・環の回廊 へワープ",
    action: () => switchMap("kyotoukyu-corridor", KYOTOUKYU_CORRIDOR_ENTRY.tileX, KYOTOUKYU_CORRIDOR_ENTRY.tileY),
  },
  {
    label: () => "マップ: 虚灯宮・眠りの間 へワープ",
    action: () => switchMap("kyotoukyu-sleep", KYOTOUKYU_SLEEP_ENTRY.tileX, KYOTOUKYU_SLEEP_ENTRY.tileY),
  },
  {
    label: () => "マップ: 虚灯宮・奥の間 へワープ",
    action: () => switchMap("kyotoukyu-sanctum", KYOTOUKYU_SANCTUM_ENTRY.tileX, KYOTOUKYU_SANCTUM_ENTRY.tileY),
  },
  {
    label: () => "マップ: 虚灯宮・深部 第1階層 へワープ",
    action: () => switchMap("deep-1", DEEP_ENTRY.tileX, DEEP_ENTRY.tileY),
  },
  {
    label: () => "マップ: 8神の禁域（女神） へワープ",
    action: () => switchMap("god-shrine-1", 8, 9),
  },
  {
    label: () => "マップ: 芯環塔・根の階 へワープ",
    action: () => switchMap("tower-1", 10, 11),
  },
  {
    label: () => "マップ: 環奥・全環の間 へワープ",
    action: () => switchMap("kanou-4", 10, 11),
  },
  {
    label: () => `灯貨 +1000（現在${gold}）`,
    action: () => {
      gold = addGold(gold, 1000);
    },
  },
  {
    label: () => "お店を開く（3段目）",
    action: () => {
      shopMenu = openShopMenu("tier-3");
      debugMenu = { ...debugMenu, open: false };
    },
  },
  {
    label: () => "スタッフロールを流す",
    action: () => {
      debugMenu = { ...debugMenu, open: false };
      staffRoll = startStaffRoll();
    },
  },
  {
    label: () => "仲間5人を加える（ジョブ画面も使える）",
    action: () => {
      for (const { flag } of COMPANION_JOIN_FLAGS) {
        flags[flag] = true;
      }
      debugMenu = { ...debugMenu, open: false };
    },
  },
  {
    label: () => "「かばう」「びっくり箱」を覚える",
    action: () => {
      learnCoverAndSurprise();
      debugMenu = { ...debugMenu, open: false };
    },
  },
  {
    label: () => `レベル +1（現在Lv${heroStats.level}）`,
    action: () => {
      heroStats = gainExp(createInitialHeroStats(), expRequiredForLevel(heroStats.level + 1), SAMPLE_GROWTH).stats;
    },
  },
  {
    label: () => `レベル -1（現在Lv${heroStats.level}）`,
    action: () => {
      const targetLevel = Math.max(1, heroStats.level - 1);
      heroStats = gainExp(createInitialHeroStats(), expRequiredForLevel(targetLevel), SAMPLE_GROWTH).stats;
    },
  },
  {
    label: () => `無敵: ${debugInvincible ? "ON" : "OFF"}`,
    action: () => {
      debugInvincible = !debugInvincible;
    },
  },
  {
    label: () => `エンカウントなし: ${debugNoEncounter ? "ON" : "OFF"}`,
    action: () => {
      debugNoEncounter = !debugNoEncounter;
    },
  },
  {
    label: () => "フラグを全部クリア",
    action: () => {
      for (const key of Object.keys(flags)) {
        delete flags[key];
      }
    },
  },
];

if (import.meta.env.DEV) {
  window.addEventListener("keydown", (event) => {
    if (event.key === "`") {
      debugMenu = toggleMenu(debugMenu, DEBUG_MENU_ROWS.length);
    }
  });
}

function applyVictoryExpIfNeeded(finishedBattle: BattleController): void {
  if (victoryExpApplied) {
    return;
  }
  victoryExpApplied = true;
  const outcome = finishedBattle.getUiState();
  if (outcome.kind !== "finished") {
    return;
  }
  // 勝ち・全滅の効果音がはっきり聞こえるように、戦闘の曲はここで止める（地図に戻ると地図の曲が鳴る）
  if (outcome.outcome === "won" || outcome.outcome === "lost") {
    audio.stopBgm();
  }
  if (outcome.outcome === "lost") {
    audio.playSe(seOf("defeat"));
    return;
  }
  if (outcome.outcome !== "won") {
    return;
  }
  audio.playSe(seOf("victory"));
  const expGained = computeVictoryExp(finishedBattle.getState());
  const result = gainExp(heroStats, expGained, SAMPLE_GROWTH);
  heroStats = result.stats;
  const levelUpNames: string[] = [];
  if (result.levelsGained > 0) {
    levelUpNames.push(`ユーリ（Lv${heroStats.level}）`);
  }
  for (const [id, stats] of Object.entries(companionStats)) {
    const companionResult = gainExp(stats, expGained, COMPANIONS[id].growth);
    companionStats[id] = companionResult.stats;
    if (companionResult.levelsGained > 0) {
      levelUpNames.push(`${COMPANIONS[id].name}（Lv${companionResult.stats.level}）`);
    }
  }
  if (isJobSystemUnlocked(flags)) {
    jobStates = awardVictoryMastery(jobStates, ["hero", ...Object.keys(companionStats)]);
  }
  if (levelUpNames.length > 0) {
    window.setTimeout(() => audio.playSe(seOf("level-up")), 1800);
  }
  const goldGained = computeVictoryGold(finishedBattle.getState());
  gold = addGold(gold, goldGained);
  victoryMessage =
    levelUpNames.length > 0
      ? `${expGained}の経験値と${goldGained}灯貨を得た！ ${levelUpNames.join("、")}がレベルアップ！`
      : `${expGained}の経験値と${goldGained}灯貨を得た！`;
  if (pendingVictoryFlag) {
    flags[pendingVictoryFlag] = true;
    pendingVictoryFlag = null;
  }
  autosave();
}

/**
 * いまカーソルで選んでいる一覧を区別する名前（一覧が出ていなければ null）。
 * 押しっぱなしでカーソルが続けて動くのは、同じ名前の画面にいるあいだだけ。並びは update の分かれ方と同じ。
 */
function cursorScreenName(): string | null {
  if (title.open) return `title:${title.screen}`;
  if (staffRoll.open) return null;
  if (pauseMenu.open) return `pause:${pauseMenu.screen}`;
  if (shopMenu.open) return `shop:${shopMenu.shopId}`;
  if (debugMenu.open) return "debug";
  if (jobMenu.open) return `job:${jobMenu.stage}`;
  if (battle) {
    const ui = battle.getUiState();
    return ui.kind === "command" || ui.kind === "skillList" || ui.kind === "target" ? `battle:${ui.kind}:${ui.actorId}` : null;
  }
  const talk = dialogue.getRenderState();
  return talk?.kind === "choice" ? `choice:${talk.text}` : null;
}

const loop = createGameLoop({
  update(dtMs) {
    syncCompanionsFromFlags();

    if (saveMessageTimer > 0) {
      saveMessageTimer -= dtMs;
      if (saveMessageTimer <= 0) {
        saveMessageTimer = 0;
        saveMessage = null;
      }
    }

    const actionPressed = actionButton.consume();
    // 毎回受け取る。使わなかった「押した瞬間」を、次に開いた画面へ持ちこさないため。
    const tapped = input.consumeTap();
    // カーソル用の方向。押しっぱなしなら、少し待ってから続けて届く。
    const cursorMove = cursorRepeat.update(tapped, input.getDirection(), cursorScreenName(), dtMs);
    const step = verticalStep(cursorMove);
    if (actionPressed) {
      audio.playSe(seOf("confirm"));
    }

    if (title.open) {
      if (step !== 0) {
        title = moveTitleCursor(title, step);
        audio.playSe(seOf("cursor"));
      }
      if (actionPressed) {
        const result = confirmTitle(title);
        title = result.state;
        if (result.action === "continue") {
          const data = loadFromSlot(window.localStorage, "autosave");
          if (data) {
            applySaveData(data);
          } else {
            dialogue.start(CHAPTER0_OPENING_COMMANDS);
          }
          playMapBgm(currentMapId);
        } else if (result.action === "new") {
          resetToNewGame();
          dialogue.start(CHAPTER0_OPENING_COMMANDS);
          playMapBgm(currentMapId);
        }
      }
      return;
    }

    if (staffRoll.open) {
      staffRoll = actionPressed ? skipStaffRoll() : updateStaffRoll(staffRoll, dtMs, LOGICAL_HEIGHT);
      if (!staffRoll.open) {
        playMapBgm(currentMapId);
      }
      return;
    }

    if (pauseMessageTimer > 0) {
      pauseMessageTimer -= dtMs;
      if (pauseMessageTimer <= 0) {
        pauseMessage = null;
      }
    }
    if (pauseMenu.open) {
      if (step !== 0) {
        pauseMenu = movePauseCursor(pauseMenu, step);
        audio.playSe(seOf("cursor"));
      }
      if (actionPressed) {
        const result = confirmPauseMenu(pauseMenu);
        pauseMenu = result.state;
        if (result.action === "save") {
          autosave();
          audio.playSe(seOf("save"));
          pauseMessage = "セーブしました";
          pauseMessageTimer = 2000;
        } else if (result.action === "title") {
          autosave();
          title = createTitleState(hasAutosave());
          currentBgmTrack = getTrack("title");
          audio.playBgm(currentBgmTrack);
        }
      }
      return;
    }

    if (shopMenu.open) {
      if (step !== 0) {
        shopMenu = moveShopCursor(shopMenu, step);
        audio.playSe(seOf("cursor"));
      }
      if (actionPressed) {
        const item = shopMenu.items[shopMenu.cursor];
        if (item) {
          const result = buyItem(item.id, gold, heroEquipment);
          if (result.ok) {
            gold = result.gold;
            heroEquipment = result.equipment;
            autosave();
            audio.playSe(seOf("buy"));
          } else {
            audio.playSe(seOf("error"));
          }
          shopMenu = withShopMessage(shopMenu, result.message);
        }
      }
      return;
    }

    if (debugMenu.open) {
      if (step !== 0) {
        debugMenu = moveMenuCursor(debugMenu, step, DEBUG_MENU_ROWS.length);
        audio.playSe(seOf("cursor"));
      }
      if (actionPressed) {
        DEBUG_MENU_ROWS[debugMenu.cursor]?.action();
      }
      return;
    }

    if (jobMenu.open) {
      const members = jobMenuMembers();
      if (step !== 0) {
        jobMenu = moveJobMenu(jobMenu, step, members.length, selectableJobIds().length);
        audio.playSe(seOf("cursor"));
      }
      if (actionPressed) {
        const memberId = members[jobMenu.memberCursor]?.id;
        const result = confirmJobMenu(jobMenu, selectableJobIds());
        jobMenu = result.state;
        if (result.chosen && memberId) {
          jobStates = changeJob(jobStates, memberId, result.chosen);
          autosave();
        }
      }
      return;
    }

    if (battle) {
      const uiState = battle.getUiState();
      // 戦闘のメッセージが出るたびに、その内容に合った効果音を1回鳴らす（斬撃・ダメージ・回復・倒したなど）。
      if (uiState.kind === "message") {
        if (uiState.text !== lastBattleMessage) {
          lastBattleMessage = uiState.text;
          const effect = battleEffectFor(uiState.text, battle.getState().party.map((c) => c.name));
          battleEffect = effect ? { effect, startedAt: performance.now() } : null;
          const se = battleSeFor(uiState.text, battle.getState().party.map((c) => c.name));
          if (se && audioStarted) {
            audio.playSe(seOf(se));
          }
        }
      } else {
        lastBattleMessage = null;
      }
      if (uiState.kind === "finished") {
        applyVictoryExpIfNeeded(battle);
      }
      if (cursorMove && (uiState.kind === "command" || uiState.kind === "skillList" || uiState.kind === "target")) {
        battle.moveCursor(cursorMove === "up" || cursorMove === "left" ? -1 : 1);
        audio.playSe(seOf("cursor"));
      }
      if (actionPressed) {
        if (uiState.kind === "finished") {
          battle = null;
          playMapBgm(currentMapId);
        } else {
          if (!battle.confirm()) {
            audio.playSe(seOf("error"));
          }
          lastBattleMessage = null;
        }
      }
      return;
    }

    if (dialogue.isActive()) {
      dialogue.update(dtMs);
      updateWander(npcs, map, { x: -1, y: -1 }, dtMs, true, Math.random);
      const state = dialogue.getRenderState();
      if (state?.kind === "choice" && step !== 0) {
        dialogue.moveChoice(step);
        audio.playSe(seOf("cursor"));
      }
      if (actionPressed) {
        dialogue.confirm();
      }
      return;
    }

    if (worldOverviewOpen) {
      // スマホの「決定」でも閉じる。
      if (actionPressed) {
        worldOverviewOpen = false;
      }
      return;
    }
    const onWorld = currentMapId === "world-map";
    if (onWorld) {
      syncWorldState();
    }
    const moveMap = onWorld && vehicle === "ship" ? getVehicleMaps().ship : onWorld && vehicle === "air" ? getVehicleMaps().air : map;
    player = updatePlayer(player, input.getDirection() ?? tapped, dtMs * (onWorld ? (onSailcart() ? SAILCART_SPEED : VEHICLE_SPEED[vehicle]) : 1), moveMap);
    let actionUsed = false;
    if (onWorld) {
      actionUsed = updateVehicleAfterMove(
        { x: Math.floor((player.x + player.width / 2) / map.data.tileWidth), y: Math.floor((player.y + player.height / 2) / map.data.tileHeight) },
        actionPressed,
      );
      if (vehicleHint) {
        vehicleHint.ms -= dtMs;
        if (vehicleHint.ms <= 0) vehicleHint = null;
      }
    }
    partyTrail.update(player, dtMs, followerSpecs().length);
    updateWander(
      npcs,
      map,
      { x: Math.floor((player.x + player.width / 2) / map.data.tileWidth), y: Math.floor((player.y + player.height / 2) / map.data.tileHeight) },
      dtMs,
      false,
      Math.random,
    );
    const centerTileX = Math.floor((player.x + player.width / 2) / map.data.tileWidth);
    const centerTileY = Math.floor((player.y + player.height / 2) / map.data.tileHeight);
    const exit = vehicle === "foot" ? findExitAt(map, centerTileX, centerTileY) : undefined;
    if (exit) {
      // 世界地図から入る場所と、条件つきの出入り口には、通る条件がある。足りなければ、ヒントを出して押し戻す。
      const problems = currentMapId === "world-map" ? worldEntryProblems(exit.targetMapId, flags) : exitProblems(exit, flags);
      if (problems.length > 0) {
        player = pushBack(player, map.data.tileHeight);
        dialogue.start(problems.map((text) => ({ type: "message" as const, text })));
        return;
      }
      if (exit.targetMapId === "tower-1") {
        flags["tower_gate_open"] = true;
      }
      switchMap(exit.targetMapId, exit.targetTileX, exit.targetTileY);
      autosave();
      return;
    }

    // 歩くたびに、ランダムエンカウントの歩数を進める（タイルが変わったときだけ数える）。
    if (!lastStepTile || lastStepTile.mapId !== currentMapId) {
      lastStepTile = { x: centerTileX, y: centerTileY, mapId: currentMapId };
    } else if (lastStepTile.x !== centerTileX || lastStepTile.y !== centerTileY) {
      lastStepTile = { x: centerTileX, y: centerTileY, mapId: currentMapId };
      if (!debugNoEncounter) {
        // 世界地図では、足もとの地形で出会う敵と戦闘の背景を決める（道の上では出会わない）。
        let encounterMapId: string | null = currentMapId;
        if (currentMapId === "world-map") {
          const tileId = map.data.layers[0].data[centerTileY * map.data.width + centerTileX];
          if (vehicle === "ship") {
            encounterMapId = "world-sea";
            worldBattleBiome = "coast";
          } else if (vehicle === "air") {
            encounterMapId = "world-air";
            worldBattleBiome = "sky";
          } else {
            encounterMapId = worldZoneIdAt(tileId, centerTileX, centerTileY);
            worldBattleBiome = tileId === 18 ? "lava" : tileId === 5 ? "desert" : tileId === 6 || tileId === 12 ? "snow" : "grass";
          }
        }
        const stepped = encounterMapId ? stepEncounter(encounterState, encounterMapId, Math.random, Object.keys(companionStats).length === 0) : { state: encounterState, enemies: null };
        encounterState = stepped.state;
        if (stepped.enemies) {
          startRandomBattle(stepped.enemies);
          return;
        }
      }
    }

    if (actionPressed && !actionUsed && vehicle === "foot") {
      const npc = findNpcToTalk(visibleNpcs(npcs, flags), player, map.data.tileWidth, map.data.tileHeight);
      if (npc) {
        faceNpc(npc, opposite(player.direction));
        dialogue.start(npc.commands);
      }
    }
  },
  render() {
    // 画面の下に戦闘のコマンドや会話の枠が出ているあいだは、画面上のボタンを枠の上へよける（style.css）。
    app.classList.toggle("has-bottom-window", Boolean(battle) || Boolean(dialogue.getRenderState()));
    app.classList.toggle("in-battle", Boolean(battle));
    // 勝ち・全滅の画面と、スタッフロールは「決定」だけで進むので、十字ボタンを隠す（style.css）。
    app.classList.toggle("decide-only", staffRoll.open || battle?.getUiState().kind === "finished");
    app.classList.toggle("in-choice", !battle && dialogue.getRenderState()?.kind === "choice");
    app.classList.toggle("in-overview", worldOverviewOpen);
    app.classList.toggle(
      "in-reading",
      (title.open && title.screen !== "menu") || (pauseMenu.open && pauseMenu.screen === "status"),
    );
    updateTouchMenuButtons();
    ctx.fillStyle = "#101018";
    ctx.fillRect(0, 0, LOGICAL_WIDTH, LOGICAL_HEIGHT);

    if (title.open) {
      renderTitle(ctx, title, GAME_TITLE, LOGICAL_WIDTH, LOGICAL_HEIGHT);
      return;
    }
    if (staffRoll.open) {
      renderStaffRoll(ctx, staffRoll, LOGICAL_WIDTH, LOGICAL_HEIGHT);
      return;
    }

    if (battle) {
      renderBattle(
        ctx,
        battle.getDisplayState(),
        battle.getUiState(),
        LOGICAL_WIDTH,
        LOGICAL_HEIGHT,
        battleEffect ? { effect: battleEffect.effect, elapsedMs: performance.now() - battleEffect.startedAt } : null,
        battleInsets(),
      );
      if (battle !== introBattle) {
        introBattle = battle;
        introStartedAt = performance.now();
      }
      drawBattleIntro(ctx, performance.now() - introStartedAt, LOGICAL_WIDTH, LOGICAL_HEIGHT);
      if (victoryMessage && battle.getUiState().kind === "finished") {
        renderVictoryMessage(ctx, victoryMessage, LOGICAL_WIDTH, LOGICAL_HEIGHT);
      }
      if (import.meta.env.DEV) {
        ctx.fillStyle = "#88ff88";
        ctx.font = "10px monospace";
        ctx.textBaseline = "top";
        ctx.fillText(`FPS: ${loop.getFps()}`, 4, LOGICAL_HEIGHT - 12);
        renderDebugMenu(ctx, debugMenu, DEBUG_MENU_ROWS, LOGICAL_WIDTH, LOGICAL_HEIGHT);
      }
      return;
    }

    setLitBeacons(new Set([1, 2, 3, 4, 5, 6, 7, 8].filter((n) => flags[`beacon${n}_lit`])));
    // 係留庫の灯柱。扉が開いたあとは、3本ともともったまま。
    const dockOpen = flags["chapter7_dock_open"] || flags["chapter7_yugami_defeated"];
    setLitLamps(new Set(["east", "west", "door"].filter((n) => dockOpen || flags[`chapter7_lamp_${n}`]).map((n) => `fushima-lamp-${n}`)));
    if (worldOverviewOpen) {
      renderWorldOverview(
        ctx,
        map,
        { x: Math.floor((player.x + player.width / 2) / map.data.tileWidth), y: Math.floor((player.y + player.height / 2) / map.data.tileHeight) },
        new Set([1, 2, 3, 4, 5, 6, 7, 8].filter((n) => flags[`beacon${n}_lit`])),
        LOGICAL_WIDTH,
        LOGICAL_HEIGHT,
        performance.now(),
      );
      return;
    }
    // カメラは描くたびに合わせる（地図が切り替わってすぐ会話が始まっても、前の地図の位置が残らないように）。
    renderCamera = centerCameraOn(
      camera,
      player.x + player.width / 2,
      player.y + player.height / 2,
      map.widthPx,
      map.heightPx,
    );
    renderTileMap(ctx, map, renderCamera);
    // 奥にいる人を先に、手前にいる人をあとに描く（足元の位置の順）。
    const playerFeetY = player.y + player.height;
    renderProps(ctx, map.data, renderCamera, (prop) => propFeetY(prop, map.data.tileHeight) <= playerFeetY);
    renderNpcs(ctx, visibleNpcs(npcs, flags), map, renderCamera, (npc) => npcFeetY(npc, map.data.tileHeight) <= playerFeetY);
    const followers = followerSpecs();
    const onWorldMap = currentMapId === "world-map";
    const riding = onWorldMap && vehicle !== "foot";
    const nowMs = performance.now();
    if (onWorldMap) {
      renderVortex(ctx, map, renderCamera, nowMs);
      // 停泊中の船・着陸中の飛空艇
      const ts = map.data.tileWidth;
      if (flags["has_ship"] && vehicle !== "ship") {
        drawShip(ctx, shipPos.x * ts + ts / 2 - renderCamera.x, shipPos.y * ts + ts - renderCamera.y, "right", true);
      }
      if (flags["has_airship"] && vehicle !== "air") {
        drawAirship(ctx, airshipPos.x * ts + ts / 2 - renderCamera.x, airshipPos.y * ts + ts - renderCamera.y, "down", nowMs, false);
      }
    }
    if (onSailcart()) {
      // 帆走車には、みんなで乗る（仲間の絵は出さない）。
      const fx = player.x + player.width / 2 - renderCamera.x;
      const fy = player.y + player.height - renderCamera.y;
      drawSailcartBack(ctx, fx, fy, player.direction);
      renderPlayer(ctx, player, renderCamera, 0.6);
      drawSailcartFront(ctx, fx, fy, nowMs, player.moving);
    } else if (!riding) {
      renderFollowers(ctx, partyTrail, followers, renderCamera, (feetY) => feetY <= playerFeetY, onWorldMap ? 0.6 : 1);
      renderPlayer(ctx, player, renderCamera, onWorldMap ? 0.6 : 1);
      renderFollowers(ctx, partyTrail, followers, renderCamera, (feetY) => feetY > playerFeetY, onWorldMap ? 0.6 : 1);
    } else {
      const fx = player.x + player.width / 2 - renderCamera.x;
      const fy = player.y + player.height - renderCamera.y;
      if (vehicle === "ship") {
        drawShip(ctx, fx, fy, player.direction);
      } else {
        drawAirship(ctx, fx, fy, player.direction, nowMs, true);
      }
    }
    renderNpcs(ctx, visibleNpcs(npcs, flags), map, renderCamera, (npc) => npcFeetY(npc, map.data.tileHeight) > playerFeetY);
    renderProps(ctx, map.data, renderCamera, (prop) => propFeetY(prop, map.data.tileHeight) > playerFeetY);
    if (onWorldMap) {
      if (!flags["vortex_route_open"]) {
        renderStorm(ctx, map, renderCamera, nowMs);
      }
      renderVehicleNotice(ctx, vehicleHint?.text ?? null, vehicle === "air", LOGICAL_WIDTH, LOGICAL_HEIGHT);
    }

    const dialogueState = dialogue.getRenderState();
    if (dialogueState) {
      renderDialogue(ctx, dialogueState, LOGICAL_WIDTH, LOGICAL_HEIGHT, battleInsets().left);
    }

    ctx.font = "10px monospace";
    ctx.textBaseline = "top";
    drawShadowedText(ctx, GAME_TITLE, 4, 2, "#f0f0f0");
    ctx.textAlign = "right";
    drawShadowedText(ctx, `灯貨 ${gold}`, LOGICAL_WIDTH - 4, 2, "#f0f0f0");
    ctx.textAlign = "left";

    if (saveMessage) {
      renderSaveNotice(ctx, saveMessage);
    }
    renderJobMenu(ctx, jobMenu, jobMenuMembers(), jobStates, selectableJobIds(), LOGICAL_WIDTH, LOGICAL_HEIGHT);
    renderShop(ctx, shopMenu, gold, heroEquipment, LOGICAL_WIDTH, LOGICAL_HEIGHT);
    renderPauseMenu(ctx, pauseMenu, pauseMenu.screen === "status" ? statusRows() : [], pauseMessage, gold, LOGICAL_WIDTH, LOGICAL_HEIGHT);

    if (import.meta.env.DEV) {
      ctx.fillStyle = "#88ff88";
      ctx.fillText(`FPS: ${loop.getFps()}`, 4, LOGICAL_HEIGHT - 12);
      renderDebugMenu(ctx, debugMenu, DEBUG_MENU_ROWS, LOGICAL_WIDTH, LOGICAL_HEIGHT);
    }
  },
});


function frame(nowMs: number): void {
  loop.tick(nowMs);
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
