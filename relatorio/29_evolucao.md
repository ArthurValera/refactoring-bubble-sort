# Tabela de evolução

f(n) do pior caso (vetor decrescente) pela regra da disciplina, que supõe que todo `if` entra.

| versão | o que mudou | f(n) | classe Θ | f(1.000) |
|---|---|---|---|---|
| v0 | código de partida | 16n² − 11n + 2 | Θ(n²) | 15.989.002 |
| v1 | laço interno vai até n − 1 − i | 8,5n² − 2,5n + 2 | Θ(n²) | 8.497.502 |
| v2 | limite `n − 1 − i` guardado em `lim`, uma vez por passada | 7,5n² − 0,5n + 2 | Θ(n²) | 7.499.502 |
| v3 | laço externo controla `lim` direto (de n − 1 até 1): some o `i` e a última passada | 7,5n² − 3,5n − 1 | Θ(n²) | 7.496.499 |
| v4 | **[A FAZER]** | | | |
| v5 | **[A FAZER]** | | | |
| v6 | **[A FAZER]** | | | |

Na v0 nenhuma entrada faz todo `if` entrar (ver a Etapa 1). No vetor decrescente, a
contagem exata da v0 é (23n² − 13n + 4)/2 = 11.493.502 em n = 1.000; é esse valor que o
contador do código confere. Da v1 em diante a f(n) da regra é exata no vetor decrescente.
