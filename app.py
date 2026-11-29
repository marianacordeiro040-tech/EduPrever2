from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="EduPrever", page_icon="📊", layout="wide")

DATA_PATH = Path(__file__).parent / "data" / "escolas_rn_2024.csv"

ETAPAS = {
    "Todas as etapas": "QT_MAT_BAS",
    "Educação Infantil": "QT_MAT_INF",
    "Ensino Fundamental": "QT_MAT_FUND",
    "Fundamental - Anos Iniciais": "QT_MAT_FUND_AI",
    "Fundamental - Anos Finais": "QT_MAT_FUND_AF",
    "Ensino Médio": "QT_MAT_MED",
    "Educação Profissional": "QT_MAT_PROF",
    "EJA": "QT_MAT_EJA",
    "Educação Especial": "QT_MAT_ESP",
}

@st.cache_data
def carregar_dados():
    return pd.read_csv(DATA_PATH, encoding="utf-8-sig")

def formatar_numero(valor):
    return f"{int(valor):,}".replace(",", ".")

def salvar_filtros(municipio, rede, localizacao, etapa):
    st.session_state["filtros"] = {
        "municipio": municipio,
        "rede": rede,
        "localizacao": localizacao,
        "etapa": etapa,
    }

df = carregar_dados()

st.title("📊 EduPrever")
st.subheader("Consulta aos indicadores do Censo Escolar 2024")
st.caption("Fonte: INEP — Microdados do Censo da Educação Básica 2024. Recorte: Rio Grande do Norte.")

st.markdown("""
O EduPrever permite consultar escolas e matrículas do Rio Grande do Norte por município,
rede administrativa, localização e etapa de ensino. Use os filtros abaixo e depois abra a
página **Indicadores** para visualizar gráficos e baixar o recorte selecionado.
""")

with st.sidebar:
    st.header("Filtros")
    st.selectbox("Ano", [2024], disabled=True)
    st.selectbox("UF", ["RN"], disabled=True)

    municipios = ["Todos"] + sorted(df["NO_MUNICIPIO"].dropna().unique().tolist())
    municipio = st.selectbox("Município", municipios)

    temp = df if municipio == "Todos" else df[df["NO_MUNICIPIO"] == municipio]
    redes = ["Todas"] + sorted(temp["REDE"].dropna().unique().tolist())
    rede = st.selectbox("Rede administrativa", redes)

    temp2 = temp if rede == "Todas" else temp[temp["REDE"] == rede]
    localizacoes = ["Todas"] + sorted(temp2["LOCALIZACAO"].dropna().unique().tolist())
    localizacao = st.selectbox("Localização", localizacoes)
    etapa = st.selectbox("Etapa de ensino", list(ETAPAS.keys()))

    aplicar = st.button("Aplicar filtros", type="primary", use_container_width=True)
    limpar = st.button("Limpar filtros", use_container_width=True)

if limpar:
    st.session_state.pop("filtros", None)
    st.rerun()

if aplicar or "filtros" not in st.session_state:
    salvar_filtros(municipio, rede, localizacao, etapa)

f = st.session_state["filtros"]
filtrado = df.copy()
if f["municipio"] != "Todos":
    filtrado = filtrado[filtrado["NO_MUNICIPIO"] == f["municipio"]]
if f["rede"] != "Todas":
    filtrado = filtrado[filtrado["REDE"] == f["rede"]]
if f["localizacao"] != "Todas":
    filtrado = filtrado[filtrado["LOCALIZACAO"] == f["localizacao"]]
col_etapa = ETAPAS[f["etapa"]]
if f["etapa"] != "Todas as etapas":
    filtrado = filtrado[filtrado[col_etapa] > 0]

st.markdown("### Resultado da consulta")
if filtrado.empty:
    st.warning("Nenhum dado encontrado para essa combinação. Altere ou limpe os filtros.")
else:
    st.success(f"Filtros aplicados. {formatar_numero(len(filtrado))} escolas encontradas.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Escolas", formatar_numero(filtrado["CO_ENTIDADE"].nunique()))
    c2.metric(f"Matrículas — {f['etapa']}", formatar_numero(filtrado[col_etapa].sum()))
    c3.metric("Turmas", formatar_numero(filtrado["QT_TUR_BAS"].sum()))

    ativos = []
    if f["municipio"] != "Todos": ativos.append(f"Município: {f['municipio']}")
    if f["rede"] != "Todas": ativos.append(f"Rede: {f['rede']}")
    if f["localizacao"] != "Todas": ativos.append(f"Localização: {f['localizacao']}")
    ativos.append(f"Etapa: {f['etapa']}")
    st.info(" | ".join(ativos))

    st.dataframe(
        filtrado[["NO_ENTIDADE", "NO_MUNICIPIO", "REDE", "LOCALIZACAO", col_etapa]]
        .rename(columns={
            "NO_ENTIDADE": "Escola", "NO_MUNICIPIO": "Município",
            "REDE": "Rede", "LOCALIZACAO": "Localização", col_etapa: "Matrículas"
        }).head(20),
        use_container_width=True, hide_index=True
    )
    st.page_link("pages/2_Indicadores.py", label="Abrir painel de indicadores", icon="📈")

st.divider()
st.caption("Os dados representam escolas em atividade com matrícula de escolarização. Docentes são vínculos informados por escola, não pessoas únicas.")
