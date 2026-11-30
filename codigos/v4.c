#include "bubble.h"

void bubble_v4(int v[], int n) {
    for (int lim = n - 1; lim > 0; lim--) {
        for (int j = 0; j < lim; j++) {
            int a = v[j];
            int b = v[j + 1];
            if (a > b) {
                v[j] = b;
                v[j + 1] = a;
            }
        }
    }
}

u64 bubble_v4_conta(int v[], int n) {
    u64 p = 0;
    int lim, j;
    for (p += 2, lim = n - 1; p += 1, lim > 0; p += 1, lim--) {  /* n - 1, lim = | lim > | lim-- */
        for (p += 1, j = 0; p += 1, j < lim; p += 1, j++) {      /* j = | j < | j++ */
            int a = v[j];            p += 2; /* a =, v[j] */
            int b = v[j + 1];        p += 3; /* b =, j + 1, v[j + 1] */
            p += 1;                          /* a > b */
            if (a > b) {
                v[j] = b;            p += 2; /* v[j], = */
                v[j + 1] = a;        p += 3; /* j + 1, v[j + 1], = */
            }
        }
    }
    return p;
}