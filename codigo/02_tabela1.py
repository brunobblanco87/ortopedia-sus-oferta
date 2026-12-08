"""Tabela 1: densidade de médicos (total e SUS) por 100 mil habitantes, estabelecimentos e produção, por UF, 2012 e 2022."""
import pandas as pd
from comum import dados
D = dados("../dados/dados.xlsx")
t = pd.DataFrame({f"{k}{a % 100}": (D[k][a] / D["pop"][a] * 1e5 if k in ("med", "sus") else D[k][a])
                  for k in ("med", "sus", "est", "prod") for a in (2012, 2022)})
t = t.sort_values("med22", ascending=False)
t.loc["Média"] = t.mean()
t.to_csv("../resultados/tabela1_uf.csv")
print(t.round(1).to_string())
