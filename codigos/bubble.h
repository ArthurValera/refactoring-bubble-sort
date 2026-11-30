#ifndef BUBBLE_H
#define BUBBLE_H

//isso eu deixei com o claudinho

/*
 * Cada versao tem duas funcoes:
 *   bubble_vX(v, n)        -> versao "limpa", usada para medir o tempo
 *   bubble_vX_conta(v, n)  -> mesma logica + contador de primitivas
 *                             (devolve quantas primitivas foram executadas)
 */

typedef unsigned long long u64;

void bubble_v0(int v[], int n);
u64  bubble_v0_conta(int v[], int n);

void bubble_v1(int v[], int n);
u64  bubble_v1_conta(int v[], int n);

void bubble_v2(int v[], int n);
u64  bubble_v2_conta(int v[], int n);

void bubble_v3(int v[], int n);
u64  bubble_v3_conta(int v[], int n);

void bubble_v4(int v[], int n);
u64  bubble_v4_conta(int v[], int n);

void bubble_v5(int v[], int n);
u64  bubble_v5_conta(int v[], int n);

void bubble_v6(int v[], int n);
u64  bubble_v6_conta(int v[], int n);

/* Tabela de versoes usada pelo teste e pelo experimento.
 * Para adicionar a v2, v3...: declarar as funcoes acima e
 * acrescentar uma linha em versoes.c. */
typedef struct {
    const char *nome;
    void (*ordena)(int v[], int n);
    u64  (*conta)(int v[], int n);
    u64  (*f)(long long n);        /* primitivas com vetor decrescente (pior caso) */
    u64  (*f_melhor)(long long n); /* primitivas com vetor ja ordenado (melhor caso) */
} Versao;

extern const Versao VERSOES[];
extern const int NUM_VERSOES;

#endif