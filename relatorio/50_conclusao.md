# Etapa 5 · Conclusão

## Qual refatoração rendeu mais e por quê?

Considerando teoria e prática separadamente, duas refatorações se destacaram:

- **Na contagem teórica de primitivas (`f(n)`), a v1 foi o maior corte absoluto:** ao
  limitar o laço interno a `n − 1 − i`, a v1 eliminou metade das comparações e das
  iterações da v0, reduzindo a constante dominante de 16 para 8,5 (quase 7,5 milhões de
  primitivas a menos em n = 1.000, uma queda de ≈ 47%) e derrubando o tempo em n = 20.000
  de 640,4 ms para 405,5 ms (1,58× mais rápida).
- **Na prática (tempo de execução medido), a v5 trouxe o maior ganho real:** ao substituir
  a troca completa pelo deslocamento (*shift*) com a variável `atual`, ela reduziu o custo
  do corpo interno de 12 para 8 primitivas (constante dominante de 6,5 para 4,5) e removeu
  a escrita-seguida-de-leitura em `v[j + 1]` a cada passo do laço interno. Com isso, o
  tempo em n = 20.000 caiu de 400,4 ms (v4) para 118,1 ms (v5) — uma aceleração de 3,39×
  num único passo. No balanço final em n = 20.000, a **v6 ficou 4,71× mais rápida que a
  v0** (640,4 ms → 136,1 ms), enquanto a **v5 alcançou 5,42×** no pior caso.

## Alguma refatoração mudou a classe de complexidade?

No **pior caso** (vetor em ordem decrescente), **nenhuma versão mudou de classe**: todas
permaneceram em **Θ(n²)**, reduzindo apenas a constante do termo quadrático (de 16 na v0
para 4,5 na v5 e na v6 — 71,8% menos primitivas em n = 1.000). Isso é esperado: mantendo
o algoritmo como Bubble Sort (trocas/deslocamentos apenas entre elementos adjacentes), um
vetor decrescente possui n(n − 1)/2 inversões e cada passo desfaz no máximo uma inversão,
impondo um limite inferior Ω(n²).

No **melhor caso** (vetor já ordenado), houve **mudança de classe**: as versões v0 a v4
são Θ(n²), enquanto a **v5** (parada antecipada com `trocou`) e a **v6** (limite pela
última troca) caíram para **Θ(n)**, encerrando após uma única varredura. A v6 ainda
estende esse benefício a vetores parcialmente ordenados, pulando trechos finais já
corretos.

## Onde a medição e a teoria discordaram — e por quê?

Os experimentos mostraram quatro discrepâncias claras entre o modelo de primitivas e o
comportamento real do computador:

1. **Otimizações do compilador absorvem refatorações locais (v2 e v4):** a v2 (extrair
   `lim = n - 1 - i`) e a v4 (guardar `v[j]` e `v[j + 1]` em variáveis locais) reduziram
   milhões de primitivas na contagem sobre o código C, mas produziram tempos praticamente
   idênticos aos da v1 (todos em torno de 397–405 ms em n = 20.000) porque o GCC com `-O2`
   já aplica *loop-invariant code motion* e alocação em registradores automaticamente.
2. **Ganhos de ordem linear desaparecem no ruído (v3 e v6 no pior caso):** cortes de ordem
   Θ(n) sobre um custo total Θ(n²) — como 3n + 3 na v3 e n − 1 na v6 — representam menos
   de 0,002% das operações em n = 20.000, ficando totalmente encobertos pela variação
   normal de execução e escalonamento do sistema operacional.
3. **Efeitos de microarquitetura e compilador pesam mais que a contagem uniforme:** a regra
   da disciplina dá peso 1 a qualquer operação, mas no hardware a vetorização SLP em
   versões recentes do GCC pode causar *store-forwarding stalls* que atrasam o código em
   10 a 20× (exigindo `-fno-tree-slp-vectorize`). No sentido inverso, o deslocamento da v5
   eliminou a dependência de memória entre iterações consecutivas e gerou um ganho de tempo
   (5,42× sobre a v0) muito maior do que a queda de primitivas no vetor decrescente previa
   (2,56×).
4. **Custo prático de manter `ultima = j` (v5 × v6 no pior caso):** embora a v6 execute
   n − 1 primitivas a menos que a v5 no vetor decrescente, atualizar `ultima = j` dentro
   do laço interno e controlar o `while` dinamicamente tornou a v6 ligeiramente mais lenta
   que a v5 nesse caso extremo (136,1 ms contra 118,1 ms em n = 20.000), pois a vantagem
   real da v6 só se manifesta em entradas com trechos já ordenados.

Em resumo, a análise assintótica previu corretamente a taxa de crescimento de todas as
versões (confirmada pelo comportamento horizontal de `tempo ÷ f(n)`), mas a medição real
foi indispensável para revelar quais reduções de constante sobrevivem ao compilador e
realmente aceleram o código na CPU.