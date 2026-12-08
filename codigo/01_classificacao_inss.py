"""Série anual de benefícios por incapacidade temporária concedidos pelo INSS, total e por condições
ortopédicas (classificação dos códigos CID-10 definida pela equipe do estudo), 2012-2022."""
import pandas as pd
B = "../dados/"
cl = pd.read_csv(B + "classificacao_cid10_ortopedia.csv")
d = pd.read_csv(B + "inss_beneficios_cid10_2010_2023.csv", skiprows=1)
d = d[d.CID10.astype(str).str.match(r"^[A-Z]\d\d$")]
anos = [str(a) for a in range(2012, 2023)]
d[anos] = d[anos].apply(pd.to_numeric, errors="coerce").fillna(0)
orto = d.CID10.isin(cl.loc[cl.ortopedico == "sim", "cid10"])
r = pd.DataFrame({"total": d[anos].sum(), "ortopedicos": d.loc[orto, anos].sum()}).astype(int)
r.index = r.index.astype(int); r.index.name = "ano"
r["pct"] = (r.ortopedicos / r.total * 100).round(1)
r.to_csv("../resultados/inss_beneficios_anual_2012_2022.csv")
print(r.to_string())
