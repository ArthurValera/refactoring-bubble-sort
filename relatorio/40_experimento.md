# Etapa 4 · Experimento

## Ambiente

| | |
|---|---|
| Processador | AMD Ryzen 5 3400G with Radeon Vega Graphics (8 threads) |
| Memória | 6,7 GiB (disponível no ambiente Linux/WSL2) |
| Sistema | Ubuntu 24.04.4 LTS (WSL2) |
| Linguagem / compilador | C11, GCC 13.3.0 (`gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0`) |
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

Todas as 7 versões foram medidas na mesma execução, na mesma máquina e com as mesmas
opções de compilação.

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
| 1.000 | 1,593 | 1,289 | 0,916 | 1,399 | 1,400 | 0,213 | 0,312 |
| 2.500 | 9,582 | 6,076 | 5,878 | 5,995 | 5,905 | 1,959 | 1,903 |
| 5.000 | 38,985 | 25,871 | 25,712 | 23,967 | 24,352 | 5,273 | 7,435 |
| 7.500 | 87,168 | 56,031 | 53,874 | 56,602 | 56,004 | 14,536 | 17,024 |
| 10.000 | 158,180 | 100,255 | 100,544 | 98,120 | 98,080 | 23,500 | 33,249 |
| 12.500 | 250,054 | 154,611 | 158,550 | 154,677 | 155,483 | 33,513 | 83,384 |
| 15.000 | 357,140 | 226,257 | 225,247 | 226,576 | 225,828 | 51,793 | 95,384 |
| 20.000 | 640,364 | 405,465 | 397,998 | 397,277 | 400,429 | 118,125 | 136,067 |

![Tempo × n](../graficos%20e%20analises/tempo_x_n.png)

## Tempo ÷ f(n) (ns por primitiva)

| n | v0 | v1 | v2 | v3 | v4 | v5 | v6 |
|---|---|---|---|---|---|---|---|
| 1.000 | 0,1386 | 0,1517 | 0,1222 | 0,1866 | 0,2155 | 0,0473 | 0,0692 |
| 2.500 | 0,1334 | 0,1144 | 0,1254 | 0,1279 | 0,1454 | 0,0696 | 0,0676 |
| 5.000 | 0,1356 | 0,1218 | 0,1371 | 0,1278 | 0,1499 | 0,0469 | 0,0661 |
| 7.500 | 0,1348 | 0,1172 | 0,1277 | 0,1342 | 0,1532 | 0,0574 | 0,0672 |
| 10.000 | 0,1376 | 0,1180 | 0,1341 | 0,1308 | 0,1509 | 0,0522 | 0,0739 |
| 12.500 | 0,1392 | 0,1164 | 0,1353 | 0,1320 | 0,1531 | 0,0477 | 0,1186 |
| 15.000 | 0,1380 | 0,1183 | 0,1335 | 0,1343 | 0,1544 | 0,0511 | 0,0942 |
| 20.000 | 0,1392 | 0,1193 | 0,1327 | 0,1324 | 0,1540 | 0,0656 | 0,0756 |

A partir de n = 2.500, as curvas de v0 a v4 permanecem praticamente horizontais (v0 perto
de 0,137 ns, v1 perto de 0,118 ns, v2/v3 perto de 0,132 ns e v4 perto de 0,152 ns),
confirmando o crescimento Θ(n²). Na v5 e na v6, a razão cai para um patamar bem mais baixo
(entre 0,047 e 0,076 ns na maior parte dos tamanhos), com oscilações pontuais — como na v6
em n = 12.500 (0,1186 ns) — típicas de variação de frequência e escalonamento do sistema
operacional. Nos tamanhos menores (n = 1.000), o tempo total é da ordem de 1 ms e qualquer
custo fixo pesa mais sobre a razão.

![Tempo ÷ f(n) × n](../graficos%20e%20analises/tempo_por_f_x_n.png)

## Ganho total

Em n = 20.000 (o maior n que todas rodaram): **v6 é 4,71× mais rápida que a v0**
(640,4 ms → 136,1 ms). No pior caso medido, a **v5** atingiu o menor tempo absoluto:
**118,1 ms** (**5,42× mais rápida que a v0**).

| versão | tempo em n = 20.000 | ganho sobre a v0 (tempo) | ganho sobre a v0 (primitivas no decrescente) |
|---|---|---|---|
| v0 | 640,4 ms | 1,00× | 1,00× |
| v1 | 405,5 ms | 1,58× | 1,35× |
| v2 | 398,0 ms | 1,61× | 1,53× |
| v3 | 397,3 ms | 1,61× | 1,53× |
| v4 | 400,4 ms | 1,60× | 1,77× |
| v5 | 118,1 ms | 5,42× | 2,56× |
| v6 | 136,1 ms | 4,71× | 2,56× |

*(Nota: a coluna de primitivas compara a contagem exata no vetor decrescente medida pelo
contador, onde a v0 executa (23n² − 13n + 4)/2 primitivas. Pela fórmula da regra da
disciplina, 16n² − 11n + 2, o ganho teórico de v0 para v6 em n = 20.000 é de 3,56×.)*

## Teoria × medição

**1. O compilador pode penalizar a troca com vetorização SLP (e por isso a flag nova).**
Com `-O2` puro em versões recentes do GCC, o compilador pode juntar a troca
`v[j] = v[j + 1]; v[j + 1] = aux;` numa única leitura e escrita de 8 bytes (vetorização
SLP). Na volta seguinte o laço lê `v[j + 1]`, metade daquela escrita de 8 bytes, e o
processador sofre um *store-forwarding stall*: cada iteração precisa esperar a escrita
chegar à cache, deixando o código de 10 a 20× mais lento. Desligar apenas essa otimização
com `-fno-tree-slp-vectorize`, de forma idêntica para todas as versões, garante uma
comparação justa e reproduzível entre versões diferentes do GCC.

**2. v2, v3 e v4 reduzem primitivas na teoria sem alterar o tempo em relação à v1.**
Em n = 20.000, v1, v2, v3 e v4 ficaram praticamente empatadas entre 397,3 ms e 405,5 ms
(variação de ~2%). Com `-O2`, o compilador já calcula `n - 1 - i` fora do laço interno
(*loop-invariant code motion*, o que a v2 faz manualmente) e já mantém `v[j]` e `v[j + 1]`
em registradores (o que a v4 explicita no código C). Já a v3 economiza apenas um termo
linear (3n + 3, ou 0,002% das primitivas em n = 20.000), invisível no tempo. Como o tempo
fica igual enquanto a f(n) cai, o valor de `tempo ÷ f(n)` chega a subir de 0,1193 ns (v1)
para 0,1540 ns (v4): a mesma execução de máquina está sendo dividida por uma contagem
teórica menor.

**3. O grande salto prático vem do deslocamento (*shift*) na v5 e na v6.**
Mesmo mantendo o mesmo número de comparações da v1–v4 no pior caso, a v5 derrubou o tempo
de 400,4 ms (v4) para 118,1 ms em n = 20.000 (3,39× mais rápida num único passo). Em vez
de escrever o elemento em `v[j + 1]` e lê-lo de volta na iteração seguinte, a v5 mantém
esse valor no registrador `atual` e faz apenas uma escrita por passo (`v[j] = prox`). Isso
remove a dependência de escrita-para-leitura na mesma posição de memória (*store-to-load
forwarding*) dentro do laço interno e reduz drasticamente os nanossegundos por primitiva
(de ~0,154 ns na v4 para ~0,05–0,066 ns na v5).

**4. Por que a v5 superou a v6 no pior caso (118,1 ms × 136,1 ms).**
No vetor estritamente decrescente, a economia teórica da v6 sobre a v5 é de apenas n − 1
primitivas (19.999 num total de 1,8 bilhão em n = 20.000, ou 0,001%), imperceptível no
tempo. Além disso, a vantagem prática da v6 — pular blocos já ordenados no fim do vetor —
nunca é acionada no vetor totalmente invertido, onde a última troca ocorre sempre em
`lim − 1`. Em contrapartida, atribuir a variável mutável `ultima = j` a cada iteração do
laço interno e usá-la como limite dinâmico do `while` gera um laço ligeiramente mais caro
em código de máquina do que atribuir a constante `trocou = 1` com `lim--`.

**5. Peso das operações na regra × custo real no hardware.**
A regra da disciplina atribui custo 1 igual para atribuição, aritmética e acesso à memória.
No processador real, porém, acessos à memória com dependência imediata entre iterações
custam muito mais do que operações em registrador. Isso explica tanto o ganho da v1 sobre
a v0 ser maior em tempo (1,58×) do que em primitivas reais (1,35×) quanto o salto da v5
ser muito maior em tempo (5,42× sobre a v0) do que a razão de primitivas previa (2,56×).

## Como reproduzir

```bash
make
./teste                                  # tem que terminar com "TUDO OK"
taskset -c 0 ./experimento > "graficos e analises/resultados.csv"
.venv/bin/python "graficos e analises/graficos.py"
```