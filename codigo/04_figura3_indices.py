"""Figura 3: índices (2012 = 100) de médicos, médicos SUS, produção e razão, Brasil e regiões."""
import pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from comum import dados, ANOS
D = dados("../dados/dados.xlsx"); reg = D["reg"]
def agrega(k):
    a = D[k][ANOS].groupby(reg).sum(); a.loc["Brasil"] = D[k][ANOS].sum(); return a
med, sus, prod = agrega("med"), agrega("sus"), agrega("prod"); raz = prod / med
idx = lambda s: s.div(s[2012], axis=0) * 100
series = [(idx(med), "Médicos ortopedistas", "-o", "black"), (idx(sus), "Médicos ortopedistas no SUS", "--s", "0.4"),
          (idx(prod), "Produção ambulatorial", ":^", "0.55"), (idx(raz), "Razão produção/médico", "-D", "0.25")]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
fig, axs = plt.subplots(2, 3, figsize=(11, 6.5), sharey=True)
for ax, g in zip(axs.flat, ["Brasil", "Norte", "Nordeste", "Sudeste", "Sul", "Centro-Oeste"]):
    for s, lab, m, c in series: ax.plot(ANOS, s.loc[g], m, color=c, ms=3, lw=1.2, label=lab)
    ax.axhline(100, color="0.8", lw=0.6); ax.set_title(g); ax.set_xticks([2012, 2015, 2018, 2022])
    ax.spines[["top", "right"]].set_visible(False)
for ax in axs[:, 0]: ax.set_ylabel("Índice (2012 = 100)")
fig.legend(*axs[0, 0].get_legend_handles_labels(), loc="lower center", ncol=4, frameon=False)
fig.tight_layout(rect=(0, 0.06, 1, 1))
fig.savefig("../figuras/figura3_indices_regiao.png", dpi=300)
