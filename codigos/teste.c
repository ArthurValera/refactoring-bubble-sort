/*
 * Teste de equivalencia (Etapa 3) + conferencia do contador (Etapa 4).
 *
 * 1) Casos de borda e 1.000+ vetores aleatorios: toda versao (e sua
 *    variante com contador) tem que deixar o vetor igual ao da v0.
 * 2) Contador de primitivas: com vetor decrescente tem que bater com f(n);
 *    com vetor ja ordenado, com a formula do melhor caso.
 *
 * Saida: 0 se tudo passou, 1 se algo falhou.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#include "bubble.h"

#define MAX_N 300
#define NUM_ALEATORIOS 2000

static int falhas = 0;
static int casos = 0;

static void imprime(const int v[], int n) {
    printf("[");
    for (int i = 0; i < n && i < 20; i++) printf("%s%d", i ? ", " : "", v[i]);
    if (n > 20) printf(", ...");
    printf("]");
}

/* Roda todas as versoes sobre 'entrada' e compara com a saida da v0. */
static void testa(const char *nome, const int entrada[], int n) {
    int ref[MAX_N], w[MAX_N];
    casos++;

    memcpy(ref, entrada, n * sizeof(int));
    VERSOES[0].ordena(ref, n);

    for (int i = 0; i + 1 < n; i++) {
        if (ref[i] > ref[i + 1]) {
            printf("FALHA [%s] v0 nao ordenou: ", nome);
            imprime(entrada, n); printf("\n");
            falhas++;
            return;
        }
    }

    for (int k = 0; k < NUM_VERSOES; k++) {
        memcpy(w, entrada, n * sizeof(int));
        VERSOES[k].ordena(w, n);
        if (memcmp(w, ref, n * sizeof(int)) != 0) {
            printf("FALHA [%s] %s difere da v0 (n=%d): ", nome, VERSOES[k].nome, n);
            imprime(entrada, n); printf("\n");
            falhas++;
        }

        memcpy(w, entrada, n * sizeof(int));
        VERSOES[k].conta(w, n);
        if (memcmp(w, ref, n * sizeof(int)) != 0) {
            printf("FALHA [%s] %s_conta difere da v0 (n=%d)\n", nome, VERSOES[k].nome, n);
            falhas++;
        }
    }
}

static int aleatorio(int lo, int hi) {           /* inteiro em [lo, hi] */
    return lo + (int)(((unsigned)rand() * (RAND_MAX + 1u) + (unsigned)rand())
                      % (unsigned)(hi - lo + 1));
}

static void casos_de_borda(void) {
    int v[MAX_N] = { 0 };

    testa("vazio", v, 0);

    v[0] = 42;                testa("1 elemento", v, 1);
    v[0] = -7;                testa("1 elemento negativo", v, 1);
    v[0] = 1; v[1] = 2;       testa("2 ordenados", v, 2);
    v[0] = 2; v[1] = 1;       testa("2 invertidos", v, 2);
    v[0] = 5; v[1] = 5;       testa("2 iguais", v, 2);

    for (int n = 1; n <= 50; n++) {
        for (int i = 0; i < n; i++) v[i] = 7;
        testa("todos iguais", v, n);
        for (int i = 0; i < n; i++) v[i] = i;
        testa("ja ordenado", v, n);
        for (int i = 0; i < n; i++) v[i] = n - i;
        testa("ordem inversa", v, n);
        for (int i = 0; i < n; i++) v[i] = -i;
        testa("negativos decrescentes", v, n);
        for (int i = 0; i < n; i++) v[i] = (i % 2) ? -i : i;
        testa("negativos alternados", v, n);
        for (int i = 0; i < n; i++) v[i] = (i % 3) - 1;
        testa("muitos repetidos", v, n);
    }

    int extremos[] = { INT_MAX, INT_MIN, 0, -1, 1, INT_MAX, INT_MIN };
    testa("INT_MIN/INT_MAX", extremos, 7);
}

static void casos_aleatorios(void) {
    int v[MAX_N];
    for (int t = 0; t < NUM_ALEATORIOS; t++) {
        int n = aleatorio(0, MAX_N);
        /* metade com faixa pequena (forca repetidos), metade com faixa grande */
        int faixa = (t % 2) ? 20 : 1000000;
        for (int i = 0; i < n; i++) v[i] = aleatorio(-faixa, faixa);
        testa("aleatorio", v, n);
    }
}

static void confere_contador(void) {
    int v[MAX_N];
    for (int k = 0; k < NUM_VERSOES; k++) {
        int ok = 1;
        for (int n = 0; n <= MAX_N; n++) {
            u64 c, esperado;

            for (int i = 0; i < n; i++) v[i] = n - i;           /* decrescente */
            c = VERSOES[k].conta(v, n);
            esperado = VERSOES[k].f(n);
            if (c != esperado) {
                printf("FALHA contador %s, decrescente, n=%d: contou %llu, f(n)=%llu\n",
                       VERSOES[k].nome, n, c, esperado);
                falhas++; ok = 0;
            }

            for (int i = 0; i < n; i++) v[i] = i;               /* ja ordenado */
            c = VERSOES[k].conta(v, n);
            esperado = VERSOES[k].f_melhor(n);
            if (c != esperado) {
                printf("FALHA contador %s, ordenado, n=%d: contou %llu, esperado %llu\n",
                       VERSOES[k].nome, n, c, esperado);
                falhas++; ok = 0;
            }
        }
        printf("contador %s: %s (n de 0 a %d, decrescente e ordenado)\n",
               VERSOES[k].nome, ok ? "OK" : "FALHOU", MAX_N);
    }
}

int main(void) {
    srand(12345);   /* semente fixa: o teste e reproduzivel */

    casos_de_borda();
    casos_aleatorios();
    printf("equivalencia: %d entradas testadas em %d versoes\n", casos, NUM_VERSOES);

    confere_contador();

    if (falhas == 0) {
        printf("TUDO OK\n");
        return 0;
    }
    printf("%d FALHA(S)\n", falhas);
    return 1;
}
