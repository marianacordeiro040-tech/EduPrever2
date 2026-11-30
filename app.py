import streamlit as st

import ui

st.set_page_config(page_title="EduPrever", page_icon="📊", layout="wide")
ui.aplicar_estilo()

df = ui.carregar_dados()
ui.garantir_estado()

# Barra lateral (EU01 - filtros encadeados, aplicar e limpar)
ui.barra_lateral(df)

# Barra superior e conteúdo principal
ui.topbar("visao")

f = ui.filtros_atuais()
filtrado, col_etapa = ui.filtrar(df, f)

ui.titulo_painel("Prévia do recorte")

if filtrado.empty:
    ui.caixa_erro("Estado alternativo: nenhum dado para a combinação selecionada.")
    st.markdown('<div class="sub-title mono" style="font-size:0.8rem">Ação do sistema</div>', unsafe_allow_html=True)
    st.write(
        "Os filtros foram mantidos. Não há escolas com essa combinação; "
        "altere algum filtro ou use “Limpar filtros”."
    )
    st.button("Limpar filtros", on_click=ui.limpar_filtros, key="limpar_principal")
else:
    k1, k2, k3 = st.columns(3)
    k1.markdown(
        ui.kpi_html("Matrículas", ui.fmt(filtrado[col_etapa].sum()), f"alunos · {f['etapa']}"),
        unsafe_allow_html=True,
    )
    k2.markdown(
        ui.kpi_html("Escolas ativas", ui.fmt(filtrado["CO_ENTIDADE"].nunique()), "unidades"),
        unsafe_allow_html=True,
    )
    k3.markdown(
        ui.kpi_html("Turmas", ui.fmt(filtrado["QT_TUR_BAS"].sum()), "turmas"),
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sub-title">Distribuição por etapa</div>', unsafe_allow_html=True)
    st.bar_chart(ui.dados_grafico_etapas(filtrado), color=ui.COR_BARRAS)

    st.markdown('<div class="sub-title">Escolas do recorte (20 maiores)</div>', unsafe_allow_html=True)
    prev = (
        filtrado[["NO_ENTIDADE", "NO_MUNICIPIO", "REDE", "LOCALIZACAO", col_etapa]]
        .rename(
            columns={
                "NO_ENTIDADE": "Escola",
                "NO_MUNICIPIO": "Município",
                "REDE": "Rede",
                "LOCALIZACAO": "Localização",
                col_etapa: "Matrículas",
            }
        )
        .sort_values("Matrículas", ascending=False)
        .head(20)
    )
    ui.tabela(prev)
    st.page_link("pages/2_Indicadores.py", label="Abrir painel de indicadores →")

st.markdown(
    '<div class="fonte">Fonte: INEP / Censo Escolar 2024 · Rio Grande do Norte · '
    "dados agregados por escola (sem identificação de alunos)</div>",
    unsafe_allow_html=True,
)
