# Oferta de serviços em ortopedia pelo SUS, 2012 a 2022

Dados e rotinas do artigo "Oferta de serviços em ortopedia pelo Sistema Único de Saúde (SUS): análise dos dados entre 2012 e 2022" (Ciência & Saúde Coletiva).

## Dados (`dados/`)

Dados públicos usados nas análises.

- `dados.xlsx`: por UF e ano, médicos ortopedistas (CBO 225270 e 223146, média anual do CNES), total e no SUS, estabelecimentos habilitados em ortopedia, produção ambulatorial aprovada (SIA/SUS) e população (IBGE).
- `inss_beneficios_cid10_2010_2023.csv`: benefícios por incapacidade temporária concedidos pelo INSS, por código CID-10 e ano.
- `classificacao_cid10_ortopedia.csv`: classificação dos códigos CID-10 de três caracteres em ortopédicos (157) ou não, definida pela equipe do estudo.
- `mapa_uf.geojson`: limites das UF (simplemaps.com), usados na Figura 2.
- `sia_grupos_anual/`: produção ambulatorial aprovada por UF e grupo de procedimento (mesmos CBO, por local de atendimento), um arquivo por ano.

## Rotinas (`codigo/`)

Requer Python 3 com pandas, openpyxl e matplotlib. Dentro de `codigo/`, executar `sh executar_tudo.sh`. As rotinas geram as tabelas de `resultados/` e as Figuras 1 a 4 em `figuras/`. A última (`08_conferencia.py`) confere os números citados no artigo.

## Licença

CC BY 4.0. Os dados brutos são públicos (DATASUS, IBGE e INSS).
