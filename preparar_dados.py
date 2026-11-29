from pathlib import Path
import pandas as pd

ORIGEM = Path("microdados_ed_basica_2024.csv")
DESTINO = Path("data/escolas_rn_2024.csv")
COLUNAS = [
    "NU_ANO_CENSO","SG_UF","NO_MUNICIPIO","CO_MUNICIPIO","NO_ENTIDADE","CO_ENTIDADE",
    "TP_DEPENDENCIA","TP_LOCALIZACAO","TP_SITUACAO_FUNCIONAMENTO","IN_ESCOLARIZACAO",
    "QT_MAT_BAS","QT_MAT_INF","QT_MAT_FUND","QT_MAT_FUND_AI","QT_MAT_FUND_AF",
    "QT_MAT_MED","QT_MAT_PROF","QT_MAT_EJA","QT_MAT_ESP","QT_DOC_BAS","QT_TUR_BAS"
]

df = pd.read_csv(ORIGEM, sep=";", encoding="cp1252", usecols=COLUNAS, low_memory=False)
df = df[(df.SG_UF == "RN") & (df.TP_SITUACAO_FUNCIONAMENTO == 1) & (df.IN_ESCOLARIZACAO == 1)].copy()
for c in [c for c in COLUNAS if c.startswith("QT_")]:
    df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0).astype(int)
df["REDE"] = df.TP_DEPENDENCIA.map({1:"Federal", 2:"Estadual", 3:"Municipal", 4:"Privada"})
df["LOCALIZACAO"] = df.TP_LOCALIZACAO.map({1:"Urbana", 2:"Rural"})
saida = ["NU_ANO_CENSO","NO_MUNICIPIO","CO_MUNICIPIO","NO_ENTIDADE","CO_ENTIDADE","REDE","LOCALIZACAO"] + [c for c in COLUNAS if c.startswith("QT_")]
DESTINO.parent.mkdir(exist_ok=True)
df[saida].sort_values(["NO_MUNICIPIO","NO_ENTIDADE"]).to_csv(DESTINO, index=False, encoding="utf-8-sig")
print(f"Arquivo criado: {DESTINO} | {len(df)} escolas")
