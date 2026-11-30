#include "bubble.h"

void bubble_v6(int v[], int n) {
    int lim = n - 1;
    while (lim > 0) {
        int ultima = 0;
        int atual = v[0];
        for (int j = 0; j < lim; j++) {
            int prox = v[j + 1];
            if (atual > prox) {
                v[j] = prox;
                ultima = j;
            } else {
                v[j] = atual;
                atual = prox;
            }
        }
        v[lim] = atual;
        lim = ultima;
    }
}

u64 bubble_v6_conta(int v[], int n) {
    u64 p = 0;
    int lim = n - 1;                 p += 2; /* n - 1, lim = */
    while (p += 1, lim > 0) {                /* lim > */
        int ultima = 0;              p += 1; /* ultima = */
        int atual = v[0];            p += 2; /* atual =, v[0] */
        int j;
        for (p += 1, j = 0; p += 1, j < lim; p += 1, j++) {      /* j = | j < | j++ */
            int prox = v[j + 1];     p += 3; /* prox =, j + 1, v[j + 1] */
            p += 1;                          /* atual > prox */
            if (atual > prox) {
                v[j] = prox;         p += 2; /* v[j], = */
                ultima = j;          p += 1; /* ultima = */
            } else {
                v[j] = atual;        p += 2; /* v[j], = */
                atual = prox;        p += 1; /* atual = */
            }
        }
        v[lim] = atual;              p += 2; /* v[lim], = */
        lim = ultima;                p += 1; /* lim = */
    }
    return p;
}