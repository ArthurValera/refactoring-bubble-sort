#include "bubble.h"

void bubble_v5(int v[], int n) {
    for (int lim = n - 1; lim > 0; lim--) {
        int trocou = 0;
        int atual = v[0];
        for (int j = 0; j < lim; j++) {
            int prox = v[j + 1];
            if (atual > prox) {
                v[j] = prox;
                trocou = 1;
            } else {
                v[j] = atual;
                atual = prox;
            }
        }
        v[lim] = atual;
        if (trocou == 0) {
            break;
        }
    }
}

u64 bubble_v5_conta(int v[], int n) {
    u64 p = 0;
    int lim, j;
    for (p += 2, lim = n - 1; p += 1, lim > 0; p += 1, lim--) {  /* n - 1, lim = | lim > | lim-- */
        int trocou = 0;              p += 1; /* trocou = */
        int atual = v[0];            p += 2; /* atual =, v[0] */
        for (p += 1, j = 0; p += 1, j < lim; p += 1, j++) {      /* j = | j < | j++ */
            int prox = v[j + 1];     p += 3; /* prox =, j + 1, v[j + 1] */
            p += 1;                          /* atual > prox */
            if (atual > prox) {
                v[j] = prox;         p += 2; /* v[j], = */
                trocou = 1;          p += 1; /* trocou = */
            } else {
                v[j] = atual;        p += 2; /* v[j], = */
                atual = prox;        p += 1; /* atual = */
            }
        }
        v[lim] = atual;              p += 2; /* v[lim], = */
        p += 1;                              /* trocou == 0 */
        if (trocou == 0) {
            break;
        }
    }
    return p;
}