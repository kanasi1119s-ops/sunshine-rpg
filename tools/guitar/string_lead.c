/* ソロ用のギターの弦を、計算で鳴らす（2026-12-19 人間「いっそ合うような音源を作るか」「両方やるか」）。
 * 1本の弦（Karplus-Strong を広げた形）: 遅れの長さ＝音程。ピックではじくと、ピックの位置で形を変えた雑音を弦に入れる。
 * つなげて弾く（ハンマリング）: はじかずに、指で押さえ直した所から鳴り続ける（小さな当たりだけ入れる）。
 * チョーキング・スライド: 遅れの長さを、鳴っている途中でなめらかに変える（録音を引きのばさないので、本物と同じしくみで音程が動く）。
 * 音を止める: 指を浮かせて 40ms ほどで弦の響きを止める（いきなり切らない）。ビブラートは入れない（人間「ゴムが伸びる音」は嫌い）。
 * 入力（標準入力の1行ごと）: 始まり秒 長さ秒 MIDI 強さ(0-127) つなぐ(0/1) 曲げる半音 曲げ始め秒 曲げにかける秒 すべり先MIDI(0=なし)
 * 出力: 32bit float のモノラル（44100Hz）を標準出力へ。 使い方: string_lead <全体の秒> [明るさ0-1] [ピックの位置0-1] [のびの秒] < notes.txt > out.f32 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define SR 44100
#define BUF 8192
typedef struct { double t, d; double m; double v; int leg; double bend, bs, bt; double slide; } Ev;
static double hz(double m) { return 440.0 * pow(2.0, (m - 69.0) / 12.0); }
static unsigned int rs = 1219;
static double rnd(void) { rs = rs * 1664525u + 1013904223u; return ((rs >> 8) / 8388608.0) - 1.0; }
int main(int argc, char **argv) {
  double total = atof(argv[1]), bright = argc > 2 ? atof(argv[2]) : 0.6, pickpos = argc > 3 ? atof(argv[3]) : 0.13, sustain = argc > 4 ? atof(argv[4]) : 3.0;
  Ev ev[4096]; int n = 0;
  while (n < 4096 && scanf("%lf %lf %lf %lf %d %lf %lf %lf %lf", &ev[n].t, &ev[n].d, &ev[n].m, &ev[n].v, &ev[n].leg, &ev[n].bend, &ev[n].bs, &ev[n].bt, &ev[n].slide) == 9) n++;
  long N = (long)(total * SR);
  float *out = calloc(N, sizeof(float));
  double *buf = calloc(BUF, sizeof(double)); long w = 0;
  double lp = 0, lp2 = 0, damp = 0.0, curm = 64, gain_mute = 1.0;
  double *exc = calloc(SR, sizeof(double)); long exc_len = 0, exc_pos = 0;
  int cur = -1;
  double dc_x = 0, dc_y = 0;
  for (long i = 0; i < N; i++) {
    double t = (double)i / SR;
    /* 今の音を探す */
    int k = cur;
    while (k + 1 < n && ev[k + 1].t <= t) {
      k++;
      /* 新しい音: はじく（つなぐ音は小さな当たり） */
      double v = ev[k].v / 127.0, P = SR / hz(ev[k].m);
      int L = (int)P; if (L < 8) L = 8; if (L > SR / 2) L = SR / 2;
      double a = 0.12 + 0.55 * bright * (0.4 + 0.6 * v);       /* 2026-12-19 直し: 少し丸く */       /* 強く弾くほど明るい */
      double s = 0, amp = ev[k].leg ? 0.22 * v : 0.9 * v;
      int pp = (int)(pickpos * L); if (pp < 1) pp = 1;
      double tmp[SR / 2 + 8];
      for (int j = 0; j < L; j++) { s = a * rnd() + (1 - a) * s; tmp[j] = s; }
      for (int j = 0; j < L; j++) exc[j] = amp * (tmp[j] - (j >= pp ? tmp[j - pp] : 0));   /* ピックの位置で形を変える */
      exc_len = L; exc_pos = 0; damp = 0; gain_mute = 1.0;
      if (!ev[k].leg) { for (int j = 0; j < BUF; j++) buf[j] *= 0.35; }                  /* ピックが弦に当たると前の響きは止まる */
      cur = k;
    }
    double m = 0, on = 0;
    if (cur >= 0) {
      Ev *e = &ev[cur]; double tt = t - e->t;
      m = e->m;
      if (e->bend != 0 && tt > e->bs) { double x = (tt - e->bs) / (e->bt > 0.01 ? e->bt : 0.01); if (x > 1) x = 1; m += e->bend * (0.5 - 0.5 * cos(M_PI * x)); }   /* 上げたまま止める */
      if (e->slide > 0) { double x = (tt - 0.35 * e->d) / (0.5 * e->d); if (x < 0) x = 0; if (x > 1) x = 1; m += (e->slide - e->m) * (0.5 - 0.5 * cos(M_PI * x)); }
      on = tt < e->d ? 1 : 0;
      curm = m;
    } else m = curm;
    if (cur >= 0 && !on) { int nextsoon = (cur + 1 < n) && (ev[cur + 1].t - t < 0.02); if (!nextsoon) gain_mute *= 0.9985; }   /* 指を浮かせて止める（約40ms） */
    double P = SR / hz(m);
    double rd = w - P; while (rd < 0) rd += BUF;
    long i0 = (long)rd; double fr = rd - i0;
    double ym1 = buf[(i0 - 1 + BUF) % BUF], y0 = buf[i0 % BUF], y1 = buf[(i0 + 1) % BUF], y2 = buf[(i0 + 2) % BUF];
    double c0 = y0, c1 = 0.5 * (y1 - ym1), c2 = ym1 - 2.5 * y0 + 2 * y1 - 0.5 * y2, c3 = 0.5 * (y2 - ym1) + 1.5 * (y0 - y1);
    double y = ((c3 * fr + c2) * fr + c1) * fr + c0;                              /* なめらかな遅れ（音程が動いても濁らない） */
    double fhz = hz(m), T60 = sustain * pow(220.0 / fhz, 0.35);                     /* 高い弦ほど早く消える */
    double g = pow(10.0, -3.0 / (T60 * fhz));
    double bc = 0.3 + 0.4 * (1 - bright);
    lp = (1 - bc) * y + bc * lp;                                                    /* 弦の高い音ほど早く消える */
    double fb = g * lp * gain_mute;
    if (exc_pos < exc_len) fb += exc[exc_pos++];
    buf[w] = fb; w = (w + 1) % BUF;
    /* ピックアップ（ブリッジ寄り）: 少しだけ高い音を足す */
    double o = fb - 0.15 * lp2; lp2 = fb;                                  /* 2026-12-19 直し: 0.35 では高い音ばかりで細かった */
    dc_y = o - dc_x + 0.995 * dc_y; dc_x = o;
    out[i] = (float)dc_y;
  }
  fwrite(out, sizeof(float), N, stdout);
  return 0;
}
