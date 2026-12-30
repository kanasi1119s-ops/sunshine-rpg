// プロ音源の音作りの部品（圧縮・アタックの強調・ゲート）。1サンプルずつ計算するので C で書く
// 作り方: gcc -O3 -march=native -ffast-math -shared -fPIC -o dsp.so dsp.c -lm（dsp.py が自動で作る）
#include <math.h>
#include <stdlib.h>
#include <xmmintrin.h>
/* とても小さい数（無音の所で、フィルタの中に残る数）を 0 にする。これがないと、長い無音のあるステムで、計算が何十倍もおそくなる（2026-12-30） */
void ftz(void) { _mm_setcsr(_mm_getcsr() | 0x8040); }
static double co(double ms, double sr) { return ms <= 0 ? 0.0 : exp(-1.0 / (ms * 0.001 * sr)); }
// key（検知用のモノラル）で x（n×ch）を圧縮する。rms_ms>0 なら実効値で検知。戻り値は平均の下げ幅（dB。下がっている所だけ）
double comp(const float *key, float *x, int n, int ch, double sr, double thr, double ratio, double att, double rel, double knee, double makeup, double mix, double rms_ms) {
  double a = co(att, sr), r = co(rel, sr), m = co(rms_ms, sr), e = 0, g = 0, sl = 1.0 - 1.0 / ratio, mk = pow(10, makeup / 20), sum = 0; long cnt = 0;
  for (int i = 0; i < n; i++) {
    double k = key[i]; double L;
    if (rms_ms > 0) { e = m * e + (1 - m) * k * k; L = 10 * log10(e + 1e-12); } else L = 20 * log10(fabs(k) + 1e-6);
    double o = L - thr, d = o <= -knee / 2 ? 0 : o >= knee / 2 ? sl * o : sl * (o + knee / 2) * (o + knee / 2) / (2 * knee);
    g = d > g ? a * g + (1 - a) * d : r * g + (1 - r) * d;
    double w = pow(10, -g / 20) * mk; w = mix * w + (1 - mix);
    if (g > 0.5) { sum += g; cnt++; }
    for (int c = 0; c < ch; c++) x[(long)i * ch + c] = (float)(x[(long)i * ch + c] * w);
  }
  return cnt ? sum / cnt : 0;
}
// 立ち上がりと余韻の強調・抑え（速い包絡と遅い包絡の差で決める）
void transient(const float *key, float *x, int n, int ch, double sr, double att_db, double sus_db) {
  double f1 = co(0.5, sr), f2 = co(25, sr), s1 = co(12, sr), s2 = co(25, sr), l1 = co(1, sr), l2 = co(220, sr), ef = 0, es = 0, el = 0;
  for (int i = 0; i < n; i++) {
    double k = fabs(key[i]) + 1e-7;
    ef = k > ef ? f1 * ef + (1 - f1) * k : f2 * ef + (1 - f2) * k; es = k > es ? s1 * es + (1 - s1) * k : s2 * es + (1 - s2) * k; el = k > el ? l1 * el + (1 - l1) * k : l2 * el + (1 - l2) * k;
    double a = 20 * log10(ef / es), s = 20 * log10(el / ef); a = a < 0 ? 0 : a > 12 ? 12 : a; s = s < 0 ? 0 : s > 12 ? 12 : s;
    double w = pow(10, (att_db * a / 12 + sus_db * s / 12) / 20);
    for (int c = 0; c < ch; c++) x[(long)i * ch + c] = (float)(x[(long)i * ch + c] * w);
  }
}
// ゲート（きれい目）: key が thr より小さい間、range dB まで下げる
void gate(const float *key, float *x, int n, int ch, double sr, double thr, double range, double hold, double rel) {
  double r = co(rel, sr), a = co(0.3, sr), g = pow(10, range / 20), lo = pow(10, range / 20), t = pow(10, thr / 20); int h = 0, H = (int)(hold * 0.001 * sr);
  for (int i = 0; i < n; i++) {
    if (fabs(key[i]) > t) h = H; else if (h > 0) h--;
    double w = h > 0 ? 1.0 : lo; g = w > g ? a * g + (1 - a) * w : r * g + (1 - r) * w;
    for (int c = 0; c < ch; c++) x[(long)i * ch + c] = (float)(x[(long)i * ch + c] * g);
  }
}
// 先読みのリミッター: 山が来る look ms 前から、まっすぐ下げはじめる。もどすときは rel ms でなめらかに。env = 1サンプルごとの山（4倍の細かさで測ったもの）
double limiter(const float *env, float *x, int n, int ch, double sr, double ceil, double look_ms, double rel_ms) {
  int L = (int)(look_ms * 0.001 * sr); if (L < 1) L = 1; double r = co(rel_ms, sr), g = 1, mx = 0; double *q = malloc(sizeof(double) * (n + 1));
  for (int i = 0; i < n; i++) q[i] = env[i] > ceil ? ceil / env[i] : 1.0;
  // うしろから: 先の山に向けて、dB でまっすぐ下がる線を引く
  double st = 0, tgt = 1; int left = 0; double *l = malloc(sizeof(double) * n);
  for (int i = 0; i < n; i++) l[i] = 20 * log10(q[i]);
  double c = 0; (void)st; (void)tgt; (void)left;
  for (int i = n - 1; i >= 0; i--) { double s = 24.0 / L; c = c + s; if (c > 0) c = 0; if (l[i] < c) c = l[i]; l[i] = c; }
  g = 0;
  for (int i = 0; i < n; i++) { g = l[i] < g ? l[i] : r * g + (1 - r) * l[i]; if (-g > mx) mx = -g; double w = pow(10, g / 20); for (int k = 0; k < ch; k++) x[(long)i * ch + k] = (float)(x[(long)i * ch + k] * w); }
  free(q); free(l); return mx;
}
