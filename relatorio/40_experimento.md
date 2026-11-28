# Etapa 4 · Experimento

## Ambiente

| | |
|---|---|
| Processador | Intel Core Ultra 7 255H (16 threads), governador de frequência `powersave` |
| Memória | 14 GiB |
| Sistema | Ubuntu 26.04.1 LTS |
| Linguagem / compilador | C11, GCC 15.2.0 |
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

O experimento foi rodado 3 vezes. As três rodadas concordam, mas alguns pontos isolados
variam até cerca de 20% entre rodadas (por exemplo, a v1 em n = 15.000 deu 42 ms numa
rodada e 52 ms em outra), por causa da frequência variável do processador. O
`resultados.csv` é a 2ª rodada, que não tinha nenhum desses pontos fora da curva.

## Contador de primitivas × f(n)

Em **todas** as 32 linhas do CSV (4 versões × 8 tamanhos) o contador deu exatamente a
f(n) (coluna `bate` = `sim`). O `teste.c` confere também todo n de 0 a 300, no vetor
decrescente e no vetor ordenado (melhor caso).

Lembrete: para a v0 a f(n) conferida é a contagem exata do vetor decrescente,
(23n² − 13n + 4)/2, e não a f(n) da regra (16n² − 11n + 2), porque na v0 nenhuma entrada
faz todo `if` entrar (ver a Etapa 1). Da v1 em diante as duas coincidem.

## Tempos (mediana, ms)

| n | v0 | v1 | v2 | v3 |
|---|---|---|---|---|
| 1.000 | 0,594 | 0,236 | 0,228 | 0,230 |
| 2.500 | 3,479 | 1,398 | 1,398 | 1,607 |
| 5.000 | 10,347 | 5,869 | 5,853 | 5,746 |
| 7.500 | 19,550 | 12,863 | 12,821 | 13,165 |
| 10.000 | 33,515 | 22,896 | 22,677 | 22,881 |
| 12.500 | 63,555 | 35,294 | 35,219 | 34,880 |
| 15.000 | 98,181 | 42,373 | 51,512 | 50,737 |
| 20.000 | 174,206 | 92,802 | 92,717 | 91,697 |

![Tempo × n](../graficos%20e%20analises/tempo_x_n.png)

## Tempo ÷ f(n) (ns por primitiva)

| n | v0 | v1 | v2 | v3 |
|---|---|---|---|---|
| 1.000 | 0,0517 | 0,0278 | 0,0304 | 0,0307 |
| 2.500 | 0,0484 | 0,0263 | 0,0298 | 0,0343 |
| 5.000 | 0,0360 | 0,0276 | 0,0312 | 0,0307 |
| 7.500 | 0,0302 | 0,0269 | 0,0304 | 0,0312 |
| 10.000 | 0,0291 | 0,0269 | 0,0302 | 0,0305 |
| 12.500 | 0,0354 | 0,0266 | 0,0301 | 0,0298 |
| 15.000 | 0,0379 | 0,0222 | 0,0305 | 0,0301 |
| 20.000 | 0,0379 | 0,0273 | 0,0309 | 0,0306 |

Da v1 à v3, a razão fica praticamente parada (variação de ±10%, dentro do ruído), o que
confirma que o crescimento é n², como a análise diz. A v0 oscila mais: nos n pequenos o
tempo é de menos de 1 ms, e qualquer custo fixo pesa; nos n grandes ela se estabiliza
perto de 0,038.

![Tempo ÷ f(n) × n](../graficos%20e%20analises/tempo_por_f_x_n.png)

## Ganho total

Em n = 20.000 (o maior n que todas rodaram): **v3 é 1,90× mais rápida que a v0**
(174,2 ms → 91,7 ms).

| versão | tempo em n = 20.000 | ganho sobre a v0 (tempo) | ganho sobre a v0 (primitivas) |
|---|---|---|---|
| v0 | 174,2 ms | 1,00× | 1,00× |
| v1 | 92,8 ms | 1,88× | 1,35× |
| v2 | 92,7 ms | 1,88× | 1,53× |
| v3 | 91,7 ms | 1,90× | 1,53× |

## Teoria × medição

**1. O compilador deixou o código 10 a 20× mais lento (e por isso a flag nova).**
Com `-O2` puro, o GCC 15 junta a troca `v[j] = v[j + 1]; v[j + 1] = aux;` numa única
leitura e escrita de 8 bytes (vetorização SLP). Na volta seguinte o laço lê `v[j + 1]`,
metade daquela escrita de 8 bytes, e o processador não consegue repassar o valor direto
da escrita pendente para a leitura (*store-forwarding stall*): cada iteração espera a
escrita chegar na cache. Com `-O2` puro a v0 levou 120 ms em n = 5.000; com
`-fno-tree-slp-vectorize`, 10 ms. O GCC do MinGW usado na 1ª medição (Windows) não fazia
essa transformação, por isso lá os tempos eram normais. Desligar só essa otimização,
igual para todas as versões, mantém a comparação justa.

**2. A v2 não mudou nada no tempo porque o compilador já fazia a v2 sozinho.**
O código de máquina gerado para a v1 e para a v2 é **idêntico** (mesmas instruções; a
única diferença é um byte de preenchimento no fim). O GCC percebe que `n - 1 - i` não
muda durante o laço interno e calcula o limite uma vez por passada (*loop-invariant code
motion*), que é exatamente a refatoração da v2. A contagem de primitivas mede o código C
como escrito; o processador roda o código depois do compilador.

**3. A v3 só ganha um termo linear (3n + 3), invisível no tempo.**
Em n = 20.000 são 60.003 primitivas a menos num total de 3 bilhões (0,002%), bem abaixo
do ruído da medição.

**4. O tempo acompanha as comparações, não as primitivas.**
Pela contagem, a v1 faz só 1,35× menos primitivas que a v0, mas roda 1,88× mais rápido.
O que bate com o tempo é o número de iterações do laço interno: a v0 faz n(n − 1)
comparações, a v1 faz n(n − 1)/2, razão 2. No processador, as 9 primitivas da troca viram
2 escritas que custam quase nada a mais, então uma iteração com troca e uma sem troca
custam parecido. Por isso a v0, que tem metade das iterações sem troca (baratas na
contagem, 7 primitivas, mas não no tempo), mostra mais ns por primitiva (0,038) que as
outras (0,027 a 0,031): a regra de contagem dá peso de mais à troca em relação ao que ela
custa no hardware.

**5. O laço interno já está no mínimo em código de máquina.**
O laço interno da v1/v2/v3, depois do `-O2`, tem 9 instruções: 2 leituras, 1 comparação,
1 desvio, 2 escritas (só quando troca), 1 soma e o teste do laço. Refatorações que só
"guardam valores em variáveis locais" provavelmente vão diminuir a f(n) sem mudar o
tempo, como aconteceu com a v2. O que mexe no tempo é diminuir **comparações** (como fez
a v1) ou, no melhor caso, parar antes.

## Como reproduzir

```
make
./teste                                  # tem que terminar com "TUDO OK"
taskset -c 0 ./experimento > "graficos e analises/resultados.csv"
.venv/bin/python "graficos e analises/graficos.py"
```
