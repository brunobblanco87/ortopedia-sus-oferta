"""Figura 4: perfil da produção ambulatorial por grupo de procedimento, por UF, soma 2012-2022 (escala de cinza)."""
import pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
d = pd.read_csv("../resultados/sia_grupos_uf_ano.csv")
d = d[d.grupo.str.match(r"^0[1-8] ") & d.ano.between(2012, 2022)]
cat = {"03": "Procedimentos clínicos", "02": "Procedimentos com finalidade diagnóstica",
       "04": "Procedimentos cirúrgicos", "08": "Ações complementares da atenção à saúde"}
OUT = "Outros (promoção e prevenção; órteses, próteses e materiais; transplantes)"
d["cat"] = d.grupo.str[:2].map(cat).fillna(OUT)
t = d.groupby(["uf", "cat"]).qtd.sum().unstack(fill_value=0)
tot = t.sum(axis=1).sort_values(ascending=False)
p = t.loc[tot.index].div(tot, axis=0) * 100
ordem = list(cat.values())[:1] + [cat["02"], cat["04"], cat["08"], OUT]
estilo = dict(zip(ordem, [("0.85", ""), ("0.35", ""), ("white", "////"), ("white", "...."), ("black", "")]))
p[ordem].round(4).to_csv("../resultados/figura4_dados.csv")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "hatch.linewidth": 0.6})
fig, ax = plt.subplots(figsize=(11, 5.6)); base = pd.Series(0.0, index=p.index)
for c in ordem:
    cor, h = estilo[c]
    ax.bar(range(len(p)), p[c], bottom=base, color=cor, hatch=h, edgecolor="black", linewidth=0.4, width=0.75, label=c); base += p[c]
ax.set_xticks(range(len(p))); ax.set_xticklabels(p.index, rotation=90)
ax.set_ylim(0, 100); ax.set_ylabel("Proporção da produção ambulatorial (%)"); ax.spines[["top", "right"]].set_visible(False)
for i, v in enumerate(tot): ax.text(i, 101.5, f"{v/1e6:.1f}".replace(".", ","), ha="center", va="bottom", fontsize=7, rotation=90)
ax.text(-0.6, 101.5, "Milhões:", ha="right", va="bottom", fontsize=7)
fig.subplots_adjust(bottom=0.36, top=0.9, left=0.07, right=0.99)
fig.legend(*ax.get_legend_handles_labels(), loc="lower center", ncol=2, frameon=False, fontsize=8)
fig.savefig("../figuras/figura4_perfil_producao.png", dpi=300)
print(p[ordem].round(1).to_string())
