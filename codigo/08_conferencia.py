"""Confere os números citados no artigo contra os dados processados. Falha se algum divergir."""
import pandas as pd
from comum import dados, ANOS
P = "../resultados/"; D = dados("../dados/dados.xlsx"); erros = []
def chk(nome, obtido, esperado):
    ok = obtido == esperado; print(f"{'OK ' if ok else 'ERRO'} {nome}: {obtido} (artigo: {esperado})")
    if not ok: erros.append(nome)
i = pd.read_csv(P + "inss_beneficios_anual_2012_2022.csv", index_col=0)
chk("INSS total", int(i.total.sum()), 23984337); chk("INSS ortopédicos", int(i.ortopedicos.sum()), 10234592)
chk("% ortopédicos", round(i.ortopedicos.sum() / i.total.sum() * 100, 1), 42.7)
chk("% mín (2019)", (int(i.pct.idxmin()), i.pct.min()), (2019, 41.5)); chk("% máx (2020)", (int(i.pct.idxmax()), i.pct.max()), (2020, 43.7))
chk("total 2020", int(i.loc[2020, "total"]), 891934)
c = pd.read_csv("../dados/classificacao_cid10_ortopedia.csv"); o = c[c.ortopedico == "sim"]
chk("códigos ortopédicos", len(o), 157)
b = pd.read_csv("../dados/inss_beneficios_cid10_2010_2023.csv", skiprows=1)
b = b[b.CID10.isin(o.cid10)].set_index("CID10")[[str(a) for a in ANOS]].apply(pd.to_numeric, errors="coerce").sum(axis=1)
xix = b[o.set_index("cid10").capitulo.reindex(b.index) == "XIX"].sum()
chk("% cap. XIX", round(xix / b.sum() * 100, 1), 53.8)
t = pd.read_csv(P + "tabela1_uf.csv", index_col=0).drop("Média")
chk("densidade 2012", round(t.med12.mean(), 1), 3.5); chk("densidade 2022", round(t.med22.mean(), 1), 5.6)
chk("var. densidade %", round((t.med22.mean() / t.med12.mean() - 1) * 100), 59)
chk("var. densidade SUS %", round((t.sus22.mean() / t.sus12.mean() - 1) * 100), 50)
chk("estabelecimentos", (round(t.est12.mean()), round(t.est22.mean())), (10, 12))
chk("CV 2012/2022", (round(t.med12.std() / t.med12.mean(), 2), round(t.med22.std() / t.med22.mean(), 2)), (0.64, 0.43))
chk("DP 2012/2022", (round(t.med12.std(), 1), round(t.med22.std(), 1)), (2.2, 2.4))
chk("maior/menor", (round(t.med12.max() / t.med12.min(), 1), round(t.med22.max() / t.med22.min(), 1)), (8.9, 5.2))
chk("CV SUS", (round(t.sus12.std() / t.sus12.mean(), 2), round(t.sus22.std() / t.sus22.mean(), 2)), (0.53, 0.40))
m, s, p = D["med"][ANOS].sum(), D["sus"][ANOS].sum(), D["prod"][ANOS].sum()
chk("médicos absoluto %", round((m[2022] / m[2012] - 1) * 100), 56); chk("médicos SUS absoluto %", round((s[2022] / s[2012] - 1) * 100), 42)
chk("produção 2020 / 2022 (mi)", (round(p[2020] / 1e6, 1), round(p[2022] / 1e6, 1)), (20.2, 26.7))
chk("produção 2022 vs 2012 %", round((p[2022] / p[2012] - 1) * 100), -8)
r = pd.read_csv(P + "produtividade_regiao.csv", index_col=0)
chk("razão Brasil", (r.loc["Brasil", "2012"], r.loc["Brasil", "2022"]), (3397.0, 2000.0))
chk("queda razão %", [round(-r.loc[g, "var_2012_2022_pct"]) for g in ("Brasil", "Sul", "Nordeste", "Norte", "Centro-Oeste", "Sudeste")], [41, 51, 50, 50, 37, 36])
f = pd.read_csv(P + "figura4_dados.csv", index_col=0); ac = "Ações complementares da atenção à saúde"; dg = "Procedimentos com finalidade diagnóstica"
chk("ações compl. RR/SC/MT", tuple(round(f.loc[u, ac], 1) for u in ("Roraima", "Santa Catarina", "Mato Grosso")), (65.2, 11.1, 4.9))
chk("diagnóstico RO/MT/PA/MA/PE", tuple(round(f.loc[u, dg], 1) for u in ("Rondônia", "Mato Grosso", "Pará", "Maranhão", "Pernambuco")), (27.5, 24.3, 23.7, 23.4, 22.6))
print("\nNenhuma divergência." if not erros else f"\nDIVERGÊNCIAS: {erros}")
