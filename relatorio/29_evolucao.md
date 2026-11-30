# Tabela de evolução

f(n) do pior caso (vetor decrescente) pela regra da disciplina, que supõe que todo `if` entra.

| versão | o que mudou | f(n) | classe Θ | f(1.000) |
|---|---|---|---|---|
| v0 | código de partida | 16n² − 11n + 2 | Θ(n²) | 15.989.002 |
| v1 | laço interno vai até n − 1 − i | 8,5n² − 2,5n + 2 | Θ(n²) | 8.497.502 |
| v2 | limite `n − 1 − i` guardado em `lim`, uma vez por passada | 7,5n² − 0,5n + 2 | Θ(n²) | 7.499.502 |
| v3 | laço externo controla `lim` direto (de n − 1 até 1): some o `i` e a última passada | 7,5n² − 3,5n − 1 | Θ(n²) | 7.496.499 |
| v4 | leituras de `v[j]` e `v[j + 1]` guardadas em variáveis locais (`a` e `b`) | 6,5n² − 2,5n − 1 | Θ(n²) | 6.497.499 |
| v5 | deslocamento (*shift*) mantendo o maior em `atual` + parada antecipada (`trocou`) | 4,5n² + 5,5n − 7 | Θ(n²) | 4.505.493 |
| v6 | limite dinâmico pela última troca (`ultima`), eliminando `trocou` e `if/break` | 4,5n² + 4,5n − 6 | Θ(n²) | 4.504.494 |

Na v0 nenhuma entrada faz todo `if` entrar (ver a Etapa 1). No vetor decrescente, a
contagem exata da v0 é (23n² − 13n + 4)/2 = 11.493.502 em n = 1.000; é esse valor que o
contador do código confere. Da v1 em diante a f(n) da regra é exata no vetor decrescente.

No **melhor caso** (vetor já ordenado), as versões v0 a v4 continuam Θ(n²), enquanto a v5
(9n + 2) e a v6 (9n + 3) caem para **Θ(n)**.