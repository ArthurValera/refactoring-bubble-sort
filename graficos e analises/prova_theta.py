"""
Graficos da prova de Theta (Etapas 1 e 2): as tres curvas c1*g(n), f(n) e c2*g(n).

    python prova_theta.py

Gera theta_v0.png, theta_v1.png, ... nesta pasta. Cada figura tem dois paineis:
  - esquerda: n pequeno, onde da para ver ate onde o sanduiche falha e o n0;
  - direita: as mesmas curvas divididas por n^2 (n de 1 a 1.000, escala log):
    c1 e c2 viram retas e da para ver f(n)/n^2 entrar na faixa em n0 e nao sair mais.

Para acrescentar a v4, v5, v6: uma linha nova em VERSOES com a f(n) do pior caso
pela regra da disciplina, as constantes c1, c2 e o n0 da analise.
"""
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator

PASTA = Path(__file__).resolve().parent

# nome, f(n), texto da f(n), c1, c2, n0   (g(n) = n^2 em todas)
VERSOES = [
    ("v0", lambda n: 16 * n * n - 11 * n + 2,               "16n² − 11n + 2",    15, 16, 11),
    ("v1", lambda n: Fraction(17 * n * n - 5 * n + 4, 2),   "8,5n² − 2,5n + 2",   8,  9,  4),
    ("v2", lambda n: Fraction(15 * n * n - n + 4, 2),       "7,5n² − 0,5n + 2",   7,  8,  2),
    ("v3", lambda n: Fraction(15 * n * n - 7 * n - 2, 2),   "7,5n² − 3,5n − 1",   7,  8,  8),
    ("v4", lambda n: Fraction(13 * n * n - 5 * n - 2, 2),   "6,5n² − 2,5n − 1",   6,  7,  6),
    ("v5", lambda n: Fraction(9 * n * n + 11 * n - 14, 2),  "4,5n² + 5,5n − 7",   4,  5, 10),
    ("v6", lambda n: Fraction(9 * n * n + 9 * n - 12, 2),   "4,5n² + 4,5n − 6",   4,  5,  8),
]

# mesma paleta de graficos.py (validada: ver README)
COR_F, COR_C1, COR_C2 = "#257de0", "#f47230", "#00b894"
TEXTO, TEXTO_2, GRADE, FAIXA = "#191919", "#666666", "#e6e6e6", "#eef4fc"


def milhar(x, _=None):
    return f"{x:,.0f}".replace(",", ".")


def painel(ax, f, c1, c2, n0, ns, marcar):
    g = [n * n for n in ns]
    fy = [float(f(n)) for n in ns]
    lo = [c1 * x for x in g]
    hi = [c2 * x for x in g]

    # faixa do sanduiche a partir de n0
    i0 = next(i for i, n in enumerate(ns) if n >= n0)
    ax.fill_between(ns[i0:], lo[i0:], hi[i0:], color=FAIXA, linewidth=0, zorder=0)

    kw = dict(markersize=5, markeredgecolor="white", markeredgewidth=1) if marcar else {}
    ax.plot(ns, hi, color=COR_C2, linewidth=2, linestyle="--", marker="s" if marcar else None,
            label=f"c₂·g(n) = {c2}n²", **kw)
    ax.plot(ns, fy, color=COR_F, linewidth=2.2, marker="o" if marcar else None,
            label="f(n)", zorder=3, **kw)
    ax.plot(ns, lo, color=COR_C1, linewidth=2, linestyle="--", marker="^" if marcar else None,
            label=f"c₁·g(n) = {c1}n²", **kw)

    if marcar:
        ax.axvline(n0, color=TEXTO_2, linewidth=1, linestyle=":")
        ax.annotate(f"n₀ = {n0}", (n0, 0), xytext=(4, 6), textcoords="offset points",
                    fontsize=9, color=TEXTO)

    # rotulos diretos no ultimo ponto (texto em cor de texto, nao na cor da serie)
    for y, nome in ((hi[-1], "c₂·g"), (fy[-1], "f"), (lo[-1], "c₁·g")):
        ax.annotate(nome, (ns[-1], y), xytext=(6, 0), textcoords="offset points",
                    va="center", fontsize=9, color=TEXTO)

    ax.grid(axis="y", color=GRADE, linewidth=0.8)
    ax.set_axisbelow(True)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color("#bbbbbb")
    ax.tick_params(colors=TEXTO_2, labelsize=8.5)
    ax.yaxis.set_major_formatter(FuncFormatter(milhar))
    ax.xaxis.set_major_formatter(FuncFormatter(milhar))
    ax.set_xlabel("n", color=TEXTO_2)
    ax.set_ylim(bottom=0)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_xlim(ns[0] - 0.02 * ns[-1], ns[-1] * 1.12)


def painel_razao(ax, f, c1, c2, n0):
    """f(n)/n^2 entre as retas c1 e c2."""
    ns = sorted({max(1, round(1000 ** (k / 200))) for k in range(201)})
    r = [float(f(n)) / (n * n) for n in ns]
    ax.axhspan(c1, c2, xmin=0, xmax=1, color=FAIXA, linewidth=0, zorder=0)
    ax.axhline(c2, color=COR_C2, linewidth=2, linestyle="--", label=f"c₂ = {c2}")
    ax.axhline(c1, color=COR_C1, linewidth=2, linestyle="--", label=f"c₁ = {c1}")
    ax.plot(ns, r, color=COR_F, linewidth=2.2, label="f(n) / n²", zorder=3)
    ax.axvline(n0, color=TEXTO_2, linewidth=1, linestyle=":")
    ax.set_xscale("log")
    ax.set_xlim(1, 1000)
    baixo = min(c1 - 1, min(r) - 0.5)
    ax.set_ylim(baixo, max(c2 + 1, max(r) + 0.5))
    ax.annotate(f"n₀ = {n0}", (n0, baixo), xytext=(4, 6), textcoords="offset points",
                fontsize=9, color=TEXTO)
    ax.annotate("f(1.000)/1.000² = " + f"{r[-1]:.4f}".replace(".", ","), (1000, r[-1]),
                xytext=(-6, -14), textcoords="offset points", ha="right",
                fontsize=9, color=TEXTO)
    ax.xaxis.set_major_formatter(FuncFormatter(milhar))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{y:g}".replace(".", ",")))
    ax.grid(axis="y", color=GRADE, linewidth=0.8)
    ax.set_axisbelow(True)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color("#bbbbbb")
    ax.tick_params(colors=TEXTO_2, labelsize=8.5)
    ax.set_xlabel("n (escala log)", color=TEXTO_2)
    ax.set_ylabel("primitivas ÷ n²", color=TEXTO_2)
    ax.legend(frameon=False, loc="lower right", fontsize=9, labelcolor=TEXTO)


def figura(nome, f, texto_f, c1, c2, n0):
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.6), dpi=150)
    fig.patch.set_facecolor("white")

    n_peq = max(12, 2 * n0 + 4)
    painel(a, f, c1, c2, n0, list(range(1, n_peq + 1)), marcar=True)
    a.set_title(f"n de 1 a {n_peq}: o sanduíche vale a partir de n₀ = {n0}",
                loc="left", fontsize=10, color=TEXTO_2)
    a.set_ylabel("primitivas", color=TEXTO_2)

    painel_razao(b, f, c1, c2, n0)
    b.set_title("tudo dividido por n²: a partir de n₀, f(n)/n² fica entre c₁ e c₂",
                loc="left", fontsize=10, color=TEXTO_2)

    a.legend(frameon=False, loc="upper left", fontsize=9, labelcolor=TEXTO)
    fig.suptitle(f"Prova de Θ da {nome}: f(n) = {texto_f} = Θ(n²)",
                 x=0.01, ha="left", fontsize=13, fontweight="bold", color=TEXTO)
    fig.tight_layout()
    saida = PASTA / f"theta_{nome}.png"
    fig.savefig(saida, facecolor="white")
    plt.close(fig)
    print(f"gerado: {saida}")


def confere(nome, f, c1, c2, n0):
    """Confere numericamente que o sanduiche vale de n0 ate 100.000 e falha em n0 - 1."""
    for n in range(n0, 100_001):
        assert c1 * n * n <= f(n) <= c2 * n * n, (nome, n)
    if n0 > 1:
        m = n0 - 1
        assert not (c1 * m * m <= f(m) <= c2 * m * m), (nome, "n0 nao e o menor")


if __name__ == "__main__":
    for nome, f, texto_f, c1, c2, n0 in VERSOES:
        confere(nome, f, c1, c2, n0)
        figura(nome, f, texto_f, c1, c2, n0)
