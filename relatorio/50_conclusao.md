# Etapa 5 · Conclusão

**[A FAZER quando a v6 estiver pronta.]** O enunciado pede para responder:

- Qual refatoração rendeu mais e por quê? Alguma mudou a classe, ou todas só as constantes?
- Onde a medição e a teoria discordaram (cache, compilador, linguagem) e qual a explicação?

Pontos já levantados com v0–v3 (detalhes na seção "Teoria × medição" da Etapa 4):

- Até a v3, a que mais rendeu foi a **v1** (constante de 16 para 8,5 e tempo 1,88× menor),
  porque é a única que corta **comparações**. Nenhuma mudou a classe: todas são Θ(n²).
- O compilador (`-O2`) já fazia sozinho a refatoração da v2 (código de máquina idêntico ao
  da v1), então ela reduziu a f(n) sem mudar o tempo.
- A vetorização SLP do GCC 15 deixava tudo de 10 a 20× mais lento (*store-forwarding
  stall*); foi desligada com `-fno-tree-slp-vectorize` para todas as versões.
- A regra de contagem dá peso 9 à troca, mas no processador ela custa pouco mais que uma
  comparação sem troca. Por isso o tempo segue o número de comparações, e não o de primitivas.
