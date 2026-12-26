/* 学習式アンプ（NAM の WaveNet）を、書き出し用に速く動かす。w=重み（ファイルの順）、cfg=段ごとの形（amp.py が作る） */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <immintrin.h>
typedef struct { int in, C, H, HK, HB, n, act, gated; const int *K, *D; } A;
static inline void act_(float *z, long n, int a) {
  if (a == 1) for (long i = 0; i < n; i++) z[i] = z[i] > 0 ? z[i] : 0.01f * z[i];
  else if (a == 2) for (long i = 0; i < n; i++) z[i] = z[i] > 0 ? z[i] : 0;
  else for (long i = 0; i < n; i++) z[i] = tanhf(z[i]);
}
/* W: [k][i][o]（k は古い順）、x: [t][I]、y: [t][O] に足しこむ */
static void conv(const float *W, const float *b, int I, int O, int K, int D, const float *x, float *y, long T) {
#if defined(__AVX2__) && defined(__FMA__)
  if (O == 8 && I == 8) {
    __m256 B = b ? _mm256_loadu_ps(b) : _mm256_setzero_ps();
    for (long t = 0; t < T; t++) {
      __m256 a0 = _mm256_add_ps(_mm256_loadu_ps(y + t * 8), B), a1 = _mm256_setzero_ps(), a2 = a1, a3 = a1;
      for (int k = 0; k < K; k++) {
        long s = t - (long)D * (K - 1 - k); if (s < 0) continue; const float *xp = x + s * 8, *w = W + k * 64;
        a0 = _mm256_fmadd_ps(_mm256_loadu_ps(w), _mm256_broadcast_ss(xp), a0); a1 = _mm256_fmadd_ps(_mm256_loadu_ps(w + 8), _mm256_broadcast_ss(xp + 1), a1);
        a2 = _mm256_fmadd_ps(_mm256_loadu_ps(w + 16), _mm256_broadcast_ss(xp + 2), a2); a3 = _mm256_fmadd_ps(_mm256_loadu_ps(w + 24), _mm256_broadcast_ss(xp + 3), a3);
        a0 = _mm256_fmadd_ps(_mm256_loadu_ps(w + 32), _mm256_broadcast_ss(xp + 4), a0); a1 = _mm256_fmadd_ps(_mm256_loadu_ps(w + 40), _mm256_broadcast_ss(xp + 5), a1);
        a2 = _mm256_fmadd_ps(_mm256_loadu_ps(w + 48), _mm256_broadcast_ss(xp + 6), a2); a3 = _mm256_fmadd_ps(_mm256_loadu_ps(w + 56), _mm256_broadcast_ss(xp + 7), a3);
      }
      _mm256_storeu_ps(y + t * 8, _mm256_add_ps(_mm256_add_ps(a0, a1), _mm256_add_ps(a2, a3)));
    }
    return;
  }
#endif
  for (long t = 0; t < T; t++) {
    float *yp = y + t * O; if (b) for (int o = 0; o < O; o++) yp[o] += b[o];
    for (int k = 0; k < K; k++) { long s = t - (long)D * (K - 1 - k); if (s < 0) continue; const float *xp = x + s * I, *w = W + (long)k * I * O;
      for (int i = 0; i < I; i++) { float v = xp[i]; for (int o = 0; o < O; o++) yp[o] += w[i * O + o] * v; } }
  }
}
/* ファイルの並び [o][i][k] を [k][i][o] に直す */
static const float *re(const float *w, int I, int O, int K, float *q) { for (int o = 0; o < O; o++) for (int i = 0; i < I; i++) for (int k = 0; k < K; k++) q[(k * I + i) * O + o] = *w++; return w; }
int nam_run(const float *w, const int *cfg, int na, const float *in, float *out, long T) {
  A a[4]; const int *c = cfg; int mc = 1;
  for (int q = 0; q < na; q++) { a[q].in = c[0]; a[q].C = c[1]; a[q].H = c[2]; a[q].HK = c[3]; a[q].HB = c[4]; a[q].n = c[5]; a[q].act = c[6]; a[q].gated = c[7]; a[q].K = c + 8; a[q].D = c + 8 + c[5]; c += 8 + 2 * c[5]; if (a[q].C > mc) mc = a[q].C; if (a[q].H > mc) mc = a[q].H; }
  float *x = calloc(T * mc, 4), *z = malloc(T * mc * 2 * 4), *h = calloc(T * mc, 4), *hn = malloc(T * mc * 4), *u = malloc(T * mc * 4), *Q = malloc(4 * 64 * 32 * 64), B[64]; memcpy(u, in, T * 4);
  for (int q = 0; q < na; q++) {
    int C = a[q].C, G = a[q].gated ? 2 * C : C; w = re(w, a[q].in, C, 1, Q); memset(x, 0, T * C * 4); conv(Q, 0, a[q].in, C, 1, 1, u, x, T);
    for (int l = 0; l < a[q].n; l++) {
      memset(z, 0, T * G * 4); w = re(w, C, G, a[q].K[l], Q); memcpy(B, w, G * 4); w += G; conv(Q, B, C, G, a[q].K[l], a[q].D[l], x, z, T); w = re(w, 1, G, 1, Q); conv(Q, 0, 1, G, 1, 1, in, z, T);
      if (a[q].gated) { for (long t = 0; t < T; t++) for (int o = 0; o < C; o++) z[t * C + o] = tanhf(z[t * G + o]) / (1 + expf(-z[t * G + C + o])); } else act_(z, T * C, a[q].act);
      for (long i = 0; i < T * C; i++) h[i] += z[i];
      w = re(w, C, C, 1, Q); memcpy(B, w, C * 4); w += C; conv(Q, B, C, C, 1, 1, z, x, T);
    }
    w = re(w, C, a[q].H, a[q].HK, Q); if (a[q].HB) { memcpy(B, w, a[q].H * 4); w += a[q].H; } memset(hn, 0, T * a[q].H * 4); conv(Q, a[q].HB ? B : 0, C, a[q].H, a[q].HK, 1, h, hn, T); memcpy(h, hn, T * a[q].H * 4); memcpy(u, x, T * C * 4);
  }
  float s = *w; for (long t = 0; t < T; t++) out[t] = h[t] * s; free(x); free(z); free(h); free(hn); free(u); free(Q); return 0;
}
