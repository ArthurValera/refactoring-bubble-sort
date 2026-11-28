# Bubble Sort: análise e refatoração

Projeto de Complexidade de Algoritmos (Tema 1). Linguagem: C.

## Arquivos

| arquivo | o que é |
|---|---|
| `codigos/bubble.h` | protótipos e a tabela de versões (`Versao`) |
| `codigos/v0.c`, `codigos/v1.c`, `codigos/v2.c`, `codigos/v3.c` | cada versão: `bubble_vX` (para medir tempo) e `bubble_vX_conta` (com contador de primitivas) |
| `codigos/versoes.c` | lista das versões + f(n) do pior caso (decrescente) e do melhor caso (ordenado) de cada uma |
| `codigos/teste.c` | teste de equivalência com a v0 + conferência do contador |
| `codigos/experimento.c` | medição de tempo (8 tamanhos, 5 repetições, mediana), saída em CSV |
| `relatorio.pdf` | **o relatório** (entregável), gerado a partir de `relatorio/` |
| `relatorio/NN_*.md` | as seções do relatório, uma por arquivo, na ordem do enunciado: `10` análise da v0, `20`–`29` refatorações (`21_v1`, `22_v2`, `23_v3`, …, `29` tabela de evolução), `30` testes, `40` experimento, `50` conclusão |
| `gera_relatorio.py` | junta as seções em `relatorio.pdf` (capa, sumário e gráficos embutidos) |
| `graficos e analises/resultados.csv` | saída do experimento (v0 a v3, mesma máquina) |
| `graficos e analises/graficos.py` | gera `tempo_x_n.png` e `tempo_por_f_x_n.png` a partir do CSV |
| `graficos e analises/prova_theta.py` | gera `theta_vX.png` (as três curvas c₁·g(n), f(n), c₂·g(n) de cada versão) |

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
gcc -O2 -fno-tree-slp-vectorize -Wall -Wextra -std=c11 -o teste codigos/teste.c codigos/v0.c codigos/v1.c codigos/v2.c codigos/v3.c codigos/versoes.c
gcc -O2 -fno-tree-slp-vectorize -Wall -Wextra -std=c11 -o experimento codigos/experimento.c codigos/v0.c codigos/v1.c codigos/v2.c codigos/v3.c codigos/versoes.c
```

O CSV usa `;` como separador (abre direto no Excel em português). As colunas são
`versao;n;mediana_ms;primitivas;f(n);bate;ns_por_primitiva`. A coluna `ns_por_primitiva`
é o tempo ÷ f(n) do gráfico pedido. A coluna `bate` diz se o contador deu igual à f(n).

### Python (gráficos e relatório)

Os scripts usam `matplotlib`, `markdown` e `weasyprint`. Crie um ambiente virtual na raiz
uma vez só (a pasta `.venv/` está no `.gitignore`):

```
python3 -m venv .venv
.venv/bin/pip install matplotlib markdown weasyprint        # Windows: .venv\Scripts\pip ...
.venv/bin/python "graficos e analises/graficos.py"          # gráficos de tempo
.venv/bin/python "graficos e analises/prova_theta.py"       # gráficos da prova de Θ
.venv/bin/python gera_relatorio.py                          # relatorio/*.md -> relatorio.pdf
```

No Windows o `weasyprint` precisa do GTK instalado (ver a documentação dele). Se der
trabalho, gere só os gráficos e monte o PDF no editor de vocês a partir dos `.md`.

`graficos.py` gera, dentro de `graficos e analises/`:
- `tempo_x_n.png`: tempo (mediana) × n, todas as versões no mesmo plano. O subtítulo traz o ganho total (v0 ÷ última versão, no maior n que as duas rodaram).
- `tempo_por_f_x_n.png`: tempo ÷ f(n) × n. Se a f(n) estiver certa, cada curva fica aproximadamente horizontal.

O script lê qualquer quantidade de versões do CSV, então a v4…v6 entram sozinhas. Ele aceita
o CSV em UTF-8 ou UTF-16 (o `>` do PowerShell 5 grava em UTF-16).

### Observação sobre o compilador (`-fno-tree-slp-vectorize`)

Com `-O2` puro, o GCC 15 (Linux) junta as duas escritas da troca numa escrita de 8 bytes, e a
leitura seguinte, que pega metade dela, trava o processador (*store-forwarding stall*). As
medições ficavam de 10 a 20× mais lentas, e a v0 parecia tão rápida quanto a v1. A flag desliga
só essa otimização, igual para todas as versões. Os detalhes estão em
`relatorio/40_experimento.md`.

**Todas as versões têm que ser medidas na mesma máquina, com as mesmas opções.** O
`resultados.csv` atual foi medido num Intel Core Ultra 7 255H, Ubuntu 26.04, GCC 15.2
(`taskset -c 0 ./experimento`). Quando a v6 estiver pronta, rodem o experimento de novo
**com todas as versões** numa única máquina e anotem a máquina no relatório.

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
| v2 | limite `n − 1 − i` guardado em `lim`, uma vez por passada | 7,5n² − 0,5n + 2 | Θ(n²) | 7.499.502 |
| v3 | laço externo controla `lim` direto (de n − 1 até 1): some o `i` e a última passada | 7,5n² − 3,5n − 1 | Θ(n²) | 7.496.499 |

## Como adicionar uma versão (v4, v5, v6)

1. Criar `codigos/v4.c` a partir de `codigos/v3.c` (as versões são cumulativas), com `bubble_v4`
   e `bubble_v4_conta`. No `_conta`, somar em `p` exatamente as primitivas de cada linha
   (o contador usa o operador vírgula: em `p += 1, i < n` soma no contador e depois testa).
2. Declarar as duas funções em `codigos/bubble.h`.
3. Em `codigos/versoes.c`, escrever `f_v4` (pior caso, vetor decrescente) e `m_v4` (melhor caso,
   vetor ordenado) e trocar a linha comentada por `{ "v4", bubble_v4, bubble_v4_conta, f_v4, m_v4 }`.
   Confiram a fórmula também em n = 0 e n = 1 (na v3 o n = 0 precisou de um caso à parte).
4. Acrescentar `$(SRC)/v4.c` na variável `VERSOES` do `Makefile` e nos comandos "Sem make" acima.
5. Rodar `make` e `./teste`. Se der FALHA, a versão mudou a saída ou a f(n) está errada.
6. Acrescentar a linha da versão em `VERSOES` no `graficos e analises/prova_theta.py`
   (f(n), c₁, c₂, n₀). O script confere sozinho se o sanduíche vale de n₀ até 100.000 e se
   n₀ é o menor; se as constantes estiverem erradas, ele para com erro.
7. Escrever a seção `relatorio/24_v4.md` (v5 → `25_v5.md`, v6 → `26_v6.md`) seguindo o modelo
   de `22_v2.md`/`23_v3.md`: antes/depois, por que a saída não muda, primitivas, f(n),
   diferença para a anterior em n = 1.000, prova de Θ com tabela e gráfico
   (`![...](../graficos%20e%20analises/theta_v4.png)`).
8. Atualizar a tabela de evolução (aqui e em `relatorio/29_evolucao.md`), a saída do
   `./teste` em `relatorio/30_testes.md` e rodar `gera_relatorio.py`.

## O que falta (estado em 28/11/2026)

| etapa | situação |
|---|---|
| 1. Análise da v0 | **feita** (`relatorio/10_analise_v0.md`), com tabela e gráfico das três curvas |
| 2. Refatorações | **v1, v2, v3 feitas**. Faltam **v4, v5, v6** |
| 3. Correção | **feita** para v0–v3 (`teste.c`: 2.307 entradas + contador; `relatorio/30_testes.md`). As novas versões entram sozinhas no teste |
| 4. Experimento | **feito** para v0–v3 (`relatorio/40_experimento.md`). Rodar de novo com todas as versões no fim e atualizar as tabelas |
| 5. Conclusão | **falta** (`relatorio/50_conclusao.md` já tem as perguntas do enunciado e os pontos levantados até a v3) |
| Relatório | `relatorio.pdf` já junta tudo na ordem do enunciado. Antes de entregar: nomes do grupo em `GRUPO` (no `gera_relatorio.py`) e remover todo **[A FAZER]** |

Ideias para v4–v6 (cada uma tem que **diminuir a f(n) do pior caso**, que é o vetor decrescente):

- **Variáveis locais na comparação/troca:** ler `v[j]` e `v[j + 1]` uma vez só em `a` e `b`
  e trocar com `v[j] = b; v[j + 1] = a;`. Corta primitivas do termo n². Atenção: o
  compilador já faz isso no código de máquina, então o tempo provavelmente não muda (como
  aconteceu na v2). Isso é material bom para a conclusão.
- **Parada antecipada (flag `trocou`) e "última troca":** fazem o melhor caso virar Θ(n),
  mas no vetor decrescente **aumentam** a f(n) (custam uma atribuição por troca). Para
  contarem como refatoração, a conta tem que mostrar que, junto com outra mudança na
  mesma versão, o total do pior caso diminui. Se não diminuir, dá para apresentar como
  análise extra de melhor caso, mas não como uma das 6 versões.
- Lembrar da regra: pelo menos 4 das 6 têm que ser melhorias do próprio algoritmo (v1–v3 já
  são) e o Bubble Sort tem que continuar Bubble Sort.
