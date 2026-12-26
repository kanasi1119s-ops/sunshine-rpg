export interface Camera {
  /** ワールド座標（ピクセル）でのカメラ左上の位置。 */
  x: number;
  y: number;
  viewportWidth: number;
  viewportHeight: number;
}

export function createCamera(viewportWidth: number, viewportHeight: number): Camera {
  return { x: 0, y: 0, viewportWidth, viewportHeight };
}

function clamp(value: number, min: number, max: number): number {
  return Math.min(Math.max(value, min), max);
}

/**
 * targetX/targetY（ワールド座標）が画面の中央に来るようにカメラを動かす。
 * マップの外側が映り込まないよう、マップの範囲内に収める。
 * マップが画面より小さい向きは、マップを画面の中央に置く。
 */
export function centerCameraOn(
  camera: Camera,
  targetX: number,
  targetY: number,
  mapWidthPx: number,
  mapHeightPx: number,
): Camera {
  const rawX = targetX - camera.viewportWidth / 2;
  const rawY = targetY - camera.viewportHeight / 2;

  const axis = (raw: number, mapSize: number, viewSize: number): number =>
    mapSize < viewSize ? -Math.floor((viewSize - mapSize) / 2) : clamp(raw, 0, mapSize - viewSize);

  return {
    ...camera,
    x: axis(rawX, mapWidthPx, camera.viewportWidth),
    y: axis(rawY, mapHeightPx, camera.viewportHeight),
  };
}
