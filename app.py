import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# =========================================================
# PAINEL EXECUTIVO | RELATÓRIO DE GESTÃO FACTO 2025
# =========================================================
# Como executar:
# 1. Salve este arquivo como app.py
# 2. Garanta que os arquivos abaixo estejam na mesma pasta do app.py:
#    - Facto Azul.svg
#    - Elo Vermelho.svg
#    - Elo Azul.svg
# 3. Instale as dependências:
#    pip install streamlit pandas plotly
# 4. Rode no terminal:
#    streamlit run app.py
# =========================================================

# =========================================================
# IDENTIDADE VISUAL FACTO
# =========================================================

FACTO_AZUL = "#163246"
FACTO_VERMELHO = "#d34022"
FACTO_AZUL_CLARO = "#eef4f7"
FACTO_AREIA = "#f7f3ef"
FACTO_CINZA_TEXTO = "#4b5563"
FACTO_BRANCO = "#ffffff"
FACTO_PALETA = [FACTO_AZUL, FACTO_VERMELHO, "#5f7f92", "#e8a08f", "#7b8b96", "#c7d6df"]

LOGO_FACTO = "Facto Azul.svg"
LOGO_ELO_VERMELHO = "Elo Vermelho.svg"
LOGO_ELO_AZUL = "Elo Azul.svg"


def carregar_svg_base64(caminho: str) -> str:
    """Carrega SVG local para exibição em HTML no Streamlit."""
    import base64
    path = Path(caminho)
    if not path.exists():
        return ""
    return base64.b64encode(path.read_bytes()).decode("utf-8")


logo_facto_b64 = carregar_svg_base64(LOGO_FACTO)
elo_vermelho_b64 = carregar_svg_base64(LOGO_ELO_VERMELHO)
elo_azul_b64 = carregar_svg_base64(LOGO_ELO_AZUL)

st.set_page_config(
    page_title="Relatório de Gestão Facto 2025",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# ESTILO
# =========================================================

st.markdown(
    f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"] {{
            font-family: 'Inter', sans-serif;
        }}
        .stApp {{
            background:
                radial-gradient(circle at top left, rgba(211,64,34,0.08), transparent 28%),
                linear-gradient(180deg, #ffffff 0%, {FACTO_AZUL_CLARO} 100%);
        }}
        .block-container {{
            padding-top: 1.4rem;
            padding-bottom: 3rem;
            max-width: 1320px;
        }}
        section[data-testid="stSidebar"] {{
            background: {FACTO_AZUL};
            color: white;
        }}
        section[data-testid="stSidebar"] * {{
            color: white !important;
        }}
        section[data-testid="stSidebar"] div[data-testid="stRadio"] label {{
            background: rgba(255,255,255,0.06);
            border-radius: 12px;
            padding: 0.25rem 0.4rem;
            margin-bottom: 0.2rem;
        }}
        h1 {{
            color: {FACTO_AZUL};
            font-weight: 800;
            letter-spacing: -0.04em;
            margin-bottom: 0.2rem;
        }}
        h2, h3 {{
            color: {FACTO_AZUL};
            font-weight: 750;
            letter-spacing: -0.025em;
        }}
        .hero {{
            background: linear-gradient(135deg, {FACTO_AZUL} 0%, #23495f 70%);
            border-radius: 28px;
            padding: 2rem;
            color: white;
            box-shadow: 0 18px 45px rgba(22,50,70,0.22);
            margin-bottom: 1.4rem;
            position: relative;
            overflow: hidden;
        }}
        .hero:after {{
            content: '';
            position: absolute;
            width: 240px;
            height: 160px;
            right: -70px;
            top: -45px;
            border: 26px solid rgba(211,64,34,0.55);
            border-radius: 90px;
            transform: rotate(-10deg);
        }}
        .hero-title {{
            color: white;
            font-size: 2.15rem;
            font-weight: 800;
            letter-spacing: -0.04em;
            margin-bottom: 0.25rem;
        }}
        .hero-subtitle {{
            color: rgba(255,255,255,0.86);
            font-size: 1.05rem;
            max-width: 780px;
            line-height: 1.55;
        }}
        .subtitle {{
            font-size: 1.05rem;
            color: {FACTO_CINZA_TEXTO};
            margin-bottom: 1.5rem;
            line-height: 1.55;
        }}
        .section-card {{
            background: rgba(255,255,255,0.94);
            padding: 1.3rem 1.5rem;
            border-radius: 22px;
            box-shadow: 0 12px 34px rgba(22,50,70,0.08);
            border: 1px solid rgba(22,50,70,0.08);
            margin-bottom: 1rem;
        }}
        .metric-card {{
            background: rgba(255,255,255,0.96);
            padding: 1.15rem;
            border-radius: 22px;
            box-shadow: 0 12px 34px rgba(22,50,70,0.08);
            border: 1px solid rgba(22,50,70,0.08);
            border-top: 5px solid {FACTO_VERMELHO};
            min-height: 128px;
        }}
        .metric-label {{
            font-size: 0.78rem;
            color: #64748b;
            margin-bottom: 0.35rem;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            font-weight: 700;
        }}
        .metric-value {{
            font-size: 1.65rem;
            font-weight: 800;
            color: {FACTO_AZUL};
            letter-spacing: -0.035em;
        }}
        .metric-help {{
            font-size: 0.78rem;
            color: #64748b;
            margin-top: 0.4rem;
            line-height: 1.35;
        }}
        .highlight-box {{
            background: #f8fbfc;
            border-left: 6px solid {FACTO_VERMELHO};
            padding: 1rem 1.25rem;
            border-radius: 16px;
            color: {FACTO_AZUL};
            margin: 1rem 0;
            box-shadow: 0 10px 28px rgba(22,50,70,0.06);
        }}
        .warning-box {{
            background: #fff7ed;
            border-left: 6px solid {FACTO_VERMELHO};
            padding: 1rem 1.25rem;
            border-radius: 16px;
            color: #7c2d12;
            margin: 1rem 0;
        }}
        .logo-box {{
            background: white;
            border-radius: 18px;
            padding: 0.85rem 1rem;
            margin-bottom: 1rem;
            text-align: center;
        }}
        .footer {{
            color: #64748b;
            font-size: 0.85rem;
            margin-top: 2rem;
            text-align: center;
        }}
    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# DADOS BASE
# =========================================================

financeiro = pd.DataFrame({
    "Ano": [2023, 2024, 2025],
    "Receita Executada": [46206368.65, 54454664.48, 80439751.64],
    "DOA": [2500631.28, 5050165.25, 7461181.15],
    "% DOA sobre Executado": [5.41, 9.27, 9.28],
    "Custo por R$ 1 mi": [54118.70, 92740.73, 92754.90],
    "Custo Operacional": [2785490.38, 3375852.18, 5029612.88],
    "Custo Médio da Hora": [53.73, 53.28, 72.77],
    "Variação Custo Hora": [3.21, -0.84, 36.57],
    "Variação Receita Executada": [0.15, 101.96, 47.74]
})

financeiro["Receita por R$ 1 operacional"] = financeiro["Receita Executada"] / financeiro["Custo Operacional"]
financeiro["Receita Indexada"] = financeiro["Receita Executada"] / financeiro.loc[0, "Receita Executada"] * 100
financeiro["Custo Operacional Indexado"] = financeiro["Custo Operacional"] / financeiro.loc[0, "Custo Operacional"] * 100

indicadores_operacionais = {
    "Iniciativas apoiadas": "130+",
    "Instituições parceiras": "10",
    "Bolsistas beneficiados": "1.731",
    "Parcelas de bolsas": "10.673",
    "RPAs executadas": "3.454",
    "Pessoas físicas remuneradas": "2.544",
    "Passagens emitidas": "1.038",
    "Diárias concedidas": "2.025",
    "Equipamentos": "R$ 6,39 mi",
    "Recursos públicos": "70,77%",
    "Recursos privados": "29,23%"
}

bolsas = pd.DataFrame({
    "Modalidade": ["Extensão", "Ensino", "Estímulo à Inovação", "Pesquisa"],
    "Parcelas": [3840, 3486, 1396, 1951],
    "Bolsistas": [649, 534, 206, 342]
})

despesas = pd.DataFrame({
    "Categoria": [
        "Bolsas", "RPA", "Passagens", "Pessoa Jurídica", "CLT", "Material de Consumo",
        "Diárias", "Equipamentos Nacionais", "Equipamentos Importados"
    ],
    "Valor": [
        19015099.05, 4326195.95, 1301438.79, 6507665.01, 3421522.46,
        1390721.11, 2044159.50, 2691295.58, 3706338.48
    ]
})

pessoas = pd.DataFrame({
    "Indicador": [
        "Colaboradores vinculados", "Estrutura administrativa", "Mulheres no quadro",
        "Horas de treinamento", "Horas acumuladas de capacitação", "Reuniões 1:1",
        "Comunicações internas", "Índice de engajamento"
    ],
    "Valor": [86, 36, 72.1, 137, 1138, 257, 601, 4.4]
})

fontes = pd.DataFrame({
    "Origem": ["Recursos públicos", "Recursos privados"],
    "Percentual": [70.77, 29.23]
})

# =========================================================
# FUNÇÕES
# =========================================================

def moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def moeda_mi(valor):
    return f"R$ {valor/1_000_000:,.1f} mi".replace(",", "X").replace(".", ",").replace("X", ".")


def numero_pt(valor):
    return f"{valor:,.0f}".replace(",", ".")


def card(label, value, help_text=""):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-help">{help_text}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def section_text(title, text):
    st.markdown(
        f"""
        <div class="section-card">
            <h3>{title}</h3>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def fig_layout(fig, title=None):
    fig.update_layout(
        title=title,
        template="plotly_white",
        height=420,
        margin=dict(l=20, r=20, t=60, b=30),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        font=dict(size=13, family="Inter, Arial, sans-serif", color=FACTO_AZUL),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.92)",
        colorway=FACTO_PALETA
    )
    fig.update_xaxes(showgrid=False, linecolor="rgba(22,50,70,0.16)")
    fig.update_yaxes(gridcolor="rgba(22,50,70,0.10)", linecolor="rgba(22,50,70,0.16)")
    return fig

# =========================================================
# SIDEBAR
# =========================================================

if logo_facto_b64:
    st.sidebar.markdown(
        f"""
        <div class="logo-box">
            <img src="data:image/svg+xml;base64,{logo_facto_b64}" style="width: 165px; max-width: 100%;">
        </div>
        """,
        unsafe_allow_html=True
    )
else:
    st.sidebar.title("Facto")

st.sidebar.markdown("### Relatório de Gestão")
st.sidebar.caption("Painel executivo 2025")

pagina = st.sidebar.radio(
    "Navegação",
    [
        "Visão geral",
        "Gestão financeira",
        "Execução operacional",
        "Gestão de pessoas",
        "Avaliação de desempenho",
        "Textos do relatório"
    ]
)

st.sidebar.divider()
if elo_vermelho_b64:
    st.sidebar.markdown(
        f"""
        <div style="text-align:center; opacity:0.95; margin: 1.2rem 0;">
            <img src="data:image/svg+xml;base64,{elo_vermelho_b64}" style="width: 72px; max-width: 40%;">
        </div>
        """,
        unsafe_allow_html=True
    )
st.sidebar.info("Painel executivo construído a partir da estrutura do Relatório de Gestão Facto 2025.")

# =========================================================
# PÁGINA 1 — VISÃO GERAL
# =========================================================

if pagina == "Visão geral":
    logo_html = f'<img src="data:image/svg+xml;base64,{logo_facto_b64}" style="width: 170px; background:white; padding:12px 16px; border-radius:16px; margin-bottom:16px;">' if logo_facto_b64 else ''
    st.markdown(
        f"""
        <div class="hero">
            {logo_html}
            <div class="hero-title">Relatório de Gestão Facto 2025</div>
            <div class="hero-subtitle">Painel executivo de desempenho institucional, sustentabilidade, operação e impacto. Uma leitura orientada a dados sobre escala, governança, capacidade operacional e geração de valor público.</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        card("Receita executada", moeda_mi(financeiro.loc[2, "Receita Executada"]), "Volume financeiro executado em 2025")
    with col2:
        card("DOA", moeda_mi(financeiro.loc[2, "DOA"]), "Receita para sustentação institucional")
    with col3:
        card("Bolsistas", indicadores_operacionais["Bolsistas beneficiados"], "Beneficiários diretos de bolsas")
    with col4:
        card("Parcelas de bolsas", indicadores_operacionais["Parcelas de bolsas"], "Pagamentos processados")

    col5, col6, col7, col8 = st.columns(4)
    with col5:
        card("Iniciativas apoiadas", indicadores_operacionais["Iniciativas apoiadas"], "Projetos, concursos e processos seletivos")
    with col6:
        card("Instituições parceiras", indicadores_operacionais["Instituições parceiras"], "Atuação institucional ativa")
    with col7:
        card("RPAs executadas", indicadores_operacionais["RPAs executadas"], "Remunerações a pessoas físicas")
    with col8:
        card("Equipamentos", indicadores_operacionais["Equipamentos"], "Infraestrutura nacional e importada")

    st.markdown("---")

    col_a, col_b = st.columns([1.4, 1])
    with col_a:
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=financeiro["Ano"], y=financeiro["Receita Executada"],
            mode="lines+markers", name="Receita executada"
        ))
        fig.add_trace(go.Scatter(
            x=financeiro["Ano"], y=financeiro["DOA"],
            mode="lines+markers", name="DOA"
        ))
        fig.update_yaxes(tickprefix="R$ ", tickformat=",.2s")
        st.plotly_chart(fig_layout(fig, "Evolução financeira — Receita executada e DOA"), use_container_width=True)

    with col_b:
        fig = px.pie(fontes, names="Origem", values="Percentual", hole=0.55, color_discrete_sequence=FACTO_PALETA)
        fig.update_traces(textposition="inside", textinfo="percent+label")
        st.plotly_chart(fig_layout(fig, "Origem dos recursos"), use_container_width=True)

    st.markdown(
        """
        <div class="highlight-box">
        <strong>Síntese executiva:</strong> Em 2025, a Facto consolidou um ciclo de ampliação da escala operacional, fortalecimento da governança e expansão da capacidade institucional. Os resultados evidenciam robustez financeira, diversidade operacional e compromisso com a sustentação de iniciativas de ensino, pesquisa, extensão, inovação e desenvolvimento institucional.
        </div>
        """,
        unsafe_allow_html=True
    )

# =========================================================
# PÁGINA 2 — GESTÃO FINANCEIRA
# =========================================================

elif pagina == "Gestão financeira":
    st.title("Gestão Financeira e Sustentabilidade Institucional")
    st.markdown(
        '<div class="subtitle">Análise da evolução financeira, DOA, custo operacional e capacidade de sustentação institucional.</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        card("Receita executada 2025", moeda_mi(financeiro.loc[2, "Receita Executada"]), "Crescimento expressivo frente a 2024")
    with col2:
        card("DOA 2025", moeda_mi(financeiro.loc[2, "DOA"]), "9,28% sobre o executado")
    with col3:
        card("Custo operacional", moeda_mi(financeiro.loc[2, "Custo Operacional"]), "Estrutura de sustentação institucional")
    with col4:
        card("Receita por R$ 1 operacional", f"R$ {financeiro.loc[2, 'Receita por R$ 1 operacional']:.2f}".replace(".", ","), "Indicador de sustentação operacional")

    st.markdown("---")

    section_text(
        "Leitura estratégica",
        "A sustentabilidade da Facto está diretamente associada à sua capacidade de administrar recursos com responsabilidade, eficiência, conformidade e visão estratégica. Mais do que executar financeiramente os projetos apoiados, a Fundação atua como estrutura de governança financeira, assegurando integridade na aplicação dos recursos e suporte à execução dos objetos pactuados."
    )

    col_a, col_b = st.columns(2)
    with col_a:
        fig = go.Figure()
        fig.add_trace(go.Bar(x=financeiro["Ano"], y=financeiro["Receita Executada"], name="Receita executada"))
        fig.add_trace(go.Bar(x=financeiro["Ano"], y=financeiro["Custo Operacional"], name="Custo operacional"))
        fig.update_yaxes(tickprefix="R$ ", tickformat=",.2s")
        st.plotly_chart(fig_layout(fig, "Receita executada x custo operacional"), use_container_width=True)

    with col_b:
        fig = px.line(
            financeiro,
            x="Ano",
            y="Receita por R$ 1 operacional",
            markers=True,
            title="Receita executada sustentada por R$ 1 operacional",
            color_discrete_sequence=[FACTO_VERMELHO]
        )
        fig.update_yaxes(tickprefix="R$ ", range=[0, max(financeiro["Receita por R$ 1 operacional"]) * 1.15])
        st.plotly_chart(fig_layout(fig), use_container_width=True)

    st.markdown(
        """
        <div class="highlight-box">
        <strong>Análise:</strong> Entre 2023 e 2025, cada R$ 1 investido na estrutura operacional da Facto sustentou aproximadamente R$ 16 em recursos executados. A estabilidade desse indicador demonstra que a ampliação da estrutura administrativa acompanhou proporcionalmente o crescimento da escala institucional, assegurando suporte operacional adequado à expansão do volume financeiro executado e à crescente complexidade das iniciativas apoiadas.
        </div>
        """,
        unsafe_allow_html=True
    )

    col_c, col_d = st.columns(2)
    with col_c:
        fig = px.bar(
            financeiro,
            x="Ano",
            y="Custo por R$ 1 mi",
            text_auto=".2s",
            title="Custo operacional por R$ 1 milhão executado",
            color_discrete_sequence=[FACTO_AZUL]
        )
        fig.update_yaxes(tickprefix="R$ ")
        st.plotly_chart(fig_layout(fig), use_container_width=True)

    with col_d:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=financeiro["Ano"], y=financeiro["% DOA sobre Executado"], mode="lines+markers", name="% DOA"))
        fig.update_yaxes(ticksuffix="%")
        st.plotly_chart(fig_layout(fig, "DOA sobre receita executada"), use_container_width=True)

    st.markdown("### Base de dados financeira")
    st.dataframe(
        financeiro[[
            "Ano", "Receita Executada", "DOA", "% DOA sobre Executado", "Custo por R$ 1 mi",
            "Custo Operacional", "Receita por R$ 1 operacional", "Custo Médio da Hora"
        ]],
        use_container_width=True,
        hide_index=True
    )

# =========================================================
# PÁGINA 3 — EXECUÇÃO OPERACIONAL
# =========================================================

elif pagina == "Execução operacional":
    st.title("Execução Operacional")
    st.markdown(
        '<div class="subtitle">Volume de operações administrativas e financeiras realizadas em apoio às iniciativas gerenciadas.</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        card("Bolsas", moeda_mi(19015099.05), "Valor pago em bolsas")
    with col2:
        card("Bolsistas", "1.731", "Beneficiários")
    with col3:
        card("Parcelas", "10.673", "Parcelas processadas")
    with col4:
        card("RPAs", "3.454", "Pagamentos executados")

    col_a, col_b = st.columns(2)
    with col_a:
        fig = px.bar(bolsas, x="Modalidade", y="Parcelas", text_auto=True, title="Parcelas de bolsas por modalidade", color_discrete_sequence=[FACTO_AZUL])
        st.plotly_chart(fig_layout(fig), use_container_width=True)

    with col_b:
        fig = px.bar(bolsas, x="Modalidade", y="Bolsistas", text_auto=True, title="Bolsistas por modalidade", color_discrete_sequence=[FACTO_VERMELHO])
        st.plotly_chart(fig_layout(fig), use_container_width=True)

    fig = px.bar(
        despesas.sort_values("Valor", ascending=True),
        x="Valor", y="Categoria", orientation="h",
        title="Composição das principais categorias de execução financeira"
    )
    fig.update_xaxes(tickprefix="R$ ", tickformat=",.2s")
    st.plotly_chart(fig_layout(fig), use_container_width=True)

    st.markdown(
        """
        <div class="highlight-box">
        <strong>Síntese operacional:</strong> A escala operacional observada em 2025 demonstra a capacidade da Facto de executar, com conformidade e eficiência, elevado volume de operações administrativas e financeiras em apoio às iniciativas gerenciadas.
        </div>
        """,
        unsafe_allow_html=True
    )

# =========================================================
# PÁGINA 4 — GESTÃO DE PESSOAS
# =========================================================

elif pagina == "Gestão de pessoas":
    st.title("Gestão de Pessoas")
    st.markdown(
        '<div class="subtitle">Indicadores de pessoas, desenvolvimento, engajamento e maturidade organizacional.</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        card("Colaboradores", "86", "Vinculados à estrutura e projetos")
    with col2:
        card("Estrutura administrativa", "36", "Equipe interna")
    with col3:
        card("Mulheres", "72,1%", "Composição do quadro")
    with col4:
        card("Engajamento", "4,4", "Pesquisa de clima")

    col_a, col_b = st.columns(2)
    with col_a:
        dados_pessoas = pessoas[pessoas["Indicador"].isin([
            "Horas de treinamento", "Horas acumuladas de capacitação", "Reuniões 1:1", "Comunicações internas"
        ])]
        fig = px.bar(dados_pessoas, x="Indicador", y="Valor", text_auto=True, title="Práticas de desenvolvimento e engajamento")
        st.plotly_chart(fig_layout(fig), use_container_width=True)

    with col_b:
        genero = pd.DataFrame({"Gênero": ["Mulheres", "Homens"], "Percentual": [72.1, 27.9]})
        fig = px.pie(genero, names="Gênero", values="Percentual", hole=0.55, title="Distribuição por gênero", color_discrete_sequence=FACTO_PALETA)
        fig.update_traces(textposition="inside", textinfo="percent+label")
        st.plotly_chart(fig_layout(fig), use_container_width=True)

    section_text(
        "Leitura estratégica",
        "A capacidade institucional da Facto está diretamente associada à competência, ao engajamento e ao desenvolvimento de suas pessoas. Em uma organização cuja atuação depende de precisão operacional, conformidade regulatória, relacionamento institucional e capacidade técnica, a gestão de pessoas constitui eixo estratégico para sustentação da excelência organizacional."
    )

# =========================================================
# PÁGINA 5 — AVALIAÇÃO DE DESEMPENHO
# =========================================================

elif pagina == "Avaliação de desempenho":
    st.title("Avaliação de Desempenho Organizacional")
    st.markdown(
        '<div class="subtitle">Dimensões estratégicas para leitura do desempenho institucional da Facto.</div>',
        unsafe_allow_html=True
    )

    dimensoes = [
        ("Capacidade operacional", "Volume de iniciativas, pagamentos, bolsas, contratos, aquisições e recursos financeiros geridos."),
        ("Eficiência operacional", "Relação entre estrutura, volume processado, tempo de execução e custo operacional."),
        ("Sustentabilidade institucional", "Evolução da DOA, receita institucional, diversificação de fontes e capacidade de crescimento responsável."),
        ("Governança e conformidade", "Controles internos, prestações de contas, auditorias, processos revisados e aderência regulatória."),
        ("Capital humano", "Engajamento, capacitação, desenvolvimento de lideranças e maturidade organizacional.")
    ]

    for titulo, texto in dimensoes:
        section_text(titulo, texto)

    col_a, col_b = st.columns(2)
    with col_a:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=financeiro["Ano"], y=financeiro["Receita Executada"], mode="lines+markers", name="Receita executada"))
        fig.add_trace(go.Scatter(x=financeiro["Ano"], y=financeiro["DOA"], mode="lines+markers", name="DOA"))
        fig.update_yaxes(tickprefix="R$ ", tickformat=",.2s")
        st.plotly_chart(fig_layout(fig, "Indicadores de sustentabilidade"), use_container_width=True)

    with col_b:
        fig = px.line(financeiro, x="Ano", y="Receita por R$ 1 operacional", markers=True, title="Eficiência de sustentação operacional")
        fig.update_yaxes(tickprefix="R$ ")
        st.plotly_chart(fig_layout(fig), use_container_width=True)

    st.markdown(
        """
        <div class="highlight-box">
        <strong>Síntese avaliativa:</strong> A leitura integrada dos indicadores evidencia uma organização em processo consistente de amadurecimento institucional, com fortalecimento de sua capacidade operacional, consolidação de práticas de governança, ampliação de escala e compromisso com eficiência e sustentabilidade.
        </div>
        """,
        unsafe_allow_html=True
    )

# =========================================================
# PÁGINA 6 — TEXTOS DO RELATÓRIO
# =========================================================

elif pagina == "Textos do relatório":
    st.title("Textos executivos para o relatório")
    st.markdown(
        '<div class="subtitle">Blocos textuais prontos para uso no Relatório de Gestão Facto 2025.</div>',
        unsafe_allow_html=True
    )

    st.subheader("Mensagem da Diretoria")
    st.write(
        """
        O ano de 2025 representou um marco na trajetória da Facto. Ao completar 25 anos de atuação, a Fundação reafirmou seu compromisso com a excelência na gestão de projetos, com a integridade institucional e com a geração de impacto científico, tecnológico, educacional, social e ambiental.

        Mais do que a continuidade de sua operação, 2025 foi um período de consolidação institucional, modernização de processos e fortalecimento estratégico. Em um cenário de crescente complexidade regulatória, expansão das demandas institucionais e necessidade contínua de eficiência, a Facto avançou no aprimoramento de sua governança, na qualificação de sua gestão e na ampliação de sua capacidade de apoio às instituições parceiras.
        """
    )

    st.subheader("Gestão Financeira e Sustentabilidade")
    st.write(
        """
        A sustentabilidade da Facto está diretamente associada à sua capacidade de administrar recursos com responsabilidade, eficiência, conformidade e visão estratégica. Mais do que executar financeiramente os projetos apoiados, a Fundação atua como estrutura de governança financeira, assegurando integridade na aplicação dos recursos, suporte à execução dos objetos pactuados e preservação da sustentabilidade institucional necessária à continuidade de sua atuação.
        """
    )

    st.subheader("Receita sustentada por R$ 1 operacional")
    st.write(
        """
        A análise da relação entre os custos operacionais e o volume financeiro executado demonstra estabilidade da capacidade operacional da Facto ao longo do período analisado, mesmo diante da ampliação expressiva da escala institucional e do aumento da complexidade operacional das iniciativas apoiadas.

        Entre 2023 e 2025, cada R$ 1 investido na estrutura operacional da Fundação sustentou aproximadamente R$ 16 em recursos executados, evidenciando manutenção da capacidade institucional de suporte à expansão da operação.

        Esse comportamento demonstra que o fortalecimento da estrutura administrativa e operacional ocorreu de forma proporcional à ampliação da atuação institucional da Facto, assegurando sustentação adequada ao crescimento do volume financeiro gerido, às exigências regulatórias e à crescente complexidade das operações executadas.
        """
    )

    st.subheader("Avaliação de Desempenho")
    st.write(
        """
        A avaliação de desempenho institucional da Facto deve refletir não apenas volume operacional, mas sobretudo sua capacidade de gerar eficiência, sustentabilidade, conformidade e impacto no apoio às instituições parceiras. Considerando sua natureza de fundação de apoio, a análise de desempenho precisa evidenciar ganhos institucionais objetivos relacionados à capacidade operacional, à governança e à entrega de valor público.
        """
    )

st.markdown('<div class="footer">Painel executivo | Relatório de Gestão Facto 2025</div>', unsafe_allow_html=True)
