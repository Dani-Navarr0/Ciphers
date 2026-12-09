/* Simulated annealing over code-word meanings under a word bigram model (interpolated absolute discounting),
   the C counterpart of lm_phrase.anneal_phrase. Reads one text input file, writes one result per restart.

   build:  python -m ziglang cc -O2 -o phr_anneal.exe phr_anneal.c
   run:    phr_anneal input.txt output.txt

   input (all ints unless noted, whitespace separated):
     V VP D(double) NBI          vocabulary size, the Python model's V (= V+1) for p_cont, discount, bigram types
     uni[V] ctx[V] follow[V] cont[V]
     NBI x (a b count)
     S E U                       ids of <s>, </s>, <unk>
     NADS, then per ad: n, n tokens (word id >= 0, or -(key+1) for code key `key`)
     NCAND, then per candidate: len, len word ids   (unigram candidates first, NUNI of them)
     NUNI NKEYS
     RESTARTS STEPS SEED LAM(double) T0(double) T1(double)
   output: per restart one line: score then NKEYS candidate indexes. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int V, VP, NBI, S, E, U, NADS, NCAND, NUNI, NKEYS, RESTARTS, STEPS;
static double D, LAM, T0, T1;
static uint64_t SEED;
static int *uni, *ctx, *follow, *cont;
static int64_t *hkey; static int *hval; static uint64_t hmask;
static int **ad_tok, *ad_len;
static int **cand_tok, *cand_len;
static int **where, *where_n;          /* ads touched by each key */
static double *logp_cache_cont;         /* log p_cont(b) */

static uint64_t rng_s;
static inline uint64_t rnext(void) { rng_s ^= rng_s >> 12; rng_s ^= rng_s << 25; rng_s ^= rng_s >> 27; return rng_s * 2685821657736338717ULL; }
static inline double runif(void) { return (rnext() >> 11) * (1.0 / 9007199254740992.0); }

static void hput(int64_t k, int v) {
    uint64_t h = (uint64_t)k * 11400714819323198485ULL;
    uint64_t i = h >> 1 & hmask;
    while (hkey[i] != -1) i = (i + 1) & hmask;
    hkey[i] = k; hval[i] = v;
}
static inline int hget(int64_t k) {
    uint64_t h = (uint64_t)k * 11400714819323198485ULL;
    uint64_t i = h >> 1 & hmask;
    while (hkey[i] != -1) { if (hkey[i] == k) return hval[i]; i = (i + 1) & hmask; }
    return 0;
}
static inline double logp(int a, int b) {
    double pc = logp_cache_cont[b];
    int c = ctx[a];
    if (c == 0) return log(pc);
    double n = hget((int64_t)a * (V + 2) + b) - D;
    if (n < 0) n = 0;
    return log(n / c + D * follow[a] / c * pc);
}

static int *assign;   /* key -> candidate index */
static double ad_score(int ad) {
    int n = ad_len[ad], *t = ad_tok[ad];
    double total = 0; int prev = S, extra = 0;
    for (int i = 0; i < n; i++) {
        int x = t[i];
        if (x < 0) {
            int c = assign[-x - 1];
            int *ct = cand_tok[c], cl = cand_len[c];
            extra += cl - 1;
            for (int j = 0; j < cl; j++) {
                if (prev != U && ct[j] != U) total += logp(prev, ct[j]);
                prev = ct[j];
            }
        } else {
            if (prev != U && x != U) total += logp(prev, x);
            prev = x;
        }
    }
    if (prev != U) total += logp(prev, E);
    return total + LAM * extra;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: phr_anneal input output\n"); return 2; }
    FILE *f = fopen(argv[1], "r"); if (!f) { perror("input"); return 2; }
    if (fscanf(f, "%d %d %lf %d", &V, &VP, &D, &NBI) != 4) return 3;
    uni = malloc(sizeof(int) * V); ctx = malloc(sizeof(int) * V); follow = malloc(sizeof(int) * V); cont = malloc(sizeof(int) * V);
    for (int i = 0; i < V; i++) fscanf(f, "%d", &uni[i]);
    for (int i = 0; i < V; i++) fscanf(f, "%d", &ctx[i]);
    for (int i = 0; i < V; i++) fscanf(f, "%d", &follow[i]);
    for (int i = 0; i < V; i++) fscanf(f, "%d", &cont[i]);
    uint64_t hs = 1; while (hs < (uint64_t)NBI * 4) hs <<= 1; hmask = hs - 1;
    hkey = malloc(sizeof(int64_t) * hs); hval = malloc(sizeof(int) * hs);
    for (uint64_t i = 0; i < hs; i++) hkey[i] = -1;
    for (int i = 0; i < NBI; i++) { int a, b, c; fscanf(f, "%d %d %d", &a, &b, &c); hput((int64_t)a * (V + 2) + b, c); }
    fscanf(f, "%d %d %d", &S, &E, &U);
    logp_cache_cont = malloc(sizeof(double) * V);
    for (int b = 0; b < V; b++) logp_cache_cont[b] = (cont[b] + 0.5) / (NBI + 0.5 * VP);
    fscanf(f, "%d", &NADS);
    ad_tok = malloc(sizeof(int *) * NADS); ad_len = malloc(sizeof(int) * NADS);
    for (int a = 0; a < NADS; a++) { fscanf(f, "%d", &ad_len[a]); ad_tok[a] = malloc(sizeof(int) * (ad_len[a] + 1)); for (int i = 0; i < ad_len[a]; i++) fscanf(f, "%d", &ad_tok[a][i]); }
    fscanf(f, "%d", &NCAND);
    cand_tok = malloc(sizeof(int *) * NCAND); cand_len = malloc(sizeof(int) * NCAND);
    for (int c = 0; c < NCAND; c++) { fscanf(f, "%d", &cand_len[c]); cand_tok[c] = malloc(sizeof(int) * cand_len[c]); for (int i = 0; i < cand_len[c]; i++) fscanf(f, "%d", &cand_tok[c][i]); }
    fscanf(f, "%d %d", &NUNI, &NKEYS);
    unsigned long long seed;
    fscanf(f, "%d %d %llu %lf %lf %lf", &RESTARTS, &STEPS, &seed, &LAM, &T0, &T1);
    SEED = seed;
    fclose(f);
    if (NUNI < NKEYS) { fprintf(stderr, "not enough unigram candidates\n"); return 4; }
    /* where: ads touched by each key */
    where = malloc(sizeof(int *) * NKEYS); where_n = calloc(NKEYS, sizeof(int));
    for (int a = 0; a < NADS; a++) for (int i = 0; i < ad_len[a]; i++) if (ad_tok[a][i] < 0) where_n[-ad_tok[a][i] - 1]++;
    for (int k = 0; k < NKEYS; k++) { where[k] = malloc(sizeof(int) * (where_n[k] + 1)); where_n[k] = 0; }
    for (int a = 0; a < NADS; a++) for (int i = 0; i < ad_len[a]; i++) if (ad_tok[a][i] < 0) {
        int k = -ad_tok[a][i] - 1;
        if (where_n[k] == 0 || where[k][where_n[k] - 1] != a) where[k][where_n[k]++] = a;
    }
    assign = malloc(sizeof(int) * NKEYS);
    int *best_assign = malloc(sizeof(int) * NKEYS);
    unsigned char *used = calloc(NCAND, 1);
    double *scores = malloc(sizeof(double) * NADS);
    int *perm = malloc(sizeof(int) * NUNI);
    int *touched = malloc(sizeof(int) * NADS); double *newsc = malloc(sizeof(double) * NADS);
    FILE *out = fopen(argv[2], "w"); if (!out) { perror("output"); return 2; }
    for (int r = 0; r < RESTARTS; r++) {
        rng_s = (SEED * 1000ULL + (uint64_t)r) * 0x9E3779B97F4A7C15ULL + 0x632BE59BD9B4E019ULL;
        for (int i = 0; i < 16; i++) rnext();
        memset(used, 0, NCAND);
        for (int i = 0; i < NUNI; i++) perm[i] = i;
        for (int i = NUNI - 1; i > 0; i--) { int j = (int)(runif() * (i + 1)); int t = perm[i]; perm[i] = perm[j]; perm[j] = t; }
        for (int k = 0; k < NKEYS; k++) { assign[k] = perm[k]; used[perm[k]] = 1; }
        double cur = 0; for (int a = 0; a < NADS; a++) { scores[a] = ad_score(a); cur += scores[a]; }
        double best = cur; memcpy(best_assign, assign, sizeof(int) * NKEYS);
        double lr = log(T1 / T0);
        for (int step = 0; step < STEPS; step++) {
            double T = T0 * exp(lr * step / STEPS);
            int k = (int)(runif() * NKEYS), old = assign[k];
            int k2 = -1, newc = -1;
            if (runif() < 0.3) {
                k2 = (int)(runif() * NKEYS); if (k2 == k) continue;
            } else {
                newc = (int)(pow(runif(), 2.5) * NCAND); if (newc >= NCAND) newc = NCAND - 1;
                if (used[newc]) continue;
            }
            int nt = 0;
            for (int i = 0; i < where_n[k]; i++) touched[nt++] = where[k][i];
            if (k2 >= 0) for (int i = 0; i < where_n[k2]; i++) { int a = where[k2][i], dup = 0; for (int j = 0; j < nt; j++) if (touched[j] == a) { dup = 1; break; } if (!dup) touched[nt++] = a; }
            int old2 = -1;
            if (k2 >= 0) { old2 = assign[k2]; assign[k] = old2; assign[k2] = old; } else assign[k] = newc;
            double delta = 0;
            for (int i = 0; i < nt; i++) { newsc[i] = ad_score(touched[i]); delta += newsc[i] - scores[touched[i]]; }
            if (delta >= 0 || runif() < exp(delta / T)) {
                for (int i = 0; i < nt; i++) scores[touched[i]] = newsc[i];
                cur += delta;
                if (k2 < 0) { used[old] = 0; used[newc] = 1; }
                if (cur > best) { best = cur; memcpy(best_assign, assign, sizeof(int) * NKEYS); }
            } else {
                if (k2 >= 0) { assign[k] = old; assign[k2] = old2; } else assign[k] = old;
            }
        }
        fprintf(out, "%.6f", best);
        for (int k = 0; k < NKEYS; k++) fprintf(out, " %d", best_assign[k]);
        fprintf(out, "\n");
        fflush(out);
    }
    fclose(out);
    return 0;
}
