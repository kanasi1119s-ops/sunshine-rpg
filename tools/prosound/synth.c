// プロ音源（新しいシンセ）の計算: 波形の表（帯域をしぼったもの）を読む発振器 × 3、ユニゾン、位相の変調、雑音、フィルター、エンベロープ、ゆれ。2倍の細かさ（88.2kHz）で計算する
// 作り方: gcc -O3 -march=native -ffast-math -shared -fPIC -o synth.so synth.c -lm（synth.py が自動で作る）
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define TN 2048
#define NOCT 11
typedef struct { unsigned long s; } Rng;
static double rnd(Rng *r) { r->s = r->s * 6364136223846793005UL + 1442695040888963407UL; return (double)(r->s >> 33) / 2147483648.0; }
static double rs(Rng *r) { return rnd(r) * 2 - 1; }
// エンベロープ: A（まっすぐ上がる）→ H（とどまる）→ D（だんだん下がる）→ S → 離したら R
typedef struct { double a, h, d, s, r; } Env;
static double env(const Env *e, double t, double off, double cur) {
  if (t < off) { if (t < e->a) { double q = t / e->a; return q * (2 - q); } t -= e->a; if (t < e->h) return 1; t -= e->h; return e->s + (1 - e->s) * exp(-t / e->d); }
  return cur;
}
typedef struct {
  int wt, uni; double pos, posEnv, posLfo, lev, semi, cent, det, spr, phr;
} Osc;
static inline double tab(const float *T, double ph) { double p = ph * TN; int i = (int)p; double f = p - i; const float *q = T + i; double a = q[0], b = q[1], c = q[2], d = q[3]; return b + .5 * f * (c - a + f * (2 * a - 5 * b + 4 * c - d + f * (3 * (b - c) + d - a))); }
static double lfo(int sh, double p, double r0, double r1) { p -= floor(p); switch (sh) { case 0: return sin(2 * M_PI * p); case 1: return 4 * fabs(p - .5) - 1; case 2: return 1 - 2 * p; case 3: { double w = p * p * (3 - 2 * p); return r0 + (r1 - r0) * w; } case 4: return p < .5 ? 1 : -1; } return 0; }
// notes: 声ごとに [始まり秒, 離す秒, 強さ0-1, 点の始まり, 点の数, 左右]。pts: [秒, 高さ]
void synth_run(const float *WT, const int *wtFrames, const long *wtOff, const double *P, const double *notes, int nn, const double *pts, float *out, long N, double sr, long seed) {
  // P の並びは synth.py の PACK と同じ
  int k = 0; Osc O[3]; for (int i = 0; i < 3; i++) { O[i].wt = (int)P[k++]; O[i].pos = P[k++]; O[i].posEnv = P[k++]; O[i].posLfo = P[k++]; O[i].lev = P[k++]; O[i].semi = P[k++]; O[i].cent = P[k++]; O[i].uni = (int)P[k++]; O[i].det = P[k++]; O[i].spr = P[k++]; O[i].phr = P[k++]; }
  double fm = P[k++], fmEnv = P[k++], fmVel = P[k++], fmKey = P[k++], nz = P[k++], nzHp = P[k++], nzEnv = P[k++]; int ft = (int)P[k++]; double cut = P[k++], res = P[k++], cEnv = P[k++], cKey = P[k++], cVel = P[k++], cLfo = P[k++], drv = P[k++];
  Env A = {P[k], P[k + 1], P[k + 2], P[k + 3], P[k + 4]}; k += 5; Env F = {P[k], P[k + 1], P[k + 2], P[k + 3], P[k + 4]}; k += 5; Env M = {P[k], P[k + 1], P[k + 2], P[k + 3], P[k + 4]}; k += 5;
  double lr = P[k++]; int ls = (int)P[k++]; double lFade = P[k++], lGlob = P[k++], pEnv = P[k++], vib = P[k++], vibR = P[k++], vibD = P[k++], glide = P[k++], vAmp = P[k++], drift = P[k++], aLfo = P[k++], sat = P[k++];
  const int CR = 16; double dt = 1 / sr;
  for (int v = 0; v < nn; v++) {
    const double *q = notes + 6 * v; double t0 = q[0], off = q[1] - q[0], vel = q[2], pan = q[5]; int p0 = (int)q[3], np = (int)q[4]; Rng R = {(unsigned long)(seed * 7919 + v * 104729 + 12345)}; for (int i = 0; i < 5; i++) rnd(&R);
    long s0 = (long)(t0 * sr), len = (long)((off + A.r * 7 + .02) * sr); if (s0 + len > N) len = N - s0; if (len <= 0) continue;
    double ph[3][16], dph[3][16], gl[3][16], gr[3][16], inc[3][16]; double dr[3][16], drT[3][16];
    for (int o = 0; o < 3; o++) for (int u = 0; u < O[o].uni; u++) { int U = O[o].uni; double x = U > 1 ? 2.0 * u / (U - 1) - 1 : 0; ph[o][u] = O[o].phr > 0 ? rnd(&R) * O[o].phr : 0; dph[o][u] = x * O[o].det + (U > 1 ? rs(&R) * O[o].det * .12 : 0); double pn = pan + x * O[o].spr * ((U & 1) && (u & 1) == 0 ? -1 : 1);      /* 奇数枚のときは左右を入れちがえる（低い方が左、にならないように）。偶数枚で入れちがえると、2枚とも右に寄る */ pn = pn < -1 ? -1 : pn > 1 ? 1 : pn; double w = 1.0 / sqrt((double)U); double a = (pn + 1) * M_PI / 4; gl[o][u] = cos(a) * 1.414 * w; gr[o][u] = sin(a) * 1.414 * w; dr[o][u] = 0; drT[o][u] = rs(&R); }
    double ae = 0, fe = 0, me = 0, aR = 0, fR = 0, mR = 0; int rel = 0; double ic[4][2]; memset(ic, 0, sizeof ic); double hpz[2] = {0, 0}, lp1 = 0, lp2 = 0; double g = 0, kq = 0, a1 = 0, a2 = 0, a3 = 0; double r0 = rs(&R), r1 = rs(&R); double lph = lGlob ? 0 : (ls == 3 ? rnd(&R) : 0), lastp = -1; double cp = pts[2 * p0 + 1]; int ci = 0; double from = cp, tg = cp, tc = 0; const float *T[3][2] = {{0}}; double fr[3] = {0}; double nl = 0, nr = 0; double amp = 1 - vAmp + vAmp * vel; double prevL = 0;
    for (long n = 0; n < len; n++) {
      double t = n * dt;
      if (n % CR == 0) {
        // 高さ（すべらせる・ゆらす・落とす）
        while (ci + 1 < np && t0 + t >= pts[2 * (p0 + ci + 1)]) { ci++; from = cp; tg = pts[2 * (p0 + ci) + 1]; tc = t; }
        if (glide > 1e-4 && ci > 0) { double w = (t - tc) / glide; w = w > 1 ? 1 : w; w = w * w * (3 - 2 * w); cp = from + (tg - from) * w; } else cp = tg;
        double L = lfo(ls, (lGlob ? (t0 + t) : t) * lr + lph, r0, r1), pf = floor((lGlob ? (t0 + t) : t) * lr + lph); if (pf != lastp) { if (lastp >= 0) { r0 = r1; r1 = rs(&R); } lastp = pf; } if (lFade > 0) L *= t < lFade ? t / lFade : 1; prevL = L;
        if (!rel && t >= off) { rel = 1; aR = ae; fR = fe; mR = me; }
        if (rel) { double z = t - off; ae = aR * exp(-z / A.r); fe = fR * exp(-z / F.r); me = mR * exp(-z / M.r); } else { fe = env(&F, t, 1e9, 0); me = env(&M, t, 1e9, 0); }
        double vb = vib > 0 ? vib * (t < vibD ? 0 : fmin(1, (t - vibD) / .35)) * sin(2 * M_PI * vibR * (t0 + t)) : 0;
        for (int o = 0; o < 3; o++) if (O[o].lev > 0 || (o == 1 && (fm > 0 || fmEnv > 0))) {
          double note = cp + O[o].semi + (O[o].cent + vb) / 100 + pEnv * me; double f0 = 440 * pow(2, (note - 69) / 12); int oc = (int)floor(log2(f0 / 20.0) + 1e-9) + 1; oc = oc < 0 ? 0 : oc >= NOCT ? NOCT - 1 : oc;
          int nf = wtFrames[O[o].wt]; double ps = O[o].pos + O[o].posEnv * me + O[o].posLfo * L; ps = ps < 0 ? 0 : ps > 1 ? 1 : ps; ps *= nf - 1; int fi = (int)ps; if (fi > nf - 2) fi = nf - 2 < 0 ? 0 : nf - 2; fr[o] = nf > 1 ? ps - fi : 0; T[o][0] = WT + wtOff[O[o].wt] + ((long)fi * NOCT + oc) * (TN + 4); T[o][1] = nf > 1 ? T[o][0] + (long)NOCT * (TN + 4) : T[o][0];
          for (int u = 0; u < O[o].uni; u++) { dr[o][u] += (drT[o][u] - dr[o][u]) * .0016; if (fabs(drT[o][u] - dr[o][u]) < .05) drT[o][u] = rs(&R); inc[o][u] = f0 * pow(2, (dph[o][u] + drift * dr[o][u]) / 1200) * dt; }
        }
        double oct = cEnv * fe + cKey * (cp - 60) / 12 + cVel * (vel - .7) + cLfo * L; double fc = cut * pow(2, oct); fc = fc < 20 ? 20 : fc > sr * .42 ? sr * .42 : fc; g = tan(M_PI * fc / sr); kq = 2 - 1.96 * res; a1 = 1 / (1 + g * (g + kq)); a2 = g * a1; a3 = g * a2;
      }
      if (!rel) ae = env(&A, t, 1e9, 0); else if (n % CR) ae *= exp(-dt / A.r);
      double l = 0, r = 0, mod = 0;
      if (fm > 0 || fmEnv > 0) { double x = tab(T[1][0], ph[1][0]); ph[1][0] += inc[1][0]; ph[1][0] -= floor(ph[1][0]); double kk = fmKey ? pow(2, -fmKey * (cp - 60) / 12) : 1; mod = x * (fm + fmEnv * me) * (1 - fmVel + fmVel * vel * 1.3) * kk / (2 * M_PI); if (O[1].lev > 0) { l += x * O[1].lev; r += x * O[1].lev; } }
      for (int o = 0; o < 3; o++) { if (O[o].lev <= 0 || (o == 1 && (fm > 0 || fmEnv > 0))) continue; const float *Ta = T[o][0], *Tb = T[o][1]; double f = fr[o], sl = 0, sr_ = 0; for (int u = 0; u < O[o].uni; u++) { double p = ph[o][u]; if (o == 0 && mod != 0) { p += mod; p -= floor(p); } double x = tab(Ta, p); if (f > 0) x += (tab(Tb, p) - x) * f; sl += x * gl[o][u]; sr_ += x * gr[o][u]; ph[o][u] += inc[o][u]; if (ph[o][u] >= 1) ph[o][u] -= 1; } l += sl * O[o].lev; r += sr_ * O[o].lev; }
      if (nz > 0) { double ne = nzEnv > 0 ? 1 - nzEnv + nzEnv * me : 1; double a = rs(&R), b = rs(&R); double c = 1 - exp(-2 * M_PI * nzHp * dt); nl += (a - nl) * c; nr += (b - nr) * c; l += (a - nl) * nz * ne; r += (b - nr) * nz * ne; }
      if (ft) {
        double in[2] = {l, r}; for (int c = 0; c < 2; c++) { double x = in[c]; if (drv > 0) x = tanh(x * (1 + drv)) / (1 + drv * .6); double *z = ic[c]; double v3 = x - z[1], v1 = a1 * z[0] + a2 * v3, v2 = z[1] + a2 * z[0] + a3 * v3; z[0] = 2 * v1 - z[0]; z[1] = 2 * v2 - z[1]; double y = ft == 1 || ft == 2 ? v2 : ft == 3 ? v1 * kq * 1.2 : x - kq * v1 - v2; if (ft == 2) { double *y_ = ic[2 + c]; double w3 = y - y_[1], w1 = a1 * y_[0] + a2 * w3, w2 = y_[1] + a2 * y_[0] + a3 * w3; y_[0] = 2 * w1 - y_[0]; y_[1] = 2 * w2 - y_[1]; y = w2; } in[c] = y; } l = in[0]; r = in[1];
      }
      double w = ae * amp * (1 + aLfo * (prevL * .5 - .5)); if (len - n < 200) w *= (len - n) / 200.0; if (sat > 0) { l = tanh(l * sat) / sat; r = tanh(r * sat) / sat; }
      out[2 * (s0 + n)] += (float)(l * w); out[2 * (s0 + n) + 1] += (float)(r * w);
    }
  }
}
