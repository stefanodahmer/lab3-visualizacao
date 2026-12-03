"""
Lab 3 - Visualização (INF01047)

Trajetórias de PIB per capita x expectativa de vida (1952-2007) no dataset
Gapminder. Destaca países do sul da África, que entre 1987 e 2002 perderam
muitos anos de expectativa de vida sem que o PIB per capita caísse.

Dependências: pip install gapminder pandas matplotlib
Uso:          python plot.py   (gera vis-gapminder.png e vis-gapminder.svg)
"""

import importlib.util
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd

# Lê o CSV que vem dentro do pacote 'gapminder' sem importá-lo: o __init__ do
# pacote usa pkg_resources, que não existe mais no setuptools recente.
_pacote = importlib.util.find_spec("gapminder")
if _pacote is None:
    raise SystemExit("Pacote 'gapminder' não encontrado. Rode: pip install gapminder")
df = pd.read_csv(Path(_pacote.submodule_search_locations[0]) / "gapminder.csv")

DESTAQUES = {
    # país: (rótulo, cor)
    "Botswana": ("Botsuana", "#d62728"),       # vermelho
    "South Africa": ("África do Sul", "#1f77b4"),  # azul
    "Zimbabwe": ("Zimbábue", "#2ca02c"),       # verde
    "Swaziland": ("Essuatíni", "#9467bd"),     # roxo
    "Lesotho": ("Lesoto", "#ff7f0e"),          # laranja
}
ANO_PICO, ANO_VALE = 1987, 2002

fig, ax = plt.subplots(figsize=(11, 6.8), dpi=150)

# --- Contexto: todos os outros países em cinza claro -------------------------
for pais, d in df[~df.country.isin(DESTAQUES)].groupby("country"):
    d = d.sort_values("year")
    ax.plot(d.gdpPercap, d.lifeExp, color="#c9c9c9", lw=0.7, alpha=0.6, zorder=1)

# --- Referência: mediana mundial a cada ano ----------------------------------
med = df.groupby("year")[["gdpPercap", "lifeExp"]].median()
ax.plot(med.gdpPercap, med.lifeExp, color="#222222", lw=2.2, ls="--", zorder=3,
        label="Mediana mundial")
ax.annotate("1952", (med.gdpPercap.iloc[0], med.lifeExp.iloc[0]),
            xytext=(-8, -14), textcoords="offset points", fontsize=8.5, color="#222222")
ax.annotate("2007", (med.gdpPercap.iloc[-1], med.lifeExp.iloc[-1]),
            xytext=(6, 4), textcoords="offset points", fontsize=8.5, color="#222222")

# --- Destaques: países do sul da África --------------------------------------
for pais, (rotulo, cor) in DESTAQUES.items():
    d = df[df.country == pais].sort_values("year")
    ax.plot(d.gdpPercap, d.lifeExp, color=cor, lw=2.4, zorder=4, label=rotulo,
            marker="o", ms=3.2)
    # setinha indicando o sentido do tempo no último segmento
    a, b = d.iloc[-2], d.iloc[-1]
    ax.annotate("", xy=(b.gdpPercap, b.lifeExp), xytext=(a.gdpPercap, a.lifeExp),
                arrowprops=dict(arrowstyle="-|>", color=cor, lw=2.4, mutation_scale=14),
                zorder=5)
    # marca o pico (1987) com círculo vazado
    p = d[d.year == ANO_PICO].iloc[0]
    ax.scatter(p.gdpPercap, p.lifeExp, s=70, facecolor="white", edgecolor=cor,
               lw=2, zorder=6)

# --- Anotação principal: Botsuana --------------------------------------------
bw = df[df.country == "Botswana"].set_index("year")
x0, y0 = bw.loc[ANO_PICO, ["gdpPercap", "lifeExp"]]
x1, y1 = bw.loc[ANO_VALE, ["gdpPercap", "lifeExp"]]
ax.annotate(
    f"Botsuana, {ANO_PICO}→{ANO_VALE}:\n"
    f"PIB per capita {x1 / x0:.1f}×".replace(".", ",") + f" maior,\n"
    f"expectativa de vida {y0 - y1:.0f} anos menor",
    xy=(x1, y1), xytext=(14500, 33.5),
    fontsize=10, color=DESTAQUES["Botswana"][1], fontweight="bold",
    arrowprops=dict(arrowstyle="->", color=DESTAQUES["Botswana"][1], lw=1.3,
                    connectionstyle="arc3,rad=-0.2"),
    zorder=7,
)

# --- Eixos, legenda, títulos --------------------------------------------------
ax.set_xscale("log")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(
    lambda v, _: f"US$ {v:,.0f}".replace(",", ".")))
ax.set_xlim(250, 60000)
ax.set_xticks([500, 1000, 2000, 5000, 10000, 20000, 50000])
ax.xaxis.set_minor_formatter(mticker.NullFormatter())
ax.set_ylim(28, 84)
ax.set_xlabel("PIB per capita (US$ de 2005, ajustado por PPC, escala log)", fontsize=11)
ax.set_ylabel("Expectativa de vida ao nascer (anos)", fontsize=11)
ax.grid(True, which="major", color="#eeeeee", lw=0.8)
ax.spines[["top", "right"]].set_visible(False)

handles, labels = ax.get_legend_handles_labels()
handles.append(plt.Line2D([], [], color="#c9c9c9", lw=1.5))
labels.append("Demais 137 países")
handles.append(plt.Line2D([], [], ls="", marker="o", mfc="white", mec="#555555",
                          mew=2, ms=7))
labels.append(f"Posição em {ANO_PICO}")
ax.legend(handles, labels, loc="upper left", frameon=False, fontsize=9.5,
          title="Trajetórias 1952 → 2007", title_fontsize=10)

fig.suptitle("No sul da África, ficar mais rico não impediu a vida de encurtar",
             x=0.075, ha="left", fontsize=15, fontweight="bold")
ax.set_title("Trajetória de cada país entre 1952 e 2007 (um ponto a cada 5 anos)",
             loc="left", fontsize=10.5, color="#555555")
fig.text(0.075, 0.01, "Fonte: Gapminder (gapminder.org), via pacote Python 'gapminder'",
         fontsize=8, color="#777777")

fig.tight_layout(rect=(0, 0.02, 1, 1))
fig.savefig("vis-gapminder.png")
fig.savefig("vis-gapminder.svg")
print("Salvo: vis-gapminder.png / vis-gapminder.svg")
