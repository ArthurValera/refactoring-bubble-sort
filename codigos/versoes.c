#include "bubble.h"

static u64 f_v0(long long n) { return (u64)((23 * n * n - 13 * n + 4) / 2); }
static u64 f_v1(long long n) { return (u64)((17 * n * n - 5 * n + 4) / 2); }
static u64 f_v2(long long n) { return (u64)((15 * n * n - n + 4) / 2); }
/* v3 em diante: formula vale para n >= 1; com n = 0 so roda "lim = n - 1" e um teste (3). */
static u64 f_v3(long long n) { return n == 0 ? 3 : (u64)((15 * n * n - 7 * n - 2) / 2); }
static u64 f_v4(long long n) { return n == 0 ? 3 : (u64)((13 * n * n - 5 * n - 2) / 2); }
static u64 f_v5(long long n) { return n == 0 ? 3 : (u64)((9 * n * n + 11 * n - 14) / 2); }
static u64 f_v6(long long n) { return n == 0 ? 3 : (u64)((9 * n * n + 9 * n - 12) / 2); }

/* Melhor caso (vetor ja ordenado). */
static u64 m_v0(long long n) { return (u64)(7 * n * n - 2 * n + 2); }
static u64 m_v1(long long n) { return (u64)(4 * n * n + 2 * n + 2); }
static u64 m_v2(long long n) { return (u64)(3 * n * n + 4 * n + 2); }
static u64 m_v3(long long n) { return n == 0 ? 3 : (u64)(3 * n * n + n - 1); }
static u64 m_v4(long long n) { return n == 0 ? 3 : (u64)(4 * n * n - 1); }
static u64 m_v5(long long n) { return n <= 1 ? 3 : (u64)(9 * n + 2); }
static u64 m_v6(long long n) { return n <= 1 ? 3 : (u64)(9 * n + 3); }

const Versao VERSOES[] = {
    { "v0", bubble_v0, bubble_v0_conta, f_v0, m_v0 },
    { "v1", bubble_v1, bubble_v1_conta, f_v1, m_v1 },
    { "v2", bubble_v2, bubble_v2_conta, f_v2, m_v2 },
    { "v3", bubble_v3, bubble_v3_conta, f_v3, m_v3 },
    { "v4", bubble_v4, bubble_v4_conta, f_v4, m_v4 },
    { "v5", bubble_v5, bubble_v5_conta, f_v5, m_v5 },
    { "v6", bubble_v6, bubble_v6_conta, f_v6, m_v6 },
};

const int NUM_VERSOES = sizeof(VERSOES) / sizeof(VERSOES[0]);