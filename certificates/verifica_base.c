#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { CAP = 505000, K = 1000001 };
static unsigned char visite[2*CAP+1];
static unsigned char quadrati[2*CAP+1];

int main(void) {
    for (int j = 1; j*j <= 2*CAP; ++j) quadrati[j*j] = 1;
    visite[CAP] = 1;
    int x = 0, m = 1, p = 1, q = 1, P = 0, Q = 0;
    for (int k = 0; k <= K; ++k) {
        int indice, y, ep, eq, eP, eQ;
        if (scanf(" a %d %d %d %d %d %d", &indice, &y, &ep, &eq, &eP, &eQ) != 6) {
            fprintf(stderr, "riga mancante a k=%d\n", k);
            return 2;
        }
        if (k) {
            int nuovo = 0;
            for (int t = m; t <= CAP; ++t) {
                if (!visite[CAP+t] && quadrati[abs(x-t)]) {
                    nuovo = t;
                    break;
                }
                if (!visite[CAP-t] && quadrati[abs(x+t)]) {
                    nuovo = -t;
                    break;
                }
            }
            if (!nuovo) return 2;
            x = nuovo;
            visite[CAP+x] = 1;
            if (x > P) P = x;
            if (-x > Q) Q = -x;
            int64_t d = (int64_t)k - 2 * (int64_t)x;
            if ((x >= 10 && d*d >= 4 * (int64_t)x) ||
                (x >= 1000 && 10000*d*d >= 25281 * (int64_t)x)) {
                fprintf(stderr, "violazione a k=%d, n=%d\n", k, x);
                return 1;
            }
            while (p <= CAP && visite[CAP+p]) ++p;
            while (q <= CAP && visite[CAP-q]) ++q;
            m = p < q ? p : q;
        }
        if (indice != k || x != y || p != ep || q != eq || P != eP || Q != eQ) {
            fprintf(stderr, "stati discordanti a k=%d\n", k);
            return 1;
        }
    }
    if (x != -500001 || p != 500001 || q != 500002 || P != 500000 || Q != 500001) {
        fprintf(stderr, "stato base inatteso\n");
        return 1;
    }
    printf("Accordo indipendente su 0..%d. Base piena [-%d,%d], termine %d.\n", K, Q, P, x);
    puts("Entrambe le soglie verificate in interi su tutti i positivi richiesti fino a 500000.");
    return 0;
}
