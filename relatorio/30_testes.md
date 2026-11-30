# Etapa 3 · Testes de correção

O programa `codigos/teste.c` roda todas as versões cadastradas em `codigos/versoes.c` e
termina com `TUDO OK` (código de saída 0) só se todas passarem. Ele faz duas verificações.

## 1. Equivalência com a v0

Para cada entrada, o teste ordena uma cópia com a v0 (a referência), confere que o
resultado da v0 está mesmo em ordem crescente e depois compara elemento por elemento
(`memcmp`) a saída de cada versão com a da v0. Isso é feito tanto para a função limpa
(`bubble_vX`) quanto para a função com contador (`bubble_vX_conta`), para garantir que o
contador não mudou o comportamento.

**Casos de borda (307 entradas):**

| caso | tamanhos |
|---|---|
| vetor vazio | n = 0 |
| 1 elemento (positivo e negativo) | n = 1 |
| 2 elementos: ordenados, invertidos, iguais | n = 2 |
| todos iguais | n = 1 a 50 |
| já ordenado | n = 1 a 50 |
| ordem inversa | n = 1 a 50 |
| negativos decrescentes (0, −1, −2, …) | n = 1 a 50 |
| negativos alternados (0, −1, 2, −3, …) | n = 1 a 50 |
| muitos repetidos (só −1, 0 e 1) | n = 1 a 50 |
| extremos: `INT_MAX`, `INT_MIN`, 0, −1, 1 (com repetição) | n = 7 |

**Aleatórios (2.000 entradas):** tamanho sorteado entre 0 e 300. Metade com valores em
[−20, 20], para forçar muitos repetidos, e metade em [−1.000.000, 1.000.000]. A semente é
fixa (`srand(12345)`), então o teste é reproduzível.

No total são **2.307 entradas**, acima das 1.000 pedidas.

## 2. Contador de primitivas × f(n)

Para cada versão e para todo n de 0 a 300, o teste roda a função com contador:

- no **vetor decrescente** e compara com a f(n) do pior caso;
- no **vetor já ordenado** e compara com a fórmula do melhor caso.

Qualquer diferença aparece como `FALHA contador`. Foi esse teste que mostrou os casos de
borda das fórmulas fechadas — como `n = 0` da v3 em diante (onde o laço externo não entra
e o custo é 3) e `n ≤ 1` no melhor caso da v5 e da v6.

## Resultado

```
$ ./teste
equivalencia: 2307 entradas testadas em 7 versoes
contador v0: OK (n de 0 a 300, decrescente e ordenado)
contador v1: OK (n de 0 a 300, decrescente e ordenado)
contador v2: OK (n de 0 a 300, decrescente e ordenado)
contador v3: OK (n de 0 a 300, decrescente e ordenado)
contador v4: OK (n de 0 a 300, decrescente e ordenado)
contador v5: OK (n de 0 a 300, decrescente e ordenado)
contador v6: OK (n de 0 a 300, decrescente e ordenado)
TUDO OK
```

Todas as 7 versões dão a mesma saída da v0 em todas as 2.307 entradas, e o contador de
cada versão bate exatamente com as fórmulas de pior e melhor caso para todo n de 0 a 300.