import os
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Confiabilidade de Frota | MTBF & MTTR",
    page_icon="●",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==============================================================================
# CSS PREMIUM SAAS (BENTO GRID)
# ==============================================================================
st.markdown(
    """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    color: #0f172a;
}

.stApp {
    background-color: #f8fafc;
}

#MainMenu, footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

.block-container {
    padding-top: 1.4rem !important;
    padding-bottom: 2.5rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    max-width: 1440px;
}

section[data-testid="stSidebar"] {
    background-color: #ffffff;
    border-right: 1px solid #e2e8f0;
    min-width: 220px !important;
    max-width: 235px !important;
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 1.2rem !important;
    padding-left: 1rem !important;
    padding-right: 1rem !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #e2e8f0 !important;
    border-radius: 14px !important;
    padding: 16px 18px !important;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
}

.brand-box {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 4px 6px 16px 6px;
    border-bottom: 1px solid #f1f5f9;
    margin-bottom: 14px;
}

.brand-mark {
    width: 30px;
    height: 30px;
    border-radius: 8px;
    background: #0f172a;
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 13px;
}

.brand-name {
    font-size: 14px;
    font-weight: 700;
    color: #0f172a;
    line-height: 1.15;
}

.brand-sub {
    font-size: 11px;
    color: #64748b;
}

div[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 4px;
}

div[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding: 8px 12px;
    border-radius: 8px;
    border: 1px solid transparent;
    transition: all 0.15s ease;
    margin-bottom: 2px;
}

div[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background-color: #f8fafc;
}

div[data-testid="stSidebar"] div[role="radiogroup"] label[data-checked="true"] {
    background-color: #f1f5f9;
    border-color: #e2e8f0;
    font-weight: 600;
}

.hero-cover {
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, #0f172a 0%, #134e4a 58%, #0f766e 100%);
    border-radius: 16px;
    padding: 26px 30px;
    margin-bottom: 20px;
    color: #ffffff;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    box-shadow: 0 12px 30px -10px rgba(15, 23, 42, 0.35);
    border: 1px solid rgba(255, 255, 255, 0.08);
}

.hero-cover-left {
    position: relative;
    z-index: 2;
}

.hero-kicker {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: rgba(255, 255, 255, 0.10);
    border: 1px solid rgba(255, 255, 255, 0.16);
    color: #99f6e4;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    padding: 4px 10px;
    border-radius: 999px;
    margin-bottom: 10px;
}

.hero-title {
    font-size: 27px;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.025em;
    margin: 0 0 6px 0;
    line-height: 1.15;
}

.hero-sub {
    font-size: 13px;
    color: #cbd5e1;
    margin: 0 0 16px 0;
    max-width: 620px;
}

.hero-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
}

.hero-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: rgba(15, 23, 42, 0.45);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 999px;
    padding: 6px 12px;
    font-size: 12px;
    font-weight: 500;
    color: #f8fafc;
}

.hero-art {
    position: relative;
    z-index: 2;
    flex-shrink: 0;
    opacity: 0.95;
}

.page-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    margin-bottom: 18px;
    padding-bottom: 14px;
    border-bottom: 1px solid #e2e8f0;
}

.page-title {
    font-size: clamp(19px, 2vw, 24px);
    font-weight: 700;
    color: #0f172a;
    letter-spacing: -0.025em;
    margin: 0;
}

.page-subtitle {
    font-size: 13px;
    color: #64748b;
    margin-top: 4px;
}

.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 999px;
    padding: 6px 12px;
    font-size: 12px;
    font-weight: 500;
    color: #334155;
}

.status-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10b981;
}

.bento-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 18px 20px;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
    margin-bottom: 14px;
}

.kpi-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 14px 16px;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
    height: 100%;
    overflow: hidden;
}

.kpi-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
    margin-bottom: 10px;
    flex-wrap: wrap;
}

.kpi-label {
    font-size: 11.5px;
    font-weight: 500;
    color: #64748b;
    line-height: 1.2;
}

.kpi-pill-pos, .kpi-pill-warn, .kpi-pill-danger, .kpi-pill-neutral {
    font-size: 10.5px;
    font-weight: 600;
    padding: 2px 7px;
    border-radius: 999px;
    white-space: nowrap;
    flex-shrink: 0;
}

.kpi-pill-pos {
    background: #ecfdf5;
    color: #047857;
    border: 1px solid #a7f3d0;
}

.kpi-pill-warn {
    background: #fffbeb;
    color: #b45309;
    border: 1px solid #fde68a;
}

.kpi-pill-danger {
    background: #fef2f2;
    color: #b91c1c;
    border: 1px solid #fecaca;
}

.kpi-pill-neutral {
    background: #f1f5f9;
    color: #475569;
    border: 1px solid #e2e8f0;
}

.kpi-main {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 8px;
}

.kpi-main svg {
    max-width: 68px;
    height: auto;
    flex-shrink: 0;
}

.kpi-value {
    font-size: clamp(18px, 1.8vw, 24px);
    font-weight: 700;
    color: #0f172a;
    letter-spacing: -0.03em;
    line-height: 1.1;
    white-space: nowrap;
}

.kpi-sub {
    font-size: 11px;
    color: #94a3b8;
    margin-top: 6px;
}

.section-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
}

.section-title {
    font-size: 14px;
    font-weight: 600;
    color: #0f172a;
}

.section-meta {
    font-size: 11px;
    color: #64748b;
    font-family: 'JetBrains Mono', monospace;
}

.metric-row {
    padding: 11px 14px;
    border: 1px solid #f1f5f9;
    background: #f8fafc;
    border-radius: 10px;
    margin-bottom: 9px;
}

.metric-row-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 5px;
}

.metric-row-name {
    font-size: 12px;
    font-weight: 600;
    color: #334155;
}

.metric-row-target {
    font-size: 11px;
    color: #64748b;
    font-family: 'JetBrains Mono', monospace;
}

.metric-row-val {
    font-size: 17px;
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 7px;
}

.prog-track {
    width: 100%;
    height: 6px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
}

.prog-fill {
    height: 100%;
    border-radius: 999px;
}

div.stButton > button {
    background-color: #ffffff;
    color: #0f172a;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    font-size: 12px;
    font-weight: 600;
    padding: 0.45rem 0.9rem;
    transition: all 0.15s ease;
    width: 100%;
}

div.stButton > button:hover {
    border-color: #0f172a;
    background-color: #0f172a;
    color: #ffffff;
}

@media (max-width: 1200px) {
    .block-container {
        padding-left: 1.1rem !important;
        padding-right: 1.1rem !important;
        padding-top: 1rem !important;
    }
    .hero-cover {
        padding: 18px 20px;
    }
    .hero-title {
        font-size: 21px;
    }
    .hero-art {
        display: none;
    }
    .kpi-card {
        padding: 12px 13px;
    }
    .kpi-main svg {
        display: none;
    }
}
</style>""",
    unsafe_allow_html=True,
)


# ==============================================================================
# CARGA DE DADOS
# ==============================================================================
@st.cache_data
def carregar_dados():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    ativos_path = os.path.join(base_dir, "ativos_frota.csv")
    os_path = os.path.join(base_dir, "ordens_servico.csv")

    regerar = False
    if not (os.path.exists(ativos_path) and os.path.exists(os_path)):
        regerar = True
    else:
        cols_os = pd.read_csv(os_path, nrows=1).columns
        if "causa_raiz" not in cols_os or "custo_parada" not in cols_os:
            regerar = True

    if regerar:
        from gerar_base import gerar_bases
        gerar_bases(base_dir)

    df_ativos = pd.read_csv(ativos_path)
    df_os = pd.read_csv(os_path, parse_dates=["data_abertura", "data_fechamento"])
    return df_ativos, df_os


df_ativos_all, df_os_all = carregar_dados()


# ==============================================================================
# HELPERS VISUAIS & MÉTRICAS
# ==============================================================================
def fmt_brl(valor: float) -> str:
    if valor >= 1_000_000:
        return f"R$ {valor / 1_000_000:,.2f} Mi".replace(",", "X").replace(".", ",").replace("X", ".")
    if valor >= 1_000:
        return f"R$ {valor:,.0f}".replace(",", ".")
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def fmt_dec(valor: float, casas: int = 1) -> str:
    return f"{valor:.{casas}f}".replace(".", ",")


def sparkline_svg(values: list[float], stroke: str = "#0d9488") -> str:
    if not values or len(values) < 2:
        return ""
    w, h = 84, 28
    vmin, vmax = min(values), max(values)
    span = (vmax - vmin) if vmax != vmin else 1.0
    pts = []
    for i, v in enumerate(values):
        x = round(2 + (w - 4) * (i / (len(values) - 1)), 1)
        y = round((h - 4) - ((v - vmin) / span) * (h - 8) + 2, 1)
        pts.append(f"{x},{y}")
    points_str = " ".join(pts)
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg"><polyline points="{points_str}" fill="none" stroke="{stroke}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def render_kpi_card(label: str, value: str, badge_text: str, badge_type: str, sub: str, spark_vals: list[float] | None = None, stroke: str = "#0d9488"):
    badge_cls = {
        "pos": "kpi-pill-pos",
        "warn": "kpi-pill-warn",
        "danger": "kpi-pill-danger",
        "neutral": "kpi-pill-neutral",
    }.get(badge_type, "kpi-pill-neutral")
    svg = sparkline_svg(spark_vals or [], stroke=stroke)
    html = (
        f'<div class="kpi-card">'
        f'<div class="kpi-top"><span class="kpi-label">{label}</span><span class="{badge_cls}">{badge_text}</span></div>'
        f'<div class="kpi-main"><div class="kpi-value">{value}</div><div>{svg}</div></div>'
        f'<div class="kpi-sub">{sub}</div>'
        f'</div>'
    )
    st.markdown(html, unsafe_allow_html=True)


def calcular_kpis(df_ativos: pd.DataFrame, df_os: pd.DataFrame) -> dict:
    n_ativos = max(len(df_ativos), 1)
    ativos_op = int((df_ativos["status_ativo"] == "Ativo").sum())
    n_meses = max(df_os["ano_mes"].nunique(), 1)
    horas_calendario = n_ativos * n_meses * 30 * 12
    km_total = float(df_ativos["km_mes_medio"].sum()) * n_meses

    total_os = len(df_os)
    df_corr = df_os[df_os["tipo_os"] == "Corretiva"]
    n_corr = len(df_corr)
    n_prev = total_os - n_corr

    horas_paradas_total = float(df_os["horas_paradas"].sum())
    horas_paradas_corr = float(df_corr["horas_paradas"].sum())

    disponibilidade = max(0.0, min(100.0, (1.0 - horas_paradas_total / max(horas_calendario, 1)) * 100))
    mtbf = (horas_calendario - horas_paradas_corr) / max(n_corr, 1)
    mttr = horas_paradas_corr / max(n_corr, 1) if n_corr > 0 else 0.0
    taxa_prev = (n_prev / max(total_os, 1)) * 100
    taxa_retrabalho = (df_os["retrabalho"].mean() * 100) if total_os > 0 else 0.0
    taxa_sla = (df_os["dentro_sla"].mean() * 100) if total_os > 0 else 100.0

    custo_total = float(df_os["custo_total"].sum())
    custo_pecas = float(df_os["custo_pecas"].sum())
    custo_mo = float(df_os["custo_mao_obra"].sum())
    custo_parada = float(df_os["custo_parada"].sum())
    custo_medio_os = custo_total / max(total_os, 1)
    custo_por_km = custo_total / max(km_total, 1)

    indice = min(
        100.0,
        round(
            (min(disponibilidade, 100) / 100) * 35
            + (min(taxa_prev, 85) / 85) * 25
            + (max(0, 10 - mttr) / 10) * 20
            + (taxa_sla / 100) * 20,
            1,
        ),
    )

    return {
        "n_ativos": n_ativos,
        "ativos_op": ativos_op,
        "n_meses": n_meses,
        "km_total": km_total,
        "total_os": total_os,
        "n_corr": n_corr,
        "n_prev": n_prev,
        "disponibilidade": disponibilidade,
        "mtbf": mtbf,
        "mttr": mttr,
        "taxa_prev": taxa_prev,
        "taxa_retrabalho": taxa_retrabalho,
        "taxa_sla": taxa_sla,
        "custo_total": custo_total,
        "custo_pecas": custo_pecas,
        "custo_mo": custo_mo,
        "custo_parada": custo_parada,
        "custo_medio_os": custo_medio_os,
        "custo_por_km": custo_por_km,
        "horas_paradas_total": horas_paradas_total,
        "horas_paradas_corr": horas_paradas_corr,
        "indice": indice,
    }


def layout_plotly_limpo(fig: go.Figure, height: int = 310) -> go.Figure:
    fig.update_layout(
        height=height,
        margin=dict(l=8, r=8, t=12, b=8),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", size=12, color="#475569"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, title=None),
        xaxis=dict(showgrid=False, linecolor="#e2e8f0", tickfont=dict(size=11)),
        yaxis=dict(gridcolor="#f1f5f9", zeroline=False, tickfont=dict(size=11)),
        hoverlabel=dict(bgcolor="#0f172a", font_size=12, font_family="Inter", font_color="#ffffff"),
    )
    return fig


# ==============================================================================
# NAVEGAÇÃO & FILTROS LATERAIS
# ==============================================================================
PAGES = [
    "Visão Geral",
    "Disponibilidade & MTBF",
    "Falhas, Causa Raiz & Preditiva",
    "Custos, TCO & Oficinas",
    "Simulador de Cenários",
    "Sobre o Projeto",
]

if "pagina" not in st.session_state:
    st.session_state["pagina"] = "Visão Geral"

with st.sidebar:
    st.markdown(
        '<div class="brand-box"><div class="brand-mark">CF</div><div><div class="brand-name">Confiabilidade Frota</div><div class="brand-sub">MTBF • MTTR • Manutenção</div></div></div>',
        unsafe_allow_html=True,
    )

    pagina_escolhida = st.radio(
        "Navegação",
        PAGES,
        index=PAGES.index(st.session_state["pagina"]),
        label_visibility="collapsed",
    )
    st.session_state["pagina"] = pagina_escolhida

    st.markdown("---")
    st.caption("FILTROS GLOBAIS")

    unidades = ["Todas"] + sorted(df_ativos_all["unidade"].unique().tolist())
    filtro_unidade = st.selectbox("Unidade", unidades, index=0)

    tipos_frota = ["Todos"] + sorted(df_ativos_all["tipo_frota"].unique().tolist())
    filtro_frota = st.selectbox("Tipo de Frota", tipos_frota, index=0)

    meses_disp = sorted(df_os_all["ano_mes"].unique().tolist())
    filtro_meses = st.select_slider(
        "Período (2026)",
        options=meses_disp,
        value=(meses_disp[0], meses_disp[-1]),
        format_func=lambda m: f"{m[5:]}/{m[2:4]}",
    )

    st.markdown("---")
    st.caption("Welliton Almeida · Análise de Dados")

# Aplicar filtros
df_ativos = df_ativos_all.copy()
df_os = df_os_all.copy()

if filtro_unidade != "Todas":
    df_ativos = df_ativos[df_ativos["unidade"] == filtro_unidade]
    df_os = df_os[df_os["unidade"] == filtro_unidade]

if filtro_frota != "Todos":
    df_ativos = df_ativos[df_ativos["tipo_frota"] == filtro_frota]
    df_os = df_os[df_os["tipo_frota"] == filtro_frota]

df_os = df_os[(df_os["ano_mes"] >= filtro_meses[0]) & (df_os["ano_mes"] <= filtro_meses[1])]

kpis = calcular_kpis(df_ativos, df_os)

mensal = (
    df_os.groupby(["ano_mes", "mes_label"], as_index=False)
    .agg(
        total_os=("os_id", "count"),
        corretivas=("parada_nao_programada", "sum"),
        horas_paradas=("horas_paradas", "sum"),
        custo_total=("custo_total", "sum"),
        custo_pecas=("custo_pecas", "sum"),
        custo_mo=("custo_mao_obra", "sum"),
        custo_parada=("custo_parada", "sum"),
        retrabalhos=("retrabalho", "sum"),
    )
    .sort_values("ano_mes")
)
mensal["preventivas"] = mensal["total_os"] - mensal["corretivas"]
mensal["taxa_prev"] = (mensal["preventivas"] / mensal["total_os"].clip(lower=1)) * 100
horas_mes_frota = max(len(df_ativos), 1) * 30 * 12
mensal["disponibilidade"] = (1 - mensal["horas_paradas"] / horas_mes_frota) * 100
mensal["mtbf"] = (horas_mes_frota - mensal["horas_paradas"]) / mensal["corretivas"].clip(lower=1)
mensal["mttr"] = mensal["horas_paradas"] / mensal["corretivas"].clip(lower=1)


# ==============================================================================
# PÁGINA 1: VISÃO GERAL
# ==============================================================================
if st.session_state["pagina"] == "Visão Geral":
    hero_svg = (
        '<svg width="240" height="118" viewBox="0 0 240 118" fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<defs>'
        '<linearGradient id="gLine" x1="0" y1="0" x2="240" y2="0" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#2dd4bf" stop-opacity="0.25"/>'
        '<stop offset="55%" stop-color="#5eead4" stop-opacity="0.95"/>'
        '<stop offset="100%" stop-color="#38bdf8" stop-opacity="1"/>'
        '</linearGradient>'
        '<linearGradient id="gArea" x1="0" y1="20" x2="0" y2="112" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#14b8a6" stop-opacity="0.32"/>'
        '<stop offset="100%" stop-color="#14b8a6" stop-opacity="0.0"/>'
        '</linearGradient>'
        '</defs>'
        '<g stroke="#ffffff" stroke-opacity="0.08" stroke-width="1">'
        '<line x1="0" y1="24" x2="240" y2="24"/>'
        '<line x1="0" y1="54" x2="240" y2="54"/>'
        '<line x1="0" y1="84" x2="240" y2="84"/>'
        '<line x1="48" y1="0" x2="48" y2="118"/>'
        '<line x1="112" y1="0" x2="112" y2="118"/>'
        '<line x1="176" y1="0" x2="176" y2="118"/>'
        '</g>'
        '<path d="M8 94 C 36 88, 52 70, 76 74 C 102 78, 122 46, 152 48 C 178 50, 198 22, 232 18 L 232 112 L 8 112 Z" fill="url(#gArea)"/>'
        '<path d="M8 94 C 36 88, 52 70, 76 74 C 102 78, 122 46, 152 48 C 178 50, 198 22, 232 18" stroke="url(#gLine)" stroke-width="2.6" stroke-linecap="round"/>'
        '<circle cx="76" cy="74" r="3.5" fill="#0f172a" stroke="#5eead4" stroke-width="2"/>'
        '<circle cx="152" cy="48" r="4" fill="#0f172a" stroke="#5eead4" stroke-width="2.2"/>'
        '<circle cx="232" cy="18" r="5" fill="#38bdf8" fill-opacity="0.28"/>'
        '<circle cx="232" cy="18" r="3" fill="#e0f2fe"/>'
        '</svg>'
    )
    st.markdown(
        f'<div class="hero-cover">'
        f'<div class="hero-cover-left">'
        f'<div class="hero-kicker"><span class="status-dot"></span>Engenharia de Manutenção · Dados D+0</div>'
        f'<h1 class="hero-title">Visão Geral de Confiabilidade</h1>'
        f'<div class="hero-sub">Monitoramento executivo de disponibilidade mecânica, MTBF/MTTR, retrabalho e TCO da frota</div>'
        f'<div class="hero-pills">'
        f'<span class="hero-pill"><strong>{kpis["ativos_op"]}</strong> de {kpis["n_ativos"]} ativos em operação</span>'
        f'<span class="hero-pill">Índice Geral: <strong>{fmt_dec(kpis["indice"], 1)}/100</strong></span>'
        f'<span class="hero-pill">SLA Oficinas: <strong>{fmt_dec(kpis["taxa_sla"], 1)}%</strong></span>'
        f'</div>'
        f'</div>'
        f'<div class="hero-art">{hero_svg}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi_card(
            "Disponibilidade Mecânica",
            f'{fmt_dec(kpis["disponibilidade"], 2)}%',
            "Meta 95%",
            "pos" if kpis["disponibilidade"] >= 95 else "warn",
            f'{kpis["horas_paradas_total"]:,.0f}h paradas acumuladas'.replace(",", "."),
            mensal["disponibilidade"].tolist(),
            stroke="#0d9488",
        )
    with c2:
        render_kpi_card(
            "MTBF Médio",
            f'{kpis["mtbf"]:.0f} h',
            f'MTTR {fmt_dec(kpis["mttr"], 1)}h',
            "pos" if kpis["mttr"] <= 5.5 else "warn",
            f'{kpis["n_corr"]} paradas corretivas no período',
            mensal["mtbf"].tolist(),
            stroke="#2563eb",
        )
    with c3:
        render_kpi_card(
            "Taxa Preventiva",
            f'{fmt_dec(kpis["taxa_prev"], 1)}%',
            f'Retrab. {fmt_dec(kpis["taxa_retrabalho"], 1)}%',
            "pos" if kpis["taxa_prev"] >= 70 else "warn",
            f'{kpis["n_prev"]} preventivas de {kpis["total_os"]} OS',
            mensal["taxa_prev"].tolist(),
            stroke="#7c3aed",
        )
    with c4:
        render_kpi_card(
            "Custo Total Manutenção",
            fmt_brl(kpis["custo_total"]),
            f'R$ {fmt_dec(kpis["custo_por_km"], 2)}/km',
            "neutral",
            f'Média {fmt_brl(kpis["custo_medio_os"])}/OS · Parada {fmt_brl(kpis["custo_parada"])}',
            mensal["custo_total"].tolist(),
            stroke="#0f172a",
        )

    st.write("")

    col_left, col_right = st.columns([1.65, 1.0], gap="medium")

    with col_left:
        with st.container(border=True):
            st.markdown(
                '<div class="section-head"><span class="section-title">Volume de OS (Preventiva vs. Corretiva) & Custo Mensal</span><span class="section-meta">Evolução 2026</span></div>',
                unsafe_allow_html=True,
            )
            fig = go.Figure()
            fig.add_trace(go.Bar(x=mensal["mes_label"], y=mensal["preventivas"], name="Preventiva", marker_color="#0f172a"))
            fig.add_trace(go.Bar(x=mensal["mes_label"], y=mensal["corretivas"], name="Corretiva", marker_color="#0d9488"))
            fig.add_trace(go.Scatter(x=mensal["mes_label"], y=mensal["custo_total"] / 1000, name="Custo (R$ mil)", yaxis="y2", mode="lines+markers", line=dict(color="#f59e0b", width=2.5)))
            fig.update_layout(barmode="stack", bargap=0.32, yaxis2=dict(overlaying="y", side="right", showgrid=False, title="R$ mil"))
            st.plotly_chart(layout_plotly_limpo(fig, height=315), use_container_width=True)

        with st.container(border=True):
            st.markdown(
                '<div class="section-head"><span class="section-title">Explorar Módulos Analíticos</span><span class="section-meta">Acesso rápido</span></div>',
                unsafe_allow_html=True,
            )
            b1, b2, b3, b4 = st.columns(4)
            with b1:
                if st.button("Disponibilidade →", key="nav_disp"):
                    st.session_state["pagina"] = "Disponibilidade & MTBF"
                    st.rerun()
            with b2:
                if st.button("Falhas & Preditiva →", key="nav_prev"):
                    st.session_state["pagina"] = "Falhas, Causa Raiz & Preditiva"
                    st.rerun()
            with b3:
                if st.button("Custos & Oficinas →", key="nav_cust"):
                    st.session_state["pagina"] = "Custos, TCO & Oficinas"
                    st.rerun()
            with b4:
                if st.button("Simulador →", key="nav_sim"):
                    st.session_state["pagina"] = "Simulador de Cenários"
                    st.rerun()

    with col_right:
        disp_pct = min(100, kpis["disponibilidade"])
        prev_pct = min(100, (kpis["taxa_prev"] / 75.0) * 100)
        mttr_pct = min(100, max(10, (4.5 / max(kpis["mttr"], 0.1)) * 100))
        sla_pct = min(100, kpis["taxa_sla"])

        destaques_html = (
            f'<div class="bento-card">'
            f'<div class="section-head"><span class="section-title">Destaques Operacionais</span><span class="kpi-pill-pos">Índice {fmt_dec(kpis["indice"], 1)}/100</span></div>'
            f'<div class="metric-row">'
            f'<div class="metric-row-top"><span class="metric-row-name">Disponibilidade Mecânica</span><span class="metric-row-target">Meta: 95,0%</span></div>'
            f'<div class="metric-row-val">{fmt_dec(kpis["disponibilidade"], 2)}%</div>'
            f'<div class="prog-track"><div class="prog-fill" style="width:{disp_pct:.1f}%;background:#0d9488;"></div></div>'
            f'</div>'
            f'<div class="metric-row">'
            f'<div class="metric-row-top"><span class="metric-row-name">Maturidade Preventiva</span><span class="metric-row-target">Meta: 75,0%</span></div>'
            f'<div class="metric-row-val">{fmt_dec(kpis["taxa_prev"], 1)}%</div>'
            f'<div class="prog-track"><div class="prog-fill" style="width:{prev_pct:.1f}%;background:#2563eb;"></div></div>'
            f'</div>'
            f'<div class="metric-row">'
            f'<div class="metric-row-top"><span class="metric-row-name">Cumprimento de SLA Oficinas</span><span class="metric-row-target">Meta: 85,0%</span></div>'
            f'<div class="metric-row-val">{fmt_dec(kpis["taxa_sla"], 1)}%</div>'
            f'<div class="prog-track"><div class="prog-fill" style="width:{sla_pct:.1f}%;background:#7c3aed;"></div></div>'
            f'</div>'
            f'<div class="metric-row" style="margin-bottom:0;">'
            f'<div class="metric-row-top"><span class="metric-row-name">MTTR (Tempo Médio Reparo)</span><span class="metric-row-target">Meta: &le; 4,5h</span></div>'
            f'<div class="metric-row-val">{fmt_dec(kpis["mttr"], 1)} h</div>'
            f'<div class="prog-track"><div class="prog-fill" style="width:{mttr_pct:.1f}%;background:#f59e0b;"></div></div>'
            f'</div>'
            f'</div>'
        )
        st.markdown(destaques_html, unsafe_allow_html=True)

        top_sis = (
            df_os.groupby("sistema", as_index=False)
            .agg(horas=("horas_paradas", "sum"), custo=("custo_total", "sum"))
            .sort_values("horas", ascending=False)
            .head(3)
        )
        rows_html = ""
        for _, r in top_sis.iterrows():
            rows_html += (
                f'<div style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid #f1f5f9;font-size:12px;">'
                f'<span style="color:#334155;font-weight:500;">{r["sistema"]}</span>'
                f'<span style="font-family:JetBrains Mono,monospace;color:#0f172a;font-weight:600;">{r["horas"]:.0f} h · {fmt_brl(r["custo"])}</span>'
                f'</div>'
            )
        st.markdown(
            f'<div class="bento-card"><div class="section-head"><span class="section-title">Principais Ofensores</span><span class="section-meta">3 maiores</span></div>{rows_html}</div>',
            unsafe_allow_html=True,
        )


# ==============================================================================
# PÁGINA 2: DISPONIBILIDADE & MTBF
# ==============================================================================
elif st.session_state["pagina"] == "Disponibilidade & MTBF":
    st.markdown(
        '<div class="page-header"><div><h1 class="page-title">Disponibilidade & Confiabilidade (MTBF / MTTR)</h1><div class="page-subtitle">Evolução mensal, matriz de risco por veículo (MTBF × MTTR) e ranking completo por placa</div></div></div>',
        unsafe_allow_html=True,
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("Disponibilidade", f'{fmt_dec(kpis["disponibilidade"], 2)}%', "Meta 95%", "pos" if kpis["disponibilidade"] >= 95 else "warn", "Tempo produtivo da frota")
    with k2:
        render_kpi_card("MTBF Médio", f'{kpis["mtbf"]:.0f} h', "Confiabilidade", "pos", "Tempo médio entre falhas")
    with k3:
        render_kpi_card("MTTR Médio", f'{fmt_dec(kpis["mttr"], 1)} h', "Meta <= 4,5h", "warn" if kpis["mttr"] > 4.5 else "pos", "Tempo médio de reparo")
    with k4:
        render_kpi_card("Horas Não Programadas", f'{kpis["horas_paradas_corr"]:.0f} h', f'{fmt_dec(kpis["horas_paradas_corr"]/max(kpis["horas_paradas_total"],1)*100, 0)}% do total', "danger", "Impacto direto em rota")

    st.write("")
    col1, col2 = st.columns(2, gap="medium")
    with col1:
        with st.container(border=True):
            st.markdown('<div class="section-head"><span class="section-title">Disponibilidade Mensal vs. Meta (95%)</span></div>', unsafe_allow_html=True)
            fig1 = go.Figure()
            fig1.add_trace(go.Scatter(x=mensal["mes_label"], y=mensal["disponibilidade"], mode="lines+markers", name="Disponibilidade (%)", line=dict(color="#0d9488", width=2.5), fill="tozeroy", fillcolor="rgba(13,148,136,0.08)"))
            fig1.add_hline(y=95.0, line_dash="dot", line_color="#94a3b8", annotation_text="Meta 95%")
            st.plotly_chart(layout_plotly_limpo(fig1, height=290), use_container_width=True)

    with col2:
        with st.container(border=True):
            st.markdown('<div class="section-head"><span class="section-title">MTBF (h) vs. MTTR (h)</span></div>', unsafe_allow_html=True)
            fig2 = go.Figure()
            fig2.add_trace(go.Bar(x=mensal["mes_label"], y=mensal["mtbf"], name="MTBF (h)", marker_color="#0f172a"))
            fig2.add_trace(go.Scatter(x=mensal["mes_label"], y=mensal["mttr"], name="MTTR (h)", yaxis="y2", mode="lines+markers", line=dict(color="#f59e0b", width=2.5)))
            fig2.update_layout(yaxis2=dict(overlaying="y", side="right", showgrid=False))
            st.plotly_chart(layout_plotly_limpo(fig2, height=290), use_container_width=True)

    # Matriz de Risco por Placa (MTBF x MTTR)
    horas_ativo = kpis["n_meses"] * 30 * 12
    por_placa = (
        df_os.groupby(["placa", "tipo_frota", "unidade"], as_index=False)
        .agg(
            total_os=("os_id", "count"),
            corretivas=("parada_nao_programada", "sum"),
            horas_paradas=("horas_paradas", "sum"),
            custo_total=("custo_total", "sum"),
            retrabalho_pct=("retrabalho", lambda s: round(s.mean() * 100, 1)),
        )
    )
    por_placa = por_placa.merge(df_ativos[["placa", "km_mes_medio"]], on="placa", how="left")
    por_placa["disponibilidade_pct"] = ((1 - por_placa["horas_paradas"] / horas_ativo) * 100).round(2)
    por_placa["mtbf_h"] = ((horas_ativo - por_placa["horas_paradas"]) / por_placa["corretivas"].clip(lower=1)).round(0)
    por_placa["mttr_h"] = (por_placa["horas_paradas"] / por_placa["corretivas"].clip(lower=1)).round(1)
    por_placa["custo_km"] = (por_placa["custo_total"] / (por_placa["km_mes_medio"].fillna(8000) * kpis["n_meses"])).round(2)

    with st.container(border=True):
        st.markdown('<div class="section-head"><span class="section-title">Matriz de Risco por Veículo (MTBF × MTTR × Custo)</span><span class="section-meta">Canto inferior direito = maior criticidade</span></div>', unsafe_allow_html=True)
        fig_sc = px.scatter(
            por_placa,
            x="mttr_h",
            y="mtbf_h",
            size="custo_total",
            color="tipo_frota",
            hover_name="placa",
            hover_data={"disponibilidade_pct": True, "custo_total": ":,.0f", "corretivas": True},
            labels={"mttr_h": "MTTR (horas de reparo)", "mtbf_h": "MTBF (horas entre falhas)", "tipo_frota": "Frota"},
            color_discrete_sequence=["#0f172a", "#0d9488", "#2563eb", "#f59e0b", "#7c3aed", "#64748b"],
        )
        st.plotly_chart(layout_plotly_limpo(fig_sc, height=320), use_container_width=True)

    with st.container(border=True):
        st.markdown('<div class="section-head"><span class="section-title">Ranking Completo de Confiabilidade por Placa</span></div>', unsafe_allow_html=True)
        cols_show = ["placa", "tipo_frota", "unidade", "disponibilidade_pct", "mtbf_h", "mttr_h", "corretivas", "retrabalho_pct", "custo_km", "custo_total"]
        st.dataframe(
            por_placa[cols_show].sort_values("disponibilidade_pct").rename(
                columns={
                    "placa": "Placa", "tipo_frota": "Frota", "unidade": "Unidade",
                    "disponibilidade_pct": "Disponib. (%)", "mtbf_h": "MTBF (h)", "mttr_h": "MTTR (h)",
                    "corretivas": "Corretivas", "retrabalho_pct": "Retrabalho (%)", "custo_km": "R$/km", "custo_total": "Custo Total (R$)",
                }
            ),
            use_container_width=True,
            hide_index=True,
        )


# ==============================================================================
# PÁGINA 3: FALHAS, CAUSA RAIZ & PREDITIVA
# ==============================================================================
elif st.session_state["pagina"] == "Falhas, Causa Raiz & Preditiva":
    st.markdown(
        '<div class="page-header"><div><h1 class="page-title">Falhas, Causa Raiz & Fila Preditiva</h1><div class="page-subtitle">Pareto 80/20 de sistemas, causas raiz de corretivas, mapa de calor por frota e gatilhos de revisão</div></div></div>',
        unsafe_allow_html=True,
    )

    df_corr = df_os[df_os["tipo_os"] == "Corretiva"]
    alertas_km = int((df_ativos["km_restante_preventiva"] <= 1500).sum())

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("OS Corretivas", f'{kpis["n_corr"]}', f'{fmt_dec(100 - kpis["taxa_prev"], 1)}% do total', "warn", "Paradas não planejadas")
    with k2:
        render_kpi_card("Taxa de Retrabalho", f'{fmt_dec(kpis["taxa_retrabalho"], 1)}%', "Meta <= 5%", "danger" if kpis["taxa_retrabalho"] > 5 else "pos", "OS reabertas no mesmo sistema")
    with k3:
        render_kpi_card("Custo de Parada", fmt_brl(kpis["custo_parada"]), "Lucro cessante", "danger", "Receita perdida com frota parada")
    with k4:
        render_kpi_card("Alertas Preventiva", f"{alertas_km} veículos", "< 1.500 km", "warn" if alertas_km > 0 else "pos", "Prontos p/ abertura de OS")

    st.write("")
    col1, col2 = st.columns([1.25, 1.0], gap="medium")
    with col1:
        with st.container(border=True):
            st.markdown('<div class="section-head"><span class="section-title">Pareto 80/20 — Horas Paradas por Sistema</span></div>', unsafe_allow_html=True)
            pareto = df_os.groupby("sistema", as_index=False)["horas_paradas"].sum().sort_values("horas_paradas", ascending=False)
            pareto["acum_pct"] = (pareto["horas_paradas"].cumsum() / max(pareto["horas_paradas"].sum(), 1)) * 100
            fig_p = go.Figure()
            fig_p.add_trace(go.Bar(x=pareto["sistema"], y=pareto["horas_paradas"], name="Horas Paradas", marker_color="#0f172a"))
            fig_p.add_trace(go.Scatter(x=pareto["sistema"], y=pareto["acum_pct"], name="% Acumulado", yaxis="y2", mode="lines+markers", line=dict(color="#0d9488", width=2.5)))
            fig_p.update_layout(yaxis2=dict(overlaying="y", side="right", range=[0, 105], showgrid=False, ticksuffix="%"))
            st.plotly_chart(layout_plotly_limpo(fig_p, height=300), use_container_width=True)

    with col2:
        with st.container(border=True):
            st.markdown('<div class="section-head"><span class="section-title">Causa Raiz das Falhas Corretivas</span></div>', unsafe_allow_html=True)
            causas = df_corr.groupby("causa_raiz", as_index=False)["os_id"].count().sort_values("os_id", ascending=True)
            fig_c = go.Figure(go.Bar(x=causas["os_id"], y=causas["causa_raiz"], orientation="h", marker_color="#0d9488"))
            st.plotly_chart(layout_plotly_limpo(fig_c, height=300), use_container_width=True)

    col3, col4 = st.columns([1.15, 1.0], gap="medium")
    with col3:
        with st.container(border=True):
            st.markdown('<div class="section-head"><span class="section-title">Mapa de Calor — Falhas por Sistema × Tipo de Frota</span></div>', unsafe_allow_html=True)
            piv = pd.pivot_table(df_corr, index="sistema", columns="tipo_frota", values="os_id", aggfunc="count", fill_value=0)
            fig_hm = px.imshow(piv, text_auto=True, color_continuous_scale=["#f1f5f9", "#5eead4", "#0f766e", "#0f172a"], aspect="auto")
            fig_hm.update_layout(coloraxis_showscale=False)
            st.plotly_chart(layout_plotly_limpo(fig_hm, height=290), use_container_width=True)

    with col4:
        with st.container(border=True):
            st.markdown('<div class="section-head"><span class="section-title">Fila Preditiva — Próximos da Preventiva</span><span class="section-meta">Gatilho &lt; 1.000 km</span></div>', unsafe_allow_html=True)
            fila = df_ativos[["placa", "tipo_frota", "unidade", "hodometro_atual", "km_restante_preventiva"]].sort_values("km_restante_preventiva").head(8).copy()
            fila["prioridade"] = np.where(fila["km_restante_preventiva"] <= 1000, "Crítico", np.where(fila["km_restante_preventiva"] <= 2500, "Atenção", "Normal"))
            st.dataframe(
                fila.rename(columns={"placa": "Placa", "tipo_frota": "Frota", "unidade": "Unidade", "hodometro_atual": "Hodômetro", "km_restante_preventiva": "KM Restante", "prioridade": "Status"}),
                use_container_width=True,
                hide_index=True,
            )


# ==============================================================================
# PÁGINA 4: CUSTOS, TCO & OFICINAS
# ==============================================================================
elif st.session_state["pagina"] == "Custos, TCO & Oficinas":
    st.markdown(
        '<div class="page-header"><div><h1 class="page-title">Custos, TCO & Comparativo de Oficinas</h1><div class="page-subtitle">Abertura Peças × Mão de Obra × Lucro Cessante, SLA de oficinas e auditoria detalhada de OS</div></div></div>',
        unsafe_allow_html=True,
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("Custo Direto Total", fmt_brl(kpis["custo_total"]), f'{fmt_brl(kpis["custo_medio_os"])}/OS', "neutral", "Peças + mão de obra")
    with k2:
        render_kpi_card("Custo por KM", f'R$ {fmt_dec(kpis["custo_por_km"], 2)}', "Manutenção/km", "pos" if kpis["custo_por_km"] <= 0.65 else "warn", f'{kpis["km_total"]/1000:,.0f} mil km rodados'.replace(",", "."))
    with k3:
        render_kpi_card("Peças vs. Mão de Obra", f'{fmt_dec(kpis["custo_pecas"]/max(kpis["custo_total"],1)*100, 0)}% / {fmt_dec(kpis["custo_mo"]/max(kpis["custo_total"],1)*100, 0)}%', "Composição", "neutral", f'Peças {fmt_brl(kpis["custo_pecas"])}')
    with k4:
        render_kpi_card("Custo de Oportunidade", fmt_brl(kpis["custo_parada"]), "Frota parada", "danger", "Receita não faturada")

    st.write("")
    col1, col2 = st.columns(2, gap="medium")
    with col1:
        with st.container(border=True):
            st.markdown('<div class="section-head"><span class="section-title">Composição Mensal do TCO (Peças + M.O. + Parada)</span></div>', unsafe_allow_html=True)
            fig_tco = go.Figure()
            fig_tco.add_trace(go.Bar(x=mensal["mes_label"], y=mensal["custo_pecas"] / 1000, name="Peças (R$ mil)", marker_color="#0f172a"))
            fig_tco.add_trace(go.Bar(x=mensal["mes_label"], y=mensal["custo_mo"] / 1000, name="Mão de Obra (R$ mil)", marker_color="#0d9488"))
            fig_tco.add_trace(go.Bar(x=mensal["mes_label"], y=mensal["custo_parada"] / 1000, name="Lucro Cessante (R$ mil)", marker_color="#f59e0b"))
            fig_tco.update_layout(barmode="stack")
            st.plotly_chart(layout_plotly_limpo(fig_tco, height=300), use_container_width=True)

    with col2:
        with st.container(border=True):
            st.markdown('<div class="section-head"><span class="section-title">Benchmark de Oficinas (Custo Médio, SLA & Retrabalho)</span></div>', unsafe_allow_html=True)
            por_of = (
                df_os.groupby("oficina", as_index=False)
                .agg(
                    qtd_os=("os_id", "count"),
                    custo_medio=("custo_total", "mean"),
                    tempo_medio=("horas_paradas", "mean"),
                    sla_pct=("dentro_sla", lambda s: round(s.mean() * 100, 1)),
                    retrab_pct=("retrabalho", lambda s: round(s.mean() * 100, 1)),
                )
                .sort_values("custo_medio", ascending=False)
            )
            por_of["custo_medio"] = por_of["custo_medio"].round(0)
            por_of["tempo_medio"] = por_of["tempo_medio"].round(1)
            st.dataframe(
                por_of.rename(columns={"oficina": "Oficina", "qtd_os": "OS", "custo_medio": "Custo Médio (R$)", "tempo_medio": "MTTR (h)", "sla_pct": "SLA (%)", "retrab_pct": "Retrab. (%)"}),
                use_container_width=True,
                hide_index=True,
            )

    with st.container(border=True):
        st.markdown('<div class="section-head"><span class="section-title">Auditoria Detalhada de Ordens de Serviço</span></div>', unsafe_allow_html=True)
        busca = st.text_input("Filtrar por placa, sistema ou oficina", placeholder="Ex.: ABC-4E21, Motor, Interna...")
        df_tab = df_os.copy()
        if busca.strip():
            mask = (
                df_tab["placa"].str.contains(busca, case=False, na=False)
                | df_tab["sistema"].str.contains(busca, case=False, na=False)
                | df_tab["oficina"].str.contains(busca, case=False, na=False)
            )
            df_tab = df_tab[mask]
        st.dataframe(
            df_tab[["os_id", "data_abertura", "placa", "tipo_os", "sistema", "causa_raiz", "oficina", "horas_paradas", "custo_total", "retrabalho"]].head(120),
            use_container_width=True,
            hide_index=True,
        )
        st.download_button("Baixar base filtrada (.csv)", df_tab.to_csv(index=False).encode("utf-8"), "ordens_servico_filtradas.csv", "text/csv")


# ==============================================================================
# PÁGINA 5: SIMULADOR DE CENÁRIOS
# ==============================================================================
elif st.session_state["pagina"] == "Simulador de Cenários":
    st.markdown(
        '<div class="page-header"><div><h1 class="page-title">Simulador de Cenários (Ganho Financeiro & SLA)</h1><div class="page-subtitle">Ajuste as alavancas operacionais para projetar impacto em disponibilidade, custo direto e receita recuperada</div></div></div>',
        unsafe_allow_html=True,
    )

    c_ctrl, c_res = st.columns([1.0, 1.5], gap="medium")
    with c_ctrl:
        with st.container(border=True):
            st.markdown('<div class="section-head"><span class="section-title">Alavancas Operacionais</span></div>', unsafe_allow_html=True)
            ganho_prev = st.slider("Aumento na taxa preventiva (+p.p.)", 0, 25, 10)
            reducao_mttr = st.slider("Redução no MTTR (%)", 0, 35, 15)
            reducao_retrab = st.slider("Redução no retrabalho (%)", 0, 60, 30)
            migracao_interna = st.slider("Migração de OS p/ oficina interna (%)", 0, 30, 10)

    corr_evitadas = int(kpis["n_corr"] * (ganho_prev / 100.0) * 1.35)
    custo_medio_corr = float(df_os[df_os["tipo_os"] == "Corretiva"]["custo_total"].mean() or 2500)
    custo_medio_prev = float(df_os[df_os["tipo_os"] == "Preventiva"]["custo_total"].mean() or 1400)

    econ_preventiva = max(0.0, corr_evitadas * (custo_medio_corr - custo_medio_prev))
    econ_retrabalho = kpis["custo_total"] * (kpis["taxa_retrabalho"] / 100.0) * (reducao_retrab / 100.0)
    econ_interna = kpis["custo_total"] * (migracao_interna / 100.0) * 0.18
    economia_direta = econ_preventiva + econ_retrabalho + econ_interna

    horas_recuperadas = kpis["horas_paradas_total"] * (reducao_mttr / 100.0) + corr_evitadas * 2.5
    receita_recuperada = horas_recuperadas * float(df_ativos["receita_hora"].mean() or 170)
    disp_proj = min(99.6, kpis["disponibilidade"] + (horas_recuperadas / max(kpis["n_ativos"] * kpis["n_meses"] * 30 * 12, 1)) * 100)

    with c_res:
        r1, r2, r3 = st.columns(3)
        with r1:
            render_kpi_card("Disponibilidade Projetada", f"{fmt_dec(disp_proj, 2)}%", f'+{fmt_dec(disp_proj - kpis["disponibilidade"], 2)} p.p.', "pos", "Novo patamar operacional", [kpis["disponibilidade"], disp_proj], "#0d9488")
        with r2:
            render_kpi_card("Economia Direta", fmt_brl(economia_direta), f"{corr_evitadas} corr. evitadas", "pos", "Preventiva + Retrab. + Interna", [0, economia_direta], "#0f172a")
        with r3:
            render_kpi_card("Receita Recuperada", fmt_brl(receita_recuperada), f"+{horas_recuperadas:.0f} h em rota", "pos", "Redução de lucro cessante", [0, receita_recuperada], "#2563eb")

        st.write("")
        with st.container(border=True):
            st.markdown('<div class="section-head"><span class="section-title">Comparativo TCO: Cenário Atual vs. Projetado (R$ mil)</span></div>', unsafe_allow_html=True)
            fig_sim = go.Figure()
            fig_sim.add_trace(go.Bar(name="Custo Direto", x=["Atual", "Projetado"], y=[kpis["custo_total"] / 1000, max(0, kpis["custo_total"] - economia_direta) / 1000], marker_color="#0f172a"))
            fig_sim.add_trace(go.Bar(name="Custo de Parada", x=["Atual", "Projetado"], y=[kpis["custo_parada"] / 1000, max(0, kpis["custo_parada"] - receita_recuperada) / 1000], marker_color="#0d9488"))
            fig_sim.update_layout(barmode="stack")
            st.plotly_chart(layout_plotly_limpo(fig_sim, height=260), use_container_width=True)


# ==============================================================================
# PÁGINA 6: SOBRE O PROJETO
# ==============================================================================
else:
    st.markdown(
        '<div class="page-header"><div><h1 class="page-title">Sobre o Projeto & Engenharia de Dados</h1><div class="page-subtitle">Fórmulas de confiabilidade, modelagem analítica e integração com automações de frota</div></div></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="bento-card">'
        '<div class="section-title" style="margin-bottom:10px;">Indicadores & Fórmulas Aplicadas</div>'
        '<p style="font-size:13px;color:#475569;line-height:1.7;">'
        '<strong>Disponibilidade Mecânica (%):</strong> <code>1 - (Horas Paradas / Horas Calendário Operacionais)</code><br>'
        '<strong>MTBF (Tempo Médio Entre Falhas):</strong> <code>(Horas Operacionais - Horas Corretivas) / Qtd. Paradas Corretivas</code><br>'
        '<strong>MTTR (Tempo Médio de Reparo):</strong> <code>Horas Paradas Corretivas / Qtd. Paradas Corretivas</code><br>'
        '<strong>Taxa de Retrabalho (%):</strong> <code>OS reabertas no mesmo sistema / Total de OS</code><br>'
        '<strong>Custo por KM (R$/km):</strong> <code>Custo Direto de Manutenção / Quilometragem Total Rodada</code><br>'
        '<strong>Custo de Oportunidade (Lucro Cessante):</strong> <code>Horas Paradas × Receita Média Horária do Ativo</code>'
        '</p>'
        '</div>',
        unsafe_allow_html=True,
    )
