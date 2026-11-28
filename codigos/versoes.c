#include "bubble.h"

static u64 f_v0(long long n) { return (u64)((23 * n * n - 13 * n + 4) / 2); }
static u64 f_v1(long long n) { return (u64)((17 * n * n - 5 * n + 4) / 2); }

/* Melhor caso (vetor ja ordenado): nenhum if entra, cai o custo da troca (9). */
static u64 m_v0(long long n) { return (u64)(7 * n * n - 2 * n + 2); }
static u64 m_v1(long long n) { return (u64)(4 * n * n + 2 * n + 2); }

const Versao VERSOES[] = {
    { "v0", bubble_v0, bubble_v0_conta, f_v0, m_v0 },
    { "v1", bubble_v1, bubble_v1_conta, f_v1, m_v1 },
    /* { "v2", bubble_v2, bubble_v2_conta, f_v2, m_v2 }, */
};

const int NUM_VERSOES = sizeof(VERSOES) / sizeof(VERSOES[0]);
