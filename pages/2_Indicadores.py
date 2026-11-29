from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Indicadores | EduPrever", page_icon="📈", layout="wide")
DATA_PATH = Path(__file__).parent.parent / "data" / "escolas_rn_2024.csv"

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
ETAPAS_GRAFICO = {
    "Educação Infantil": "QT_MAT_INF",
    "Fund. Anos Iniciais": "QT_MAT_FUND_AI",
    "Fund. Anos Finais": "QT_MAT_FUND_AF",
    "Ensino Médio": "QT_MAT_MED",
    "Educação Profissional": "QT_MAT_PROF",
    "EJA": "QT_MAT_EJA",
}

@st.cache_data
def carregar_dados():
    return pd.read_csv(DATA_PATH, encoding="utf-8-sig")

def numero(v):
    return f"{int(v):,}".replace(",", ".")

df = carregar_dados()
f = st.session_state.get("filtros", {
    "municipio": "Todos", "rede": "Todas", "localizacao": "Todas", "etapa": "Todas as etapas"
})

filtrado = df.copy()
if f["municipio"] != "Todos": filtrado = filtrado[filtrado["NO_MUNICIPIO"] == f["municipio"]]
if f["rede"] != "Todas": filtrado = filtrado[filtrado["REDE"] == f["rede"]]
if f["localizacao"] != "Todas": filtrado = filtrado[filtrado["LOCALIZACAO"] == f["localizacao"]]
col_etapa = ETAPAS[f["etapa"]]
if f["etapa"] != "Todas as etapas": filtrado = filtrado[filtrado[col_etapa] > 0]

st.title("📈 Painel de Indicadores")
st.caption("INEP — Censo Escolar da Educação Básica 2024 | Rio Grande do Norte")
st.page_link("app.py", label="Voltar para filtros", icon="⬅️")

ativos = ["Ano: 2024", "UF: RN"]
if f["municipio"] != "Todos": ativos.append(f"Município: {f['municipio']}")
if f["rede"] != "Todas": ativos.append(f"Rede: {f['rede']}")
if f["localizacao"] != "Todas": ativos.append(f"Localização: {f['localizacao']}")
ativos.append(f"Etapa: {f['etapa']}")
st.info(" | ".join(ativos))

if filtrado.empty:
    st.warning("Nenhum registro disponível para os filtros aplicados.")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Matrículas", numero(filtrado[col_etapa].sum()))
c2.metric("Escolas", numero(filtrado["CO_ENTIDADE"].nunique()))
c3.metric("Turmas", numero(filtrado["QT_TUR_BAS"].sum()))
c4.metric("Vínculos docentes", numero(filtrado["QT_DOC_BAS"].sum()))

st.markdown("### Matrículas por etapa")
serie_etapas = pd.DataFrame({
    "Etapa": list(ETAPAS_GRAFICO.keys()),
    "Matrículas": [filtrado[c].sum() for c in ETAPAS_GRAFICO.values()]
}).set_index("Etapa")
st.bar_chart(serie_etapas, color="#1565C0")

col1, col2 = st.columns(2)
with col1:
    st.markdown("### Escolas por rede")
    rede = filtrado.groupby("REDE")["CO_ENTIDADE"].nunique().sort_values(ascending=False).to_frame("Escolas")
    st.bar_chart(rede, color="#2E7D32")
with col2:
    st.markdown("### Escolas por localização")
    loc = filtrado.groupby("LOCALIZACAO")["CO_ENTIDADE"].nunique().sort_values(ascending=False).to_frame("Escolas")
    st.bar_chart(loc, color="#EF6C00")

st.markdown("### Detalhamento das escolas")
tabela = filtrado[[
    "CO_ENTIDADE", "NO_ENTIDADE", "NO_MUNICIPIO", "REDE", "LOCALIZACAO",
    col_etapa, "QT_TUR_BAS", "QT_DOC_BAS"
]].copy()
tabela.columns = ["Código", "Escola", "Município", "Rede", "Localização", "Matrículas", "Turmas", "Vínculos docentes"]
tabela = tabela.sort_values("Matrículas", ascending=False)
st.dataframe(tabela, use_container_width=True, hide_index=True)

csv = tabela.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig")
st.download_button(
    "Baixar dados filtrados em CSV", data=csv,
    file_name="eduprever_dados_filtrados.csv", mime="text/csv", type="primary"
)

st.divider()
st.caption("Nota metodológica: escolas em atividade com matrícula de escolarização. Vínculos docentes podem repetir pessoas que atuam em mais de uma escola.")
