"""Figura 2: médicos ortopedistas por 100 mil habitantes por UF, 2012 e 2022 (escala de cinza).
Limites das UF: simplemaps.com (dados/mapa_uf.geojson)."""
import json, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
t = pd.read_csv("../resultados/tabela1_uf.csv", index_col=0)
g = json.load(open("../dados/mapa_uf.geojson"))
vmin, vmax = t[["med12", "med22"]].drop("Média").min().min(), t[["med12", "med22"]].drop("Média").max().max()
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, axs = plt.subplots(1, 2, figsize=(11, 5.6))
for ax, col, ano in zip(axs, ("med12", "med22"), (2012, 2022)):
    polys, vals = [], []
    for f in g["features"]:
        geo = f["geometry"]; partes = geo["coordinates"] if geo["type"] == "MultiPolygon" else [geo["coordinates"]]
        for p in partes:
            if len(p[0]) > 50: polys.append(p[0]); vals.append(t.loc[f["properties"]["name"], col])  # ignora ilhas oceânicas
    pc = PolyCollection(polys, array=pd.Series(vals).values, cmap="Greys", edgecolor="0.6", linewidth=0.3)
    pc.set_clim(vmin, vmax); ax.add_collection(pc); ax.autoscale(); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(str(ano))
cb = fig.colorbar(pc, ax=axs, orientation="horizontal", fraction=0.05, pad=0.04, shrink=0.8)
cb.set_label("Médicos por 100 mil habitantes")
fig.savefig("../figuras/figura2_mapa.png", dpi=300, bbox_inches="tight")
