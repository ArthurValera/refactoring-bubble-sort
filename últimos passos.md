# ⚠️ ÚLTIMOS PASSOS — APAGAR ESTE ARQUIVO ANTES DO COMMIT FINAL ⚠️

> **IMPORTANTE:** Este arquivo é apenas um guia temporário de passagem de bastão para
> finalizar o experimento e gerar o PDF entregável. **Ele NÃO faz parte da entrega** e
> **DEVE ser removido (`rm "últimos passos.md"`) antes do commit final / zip para o professor.**

---

## Resumo: o que já está pronto vs. o que falta

- **Etapa 1 (Análise da v0):** ✅ Concluída (`relatorio/10_analise_v0.md` e `theta_v0.png`).
- **Etapa 2 (6 refatorações cumulativas):** ✅ Concluída (`codigos/v1.c` a `v6.c`, `relatorio/21_v1.md` a `26_v6.md`, `29_evolucao.md` e `theta_v1.png` a `theta_v6.png`).
- **Etapa 3 (Testes de correção):** ✅ Concluída (`codigos/teste.c` com 2.307 entradas + conferência dos contadores; `relatorio/30_testes.md`).
- **Etapa 4 (Experimento):** ⏳ **Falta rodar na máquina definitiva do grupo**, gerar os 2 gráficos finais e preencher `relatorio/40_experimento.md`.
- **Etapa 5 (Conclusão e relatório PDF):** ⏳ **Falta preencher os números finais** em `relatorio/50_conclusao.md`, colocar os nomes do grupo em `gera_relatorio.py` e gerar `relatorio.pdf`.

---

## Passo a passo para finalizar (na máquina definitiva)

Todas as versões (`v0` a `v6`) **precisam ser medidas na mesma máquina, com a mesma entrada e as mesmas flags de compilação**. Recomenda-se rodar no **Linux ou Ubuntu (WSL)** com programas pesados fechados.

### 1. Compilar e validar os testes na máquina definitiva

Na raiz do projeto:

```bash
make clean && make
./teste
```

**Conferir:** deve exibir `equivalencia: 2307 entradas testadas em 7 versoes`, `OK` de `contador v0` até `contador v6` e terminar com `TUDO OK`.

---

### 2. Rodar o experimento completo (`v0` a `v6`)

```bash
taskset -c 0 ./experimento > "graficos e analises/resultados.csv"
```

- Se quiser reduzir picos de ruído causados por oscilação de frequência da CPU, rode 2 ou 3 vezes e mantenha a rodada mais estável.
- **Conferir:** abra `graficos e analises/resultados.csv` e verifique se existem **56 linhas de dados** (7 versões × 8 tamanhos) e se a coluna `bate` está `sim` em **todas** as linhas.

---

### 3. Gerar os gráficos oficiais (Etapas 2 e 4)

Se ainda não tiver o ambiente virtual Python criado nessa máquina:

```bash
python3 -m venv .venv
.venv/bin/pip install matplotlib markdown weasyprint
```

*(No Ubuntu/WSL, se der erro ao criar a `.venv`, rode `sudo apt update && sudo apt install -y python3-venv` antes.)*

Gere os gráficos:

```bash
.venv/bin/python "graficos e analises/prova_theta.py"
.venv/bin/python "graficos e analises/graficos.py"
```

**Conferir visualmente** as imagens em `graficos e analises/`:
- `tempo_x_n.png`: todas as 7 curvas legíveis, sem rótulos sobrepostos, com o ganho total no subtítulo.
- `tempo_por_f_x_n.png`: curvas tendendo à horizontal nos maiores `n`, legenda sem cobrir os rótulos da direita.
- `theta_v0.png` até `theta_v6.png`: todos presentes na pasta.

---

### 4. Coletar as especificações da máquina usada

Anote os dados do ambiente (exigência da seção 5 do enunciado):

```bash
lscpu | grep "Model name"     # processador
free -h                       # memória RAM
lsb_release -d                # sistema operacional
gcc --version | head -n 1     # versão do compilador
```

---

### 5. Preencher os marcadores `[PREENCHER]` nos arquivos do relatório

Procure todos os `[PREENCHER]` e `[A FAZER]` no projeto:

```bash
grep -rn "PREENCHER\|A FAZER" relatorio/ gera_relatorio.py
```

1. **`relatorio/40_experimento.md`:**
   - Preencher a tabela **Ambiente** com os dados do passo 4.
   - Copiar os valores de `mediana_ms` e `ns_por_primitiva` do `graficos e analises/resultados.csv` para as tabelas **Tempos (mediana, ms)** e **Tempo ÷ f(n) (ns por primitiva)** (usando vírgula como separador decimal).
   - Calcular e preencher a tabela **Ganho total** em `n = 20.000` (`tempo_v0 / tempo_vX`) e o texto acima dela.
   - Revisar o item 4 de **Teoria × medição** para garantir que o texto bate exatamente com o comportamento observado entre `v5` e `v6` nessa máquina.
2. **`relatorio/50_conclusao.md`:**
   - Preencher os tempos de `v4`/`v5` e os fatores de ganho (`v6` sobre `v0` e, se for o caso, `v5` sobre `v0`).
   - Revisar o item 4 de acordo com o resultado real de `v5 × v6`.
3. **`gera_relatorio.py`:**
   - Substituir `GRUPO = "[nomes do grupo]"` na linha 22 pelos nomes completos dos integrantes do grupo.
4. **`README.md`:**
   - Atualizar o quadro "Estado do projeto" marcando Etapas 4, 5 e Relatório como **feitas** e removendo a seção "Checklist para fechar na máquina definitiva".

---

### 6. Gerar e revisar o `relatorio.pdf`

```bash
.venv/bin/python gera_relatorio.py
```

Abra `relatorio.pdf` na raiz e faça uma revisão completa:
- [ ] Capa com nomes corretos do grupo, nome do professor e data.
- [ ] Sumário listando todas as seções na ordem do enunciado (Etapa 1 → v1..v6 + Tabela de Evolução → Etapa 3 → Etapa 4 → Etapa 5).
- [ ] Nenhum texto `[PREENCHER]`, `[A FAZER]` ou `[nomes do grupo]` sobrando.
- [ ] Todas as imagens (`theta_v0`..`v6`, `tempo_x_n`, `tempo_por_f_x_n`) carregaram corretamente e estão legíveis.

---

### 7. Limpeza final e envio (OBRIGATÓRIO)

1. **APAGUE ESTE ARQUIVO (`últimos passos.md`):**
   ```bash
   rm "últimos passos.md"
   ```
2. **Limpe os binários compilados** para manter o repositório limpo:
   ```bash
   make clean
   ```
3. **Verifique o `git status`:**
   ```bash
   git status
   ```
   - Confirme que `últimos passos.md` foi removido.
   - Confirme que `.venv/`, `teste`, `experimento` e `*.exe` **não** estão sendo rastreados.
   - Confirme que `relatorio.pdf`, `graficos e analises/resultados.csv`, os `.png` atualizados e todos os `.md` de `relatorio/` estão incluídos.
4. **Faça o commit final e envie para o GitHub:**
   ```bash
   git add .
   git commit -m "Finaliza experimento definitivo, conclusao e relatorio.pdf"
   git push
   ```
5. **Se a entrega exigir pasta compactada (`.zip`):** compacte o repositório **sem** as pastas `.git/` e `.venv/` e sem os executáveis compilados.