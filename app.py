"""
Calculadora de Faturamento e Viabilidade Financeira
Aplicação para cálculo de ponto de equilíbrio, margem de contribuição
e viabilidade financeira de negócios.
"""

import streamlit as st
import plotly.graph_objects as go

# ---------------------------------------------------------------------------
# Configuração da página
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Calculadora de Faturamento",
    page_icon="📊",
    layout="wide",
)

# ---------------------------------------------------------------------------
# CSS customizado
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    /* Cards de métricas */
    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, #1E293B 0%, #334155 100%);
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 16px 20px;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,.3);
    }
    div[data-testid="stMetric"] label {
        color: #94A3B8 !important;
        font-size: 0.85rem !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #F8FAFC !important;
        font-weight: 700 !important;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #0F172A;
        border-right: 1px solid #1E293B;
    }

    /* Títulos */
    h1, h2, h3 {
        color: #F8FAFC !important;
    }

    /* Divider */
    hr {
        border-color: #334155 !important;
    }

    /* Expander */
    details {
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Cabeçalho
# ---------------------------------------------------------------------------
st.markdown("# 📊 Calculadora de Faturamento e Viabilidade Financeira")
st.markdown(
    "Calcule seu **ponto de equilíbrio**, **margem de contribuição** "
    "e visualize para onde vai cada real do seu faturamento."
)
st.divider()

# ---------------------------------------------------------------------------
# Sidebar – Entradas
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Parâmetros")

    # --- Custos Fixos ---
    st.subheader("💰 Custos Fixos (R$/mês)")

    aluguel = st.number_input(
        "Aluguel", min_value=0.0, value=2500.0, step=100.0, format="%.2f"
    )
    softwares = st.number_input(
        "Softwares / Ferramentas", min_value=0.0, value=500.0, step=50.0, format="%.2f"
    )
    salarios = st.number_input(
        "Salários (equipe)", min_value=0.0, value=5000.0, step=500.0, format="%.2f"
    )
    pro_labore = st.number_input(
        "Pró-labore desejado", min_value=0.0, value=8000.0, step=500.0, format="%.2f"
    )
    marketing = st.number_input(
        "Marketing", min_value=0.0, value=1000.0, step=100.0, format="%.2f"
    )
    royalties = st.number_input(
        "Royalties (fixos)", min_value=0.0, value=0.0, step=100.0, format="%.2f"
    )

    # --- Gastos Extras (dinâmicos) ---
    st.divider()
    st.subheader("➕ Gastos Extras")

    if "gastos_extras" not in st.session_state:
        st.session_state.gastos_extras = []

    if st.button("Adicionar Gasto Extra", use_container_width=True):
        st.session_state.gastos_extras.append({"nome": "", "valor": 0.0})

    gastos_extras_total = 0.0
    indices_para_remover = []
    for i, gasto in enumerate(st.session_state.gastos_extras):
        col_nome, col_val, col_del = st.columns([3, 2, 1])
        with col_nome:
            nome = st.text_input(
                "Nome", value=gasto["nome"], key=f"gasto_nome_{i}", label_visibility="collapsed",
                placeholder="Descrição"
            )
        with col_val:
            valor = st.number_input(
                "Valor", min_value=0.0, value=gasto["valor"], step=50.0,
                key=f"gasto_valor_{i}", label_visibility="collapsed", format="%.2f"
            )
        with col_del:
            if st.button("🗑️", key=f"del_gasto_{i}"):
                indices_para_remover.append(i)
        st.session_state.gastos_extras[i] = {"nome": nome, "valor": valor}
        gastos_extras_total += valor

    # Remover gastos marcados
    for idx in sorted(indices_para_remover, reverse=True):
        st.session_state.gastos_extras.pop(idx)
    if indices_para_remover:
        st.rerun()

    # --- Custos Variáveis ---
    st.divider()
    st.subheader("📉 Custos Variáveis (%)")

    imposto_simples = st.number_input(
        "Simples Nacional (%)", min_value=0.0, max_value=100.0, value=6.0,
        step=0.5, format="%.2f"
    )
    iss_navegantes = st.number_input(
        "ISS Navegantes/SC (%)", min_value=0.0, max_value=100.0, value=2.0,
        step=0.5, format="%.2f"
    )
    comissao_vendas = st.number_input(
        "Comissões de Vendas (%)", min_value=0.0, max_value=100.0, value=5.0,
        step=0.5, format="%.2f"
    )
    taxa_cartao = st.number_input(
        "Taxas de Cartão (%)", min_value=0.0, max_value=100.0, value=3.0,
        step=0.5, format="%.2f"
    )
    insumos_pct = st.number_input(
        "Insumos / Produtos por Serviço (%)", min_value=0.0, max_value=100.0,
        value=10.0, step=0.5, format="%.2f"
    )

# ---------------------------------------------------------------------------
# Cálculos
# ---------------------------------------------------------------------------
custos_fixos_total = aluguel + softwares + salarios + pro_labore + marketing + royalties + gastos_extras_total

soma_pct_variaveis = (
    imposto_simples + iss_navegantes + comissao_vendas + taxa_cartao + insumos_pct
)

# Margem de Contribuição (em fração)
margem_contribuicao = 1 - (soma_pct_variaveis / 100)

# Proteção contra divisão por zero / margem inválida
if margem_contribuicao <= 0:
    st.error(
        "⚠️ A soma dos custos variáveis é ≥ 100%. "
        "Ajuste os percentuais para que a margem de contribuição seja positiva."
    )
    st.stop()

# Ponto de equilíbrio (sem pró-labore)
custos_fixos_sem_pro = custos_fixos_total - pro_labore
ponto_equilibrio = custos_fixos_sem_pro / margem_contribuicao if custos_fixos_sem_pro > 0 else 0.0

# Faturamento necessário (com pró-labore)
faturamento_necessario = custos_fixos_total / margem_contribuicao

# Valores derivados do faturamento necessário
total_impostos = faturamento_necessario * ((imposto_simples + iss_navegantes) / 100)
total_custos_variaveis = faturamento_necessario * (soma_pct_variaveis / 100)
margem_liquida_real = faturamento_necessario - total_custos_variaveis - custos_fixos_total

# ---------------------------------------------------------------------------
# Dashboard
# ---------------------------------------------------------------------------
st.subheader("🎯 Resumo Financeiro")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Faturamento Necessário",
        value=f"R$ {faturamento_necessario:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
    )
with col2:
    st.metric(
        label="Total de Impostos",
        value=f"R$ {total_impostos:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
    )
with col3:
    st.metric(
        label="Total Custos Variáveis",
        value=f"R$ {total_custos_variaveis:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
    )
with col4:
    st.metric(
        label="Margem Líquida Real",
        value=f"R$ {margem_liquida_real:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
    )

st.divider()

# ---------------------------------------------------------------------------
# Indicadores Chave
# ---------------------------------------------------------------------------
col_a, col_b, col_c = st.columns(3)

with col_a:
    st.metric(
        label="Margem de Contribuição",
        value=f"{margem_contribuicao * 100:.1f}%",
    )
with col_b:
    st.metric(
        label="Ponto de Equilíbrio",
        value=f"R$ {ponto_equilibrio:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
        help="Faturamento mínimo para cobrir custos fixos (sem pró-labore).",
    )
with col_c:
    st.metric(
        label="Custos Fixos Totais",
        value=f"R$ {custos_fixos_total:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
    )

st.divider()

# ---------------------------------------------------------------------------
# Gráficos
# ---------------------------------------------------------------------------
st.subheader("📈 Distribuição do Faturamento")

col_chart1, col_chart2 = st.columns(2)

# --- Gráfico de Rosca: Onde o dinheiro vai ---
with col_chart1:
    impostos_valor = faturamento_necessario * ((imposto_simples + iss_navegantes) / 100)
    comissoes_valor = faturamento_necessario * (comissao_vendas / 100)
    cartao_valor = faturamento_necessario * (taxa_cartao / 100)
    insumos_valor = faturamento_necessario * (insumos_pct / 100)

    labels_rosca = [
        "Aluguel",
        "Softwares",
        "Salários",
        "Pró-labore",
        "Marketing",
        "Royalties",
    ]
    values_rosca = [aluguel, softwares, salarios, pro_labore, marketing, royalties]

    # Gastos extras no gráfico
    for gasto in st.session_state.gastos_extras:
        if gasto["valor"] > 0:
            labels_rosca.append(gasto["nome"] if gasto["nome"] else "Gasto Extra")
            values_rosca.append(gasto["valor"])

    labels_rosca += ["Impostos", "Comissões", "Taxas Cartão", "Insumos"]
    values_rosca += [impostos_valor, comissoes_valor, cartao_valor, insumos_valor]

    # Sobra (lucro)
    soma_partes = sum(values_rosca)
    sobra = faturamento_necessario - soma_partes
    if sobra > 0.01:
        labels_rosca.append("Lucro / Sobra")
        values_rosca.append(sobra)

    cores = [
        "#3B82F6", "#8B5CF6", "#EC4899", "#F59E0B", "#10B981", "#6366F1",
        "#F97316", "#14B8A6", "#EF4444", "#A855F7", "#06B6D4", "#84CC16",
        "#E11D48", "#0EA5E9",
    ]

    fig_rosca = go.Figure(
        data=[
            go.Pie(
                labels=labels_rosca,
                values=values_rosca,
                hole=0.5,
                marker=dict(colors=cores[: len(labels_rosca)]),
                textinfo="label+percent",
                textposition="outside",
                textfont=dict(size=11, color="#CBD5E1"),
                hovertemplate="<b>%{label}</b><br>R$ %{value:,.2f}<br>%{percent}<extra></extra>",
            )
        ]
    )
    fig_rosca.update_layout(
        title=dict(text="Onde o Dinheiro Vai", font=dict(color="#F8FAFC", size=16)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(font=dict(color="#CBD5E1", size=11)),
        margin=dict(t=60, b=20, l=20, r=20),
        height=450,
    )
    st.plotly_chart(fig_rosca, use_container_width=True)

# --- Gráfico de barras: Custos Fixos vs Variáveis vs Lucro ---
with col_chart2:
    categorias = ["Custos Fixos", "Custos Variáveis", "Margem Líquida"]
    valores_barras = [custos_fixos_total, total_custos_variaveis, margem_liquida_real]
    cores_barras = ["#3B82F6", "#F59E0B", "#10B981"]

    fig_barras = go.Figure(
        data=[
            go.Bar(
                x=categorias,
                y=valores_barras,
                marker_color=cores_barras,
                text=[
                    f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
                    for v in valores_barras
                ],
                textposition="outside",
                textfont=dict(color="#CBD5E1", size=12),
                hovertemplate="<b>%{x}</b><br>R$ %{y:,.2f}<extra></extra>",
            )
        ]
    )
    fig_barras.update_layout(
        title=dict(text="Composição do Faturamento", font=dict(color="#F8FAFC", size=16)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(
            tickfont=dict(color="#CBD5E1"),
            showgrid=False,
        ),
        yaxis=dict(
            tickfont=dict(color="#CBD5E1"),
            gridcolor="#334155",
            tickprefix="R$ ",
        ),
        margin=dict(t=60, b=40, l=20, r=20),
        height=450,
    )
    st.plotly_chart(fig_barras, use_container_width=True)

# ---------------------------------------------------------------------------
# Detalhamento
# ---------------------------------------------------------------------------
st.divider()

with st.expander("📋 Detalhamento Completo dos Custos", expanded=False):
    col_det1, col_det2 = st.columns(2)

    with col_det1:
        st.markdown("#### Custos Fixos")
        dados_fixos = {
            "Aluguel": aluguel,
            "Softwares": softwares,
            "Salários": salarios,
            "Pró-labore": pro_labore,
            "Marketing": marketing,
            "Royalties": royalties,
        }
        for gasto in st.session_state.gastos_extras:
            nome_g = gasto["nome"] if gasto["nome"] else "Gasto Extra"
            dados_fixos[nome_g] = gasto["valor"]

        for nome, valor in dados_fixos.items():
            st.markdown(
                f"- **{nome}:** R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
            )
        st.markdown(
            f"- **TOTAL:** R$ {custos_fixos_total:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        )

    with col_det2:
        st.markdown("#### Custos Variáveis (% sobre faturamento)")
        dados_var = {
            "Simples Nacional": imposto_simples,
            "ISS Navegantes/SC": iss_navegantes,
            "Comissões de Vendas": comissao_vendas,
            "Taxas de Cartão": taxa_cartao,
            "Insumos / Produtos": insumos_pct,
        }
        for nome, pct in dados_var.items():
            valor_abs = faturamento_necessario * (pct / 100)
            st.markdown(
                f"- **{nome}:** {pct:.2f}% → R$ {valor_abs:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
            )
        st.markdown(f"- **TOTAL:** {soma_pct_variaveis:.2f}%")

# ---------------------------------------------------------------------------
# Rodapé
# ---------------------------------------------------------------------------
st.divider()
st.markdown(
    "<div style='text-align: center; color: #64748B; font-size: 0.8rem;'>"
    "Calculadora de Faturamento e Viabilidade Financeira • "
    "Desenvolvido com Streamlit & Plotly"
    "</div>",
    unsafe_allow_html=True,
)
