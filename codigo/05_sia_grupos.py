"""Lê os arquivos anuais do SIA (qtd. aprovada por UF e grupo de procedimento, CBO 225270 e 223146, por local de atendimento)."""
import glob, re, io, pandas as pd
out = []
for f in sorted(glob.glob("../dados/sia_grupos_anual/sia_grupo_uf_*.csv")):
    ano = int(re.search(r"(\d{4})", f).group(1))
    txt = open(f, encoding="latin1").read().splitlines()
    i = next(k for k, l in enumerate(txt) if l.startswith('"UF"'))
    linhas = [l for l in txt[i:] if l.startswith('"')]
    d = pd.read_csv(io.StringIO("\n".join(linhas)), sep=";", na_values="-").fillna(0)
    d = d[~d.UF.str.startswith("Total")]
    d["uf"] = d.UF.str.replace(r"^\d+ ", "", regex=True)
    d = d.drop(columns=[c for c in ("UF", "Total") if c in d]).melt("uf", var_name="grupo", value_name="qtd")
    d["ano"] = ano; out.append(d)
s = pd.concat(out); s.to_csv("../resultados/sia_grupos_uf_ano.csv", index=False)
print(s.groupby("ano").qtd.sum().astype(int).to_string())
