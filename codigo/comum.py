"""Funções comuns: leitura de dados.xlsx e regiões."""
import pandas as pd
ANOS = list(range(2012, 2023))
REG = {"NO": "Norte", "ND": "Nordeste", "SD": "Sudeste", "SU": "Sul", "SC": "Sul", "CO": "Centro-Oeste"}
def dados(arq):
    x = pd.ExcelFile(arq)
    rd = lambda s: pd.read_excel(x, s).set_index("Estado")
    sig = pd.read_excel(x, "Siglas").set_index("Estado")
    est = rd("Estabelecimentos").reindex(sig.index).fillna(0)  # Amapá sem estabelecimentos habilitados
    return dict(med=rd("Media de medicos"), sus=rd("Media de medicos_sus"), est=est,
                prod=rd("Producao ambulatorial soma"), pop=rd("Populacao"),
                reg=sig["Regiao"].map(REG))
