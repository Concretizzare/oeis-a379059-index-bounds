#include <inttypes.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* La correzione rende esatto il risultato anche se sqrt arrotonda. */
static inline int64_t radice(int64_t n) {
    int64_t r = (int64_t)sqrt((double)n);
    while (r * r > n) --r;
    while ((r + 1) * (r + 1) <= n) ++r;
    return r;
}

/* Minimo z >= minimo con |z-x| quadrato positivo e z libero.
   Il segno è già assorbito in x. Si cercano separatamente z<x e z>x. */
static inline int64_t lato(int64_t x, int64_t minimo, int64_t cap,
                           const uint32_t *indici) {
    if (x > minimo) {
        int64_t r = radice(x - minimo);
        for (; r > 0; --r) {
            int64_t z = x - r * r;
            if (z > cap) return cap + 1;
            if (!indici[z]) return z;
        }
    }
    int64_t r = 1;
    if (x + 1 < minimo) r = radice(minimo - x - 1) + 1;
    for (int64_t z = x + r*r; z <= cap; z = x + r*r) {
        if (!indici[z]) return z;
        ++r;
    }
    return cap + 1;
}

typedef struct { int64_t n, k; } Record;

static void record(Record *best, int64_t n, int64_t k) {
    int64_t d = k - 2*n;
    int64_t old = best->k - 2*best->n;
    if (!best->n || (__int128)d*d * best->n > (__int128)old*old * n) {
        *best = (Record){n,k};
    }
}

static void mostra(const char *tipo, Record rec) {
    if (!rec.n) return;
    int64_t d = rec.k - 2*rec.n;
    printf("%s n=%" PRId64 " k=%" PRId64 " d=%" PRId64 " ratio=%.12f\n",
           tipo, rec.n, rec.k, d, fabs((double)d)/sqrt((double)rec.n));
}

static int64_t scarto_quadrato(int64_t n) {
    int64_t r = radice(n);
    int64_t sopra = n - r*r;
    int64_t sotto = n - (r+1)*(r+1);
    return sopra <= -sotto ? sopra : sotto;
}

static void struttura(int64_t N, int64_t cap, const uint32_t *pos) {
    int64_t primo_maggiore = INT64_MAX;
    int64_t massimo_offset = INT64_MIN, massimo_offset_fase = INT64_MIN;
    Record offset = {0,0}, offset_fase = {0,0};
    Record per_tipo[4][2] = {{{0,0}}};
    Record per_soglia[4][2] = {{{0,0}}};
    const int64_t soglie[] = {1000, 10000, 100000, 1000000};
    int64_t conta[4][2] = {{0}};
    for (int64_t n = cap; n >= 1000; --n) {
        int64_t k = pos[n];
        if (!k) continue;
        if (n <= N) {
            int64_t d = k - 2*n;
            int64_t r = radice(2*n);
            int64_t fase = n - (r*r)/2;
            int64_t resto = ((r+1)*(r+1))/2 - n;
            int64_t larghezza = fase > resto ? fase : resto;
            int casi[] = {
                llabs(scarto_quadrato(n)) <= 4,
                llabs(scarto_quadrato(2*n)) <= 8,
                k > primo_maggiore,
                k > primo_maggiore
            };
            for (int i = 0; i < 4; ++i) {
                int j = casi[i];
                if (i == 2 && d < 0) continue;
                if (i == 3 && d >= 0) continue;
                record(&per_tipo[i][j], n, k);
                ++conta[i][j];
            }
            for (int i = 0; i < 4; ++i) {
                if (n >= soglie[i]) record(&per_soglia[i][d < 0], n, k);
            }
            int64_t e = llabs(d) - r;
            if (e > massimo_offset) {
                massimo_offset = e;
                offset = (Record){n,k};
            }
            e = llabs(d) - larghezza;
            if (e > massimo_offset_fase) {
                massimo_offset_fase = e;
                offset_fase = (Record){n,k};
            }
        }
        if (k < primo_maggiore) primo_maggiore = k;
    }

    printf("struttura dominio n=1000..%" PRId64 "\n", N);
    printf("max |d|-floor(sqrt(2n))=%" PRId64 "\n", massimo_offset);
    mostra("testimone offset", offset);
    printf("max |d|-max(fase,resto)=%" PRId64 "\n", massimo_offset_fase);
    mostra("testimone offset fase", offset_fase);
    const char *nomi[] = {
        "|n - quadrato piu vicino| <= 4",
        "|2n - quadrato piu vicino| <= 8",
        "buco all'arrivo con d >= 0",
        "buco all'arrivo con d < 0"
    };
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 2; ++j) {
            Record caso = per_tipo[i][j];
            printf("%s vale=%d conta=%" PRId64 "\n", nomi[i], j, conta[i][j]);
            mostra("massimo", caso);
            if (caso.n) {
                printf("scarto n=%" PRId64 " scarto 2n=%" PRId64 "\n",
                       scarto_quadrato(caso.n), scarto_quadrato(2*caso.n));
            }
        }
    }
    for (int i = 0; i < 4 && soglie[i] <= N; ++i) {
        printf("massimi per n >= %" PRId64 "\n", soglie[i]);
        mostra("d >= 0", per_soglia[i][0]);
        mostra("d < 0", per_soglia[i][1]);
        printf("scarto n=%" PRId64 "/%" PRId64 " scarto 2n=%" PRId64 "/%" PRId64 "\n",
               scarto_quadrato(per_soglia[i][0].n), scarto_quadrato(per_soglia[i][1].n),
               scarto_quadrato(2*per_soglia[i][0].n), scarto_quadrato(2*per_soglia[i][1].n));
    }
}

typedef struct { int64_t k, x, m, M; } Stato;

typedef struct {
    Stato prima, peggiore;
    int64_t radice, scarto_massimo, radice_peggiore;
    int64_t istogramma[33];
} Centri;

static inline int64_t max(int64_t a, int64_t b) { return a > b ? a : b; }
static inline int64_t min(int64_t a, int64_t b) { return a < b ? a : b; }

static void osserva(Centri *c, Stato ora) {
    int64_t h = c->radice*c->radice/2;
    while (ora.m + ora.M >= 2*h) {
        int64_t wp = max(h-c->prima.m, c->prima.M-h);
        int64_t w = max(h-ora.m, ora.M-h);
        Stato migliore = w < wp ? ora : c->prima;
        w = min(w, wp);
        if (w > c->scarto_massimo) {
            c->peggiore = migliore;
            c->scarto_massimo = w;
            c->radice_peggiore = c->radice;
        }
        ++c->istogramma[min(w, 32)];
        ++c->radice;
        h = c->radice*c->radice/2;
    }
    c->prima = ora;
}

static void mostra_centri(const char *tipo, const Centri *c) {
    printf("%s r=2..%" PRId64 " scarto massimo=%" PRId64
           " a r=%" PRId64 " k=%" PRId64 " a(k)=%" PRId64
           " m=%" PRId64 " M=%" PRId64 "\n",
           tipo, c->radice-1, c->scarto_massimo, c->radice_peggiore,
           c->peggiore.k, c->peggiore.x, c->peggiore.m, c->peggiore.M);
    for (int i = 0; i <= 32; ++i) {
        if (c->istogramma[i]) printf("  scarto %d: %" PRId64 "\n", i, c->istogramma[i]);
    }
}

int main(int argc, char **argv) {
    int analisi = argc == 3 && !strcmp(argv[2], "--struttura");
    int gusci = argc == 3 && !strcmp(argv[2], "--gusci");
    if (argc != 2 && argc != 4 && !analisi && !gusci) {
        fprintf(stderr, "uso: %s ultimo_n [--struttura | --gusci | primo_k ultimo_k]\n", argv[0]);
        return 2;
    }
    int64_t N = strtoll(argv[1], NULL, 10);
    if (N < 10 || N > 300000000 || (analisi && N < 1000)) return 2;
    int64_t first = argc == 4 ? strtoll(argv[2], NULL, 10) : 1;
    int64_t last = argc == 4 ? strtoll(argv[3], NULL, 10) : 0;
    int64_t cap = N + 4*radice(N) + 64;
    uint32_t *pos = calloc((size_t)cap + 1, sizeof(*pos));
    uint32_t *neg = calloc((size_t)cap + 1, sizeof(*neg));
    if (!pos || !neg) { perror("calloc"); return 2; }
    int64_t p = 1, q = 1, x = 0, k = 0, deadline_n = 10;
    int64_t maxp = 0, maxq = 0;
    Centri centri = {.radice = 2, .scarto_massimo = -1};
    Centri centri_pieni = centri;
    Stato tardivo = {0,0,0,0}, precoce = {0,0,0,0};
    int64_t scarto_tardivo = INT64_MIN, scarto_precoce = INT64_MIN;
    if (first <= 0 && last >= 0) printf("a 0 0 1 1 0 0\n");
    while (p <= N || k < last) {
        int64_t min_libero = min(p,q);
        ++k;
        int64_t pp = lato(x, p, cap, pos);
        int64_t qq = lato(-x, q, cap, neg);
        if (pp > cap && qq > cap) {
            fprintf(stderr, "a(%" PRId64 ") supera la capacità %" PRId64 "\n", k, cap);
            return 2;
        }
        if (pp <= qq) {
            x = pp;
            pos[pp] = (uint32_t)k;
            if (pp > maxp) maxp = pp;
            while (p <= cap && pos[p]) ++p;
            int64_t d = k - 2*pp;
            if ((pp >= 10 && d*d >= 4*pp) ||
                (pp >= 1000 && (__int128)10000*d*d >= 25281*pp)) {
                mostra("VIOLAZIONE", (Record){pp,k});
                return 1;
            }
        } else {
            x = -qq;
            neg[qq] = (uint32_t)k;
            if (qq > maxq) maxq = qq;
            while (q <= cap && neg[q]) ++q;
        }
        if (gusci) {
            Stato ora = {k, x, min(p,q)-1, max(maxp,maxq)};
            osserva(&centri, ora);
            if (maxp + maxq == k) osserva(&centri_pieni, ora);
            int64_t r = radice(k);
            int64_t t = k - 2*min_libero - r;
            int64_t e = 2*ora.M - k - r;
            if (t > scarto_tardivo) {
                scarto_tardivo = t;
                tardivo = (Stato){k,x,min_libero-1,ora.M};
            }
            if (e > scarto_precoce) {
                scarto_precoce = e;
                precoce = ora;
            }
        }
        if (first <= k && k <= last) {
            printf("a %" PRId64 " %" PRId64 " %" PRId64 " %" PRId64 " %" PRId64 " %" PRId64 "\n",
                   k, x, p, q, maxp, maxq);
        }
        while (deadline_n <= N) {
            int64_t n = deadline_n;
            int64_t h = n < 1000 ? radice(4*n - 1) : radice((25281*n - 1)/10000);
            if (k < 2*n + h) break;
            if (!pos[n]) {
                printf("ASSENTE n=%" PRId64 " ultimo_indice=%" PRId64 "\n", n, k);
                return 1;
            }
            ++deadline_n;
        }
    }
    printf("copertura n=1..%" PRId64 " ultimo_k=%" PRId64
           " minimo_positivo_libero=%" PRId64 " minimo_modulo_negativo_libero=%" PRId64 "\n", N,k,p,q);
    Record globale = {0,0}, forte = {0,0};
    Record alto = {0,0}, basso = {0,0};
    int64_t limite = 100;
    for (int64_t n = 10; n <= N; ++n) {
        int64_t indice = pos[n];
        record(&globale, n, indice);
        if (n >= 1000) record(&forte, n, indice);
        if (indice >= 2*n) record(&alto, n, indice);
        else record(&basso, n, indice);
        if (n == limite || n == N) {
            printf("limite %" PRId64 "\n", n);
            mostra("massimo n>=10", globale);
            mostra("massimo n>=1000", forte);
            mostra("blocco d>=0", alto);
            mostra("blocco d<0", basso);
            alto = basso = (Record){0,0};
            limite *= 10;
        }
    }
    if (analisi) struttura(N, cap, pos);
    if (gusci) {
        mostra_centri("centri", &centri);
        mostra_centri("solo prefissi pieni", &centri_pieni);
        printf("max k-2(m_precedente+1)-floor(sqrt(k))=%" PRId64 " a k=%" PRId64
               " a(k)=%" PRId64 " m_precedente=%" PRId64 "\n",
               scarto_tardivo, tardivo.k, tardivo.x, tardivo.m);
        printf("max 2M-k-floor(sqrt(k))=%" PRId64 " a k=%" PRId64
               " a(k)=%" PRId64 " M=%" PRId64 "\n",
               scarto_precoce, precoce.k, precoce.x, precoce.M);
    }
    free(pos);
    free(neg);
}
