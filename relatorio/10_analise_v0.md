# Etapa 1 · Análise da versão 0

```c
void bubble(int v[], int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n - 1; j++) {
            if (v[j] > v[j + 1]) {
                int aux = v[j];
                v[j] = v[j + 1];
                v[j + 1] = aux;
            }
        }
    }
}
```

Pior caso: vetor em ordem decrescente. Pela regra da disciplina, o `if` entra sempre.

Laço interno: j vai de 0 a n − 2, então o corpo roda n − 1 vezes por passada e o teste
`j < n - 1` roda n vezes por passada. Com n passadas: o teste roda n · n = n² vezes e o
corpo roda n(n − 1) = n² − n vezes.

## Primitivas

```
c1-  i =          (1)
c2-  i <          (n + 1)
c3-  i++          (n)
c4-  j =          (n)
c5-  n - 1        (n²)
c6-  j <          (n²)
c7-  j++          (n² − n)
c8-  v[j]         (n² − n)
c9-  j + 1        (n² − n)
c10- v[j + 1]     (n² − n)
c11- >            (n² − n)
c12- aux =        (n² − n)
c13- v[j]         (n² − n)
c14- v[j]         (n² − n)
c15- =            (n² − n)
c16- j + 1        (n² − n)
c17- v[j + 1]     (n² − n)
c18- j + 1        (n² − n)
c19- v[j + 1]     (n² − n)
c20- =            (n² − n)
```

(c8–c11: comparação do if; c12–c13: `aux = v[j]`; c14–c17: `v[j] = v[j + 1]`;
c18–c20: `v[j + 1] = aux`.)

- Constantes: c1 + o +1 de c2 = 2
- Termos em n: c2, c3, c4 = 3n; menos n de cada um dos 14 termos c7–c20 = −14n → −11n
- Termos em n²: c5, c6 = 2n²; c7–c20 = 14n² → 16n²

**f(n) = 16n² − 11n + 2**

Conferência: f(1) = 7 (`i =`, `i <` 2×, `i++`, `j =`, `n - 1`, `j <`).

## Observação: o que acontece de verdade no vetor decrescente

A regra "todo if entra" é um limite de cima. Nenhuma entrada consegue isso na v0: depois
da 1ª passada o maior elemento já está no fim, e as comparações com ele não trocam mais.

Cada troca de vizinhos desfaz exatamente uma inversão. O vetor decrescente tem
n(n − 1)/2 inversões, então a v0 faz n(n − 1)/2 trocas (e não n² − n). As trocas que não
acontecem custam 9 · (n² − n)/2 a menos:

- **Vetor decrescente (exato):** 16n² − 11n + 2 − 4,5n² + 4,5n = **(23n² − 13n + 4)/2**
- **Melhor caso, vetor já ordenado (nenhuma troca):** 16n² − 11n + 2 − 9(n² − n) = **7n² − 2n + 2**

Os dois são Θ(n²): na v0 o melhor caso tem a mesma classe do pior. O contador de
primitivas do código (`bubble_v0_conta`) bate exatamente com essas duas fórmulas.

## Prova de Θ

c₁ = 15 | c₂ = 16 | g(n) = n² | n = 1, 5, 10, 11, 12, 20, 100, 1000

| n | c₁·g(n) | f(n) | c₂·g(n) | Sanduíche |
|---|---|---|---|---|
| 1 | 15 | 7 | 16 | ✗ (baixo) |
| 5 | 375 | 347 | 400 | ✗ (baixo) |
| 10 | 1.500 | 1.492 | 1.600 | ✗ (baixo) |
| 11 | 1.815 | 1.817 | 1.936 | ✓ |
| 12 | 2.160 | 2.174 | 2.304 | ✓ |
| 20 | 6.000 | 6.182 | 6.400 | ✓ |
| 100 | 150.000 | 158.902 | 160.000 | ✓ |
| 1000 | 15.000.000 | 15.989.002 | 16.000.000 | ✓ |

Conclusão: fecha com **n₀ = 11**.

- Lado de cima: 16n² − 11n + 2 ≤ 16n² ⇔ 11n ≥ 2 ⇔ n ≥ 0,18 (vale para todo n ≥ 1).
- Lado de baixo: 16n² − 11n + 2 ≥ 15n² ⇔ n² − 11n + 2 ≥ 0 ⇔ n ≥ (11 + √113)/2 ≈ 10,82.

Aqui c₂ = a funciona porque o termo que sobra (−11n + 2) é negativo.
Logo **f(n) = Θ(n²)**.

![Prova de Θ da v0](../graficos%20e%20analises/theta_v0.png)

*À esquerda, as três curvas para n pequeno: f(n) fica abaixo de 15n² até n = 10 e entra no
sanduíche em n₀ = 11. À direita, as mesmas curvas divididas por n²: c₁ e c₂ viram retas e
f(n)/n² sobe até 16 sem passar dela (em n = 1.000 vale 15,989).*
