# Bubble Sort: análise e refatoração

Projeto de Complexidade de Algoritmos (Tema 1). Linguagem: C.

## Arquivos

| arquivo | o que é |
|---|---|
| `codigos/bubble.h` | protótipos e a tabela de versões (`Versao`) |
| `codigos/v0.c` a `codigos/v6.c` | cada versão: `bubble_vX` (para medir tempo) e `bubble_vX_conta` (com contador de primitivas) |
| `codigos/versoes.c` | lista das versões + f(n) do pior caso (decrescente) e do melhor caso (ordenado) de cada uma |
| `codigos/teste.c` | teste de equivalência com a v0 + conferência do contador |
| `codigos/experimento.c` | medição de tempo (8 tamanhos, 5 repetições, mediana), saída em CSV |
| `relatorio.pdf` | **o relatório** (entregável), gerado a partir de `relatorio/` |
| `relatorio/NN_*.md` | as seções do relatório, uma por arquivo, na ordem do enunciado: `10` análise da v0, `20`–`29` refatorações (`21_v1` a `26_v6`, `29` tabela de evolução), `30` testes, `40` experimento, `50` conclusão |
| `gera_relatorio.py` | junta as seções em `relatorio.pdf` (capa, sumário e gráficos embutidos) |
| `graficos e analises/resultados.csv` | saída do experimento (v0 a v6, mesma máquina) |
| `graficos e analises/graficos.py` | gera `tempo_x_n.png` e `tempo_por_f_x_n.png` a partir do CSV |
| `graficos e analises/prova_theta.py` | gera `theta_vX.png` (as três curvas c₁·g(n), f(n), c₂·g(n) de cada versão) |

## Como compilar e rodar

Precisa do `gcc` (no Windows: MinGW-w64, que traz `mingw32-make`, ou Ubuntu via WSL). Rodar tudo da pasta raiz.

```bash
make                  # (ou "mingw32-make" no Windows) gera teste e experimento
./teste               # tem que terminar com "TUDO OK"
taskset -c 0 ./experimento > "graficos e analises/resultados.csv"
./experimento 5000    # limita o maior n (útil para testes rápidos)
.venv/bin/python "graficos e analises/graficos.py"
make clean
```

Sem make:

```bash
gcc -O2 -fno-tree-slp-vectorize -Wall -Wextra -std=c11 -o teste codigos/teste.c codigos/v0.c codigos/v1.c codigos/v2.c codigos/v3.c codigos/v4.c codigos/v5.c codigos/v6.c codigos/versoes.c
gcc -O2 -fno-tree-slp-vectorize -Wall -Wextra -std=c11 -o experimento codigos/experimento.c codigos/v0.c codigos/v1.c codigos/v2.c codigos/v3.c codigos/v4.c codigos/v5.c codigos/v6.c codigos/versoes.c
```

O CSV usa `;` como separador (abre direto no Excel em português). As colunas são
`versao;n;mediana_ms;primitivas;f(n);bate;ns_por_primitiva`. A coluna `ns_por_primitiva`
é o tempo ÷ f(n) do gráfico pedido. A coluna `bate` diz se o contador deu igual à f(n).

### Python (gráficos e relatório)

Os scripts usam `matplotlib`, `markdown` e `weasyprint`. Crie um ambiente virtual na raiz
uma vez só (a pasta `.venv/` está no `.gitignore`):

```bash
python3 -m venv .venv
.venv/bin/pip install matplotlib markdown weasyprint        # Windows: .venv\Scripts\pip ...
.venv/bin/python "graficos e analises/graficos.py"          # gráficos de tempo
.venv/bin/python "graficos e analises/prova_theta.py"       # gráficos da prova de Θ
.venv/bin/python gera_relatorio.py                          # relatorio/*.md -> relatorio.pdf
```

No Windows o `weasyprint` precisa do GTK instalado (ver a documentação dele). No Ubuntu/WSL
costuma funcionar direto; se preferir, gere só os gráficos e monte o PDF no editor a partir dos `.md`.

`graficos.py` gera, dentro de `graficos e analises/`:
- `tempo_x_n.png`: tempo (mediana) × n, todas as versões no mesmo plano. O subtítulo traz o ganho total (v0 ÷ última versão, no maior n que as duas rodaram).
- `tempo_por_f_x_n.png`: tempo ÷ f(n) × n. Se a f(n) estiver certa, cada curva fica aproximadamente horizontal.

Ele aceita o CSV em UTF-8 ou UTF-16 (o `>` do PowerShell 5 grava em UTF-16).

### Observação sobre o compilador (`-fno-tree-slp-vectorize`)

Com `-O2` puro, o GCC 15 (Linux) junta as duas escritas da troca numa escrita de 8 bytes, e a
leitura seguinte, que pega metade dela, trava o processador (*store-forwarding stall*). As
medições ficavam de 10 a 20× mais lentas, e a v0 parecia tão rápida quanto a v1. A flag desliga
só essa otimização, igual para todas as versões. Os detalhes estão em
`relatorio/40_experimento.md`.

**Todas as versões têm que ser medidas na mesma máquina, com as mesmas opções.** Para a
entrega final, rode o `./experimento` com todas as 7 versões (`v0` a `v6`) na máquina
escolhida pelo grupo e anote processador, memória, sistema e versão do GCC em
`relatorio/40_experimento.md`.

## Regras de contagem usadas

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
| v2 | limite `n − 1 − i` guardado em `lim`, uma vez por passada | 7,5n² − 0,5n + 2 | Θ(n²) | 7.499.502 |
| v3 | laço externo controla `lim` direto (de n − 1 até 1): some o `i` e a última passada | 7,5n² − 3,5n − 1 | Θ(n²) | 7.496.499 |
| v4 | leituras de `v[j]` e `v[j + 1]` guardadas em variáveis locais (`a` e `b`) | 6,5n² − 2,5n − 1 | Θ(n²) | 6.497.499 |
| v5 | deslocamento (*shift*) mantendo o maior em `atual` + parada antecipada (`trocou`) | 4,5n² + 5,5n − 7 | Θ(n²) | 4.505.493 |
| v6 | limite dinâmico pela última troca (`ultima`), eliminando `trocou` e `if/break` | 4,5n² + 4,5n − 6 | Θ(n²) | 4.504.494 |

No melhor caso (vetor já ordenado), `v0`–`v4` continuam Θ(n²), enquanto `v5` (9n + 2) e `v6` (9n + 3) caem para **Θ(n)**.

## Estado do projeto (30/11/2026)

| etapa | situação |
|---|---|
| 1. Análise da v0 | **feita** (`relatorio/10_analise_v0.md`), com tabela e gráfico das três curvas |
| 2. Refatorações | **feita** (`v1` a `v6`: `21_v1.md` a `26_v6.md`, `29_evolucao.md` e `theta_v0.png` a `theta_v6.png`) |
| 3. Correção | **feita** (`teste.c`: 2.307 entradas + contador em todas as 7 versões; `relatorio/30_testes.md`) |
| 4. Experimento | **pendente medição na máquina definitiva** (rodar `./experimento` com v0–v6, atualizar `graficos.py` e preencher `relatorio/40_experimento.md`) |
| 5. Conclusão | **pendente fechar com os números finais** (`relatorio/50_conclusao.md`) |
| Relatório | preencher os nomes em `GRUPO` no `gera_relatorio.py`, remover qualquer `[A FAZER]`/`[PREENCHER]` e rodar `.venv/bin/python gera_relatorio.py` |

## Checklist para fechar na máquina definitiva

1. `make clean && make && ./teste` (confirmar `TUDO OK` nas 7 versões).
2. `taskset -c 0 ./experimento > "graficos e analises/resultados.csv"`.
3. `.venv/bin/python "graficos e analises/graficos.py"` (regenera `tempo_x_n.png` e `tempo_por_f_x_n.png`).
4. Preencher `relatorio/40_experimento.md` (ambiente, tabelas e ganho total) e `relatorio/50_conclusao.md`.
5. Conferir os nomes em `GRUPO` no `gera_relatorio.py` e rodar `.venv/bin/python gera_relatorio.py`.