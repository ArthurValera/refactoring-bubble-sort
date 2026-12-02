"""
Gera os graficos da Etapa 4 a partir de resultados.csv (saida do experimento.exe).

    python graficos.py            (rodar de dentro da pasta graficos/ ou de qualquer lugar)

Saidas (nesta mesma pasta):
    tempo_x_n.png          tempo (mediana) x n, todas as versoes no mesmo plano
    tempo_por_f_x_n.png    tempo / f(n) x n  (se a analise estiver certa, fica parado)

Tambem imprime o ganho total (v0 / ultima versao) no maior n que as duas rodaram.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

PASTA = Path(__file__).resolve().parent
CSV = PASTA / "resultados.csv"

# Ordem fixa de cores (uma por versao, nunca reciclada) e marcadores
# diferentes para nao depender so da cor.
CORES = ["#257de0", "#f47230", "#00b894", "#f2a600",
         "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
MARCADORES = ["o", "s", "^", "D", "v", "P", "X", "*"]

TEXTO = "#191919"
TEXTO_2 = "#666666"
GRADE = "#e6e6e6"


def le_csv(caminho):
    """Le o CSV aceitando UTF-8 ou UTF-16 (o '>' do PowerShell 5 grava UTF-16)."""
    bruto = caminho.read_bytes()
    if bruto[:2] in (b"\xff\xfe", b"\xfe\xff"):
        texto = bruto.decode("utf-16")
    else:
        texto = bruto.decode("utf-8-sig")

    dados = {}
    linhas = [l.strip() for l in texto.splitlines() if l.strip()]
    cabecalho = linhas[0].split(";")
    for linha in linhas[1:]:
        campos = linha.split(";")
        if len(campos) != len(cabecalho):
            continue                      # ignora linhas que nao sao do CSV
        r = dict(zip(cabecalho, campos))
        dados.setdefault(r["versao"], []).append({
            "n": int(r["n"]),
            "ms": float(r["mediana_ms"]),
            "f": int(r["f(n)"]),
            "bate": r["bate"],
            "ns_prim": float(r["ns_por_primitiva"]),
        })
    for v in dados.values():
        v.sort(key=lambda r: r["n"])
    return dados


def estilo(ax, titulo, subtitulo, ylabel):
    ax.set_title(titulo, loc="left", fontsize=13, color=TEXTO, pad=24, fontweight="bold")
    ax.text(0, 1.02, subtitulo, transform=ax.transAxes, fontsize=9.5, color=TEXTO_2)
    ax.set_xlabel("n (tamanho do vetor, ordem decrescente)", color=TEXTO_2)
    ax.set_ylabel(ylabel, color=TEXTO_2)
    ax.grid(axis="y", color=GRADE, linewidth=0.8)
    ax.set_axisbelow(True)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color("#bbbbbb")
    ax.tick_params(colors=TEXTO_2)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{y:g}".replace(".", ",")))
    ax.set_ylim(bottom=0)


def plota(dados, campo, arquivo, titulo, subtitulo, ylabel, fmt_rotulo, pos_legenda):
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=150)
    fig.patch.set_facecolor("white")

    rotulos = []
    for k, (versao, linhas) in enumerate(dados.items()):
        xs = [r["n"] for r in linhas]
        ys = [r[campo] for r in linhas]
        cor = CORES[k % len(CORES)]
        ax.plot(xs, ys, color=cor, linewidth=2, marker=MARCADORES[k % len(MARCADORES)],
                markersize=6, markeredgecolor="white", markeredgewidth=1.2, label=versao)
        rotulos.append((ys[-1], xs[-1], f"{versao}  {fmt_rotulo(ys[-1])}"))

    estilo(ax, titulo, subtitulo, ylabel)

    # rotulo direto no ultimo ponto (nome da versao + valor), em cor de texto.
    # Quando versoes terminam quase no mesmo valor, empurra os rotulos para
    # nao ficarem um em cima do outro (a linha fina liga rotulo e ponto).
    y0, y1 = ax.get_ylim()
    gap = 0.045 * (y1 - y0)
    rotulos.sort()
    pos = []
    for y, _, _ in rotulos:
        pos.append(max(y, pos[-1] + gap) if pos else y)
    excesso = pos[-1] - (y1 - gap / 2) if pos else 0
    if excesso > 0:
        pos = [p - excesso for p in pos]
    for (y, x, texto), py in zip(rotulos, pos):
        ax.annotate(texto, (x, y), xytext=(x * 1.04, py), textcoords="data",
                    xycoords="data", va="center", ha="left", fontsize=9.5, color=TEXTO,
                    annotation_clip=False,
                    arrowprops=dict(arrowstyle="-", color="#bbbbbb", linewidth=0.8,
                                    shrinkA=2, shrinkB=4, relpos=(0, 0.5)) if abs(py - y) > gap * 0.3 else None)
    n_max = max(r["n"] for ls in dados.values() for r in ls)
    ax.set_xlim(0, n_max * 1.22)          # folga a direita para os rotulos
    ax.legend(frameon=False, loc=pos_legenda, labelcolor=TEXTO, ncol=4 if "lower" in pos_legenda else 1)
    fig.tight_layout()
    fig.savefig(PASTA / arquivo, facecolor="white")
    plt.close(fig)
    print(f"gerado: {PASTA / arquivo}")


def main():
    dados = le_csv(CSV)
    if not dados:
        raise SystemExit(f"nenhum dado em {CSV}")

    nao_bate = [(v, r["n"]) for v, ls in dados.items() for r in ls if r["bate"] != "sim"]
    if nao_bate:
        print("ATENCAO: contador diferente da f(n) em:", nao_bate)

    versoes = list(dados)
    primeira, ultima = versoes[0], versoes[-1]
    ns_primeira = {r["n"]: r for r in dados[primeira]}
    comuns = [r for r in dados[ultima] if r["n"] in ns_primeira]
    sub_tempo = "Mediana de 5 repetições, vetor em ordem decrescente (pior caso)"
    if len(versoes) > 1 and comuns:
        r_ult = comuns[-1]
        n = r_ult["n"]
        ganho = ns_primeira[n]["ms"] / r_ult["ms"]
        print(f"ganho total: {ultima} e {ganho:.2f}x mais rapida que {primeira} em n = {n}")
        sub_tempo += f" · em n = {n:,}".replace(",", ".") + \
                     f", {ultima} é {ganho:.2f}× mais rápida que {primeira}".replace(".", ",", 1)

    plota(dados, "ms", "tempo_x_n.png",
          "Tempo de execução × n", sub_tempo, "tempo (ms)",
          lambda y: f"{y:.1f} ms".replace(".", ","), "upper left")

    plota(dados, "ns_prim", "tempo_por_f_x_n.png",
          "Tempo ÷ f(n) × n",
          "Tempo por primitiva prevista. Se a f(n) está certa, a curva fica parada (horizontal)",
          "tempo ÷ f(n) (ns por primitiva)",
          lambda y: f"{y:.4f} ns".replace(".", ","), "lower left")


if __name__ == "__main__":
    main()