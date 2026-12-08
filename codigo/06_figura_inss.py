"""Figura 1: benefícios por incapacidade temporária (total e ortopédicos) e proporção em 2012 e 2022.
Lê resultados/inss_beneficios_anual_2012_2022.csv"""
import sys, pandas as pd, matplotlib, matplotlib.ticker
matplotlib.use("Agg"); import matplotlib.pyplot as plt
r = pd.read_csv("../resultados/inss_beneficios_anual_2012_2022.csv", index_col=0); s = "../figuras/figura1_inss"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig = plt.figure(figsize=(11, 4.8))
ax = fig.add_axes([0.07, 0.14, 0.55, 0.76])
ax.plot(r.index, r.total/1e6, "-o", color="black", ms=4, label="Total de benefícios")
ax.plot(r.index, r.ortopedicos/1e6, "--s", color="0.45", ms=4, label="Benefícios por condições ortopédicas")
ax.set_ylim(0, 3); ax.set_ylabel("Benefícios concedidos (milhões)"); ax.set_xticks(r.index[::2]); ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p: f"{v:.1f}".replace(".", ",")))
ax.spines[["top","right"]].set_visible(False); ax.legend(frameon=False, loc="lower left")
ax.set_title("A", loc="left", fontweight="bold")
fmt = lambda p: f"{p:.1f}%".replace(".", ",")
for k, (ano, y) in enumerate(((2012, 0.53), (2022, 0.08))):
    a = fig.add_axes([0.66, y, 0.32, 0.38])
    o = r.loc[ano, "ortopedicos"]; n = r.loc[ano, "total"] - o
    w, t, at = a.pie([o, n], colors=["0.35", "0.85"], startangle=90, counterclock=False,
                     autopct=fmt, pctdistance=0.55, wedgeprops=dict(edgecolor="white", linewidth=1),
                     textprops=dict(fontsize=12, fontweight="bold"))
    at[0].set_color("white"); at[1].set_color("black")
    a.set_title(str(ano), fontsize=11)
    if k == 0: a.text(-1.9, 1.25, "B", fontweight="bold", fontsize=11)
fig.legend(handles=w, labels=["Ortopédicos", "Não ortopédicos"], loc="lower right", bbox_to_anchor=(0.99, 0.0), frameon=False, fontsize=9)
fig.savefig(s+".png", dpi=300)
