/**
 * キー（Tab・Escape・C・V）と画面上のボタン（メニュー・ジョブ・地図）を、
 * どの場面で使えるかの決まり。画面を増やすときは、ここだけを直す。
 */
export interface ScreenScene {
  title: boolean;
  staffRoll: boolean;
  battle: boolean;
  /** 戦闘で、選び直し（もどる）ができる画面か。 */
  battleCanGoBack: boolean;
  dialogue: boolean;
  /** ゲーム中のメニュー。"status" は、つよさ画面を見ているとき。 */
  pauseMenu: "closed" | "open" | "status";
  shopMenu: boolean;
  jobMenu: boolean;
  debugMenu: boolean;
  /** 世界地図の全体図を開いているか。 */
  worldOverview: boolean;
  /** 世界地図にいるか。 */
  onWorldMap: boolean;
}

/** 何の画面も開いていない（地図を歩いている）か。新しく画面を開けるのは、このときだけ。 */
function isWalking(scene: ScreenScene): boolean {
  return (
    !scene.title &&
    !scene.staffRoll &&
    !scene.battle &&
    !scene.dialogue &&
    scene.pauseMenu === "closed" &&
    !scene.shopMenu &&
    !scene.jobMenu &&
    !scene.debugMenu &&
    !scene.worldOverview
  );
}

/** ゲーム中のメニューを開けるか（Tab・Escape）。 */
export function canOpenPauseMenu(scene: ScreenScene): boolean {
  return isWalking(scene);
}

/** ジョブ画面を開けるか（C）。解禁前は、開くかわりに案内を出す。 */
export function canOpenJobMenu(scene: ScreenScene): boolean {
  return isWalking(scene);
}

/** 世界地図の全体図を開けるか（V）。 */
export function canOpenWorldOverview(scene: ScreenScene): boolean {
  return scene.onWorldMap && isWalking(scene);
}

/** 画面上の「ジョブ」ボタンを出すか。開いているあいだは「もどる」として残す。 */
export function showsJobButton(scene: ScreenScene): boolean {
  return scene.jobMenu || canOpenJobMenu(scene);
}

/**
 * 画面上の「メニュー」ボタンを出すか。メニューとお店では「もどる」「出る」として残す。
 * つよさ画面は「決定」でもどれるので、文字に重ならないように出さない。
 * 戦闘では、選び直しができるときだけ「もどる」として出す。
 */
export function showsMenuButton(scene: ScreenScene): boolean {
  return scene.pauseMenu === "open" || scene.shopMenu || (scene.battle && scene.battleCanGoBack) || canOpenPauseMenu(scene);
}

/** 画面上の「地図」ボタンを出すか。開いているあいだは、閉じるために出したままにする。 */
export function showsMapButton(scene: ScreenScene): boolean {
  return scene.worldOverview || canOpenWorldOverview(scene);
}
