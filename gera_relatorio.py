"""
Junta as secoes de relatorio/ num unico relatorio.pdf (na raiz do projeto).

    .venv/bin/python gera_relatorio.py

Cada arquivo relatorio/NN_*.md e uma secao; entram em ordem pelo numero do nome:
  10 analise da v0 | 20-29 refatoracoes (21_v1 a 26_v6, 29 tabela de evolucao)
  30 testes | 40 experimento | 50 conclusao

Precisa de: pip install markdown weasyprint
"""
import re
from datetime import date
from pathlib import Path

import markdown
from weasyprint import HTML

RAIZ = Path(__file__).resolve().parent
PASTA = RAIZ / "relatorio"
SAIDA = RAIZ / "relatorio.pdf"

GRUPO = "Arthur Valera de Castro Guerra, Hennan Heim Falcão, Guilherme Mendonça Silva, Caio Alves de Medeiros"

CSS = """
@page { size: A4; margin: 2cm 1.8cm;
        @bottom-right { content: counter(page); font-size: 9pt; color: #666; } }
@page :first { @bottom-right { content: none; } }
body { font-family: "DejaVu Sans", "Liberation Sans", Arial, sans-serif; font-size: 10.5pt;
       line-height: 1.45; color: #191919; }
.capa { page-break-after: always; padding-top: 6cm; }
.capa .disc { font-size: 11pt; color: #555; letter-spacing: 0.05em; text-transform: uppercase; }
.capa h1 { font-size: 26pt; margin: 0.3em 0 0.2em; border: none; page-break-before: auto; }
.capa .sub { font-size: 13pt; color: #444; margin-bottom: 3cm; }
.capa p { margin: 0.2em 0; }
.sumario { page-break-after: always; }
.sumario h1 { page-break-before: auto; }
.sumario a { color: #191919; text-decoration: none; }
.sumario a::after { content: leader('.') target-counter(attr(href), page); }
.sumario li { list-style: none; margin: 0.35em 0; }
.sumario ul { padding-left: 0; }
h1 { font-size: 17pt; margin: 0 0 0.6em; page-break-before: always; }
h2 { font-size: 13pt; margin: 1.3em 0 0.5em; border-bottom: 1px solid #ddd; padding-bottom: 3px; }
h3 { font-size: 11.5pt; margin: 1.1em 0 0.4em; }
code, pre { font-family: "DejaVu Sans Mono", "Liberation Mono", monospace; font-size: 9pt; }
pre { background: #f5f6f8; border: 1px solid #e3e5e8; border-radius: 4px; padding: 8px 10px;
      white-space: pre-wrap; page-break-inside: avoid; }
p code, li code, td code { background: #f0f1f3; padding: 0 3px; border-radius: 3px; }
table { border-collapse: collapse; margin: 0.6em 0; page-break-inside: avoid; }
th, td { border: 1px solid #d5d8dc; padding: 3px 9px; text-align: right; }
th { background: #f0f2f5; }
td:first-child, th:first-child { text-align: left; }
img { display: block; width: 92%; margin: 0.4em auto 0.2em; page-break-inside: avoid; }
p > em:only-child { color: #555; font-size: 9.5pt; }
"""


def main():
    secoes = sorted(PASTA.glob("[0-9][0-9]_*.md"))
    corpo, itens = [], []
    for k, md in enumerate(secoes):
        html = markdown.markdown(md.read_text(encoding="utf-8"),
                                 extensions=["tables", "fenced_code"])
        m = re.search(r"<h1>(.*?)</h1>", html)
        if m:
            ancora = f"s{k}"
            html = html.replace("<h1>", f'<h1 id="{ancora}">', 1)
            itens.append(f'<li><a href="#{ancora}">{m.group(1)}</a></li>')
        corpo.append(html)

    capa = f"""
    <div class="capa">
      <div class="disc">Complexidade de Algoritmos · Projeto prático</div>
      <h1>Bubble Sort: análise e refatoração</h1>
      <div class="sub">Tema 1 · linguagem C</div>
      <p><b>Grupo:</b> {GRUPO}</p>
      <p><b>Professor:</b> Prof. Dr. Leonardo Angelo</p>
      <p><b>Data:</b> {date.today().strftime('%d/%m/%Y')}</p>
    </div>
    <div class="sumario"><h1>Sumário</h1><ul>{''.join(itens)}</ul></div>
    """
    doc = (f'<!doctype html><html lang="pt-br"><head><meta charset="utf-8">'
           f"<style>{CSS}</style></head><body>{capa}{''.join(corpo)}</body></html>")
    HTML(string=doc, base_url=str(PASTA) + "/").write_pdf(SAIDA)
    print(f"gerado: {SAIDA.relative_to(RAIZ)} ({len(secoes)} secoes)")


if __name__ == "__main__":
    main()