"""Componentes compartilhados do EduPrever (estilo, dados, filtros e blocos visuais)."""
from pathlib import Path

import pandas as pd
import streamlit as st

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

ETAPAS_GRAFICO = {
    "Educação Infantil": "QT_MAT_INF",
    "Fund. Anos Iniciais": "QT_MAT_FUND_AI",
    "Fund. Anos Finais": "QT_MAT_FUND_AF",
    "Ensino Médio": "QT_MAT_MED",
    "Educação Profissional": "QT_MAT_PROF",
    "EJA": "QT_MAT_EJA",
}

FILTROS_PADRAO = {
    "municipio": "Todos",
    "rede": "Todas",
    "localizacao": "Todas",
    "etapa": "Todas as etapas",
}

COR_BARRAS = "#A488E8"

CSS = """
.block-container { padding-top: 1.2rem; padding-bottom: 2rem; max-width: 1280px; }
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebarNav"] { display: none; }
[data-testid="stSidebar"] { background: #F3F0F8; border-right: 2px solid #111111; }

/* Barra superior preta (marcador .topbar-marker) */
div[data-testid="stHorizontalBlock"]:has(.topbar-marker) {
    background: #0B0B0B; padding: 0.55rem 1.1rem; align-items: center;
    margin-bottom: 1.4rem; border-radius: 4px;
}
div[data-testid="stHorizontalBlock"]:has(.topbar-marker) a,
div[data-testid="stHorizontalBlock"]:has(.topbar-marker) a * {
    color: #FFFFFF !important; text-decoration: none; font-size: 0.82rem;
}
.brand { color: #FFFFFF; font-weight: 800; font-size: 1.25rem; }
.nav-active {
    background: #A488E8; color: #111111; font-size: 0.82rem; font-weight: 700;
    padding: 0.35rem 0.9rem; border-radius: 3px; display: inline-block; white-space: nowrap;
}

/* Rótulos em fonte monoespaçada */
.mono, .panel-title, .side-title, .k-label, .fonte,
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
    font-family: SFMono-Regular, Consolas, "Courier New", monospace;
    text-transform: uppercase; letter-spacing: 0.08em;
}
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p { font-size: 0.68rem; color: #333333; }
.side-title { font-size: 0.95rem; font-weight: 700; margin-bottom: 0.6rem; color: #111111; }
.panel-title { font-size: 0.95rem; font-weight: 700; margin: 0.2rem 0 0.8rem 0; color: #111111; }
.sub-title { font-size: 1.05rem; font-weight: 800; margin: 0.9rem 0 0.4rem 0; color: #111111; }
.fonte { font-size: 0.68rem; color: #666666; margin-top: 0.4rem; }
.filtros-ativos { font-size: 0.78rem; color: #2E1F6B; font-weight: 600; padding-top: 0.5rem; }

/* Cartões de indicador */
.kpi { border: 2px solid #111111; background: #F3F0F8; padding: 0.9rem 1.1rem; }
.k-label { font-size: 0.68rem; color: #333333; }
.k-value { font-size: 2.1rem; font-weight: 800; line-height: 1.2; color: #111111; margin-top: 0.2rem; }
.k-unit { font-size: 0.78rem; color: #555555; }

/* Mensagens */
.msg-ok, .msg-err {
    background: #FFFFFF; padding: 0.55rem 0.8rem; font-size: 0.8rem;
    font-weight: 600; border-radius: 3px; margin-top: 0.6rem;
}
.msg-ok { border: 1.5px solid #2E7D32; color: #2E7D32; }
.msg-err { border: 1.5px solid #C62828; color: #C62828; }

/* Tabela de detalhamento */
.det { width: 100%; border-collapse: collapse; font-size: 0.85rem; margin-bottom: 0.4rem; }
.det th {
    background: #0B0B0B; color: #FFFFFF; font-size: 0.7rem; letter-spacing: 0.08em;
    padding: 0.5rem; text-align: center; font-family: SFMono-Regular, Consolas, "Courier New", monospace;
    text-transform: uppercase;
}
.det td { border: 1px solid #DDDDDD; padding: 0.5rem; text-align: center; }

/* Caixas com borda e botões */
[data-testid="stVerticalBlockBorderWrapper"] { border-color: #111111 !important; border-radius: 0 !important; }
.stButton button, .stDownloadButton button {
    border-radius: 3px; font-weight: 700; letter-spacing: 0.06em; width: 100%;
}
"""


# ----------------------------------------------------------------- dados
@st.cache_data
def carregar_dados():
    return pd.read_csv(DATA_PATH, encoding="utf-8-sig")


def fmt(valor):
    """Número inteiro no padrão brasileiro (milhar com ponto)."""
    return f"{int(round(valor)):,}".replace(",", ".")


def fmt_dec(valor, casas=1):
    """Número decimal no padrão brasileiro (vírgula decimal)."""
    texto = f"{valor:,.{casas}f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


# ----------------------------------------------------------------- estado
def garantir_estado():
    if "filtros" not in st.session_state:
        st.session_state["filtros"] = dict(FILTROS_PADRAO)


def filtros_atuais():
    return st.session_state.get("filtros", dict(FILTROS_PADRAO))


def aplicar_filtros():
    """Callback do botão APLICAR: grava os valores escolhidos na barra lateral."""
    st.session_state["filtros"] = {
        "municipio": st.session_state.get("w_municipio", FILTROS_PADRAO["municipio"]),
        "rede": st.session_state.get("w_rede", FILTROS_PADRAO["rede"]),
        "localizacao": st.session_state.get("w_localizacao", FILTROS_PADRAO["localizacao"]),
        "etapa": st.session_state.get("w_etapa", FILTROS_PADRAO["etapa"]),
    }


def limpar_filtros():
    """Callback do botão LIMPAR: volta os campos e os filtros aplicados ao padrão."""
    st.session_state["w_municipio"] = FILTROS_PADRAO["municipio"]
    st.session_state["w_rede"] = FILTROS_PADRAO["rede"]
    st.session_state["w_localizacao"] = FILTROS_PADRAO["localizacao"]
    st.session_state["w_etapa"] = FILTROS_PADRAO["etapa"]
    st.session_state["filtros"] = dict(FILTROS_PADRAO)


def filtrar(df, f):
    """Aplica os filtros e devolve (dataframe filtrado, coluna de matrículas da etapa)."""
    filtrado = df
    if f["municipio"] != "Todos":
        filtrado = filtrado[filtrado["NO_MUNICIPIO"] == f["municipio"]]
    if f["rede"] != "Todas":
        filtrado = filtrado[filtrado["REDE"] == f["rede"]]
    if f["localizacao"] != "Todas":
        filtrado = filtrado[filtrado["LOCALIZACAO"] == f["localizacao"]]
    col_etapa = ETAPAS[f["etapa"]]
    if f["etapa"] != "Todas as etapas":
        filtrado = filtrado[filtrado[col_etapa] > 0]
    return filtrado, col_etapa


def _valido(chave, opcoes):
    if st.session_state.get(chave) not in opcoes:
        st.session_state[chave] = opcoes[0]


# ----------------------------------------------------------------- visual
def aplicar_estilo(esconder_sidebar=False):
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
    if esconder_sidebar:
        st.markdown(
            "<style>[data-testid='stSidebar'],[data-testid='stSidebarCollapsedControl'],"
            "[data-testid='collapsedControl']{display:none;}</style>",
            unsafe_allow_html=True,
        )


def topbar(ativa):
    """Barra superior preta com a navegação (Visão geral / Indicadores)."""
    c_marca, _, c_visao, c_ind = st.columns([3, 5, 1.5, 1.5])
    c_marca.markdown(
        '<span class="topbar-marker"></span><span class="brand">EduPrever</span>',
        unsafe_allow_html=True,
    )
    with c_visao:
        if ativa == "visao":
            st.markdown('<span class="nav-active">Visão geral</span>', unsafe_allow_html=True)
        else:
            st.page_link("app.py", label="Visão geral")
    with c_ind:
        if ativa == "indicadores":
            st.markdown('<span class="nav-active">Indicadores</span>', unsafe_allow_html=True)
        else:
            st.page_link("pages/2_Indicadores.py", label="Indicadores")


def kpi_html(rotulo, valor, unidade=""):
    return (
        f'<div class="kpi"><div class="k-label">{rotulo}</div>'
        f'<div class="k-value">{valor}</div><div class="k-unit">{unidade}</div></div>'
    )


def caixa_ok(texto):
    st.markdown(f'<div class="msg-ok">● {texto}</div>', unsafe_allow_html=True)


def caixa_erro(texto):
    st.markdown(f'<div class="msg-err">● {texto}</div>', unsafe_allow_html=True)


def titulo_painel(texto):
    st.markdown(f'<div class="panel-title">{texto}</div>', unsafe_allow_html=True)


def linha_filtros(f):
    partes = ["2024", "RN"]
    for chave in ("municipio", "rede", "localizacao"):
        if f[chave] not in ("Todos", "Todas"):
            partes.append(f[chave])
    partes.append(f["etapa"])
    return "Filtros ativos: " + " · ".join(partes)


def dados_grafico_etapas(filtrado):
    return pd.DataFrame(
        {
            "Etapa": list(ETAPAS_GRAFICO.keys()),
            "Matrículas": [int(filtrado[c].sum()) for c in ETAPAS_GRAFICO.values()],
        }
    ).set_index("Etapa")


def tabela(df):
    """Mostra um dataframe ocupando a largura, compatível com versões diferentes do Streamlit."""
    try:
        st.dataframe(df, width="stretch", hide_index=True)
    except Exception:
        st.dataframe(df, use_container_width=True, hide_index=True)


def tabela_detalhamento(filtrado, col_etapa):
    matriculas = filtrado[col_etapa].sum()
    escolas = filtrado["CO_ENTIDADE"].nunique()
    turmas = filtrado["QT_TUR_BAS"].sum()
    docentes = filtrado["QT_DOC_BAS"].sum()
    linhas = [
        ("Matrículas", fmt(matriculas), "alunos"),
        ("Escolas", fmt(escolas), "unid."),
        ("Turmas", fmt(turmas), "turmas"),
        ("Vínculos docentes", fmt(docentes), "vínculos"),
    ]
    if escolas > 0:
        linhas.append(("Matrículas por escola (média)", fmt_dec(matriculas / escolas), "alunos/escola"))
    if turmas > 0:
        linhas.append(("Matrículas por turma (média)", fmt_dec(matriculas / turmas), "alunos/turma"))
    corpo = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in linhas)
    return (
        '<table class="det"><thead><tr><th>Indicador</th><th>Valor</th><th>Unidade</th></tr></thead>'
        f"<tbody>{corpo}</tbody></table>"
    )


# ----------------------------------------------------------------- barra lateral (EU01)
def barra_lateral(df):
    """Filtros do cenário encadeados: Município → Rede → Localização + Etapa."""
    with st.sidebar:
        st.markdown('<div class="side-title">Filtros do cenário</div>', unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        c1.selectbox("Período", [2024], key="w_ano", disabled=True)
        c2.selectbox("UF", ["RN"], key="w_uf", disabled=True)

        municipios = ["Todos"] + sorted(df["NO_MUNICIPIO"].dropna().unique().tolist())
        _valido("w_municipio", municipios)
        municipio = st.selectbox("Município", municipios, key="w_municipio")
        base = df if municipio == "Todos" else df[df["NO_MUNICIPIO"] == municipio]

        redes = ["Todas"] + sorted(base["REDE"].dropna().unique().tolist())
        locs_base = base
        _valido("w_rede", redes)
        c3, c4 = st.columns(2)
        rede = c3.selectbox("Rede", redes, key="w_rede")
        if rede != "Todas":
            locs_base = base[base["REDE"] == rede]

        localizacoes = ["Todas"] + sorted(locs_base["LOCALIZACAO"].dropna().unique().tolist())
        _valido("w_localizacao", localizacoes)
        c4.selectbox("Localização", localizacoes, key="w_localizacao")

        etapas = list(ETAPAS.keys())
        _valido("w_etapa", etapas)
        st.selectbox("Etapa", etapas, key="w_etapa")

        b1, b2 = st.columns(2)
        b1.button("APLICAR", type="primary", on_click=aplicar_filtros, key="btn_aplicar")
        b2.button("LIMPAR", on_click=limpar_filtros, key="btn_limpar")

        filtrado, _ = filtrar(df, filtros_atuais())
        if filtrado.empty:
            caixa_erro("Nenhum registro para os filtros aplicados.")
        else:
            caixa_ok(f"Filtros válidos. {fmt(len(filtrado))} registros encontrados.")
