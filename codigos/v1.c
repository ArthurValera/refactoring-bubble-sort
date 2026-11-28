#include "bubble.h"

void bubble_v1(int v[], int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n - 1 - i; j++) {
            if (v[j] > v[j + 1]) {
                int aux = v[j];
                v[j] = v[j + 1];
                v[j + 1] = aux;
            }
        }
    }
}

u64 bubble_v1_conta(int v[], int n) {
    u64 p = 0;
    int i, j;
    for (p += 1, i = 0; p += 1, i < n; p += 1, i++) {                /* i = | i < | i++ */
        for (p += 1, j = 0; p += 3, j < n - 1 - i; p += 1, j++) {    /* j = | n - 1, - i, j < | j++ */
            p += 4;                          /* v[j], j + 1, v[j + 1], > */
            if (v[j] > v[j + 1]) {
                int aux = v[j];      p += 2; /* aux =, v[j] */
                v[j] = v[j + 1];     p += 4; /* v[j], =, j + 1, v[j + 1] */
                v[j + 1] = aux;      p += 3; /* j + 1, v[j + 1], = */
            }
        }
    }
    return p;
}