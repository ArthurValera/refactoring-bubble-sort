# Bubble Sort: análise e refatoração

Projeto de Complexidade de Algoritmos (Tema 1). Linguagem: C.

## Arquivos

| arquivo | o que é |
|---|---|
| `codigos/bubble.h` | protótipos e a tabela de versões (`Versao`) |
| `codigos/v0.c`, `codigos/v1.c` | cada versão: `bubble_vX` (para medir tempo) e `bubble_vX_conta` (com contador de primitivas) |
| `codigos/versoes.c` | lista das versões + f(n) do pior caso (decrescente) e do melhor caso (ordenado) de cada uma |
| `codigos/teste.c` | teste de equivalência com a v0 + conferência do contador |
| `codigos/experimento.c` | medição de tempo (8 tamanhos, 5 repetições, mediana), saída em CSV |
| `codigos/analise_v0_v1.pdf` | contagem de primitivas, f(n), prova de Θ da v0 e da v1 |
| `graficos e analises/` | `resultados.csv` (saída do experimento), `graficos.py` e os PNGs gerados |

## Como compilar e rodar

Precisa do `gcc` (no Windows: MinGW-w64, que traz `mingw32-make`). Rodar tudo da pasta raiz.

```
mingw32-make          # (ou "make" no Linux/macOS) gera teste.exe e experimento.exe
.\teste.exe           # tem que terminar com "TUDO OK"
.\experimento.exe > "graficos e analises\resultados.csv"
.\experimento.exe 5000   # limita o maior n (útil se a v0 demorar demais)
python "graficos e analises\graficos.py"   # gera os gráficos a partir do CSV
mingw32-make clean
```

Sem make:

```
gcc -O2 -Wall -Wextra -std=c11 -o teste codigos/teste.c codigos/v0.c codigos/v1.c codigos/versoes.c
gcc -O2 -Wall -Wextra -std=c11 -o experimento codigos/experimento.c codigos/v0.c codigos/v1.c codigos/versoes.c
```

O CSV usa `;` como separador (abre direto no Excel em português). As colunas são
`versao;n;mediana_ms;primitivas;f(n);bate;ns_por_primitiva`. A coluna `ns_por_primitiva`
é o tempo ÷ f(n) do gráfico pedido. A coluna `bate` diz se o contador deu igual à f(n).

`graficos.py` precisa do matplotlib (`pip install matplotlib`) e gera, dentro de `graficos e analises/`:
- `tempo_x_n.png`: tempo (mediana) × n, todas as versões no mesmo plano. O subtítulo traz o ganho total (v0 ÷ última versão, no maior n que as duas rodaram).
- `tempo_por_f_x_n.png`: tempo ÷ f(n) × n. Se a f(n) estiver certa, cada curva fica aproximadamente horizontal.

O script lê qualquer quantidade de versões do CSV, então a v2…v6 entram sozinhas. Ele aceita
o CSV em UTF-8 ou UTF-16 (o `>` do PowerShell 5 grava em UTF-16).

## Regras de contagem usadas (manter iguais nas próximas versões)

Cada item custa **1**: atribuição, acesso a vetor `v[i]` (inclusive do lado esquerdo do `=`),
operação aritmética, comparação, `&&`/`||`, incremento, `return`, chamada de função.
Constantes literais (`0`, `1`) não custam.

- `if (v[j] > v[j + 1])` → `v[j]`, `j + 1`, `v[j + 1]`, `>` = 4
- `int aux = v[j];` → `aux =`, `v[j]` = 2
- `v[j] = v[j + 1];` → `v[j]`, `=`, `j + 1`, `v[j + 1]` = 4
- `v[j + 1] = aux;` → `j + 1`, `v[j + 1]`, `=` = 3 (troca inteira = 9)
- teste do laço: roda uma vez a mais que o corpo; conta também as contas dentro dele
  (`j < n - 1` = 2, `j < n - 1 - i` = 3)
- laço triangular: 1 + 2 + … + n = n(n + 1)/2

Pior caso: vetor em ordem decrescente. A f(n) da regra da disciplina supõe que todo `if` entra.

**Atenção na v0:** nenhuma entrada faz todo `if` entrar (depois da 1ª passada o maior já está no
fim). A f(n) da regra é 16n² − 11n + 2, mas no vetor decrescente a v0 troca só n(n − 1)/2 vezes,
e a contagem real é (23n² − 13n + 4)/2. É essa que está em `f_v0` e que o contador confere.
Da v1 em diante o vetor decrescente faz o `if` entrar sempre, então a f(n) da regra é exata.

| versão | o que mudou | f(n) | classe Θ | f(1.000) |
|---|---|---|---|---|
| v0 | código de partida | 16n² − 11n + 2 | Θ(n²) | 15.989.002 |
| v1 | laço interno vai até n − 1 − i | 8,5n² − 2,5n + 2 | Θ(n²) | 8.497.502 |

## Como adicionar uma versão (v2, v3, …)

1. Criar `codigos/v2.c` a partir de `codigos/v1.c` (as versões são cumulativas), com `bubble_v2`
   e `bubble_v2_conta`. No `_conta`, somar em `p` exatamente as primitivas de cada linha
   (o contador usa o operador vírgula: em `p += 1, i < n` soma no contador e depois testa).
2. Declarar as duas funções em `codigos/bubble.h`.
3. Em `codigos/versoes.c`, escrever `f_v2` (pior caso, vetor decrescente) e `m_v2` (melhor caso,
   vetor ordenado) e acrescentar a linha `{ "v2", bubble_v2, bubble_v2_conta, f_v2, m_v2 }`.
4. Acrescentar `$(SRC)/v2.c` na variável `VERSOES` do `Makefile`.
5. Rodar `mingw32-make` e `.\teste.exe`. Se der FALHA, a versão mudou a saída ou a f(n) está errada.
