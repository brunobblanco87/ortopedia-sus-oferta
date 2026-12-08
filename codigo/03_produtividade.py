"""Razão produção ambulatorial / médicos ortopedistas (média anual), por UF e por região, 2012-2022.
Região e Brasil: produção total / médicos totais."""
import pandas as pd
from comum import dados, ANOS
D = dados("../dados/dados.xlsx"); prod, med, reg = D["prod"][ANOS], D["med"][ANOS], D["reg"]
uf = (prod / med).round(0); uf.insert(0, "regiao", reg)
uf["var_2012_2022_pct"] = ((uf[2022] / uf[2012] - 1) * 100).round(1)
uf.to_csv("../resultados/produtividade_uf.csv")
r = (prod.groupby(reg).sum() / med.groupby(reg).sum()).round(0)
r.loc["Brasil"] = (prod.sum() / med.sum()).round(0)
r["var_2012_2022_pct"] = ((r[2022] / r[2012] - 1) * 100).round(1)
r.to_csv("../resultados/produtividade_regiao.csv")
print(r.to_string())
