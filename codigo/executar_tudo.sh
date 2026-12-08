#!/bin/sh
# Reproduz todas as saídas a partir dos dados brutos. Executar dentro da pasta codigo/.
set -e
for s in 01_classificacao_inss 02_tabela1 03_produtividade 04_figura3_indices 05_sia_grupos 06_figura_inss 07_figura4 09_figura2_mapa 08_conferencia; do
  echo "== $s"; python3 $s.py
done
