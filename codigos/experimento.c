#define _POSIX_C_SOURCE 199309L   /* clock_gettime/CLOCK_MONOTONIC com -std=c11 no Linux */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "bubble.h"

#define REPETICOES 5

static const int TAMANHOS[] = { 1000, 2500, 5000, 7500, 10000, 12500, 15000, 20000 };
static const int NUM_TAMANHOS = sizeof(TAMANHOS) / sizeof(TAMANHOS[0]);

static double agora_ms(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec * 1000.0 + t.tv_nsec / 1e6;
}

static int compara_double(const void *a, const void *b) {
    double x = *(const double *)a, y = *(const double *)b;
    return (x > y) - (x < y);
}

int main(int argc, char *argv[]) {
    int n_max = (argc > 1) ? atoi(argv[1]) : 1 << 30;
    long long soma_controle = 0;   /* usa o resultado: impede o -O2 de apagar o calculo */

    printf("versao;n;mediana_ms;primitivas;f(n);bate;ns_por_primitiva\n");

    for (int k = 0; k < NUM_VERSOES; k++) {
        for (int t = 0; t < NUM_TAMANHOS; t++) {
            int n = TAMANHOS[t];
            if (n > n_max) break;

            int *original = malloc(n * sizeof(int));
            int *copia = malloc(n * sizeof(int));
            for (int i = 0; i < n; i++) original[i] = n - i;    /* pior caso */

            double tempos[REPETICOES];
            for (int r = 0; r < REPETICOES; r++) {
                memcpy(copia, original, n * sizeof(int));       /* fora do cronometro */
                double ini = agora_ms();
                VERSOES[k].ordena(copia, n);
                tempos[r] = agora_ms() - ini;
                soma_controle += copia[0] + copia[n - 1];
            }
            qsort(tempos, REPETICOES, sizeof(double), compara_double);
            double mediana = tempos[REPETICOES / 2];

            memcpy(copia, original, n * sizeof(int));
            u64 prim = VERSOES[k].conta(copia, n);
            u64 f = VERSOES[k].f(n);

            printf("%s;%d;%.3f;%llu;%llu;%s;%.4f\n",
                   VERSOES[k].nome, n, mediana, prim, f,
                   prim == f ? "sim" : "NAO",
                   mediana * 1e6 / (double)f);
            fflush(stdout);

            free(original);
            free(copia);
        }
    }

    fprintf(stderr, "controle: %lld\n", soma_controle);
    return 0;
}
