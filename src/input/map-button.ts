/**
 * 世界地図の全体図を開くボタン（スマホ用）とキー（V）を、どの場面で使えるかの決まり。
 */
export interface MapButtonScene {
  /** 世界地図にいるか。 */
  onWorldMap: boolean;
  /** タイトル・会話・戦闘・メニュー・お店・ジョブ画面など、ほかの画面が開いているか。 */
  busy: boolean;
  /** 全体図を開いているか。 */
  overviewOpen: boolean;
}

/** 全体図を開けるか。 */
export function canOpenWorldOverview(scene: MapButtonScene): boolean {
  return scene.onWorldMap && !scene.busy && !scene.overviewOpen;
}

/** 画面上の「地図」ボタンを出すか。開いているあいだは、閉じるために出したままにする。 */
export function showsMapButton(scene: MapButtonScene): boolean {
  return scene.overviewOpen || canOpenWorldOverview(scene);
}
