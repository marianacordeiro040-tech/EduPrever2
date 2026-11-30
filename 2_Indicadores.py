import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

import ui

st.set_page_config(page_title="Indicadores | EduPrever", page_icon="📈", layout="wide")
ui.aplicar_estilo(esconder_sidebar=True)

df = ui.carregar_dados()
ui.garantir_estado()

ui.topbar("indicadores")

f = ui.filtros_atuais()
filtrado, col_etapa = ui.filtrar(df, f)

# ---- Linha de filtros ativos + exportação (EU02)
c_filtros, c_export = st.columns([5, 1.4])
c_filtros.markdown(f'<div class="filtros-ativos">{ui.linha_filtros(f)}</div>', unsafe_allow_html=True)

if filtrado.empty:
    ui.caixa_erro("Nenhum dado disponível para os filtros aplicados.")
    st.page_link("app.py", label="← Voltar e alterar os filtros")
    st.stop()

tabela_escolas = filtrado[
    ["CO_ENTIDADE", "NO_ENTIDADE", "NO_MUNICIPIO", "REDE", "LOCALIZACAO", col_etapa, "QT_TUR_BAS", "QT_DOC_BAS"]
].copy()
tabela_escolas.columns = [
    "Código", "Escola", "Município", "Rede", "Localização", "Matrículas", "Turmas", "Vínculos docentes",
]
tabela_escolas = tabela_escolas.sort_values("Matrículas", ascending=False)

c_export.download_button(
    "EXPORTAR CSV",
    data=tabela_escolas.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig"),
    file_name="eduprever_dados_filtrados.csv",
    mime="text/csv",
    type="primary",
)

# ---- Cartões de indicadores
st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
k1, k2, k3, k4 = st.columns(4)
k1.markdown(
    ui.kpi_html("Matrículas", ui.fmt(filtrado[col_etapa].sum()), f"alunos · {f['etapa']}"),
    unsafe_allow_html=True,
)
k2.markdown(
    ui.kpi_html("Escolas ativas", ui.fmt(filtrado["CO_ENTIDADE"].nunique()), "unidades"),
    unsafe_allow_html=True,
)
k3.markdown(ui.kpi_html("Turmas", ui.fmt(filtrado["QT_TUR_BAS"].sum()), "turmas"), unsafe_allow_html=True)
k4.markdown(
    ui.kpi_html("Vínculos docentes", ui.fmt(filtrado["QT_DOC_BAS"].sum()), "vínculos"),
    unsafe_allow_html=True,
)

# ---- Gráfico por etapa + detalhamento
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
col_graf, col_det = st.columns([3, 2])

with col_graf:
    with st.container(border=True):
        ui.titulo_painel("Matrículas por etapa")
        st.bar_chart(ui.dados_grafico_etapas(filtrado), color=ui.COR_BARRAS)

with col_det:
    with st.container(border=True):
        ui.titulo_painel("Detalhamento")
        st.markdown(ui.tabela_detalhamento(filtrado, col_etapa), unsafe_allow_html=True)
        ui.caixa_ok("Painel atualizado conforme os filtros.")

# ---- Escolas por rede e por localização
g1, g2 = st.columns(2)
with g1:
    st.markdown('<div class="sub-title">Escolas por rede</div>', unsafe_allow_html=True)
    rede = (
        filtrado.groupby("REDE")["CO_ENTIDADE"].nunique().sort_values(ascending=False).to_frame("Escolas")
    )
    st.bar_chart(rede, color=ui.COR_BARRAS)
with g2:
    st.markdown('<div class="sub-title">Escolas por localização</div>', unsafe_allow_html=True)
    loc = (
        filtrado.groupby("LOCALIZACAO")["CO_ENTIDADE"].nunique().sort_values(ascending=False).to_frame("Escolas")
    )
    st.bar_chart(loc, color=ui.COR_BARRAS)

# ---- Tabela de escolas
st.markdown('<div class="sub-title">Detalhamento das escolas</div>', unsafe_allow_html=True)
ui.tabela(tabela_escolas)

st.page_link("app.py", label="← Alterar filtros")
st.markdown(
    '<div class="fonte">Fonte: INEP / Censo Escolar 2024 · Rio Grande do Norte. Escolas em atividade com '
    "matrícula de escolarização. Vínculos docentes podem repetir pessoas que atuam em mais de uma escola. "
    "Taxa de abandono e variação anual não integram este MVP (dependem de outras bases do INEP).</div>",
    unsafe_allow_html=True,
)
