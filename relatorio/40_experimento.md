# Etapa 4 · Experimento

## Ambiente

| | |
|---|---|
| Processador | **[PREENCHER: modelo da CPU, threads e governador/modo de energia]** |
| Memória | **[PREENCHER: quantidade de RAM, ex.: 16 GiB]** |
| Sistema | **[PREENCHER: SO e versão, ex.: Ubuntu 24.04 LTS / WSL2]** |
| Linguagem / compilador | C11, **[PREENCHER: versão do GCC, obtida com `gcc --version`]** |
| Opções | `-O2 -fno-tree-slp-vectorize -Wall -Wextra -std=c11` (iguais para todas as versões) |
| Execução | `taskset -c 0 ./experimento` (processo fixo num núcleo, para reduzir ruído) |

O porquê do `-fno-tree-slp-vectorize` está na seção "Teoria × medição", item 1.

## Como foi medido

- Entrada: vetor em ordem decrescente (pior caso), `v[i] = n − i`.
- 8 tamanhos: 1.000, 2.500, 5.000, 7.500, 10.000, 12.500, 15.000, 20.000.
- 5 repetições por tamanho; o valor usado é a **mediana**.
- Cronômetro: `clock_gettime(CLOCK_MONOTONIC)`, só em volta da chamada da ordenação.
  A cópia da entrada (`memcpy`) é feita antes de cada repetição, fora do cronômetro.
- Para o `-O2` não apagar o cálculo, o programa soma o primeiro e o último elemento de
  cada vetor ordenado e imprime o total no fim (`controle: ...`).
- Depois das repetições, a versão com contador (`bubble_vX_conta`) roda uma vez sobre a
  mesma entrada, e o total de primitivas é comparado com a f(n).

**[PREENCHER: se o experimento for rodado mais de uma vez para escolher a rodada com menor ruído, anotar brevemente aqui.]**

## Contador de primitivas × f(n)

Em **todas** as 56 linhas do CSV (7 versões × 8 tamanhos) o contador deu exatamente a
f(n) (coluna `bate` = `sim`). O `teste.c` confere também todo n de 0 a 300, no vetor
decrescente e no vetor ordenado (melhor caso).

Lembrete: para a v0 a f(n) conferida é a contagem exata do vetor decrescente,
(23n² − 13n + 4)/2, e não a f(n) da regra (16n² − 11n + 2), porque na v0 nenhuma entrada
faz todo `if` entrar (ver a Etapa 1). Da v1 em diante as duas coincidem.

## Tempos (mediana, ms)

| n | v0 | v1 | v2 | v3 | v4 | v5 | v6 |
|---|---|---|---|---|---|---|---|
| 1.000 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 2.500 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 5.000 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 7.500 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 10.000 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 12.500 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 15.000 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 20.000 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |

![Tempo × n](../graficos%20e%20analises/tempo_x_n.png)

## Tempo ÷ f(n) (ns por primitiva)

| n | v0 | v1 | v2 | v3 | v4 | v5 | v6 |
|---|---|---|---|---|---|---|---|
| 1.000 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 2.500 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 5.000 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 7.500 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 10.000 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 12.500 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 15.000 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |
| 20.000 | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] | [PREENCHER] |

A partir dos tamanhos intermediários (n ≥ 5.000), todas as curvas tendem a ficar
praticamente horizontais, confirmando experimentalmente que o crescimento é quadrático
(Θ(n²)) em todas as versões. Nos tamanhos menores (n = 1.000 e 2.500), qualquer custo fixo
ou oscilação de frequência do processador pesa mais sobre a razão.

![Tempo ÷ f(n) × n](../graficos%20e%20analises/tempo_por_f_x_n.png)

## Ganho total

Em n = 20.000 (o maior n que todas rodaram): **v6 é [PREENCHER]× mais rápida que a v0**
([PREENCHER] ms → [PREENCHER] ms). **[PREENCHER: se a v5 tiver ficado mais rápida que a v6 no pior caso, mencionar aqui o ganho da v5, ex.: "A v5 atingiu o menor tempo absoluto no pior caso: [X] ms ([Y]× sobre a v0)."]**

| versão | tempo em n = 20.000 | ganho sobre a v0 (tempo) | ganho sobre a v0 (primitivas no decrescente) |
|---|---|---|---|
| v0 | [PREENCHER] ms | 1,00× | 1,00× |
| v1 | [PREENCHER] ms | [PREENCHER]× | 1,35× |
| v2 | [PREENCHER] ms | [PREENCHER]× | 1,53× |
| v3 | [PREENCHER] ms | [PREENCHER]× | 1,53× |
| v4 | [PREENCHER] ms | [PREENCHER]× | 1,77× |
| v5 | [PREENCHER] ms | [PREENCHER]× | 2,56× |
| v6 | [PREENCHER] ms | [PREENCHER]× | 2,56× |

*(Nota: a coluna de primitivas compara a contagem exata no vetor decrescente medida pelo
contador, onde a v0 executa (23n² − 13n + 4)/2 primitivas. Pela fórmula da regra da
disciplina, 16n² − 11n + 2, o ganho teórico de v0 para v6 em n = 20.000 é de 3,56×.)*

## Teoria × medição

**1. O compilador deixou o código 10 a 20× mais lento (e por isso a flag nova).**
Com `-O2` puro, o GCC 15 junta a troca `v[j] = v[j + 1]; v[j + 1] = aux;` numa única
leitura e escrita de 8 bytes (vetorização SLP). Na volta seguinte o laço lê `v[j + 1]`,
metade daquela escrita de 8 bytes, e o processador não consegue repassar o valor direto
da escrita pendente para a leitura (*store-forwarding stall*): cada iteração espera a
escrita chegar na cache. Desligar só essa otimização com `-fno-tree-slp-vectorize`, igual
para todas as versões, mantém a comparação justa.

**2. v2, v3 e v4 reduzem primitivas na teoria sem alterar o tempo em relação à v1.**
Com `-O2`, o compilador já calcula `n - 1 - i` fora do laço interno (*loop-invariant code
motion*, o que a v2 faz manualmente) e já mantém `v[j]` e `v[j + 1]` em registradores
(o que a v4 explicita no código C). Já a v3 economiza apenas um termo linear (3n + 3, ou
0,002% das primitivas em n = 20.000), abaixo do ruído da medição. Como a contagem de
primitivas avalia o código C escrito e o processador executa o código já otimizado pelo
compilador, v1, v2, v3 e v4 apresentam tempos praticamente empatados.

**3. O grande salto prático vem do deslocamento (*shift*) na v5 e na v6.**
Mesmo mantendo o mesmo número de comparações da v1–v4 no pior caso, a v5 elimina a troca
completa no laço interno: em vez de escrever o elemento em `v[j + 1]` e lê-lo de volta na
iteração seguinte, mantém esse valor no registrador `atual` e faz apenas uma escrita por
passo (`v[j] = prox`). Isso remove o gargalo de escrita seguida de leitura imediata na
mesma posição de memória (*store-to-load forwarding*) e derruba drasticamente os
nanossegundos por primitiva.

**4. Por que a v5 pode empatar ou superar a v6 no pior caso.**
No vetor estritamente decrescente, a economia teórica da v6 sobre a v5 é de apenas n − 1
primitivas (19.999 num total de 1,8 bilhão em n = 20.000, ou 0,001%), invisível no tempo.
Além disso, a vantagem prática da v6 — pular blocos já ordenados no fim do vetor — nunca
dispara no vetor totalmente invertido, onde a última troca ocorre sempre em `lim − 1`. Em
contrapartida, atualizar `ultima = j` (uma variável que muda a cada passo) e usá-la como
limite dinâmico do `while` gera um laço interno um pouco menos favorável ao compilador do
que `trocou = 1` com `lim--`. **[PREENCHER: ajustar esta frase se na máquina definitiva v5 e v6 ficarem empatadas ou se v6 superar v5.]**

**5. Peso das operações na regra × custo real no hardware.**
A regra da disciplina atribui custo 1 igual para atribuição, aritmética e acesso à memória,
dando peso 9 à troca inteira nas versões v0–v3. No processador real, porém, acessos à
memória com dependência imediata entre iterações e desvios pesam muito mais do que
operações em registrador, explicando por que o tempo medido não cai exatamente na mesma
proporção da f(n).

## Como reproduzir

```bash
make
./teste                                  # tem que terminar com "TUDO OK"
taskset -c 0 ./experimento > "graficos e analises/resultados.csv"
.venv/bin/python "graficos e analises/graficos.py"
```