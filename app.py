import streamlit as st
import plotly.graph_objects as go
import plotly.express as px

# ─── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Calculadora de Faturamento",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Background */
    .stApp {
        background: linear-gradient(135deg, #0f1117 0%, #1a1d2e 50%, #0f1117 100%);
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #161824 0%, #1e2138 100%);
        border-right: 1px solid rgba(99, 102, 241, 0.2);
    }
    [data-testid="stSidebar"] .stMarkdown h2 {
        color: #a5b4fc;
    }
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #818cf8;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-top: 1.5rem;
        margin-bottom: 0.5rem;
        padding-bottom: 0.3rem;
        border-bottom: 1px solid rgba(99,102,241,0.25);
    }

    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, #1e2138 0%, #252843 100%);
        border: 1px solid rgba(99, 102, 241, 0.3);
        border-radius: 16px;
        padding: 1.4rem 1.6rem;
        text-align: center;
        transition: transform 0.2s ease, border-color 0.2s ease;
        box-shadow: 0 4px 20px rgba(0,0,0,0.3);
    }
    .metric-card:hover {
        transform: translateY(-3px);
        border-color: rgba(99, 102, 241, 0.7);
    }
    .metric-label {
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #94a3b8;
        margin-bottom: 0.5rem;
    }
    .metric-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #e2e8f0;
        line-height: 1.2;
    }
    .metric-sub {
        font-size: 0.75rem;
        color: #64748b;
        margin-top: 0.3rem;
    }
    .metric-green  { border-color: rgba(52, 211, 153, 0.5); }
    .metric-green .metric-value { color: #34d399; }
    .metric-red    { border-color: rgba(248, 113, 113, 0.5); }
    .metric-red .metric-value   { color: #f87171; }
    .metric-yellow { border-color: rgba(251, 191, 36, 0.5); }
    .metric-yellow .metric-value{ color: #fbbf24; }
    .metric-blue   { border-color: rgba(96, 165, 250, 0.5); }
    .metric-blue .metric-value  { color: #60a5fa; }
    .metric-purple { border-color: rgba(167, 139, 250, 0.5); }
    .metric-purple .metric-value{ color: #a78bfa; }

    /* Section headers */
    .section-header {
        font-size: 1.1rem;
        font-weight: 600;
        color: #c7d2fe;
        margin: 1.5rem 0 1rem 0;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .section-header::after {
        content: '';
        flex: 1;
        height: 1px;
        background: linear-gradient(90deg, rgba(99,102,241,0.4), transparent);
        margin-left: 0.5rem;
    }

    /* Alert box */
    .alert-viavel {
        background: linear-gradient(135deg, rgba(52,211,153,0.1), rgba(16,185,129,0.05));
        border: 1px solid rgba(52,211,153,0.4);
        border-radius: 12px;
        padding: 1rem 1.4rem;
        color: #6ee7b7;
        font-weight: 500;
        text-align: center;
    }
    .alert-atencao {
        background: linear-gradient(135deg, rgba(251,191,36,0.1), rgba(245,158,11,0.05));
        border: 1px solid rgba(251,191,36,0.4);
        border-radius: 12px;
        padding: 1rem 1.4rem;
        color: #fcd34d;
        font-weight: 500;
        text-align: center;
    }
    .alert-inviavel {
        background: linear-gradient(135deg, rgba(248,113,113,0.1), rgba(239,68,68,0.05));
        border: 1px solid rgba(248,113,113,0.4);
        border-radius: 12px;
        padding: 1rem 1.4rem;
        color: #fca5a5;
        font-weight: 500;
        text-align: center;
    }

    /* Divider */
    hr { border-color: rgba(99,102,241,0.2); }

    /* Number input labels */
    .stNumberInput label, .stTextInput label {
        color: #94a3b8 !important;
        font-size: 0.82rem !important;
    }

    /* Slider */
    .stSlider label { color: #94a3b8 !important; font-size: 0.82rem !important; }

    /* Remove default streamlit padding for cleaner look */
    .block-container { padding-top: 1.5rem; }

    /* Extra expense item */
    .extra-item {
        background: rgba(30,33,56,0.7);
        border: 1px solid rgba(99,102,241,0.2);
        border-radius: 10px;
        padding: 0.7rem 1rem;
        margin-bottom: 0.5rem;
    }

    /* Progress bar override */
    .stProgress > div > div { background-color: #6366f1 !important; }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        background: rgba(30,33,56,0.5);
        border-radius: 10px;
        padding: 4px;
        gap: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        color: #94a3b8;
        font-weight: 500;
    }
    .stTabs [aria-selected="true"] {
        background: rgba(99,102,241,0.3) !important;
        color: #c7d2fe !important;
    }
</style>
""", unsafe_allow_html=True)

# ─── Helpers ───────────────────────────────────────────────────────────────────
def fmt_brl(value: float) -> str:
    """Format number as BRL currency string."""
    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def fmt_pct(value: float) -> str:
    return f"{value:.2f}%"

def card(label: str, value: str, sub: str = "", color_class: str = "") -> str:
    return f"""
    <div class="metric-card {color_class}">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        {"<div class='metric-sub'>" + sub + "</div>" if sub else ""}
    </div>"""

# ─── Session state for extra expenses ──────────────────────────────────────────
if "extra_expenses" not in st.session_state:
    st.session_state.extra_expenses = []

# ─── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 💼 Calculadora")
    st.markdown("*Faturamento & Viabilidade*")
    st.markdown("---")

    # ── Custos Fixos ─────────────────────────────────────────────────────────
    st.markdown("### 🏢 Custos Fixos Mensais")

    aluguel      = st.number_input("Aluguel / Sede (R$)", min_value=0.0, value=3000.0,   step=100.0, format="%.2f")
    pro_labore   = st.number_input("Pró-labore Desejado (R$)", min_value=0.0, value=8000.0, step=500.0, format="%.2f")
    salarios     = st.number_input("Salários + Encargos (R$)", min_value=0.0, value=5000.0, step=500.0, format="%.2f")
    softwares    = st.number_input("Softwares / Assinaturas (R$)", min_value=0.0, value=800.0, step=50.0, format="%.2f")
    marketing    = st.number_input("Marketing / Publicidade (R$)", min_value=0.0, value=1500.0, step=100.0, format="%.2f")
    royalties    = st.number_input("Royalties Fixos (R$)", min_value=0.0, value=0.0, step=100.0, format="%.2f")
    outros_fixos = st.number_input("Outros Custos Fixos (R$)", min_value=0.0, value=500.0, step=50.0, format="%.2f")

    # Extra expenses (dynamic)
    if st.session_state.extra_expenses:
        st.markdown("### ➕ Gastos Extras")
        to_remove = []
        for i, exp in enumerate(st.session_state.extra_expenses):
            col_a, col_b = st.columns([3, 1])
            with col_a:
                exp["valor"] = st.number_input(
                    exp["nome"], min_value=0.0, value=exp["valor"],
                    step=50.0, format="%.2f", key=f"extra_val_{i}"
                )
            with col_b:
                st.markdown("<div style='margin-top:1.7rem'></div>", unsafe_allow_html=True)
                if st.button("✕", key=f"rm_{i}", use_container_width=True):
                    to_remove.append(i)
        for i in reversed(to_remove):
            st.session_state.extra_expenses.pop(i)

    if st.button("➕  Adicionar Gasto Extra", use_container_width=True):
        idx = len(st.session_state.extra_expenses) + 1
        st.session_state.extra_expenses.append({"nome": f"Gasto Extra {idx}", "valor": 0.0})
        st.rerun()

    st.markdown("---")

    # ── Custos Variáveis (%) ──────────────────────────────────────────────────
    st.markdown("### 📊 Custos Variáveis (%)")

    st.markdown("<small style='color:#64748b'>Regime Tributário</small>", unsafe_allow_html=True)
    regime = st.selectbox("", ["Simples Nacional (6%)", "Simples Nacional (10%)", "Simples Nacional (15.5%)", "Personalizado"], label_visibility="collapsed")
    regime_map = {
        "Simples Nacional (6%)": 6.0,
        "Simples Nacional (10%)": 10.0,
        "Simples Nacional (15.5%)": 15.5,
        "Personalizado": None,
    }
    imposto_pct = regime_map[regime]
    if imposto_pct is None:
        imposto_pct = st.number_input("Imposto Personalizado (%)", min_value=0.0, max_value=100.0, value=6.0, step=0.1, format="%.2f")

    iss_pct        = st.number_input("ISS — Navegantes/SC (%)", min_value=0.0, max_value=10.0, value=2.0, step=0.1, format="%.2f",
                                      help="ISS já incluso no Simples? Deixe 0 se sim.")
    comissao_pct   = st.number_input("Comissão de Vendas (%)", min_value=0.0, max_value=50.0, value=5.0, step=0.5, format="%.2f")
    cartao_pct     = st.number_input("Taxas de Cartão / Gateway (%)", min_value=0.0, max_value=10.0, value=2.5, step=0.1, format="%.2f")
    insumos_pct    = st.number_input("Insumos / Produtos por Serviço (%)", min_value=0.0, max_value=80.0, value=10.0, step=0.5, format="%.2f")
    outros_var_pct = st.number_input("Outros Custos Variáveis (%)", min_value=0.0, max_value=30.0, value=0.0, step=0.5, format="%.2f")

    st.markdown("---")
    st.markdown("<small style='color:#64748b;text-align:center;display:block'>Calculadora de Faturamento v1.0<br>© 2025</small>", unsafe_allow_html=True)

# ─── Core calculations ─────────────────────────────────────────────────────────
total_extras = sum(e["valor"] for e in st.session_state.extra_expenses)

custos_fixos_sem_prolabore = (
    aluguel + salarios + softwares + marketing + royalties + outros_fixos + total_extras
)
custos_fixos_totais = custos_fixos_sem_prolabore + pro_labore

total_var_pct   = imposto_pct + iss_pct + comissao_pct + cartao_pct + insumos_pct + outros_var_pct
margem_contrib  = 1 - (total_var_pct / 100)

if margem_contrib <= 0:
    margem_contrib = 0.001  # avoid division by zero

fat_necessario  = custos_fixos_totais / margem_contrib
fat_equilibrio  = custos_fixos_sem_prolabore / margem_contrib  # break-even sem pro-labore

total_impostos   = fat_necessario * (imposto_pct + iss_pct) / 100
total_comissao   = fat_necessario * comissao_pct / 100
total_cartao     = fat_necessario * cartao_pct / 100
total_insumos    = fat_necessario * insumos_pct / 100
total_outros_var = fat_necessario * outros_var_pct / 100
total_var_reais  = fat_necessario * total_var_pct / 100
margem_liq_reais = fat_necessario * margem_contrib
lucro_real       = margem_liq_reais - custos_fixos_sem_prolabore  # what's left = pro-labore

# Viability check
if total_var_pct >= 100:
    viabilidade = "inviavel"
elif margem_contrib < 0.15:
    viabilidade = "atencao"
else:
    viabilidade = "viavel"

# ─── Main layout ───────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding: 0.5rem 0 1.5rem 0;">
    <h1 style="font-size:2rem; font-weight:700; color:#e2e8f0; margin:0;">
        💼 Calculadora de Faturamento
    </h1>
    <p style="color:#64748b; margin:0.3rem 0 0 0; font-size:0.95rem;">
        Planejamento Financeiro · Ponto de Equilíbrio · Viabilidade do Negócio
    </p>
</div>
""", unsafe_allow_html=True)

# ── Viability banner ──────────────────────────────────────────────────────────
if viabilidade == "viavel":
    st.markdown(f"""<div class="alert-viavel">
        ✅ <strong>Modelo financeiro viável!</strong> Margem de contribuição de {fmt_pct(margem_contrib*100)}
        — faturando {fmt_brl(fat_necessario)}/mês você cobre todos os custos e atinge o pró-labore desejado.
    </div>""", unsafe_allow_html=True)
elif viabilidade == "atencao":
    st.markdown(f"""<div class="alert-atencao">
        ⚠️ <strong>Atenção!</strong> Margem de contribuição baixa ({fmt_pct(margem_contrib*100)}).
        Considere reduzir custos variáveis ou revisar o modelo de precificação.
    </div>""", unsafe_allow_html=True)
else:
    st.markdown(f"""<div class="alert-inviavel">
        🚨 <strong>Modelo inviável!</strong> Os custos variáveis ({fmt_pct(total_var_pct)}) consomem 100% ou mais do faturamento.
        Revise urgentemente a estrutura de custos.
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── KPI Cards Row 1 ───────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📈 Resultados Principais</div>', unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(card("Faturamento Necessário", fmt_brl(fat_necessario), "para cobrir tudo + pró-labore", "metric-blue"), unsafe_allow_html=True)
with c2:
    st.markdown(card("Ponto de Equilíbrio", fmt_brl(fat_equilibrio), "break-even (sem pró-labore)", "metric-yellow"), unsafe_allow_html=True)
with c3:
    st.markdown(card("Margem de Contribuição", fmt_pct(margem_contrib * 100), f"sobra de cada R$ 1,00 faturado", "metric-green"), unsafe_allow_html=True)
with c4:
    st.markdown(card("Margem Líquida Real", fmt_brl(margem_liq_reais), "após custos variáveis", "metric-purple"), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── KPI Cards Row 2 ───────────────────────────────────────────────────────────
c5, c6, c7, c8 = st.columns(4)
with c5:
    st.markdown(card("Total Custos Fixos", fmt_brl(custos_fixos_totais), f"incl. pró-labore {fmt_brl(pro_labore)}", ""), unsafe_allow_html=True)
with c6:
    st.markdown(card("Total Impostos", fmt_brl(total_impostos), f"{fmt_pct(imposto_pct + iss_pct)} do fat.", "metric-red"), unsafe_allow_html=True)
with c7:
    st.markdown(card("Total Custos Variáveis", fmt_brl(total_var_reais), f"{fmt_pct(total_var_pct)} do fat.", "metric-red"), unsafe_allow_html=True)
with c8:
    st.markdown(card("Pró-labore Atingível", fmt_brl(lucro_real), "se faturar o necessário", "metric-green"), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Tabs ─────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["🍩 Distribuição do Faturamento", "📊 Detalhamento de Custos", "🧮 Simulador de Cenários"])

# ─── Tab 1: Donut chart ───────────────────────────────────────────────────────
with tab1:
    col_chart, col_detail = st.columns([1.2, 1])

    with col_chart:
        labels = []
        values = []
        colors = []

        if total_impostos > 0:
            labels.append(f"Impostos ({fmt_pct(imposto_pct+iss_pct)})")
            values.append(total_impostos)
            colors.append("#f87171")
        if total_comissao > 0:
            labels.append(f"Comissões ({fmt_pct(comissao_pct)})")
            values.append(total_comissao)
            colors.append("#fb923c")
        if total_cartao > 0:
            labels.append(f"Taxas Cartão ({fmt_pct(cartao_pct)})")
            values.append(total_cartao)
            colors.append("#facc15")
        if total_insumos > 0:
            labels.append(f"Insumos ({fmt_pct(insumos_pct)})")
            values.append(total_insumos)
            colors.append("#a78bfa")
        if total_outros_var > 0:
            labels.append(f"Outros Var. ({fmt_pct(outros_var_pct)})")
            values.append(total_outros_var)
            colors.append("#94a3b8")

        # Fixed costs breakdown
        if aluguel > 0:
            labels.append("Aluguel")
            values.append(aluguel)
            colors.append("#60a5fa")
        if salarios > 0:
            labels.append("Salários")
            values.append(salarios)
            colors.append("#38bdf8")
        if softwares > 0:
            labels.append("Softwares")
            values.append(softwares)
            colors.append("#22d3ee")
        if marketing > 0:
            labels.append("Marketing")
            values.append(marketing)
            colors.append("#34d399")
        if royalties > 0:
            labels.append("Royalties")
            values.append(royalties)
            colors.append("#86efac")
        if outros_fixos > 0:
            labels.append("Outros Fixos")
            values.append(outros_fixos)
            colors.append("#6ee7b7")
        for exp in st.session_state.extra_expenses:
            if exp["valor"] > 0:
                labels.append(exp["nome"])
                values.append(exp["valor"])
                colors.append("#d1d5db")
        if pro_labore > 0:
            labels.append("Pró-labore")
            values.append(pro_labore)
            colors.append("#818cf8")

        fig = go.Figure(data=[go.Pie(
            labels=labels,
            values=values,
            hole=0.55,
            marker=dict(colors=colors, line=dict(color="#0f1117", width=2)),
            textinfo="percent",
            textfont=dict(size=11, color="#e2e8f0"),
            hovertemplate="<b>%{label}</b><br>%{value:,.2f}<br>%{percent}<extra></extra>",
        )])

        fig.update_layout(
            title=dict(
                text=f"Distribuição de {fmt_brl(fat_necessario)} faturado",
                font=dict(color="#c7d2fe", size=14),
                x=0.5,
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#94a3b8", family="Inter"),
            legend=dict(
                font=dict(color="#94a3b8", size=10),
                bgcolor="rgba(0,0,0,0)",
                orientation="v",
                x=1.02, y=0.5,
            ),
            margin=dict(t=50, b=20, l=20, r=20),
            height=420,
            annotations=[dict(
                text=f"<b>{fmt_pct(margem_contrib*100)}</b><br><span style='font-size:10px'>Margem</span>",
                x=0.5, y=0.5, font_size=18,
                font_color="#e2e8f0",
                showarrow=False,
            )],
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_detail:
        st.markdown("#### 📋 Para cada R$ 1,00 faturado")
        st.markdown("<br>", unsafe_allow_html=True)

        items = [
            ("🔴 Impostos",         imposto_pct + iss_pct, "#f87171"),
            ("🟠 Comissões",        comissao_pct, "#fb923c"),
            ("🟡 Taxas de Cartão",  cartao_pct, "#facc15"),
            ("🟣 Insumos/Produtos", insumos_pct, "#a78bfa"),
            ("⚪ Outros Variáveis", outros_var_pct, "#94a3b8"),
        ]
        for label, pct, color in items:
            if pct > 0:
                centavos = pct / 100
                st.markdown(f"""
                <div style="display:flex; justify-content:space-between; align-items:center;
                            padding:0.5rem 0.8rem; background:rgba(30,33,56,0.6);
                            border-radius:8px; margin-bottom:0.4rem;
                            border-left: 3px solid {color};">
                    <span style="color:#94a3b8; font-size:0.85rem;">{label}</span>
                    <span style="color:{color}; font-weight:600; font-size:0.9rem;">
                        R$ {centavos:.4f} &nbsp;·&nbsp; {fmt_pct(pct)}
                    </span>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"""
        <div style="display:flex; justify-content:space-between; align-items:center;
                    padding:0.8rem 1rem; background:rgba(52,211,153,0.1);
                    border-radius:10px; border: 1px solid rgba(52,211,153,0.4);">
            <span style="color:#6ee7b7; font-weight:600;">✅ Sobra para Custos Fixos</span>
            <span style="color:#34d399; font-weight:700; font-size:1.05rem;">
                R$ {margem_contrib:.4f} · {fmt_pct(margem_contrib*100)}
            </span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Waterfall mini
        st.markdown("#### 🌊 Fluxo do Real Faturado")
        labels_wf = ["Faturamento", "− Impostos", "− Comissões", "− Cartão", "− Insumos"]
        vals_wf = [1.0, -(imposto_pct+iss_pct)/100, -comissao_pct/100, -cartao_pct/100, -insumos_pct/100]
        if outros_var_pct > 0:
            labels_wf.append("− Outros Var.")
            vals_wf.append(-outros_var_pct/100)
        labels_wf.append("= Margem Contrib.")
        vals_wf.append(margem_contrib)

        fig_wf = go.Figure(go.Bar(
            x=labels_wf,
            y=[abs(v) for v in vals_wf],
            marker_color=["#6366f1" if i == 0 else ("#f87171" if v < 0 else "#34d399")
                          for i, v in enumerate(vals_wf)],
            text=[f"{v:+.1%}" if i > 0 else "100%" for i, v in enumerate(vals_wf)],
            textposition="outside",
            textfont=dict(color="#e2e8f0", size=10),
        ))
        fig_wf.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis=dict(tickfont=dict(color="#94a3b8", size=9), gridcolor="rgba(99,102,241,0.1)"),
            yaxis=dict(tickformat=".0%", tickfont=dict(color="#94a3b8", size=9),
                       gridcolor="rgba(99,102,241,0.1)"),
            margin=dict(t=20, b=20, l=10, r=10),
            height=200,
            showlegend=False,
        )
        st.plotly_chart(fig_wf, use_container_width=True)

# ─── Tab 2: Cost Breakdown ────────────────────────────────────────────────────
with tab2:
    col_fix, col_var = st.columns(2)

    with col_fix:
        st.markdown("#### 🏢 Custos Fixos Mensais")

        fixed_items = [
            ("Aluguel / Sede", aluguel),
            ("Salários + Encargos", salarios),
            ("Softwares / Assinaturas", softwares),
            ("Marketing / Publicidade", marketing),
            ("Royalties Fixos", royalties),
            ("Outros Custos Fixos", outros_fixos),
        ]
        for exp in st.session_state.extra_expenses:
            if exp["valor"] > 0:
                fixed_items.append((exp["nome"], exp["valor"]))
        fixed_items.append(("Pró-labore Desejado", pro_labore))

        for name, val in fixed_items:
            pct_of_fat = (val / fat_necessario * 100) if fat_necessario > 0 else 0
            is_prolabore = name == "Pró-labore Desejado"
            border = "rgba(129,140,248,0.5)" if is_prolabore else "rgba(99,102,241,0.2)"
            color  = "#a78bfa" if is_prolabore else "#e2e8f0"
            st.markdown(f"""
            <div style="display:flex; justify-content:space-between; align-items:center;
                        padding:0.55rem 0.9rem; background:rgba(30,33,56,0.5);
                        border-radius:8px; margin-bottom:0.35rem; border: 1px solid {border};">
                <span style="color:#94a3b8; font-size:0.83rem;">{"⭐ " if is_prolabore else ""}{name}</span>
                <span style="color:{color}; font-weight:600; font-size:0.87rem;">
                    {fmt_brl(val)}
                    <span style="color:#475569; font-weight:400; font-size:0.75rem;"> ({pct_of_fat:.1f}%)</span>
                </span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
        <div style="display:flex; justify-content:space-between; align-items:center;
                    padding:0.7rem 1rem; background:rgba(99,102,241,0.15);
                    border-radius:10px; border: 1px solid rgba(99,102,241,0.4);
                    margin-top:0.5rem;">
            <span style="color:#c7d2fe; font-weight:600;">TOTAL FIXOS</span>
            <span style="color:#818cf8; font-weight:700; font-size:1.05rem;">{fmt_brl(custos_fixos_totais)}</span>
        </div>
        """, unsafe_allow_html=True)

    with col_var:
        st.markdown("#### 📊 Custos Variáveis (sobre o Faturamento)")

        var_items = [
            ("Simples Nacional / Imposto", imposto_pct, total_impostos, "#f87171"),
            ("ISS — Navegantes/SC", iss_pct, fat_necessario * iss_pct / 100, "#f87171"),
            ("Comissão de Vendas", comissao_pct, total_comissao, "#fb923c"),
            ("Taxas de Cartão / Gateway", cartao_pct, total_cartao, "#facc15"),
            ("Insumos / Produtos", insumos_pct, total_insumos, "#a78bfa"),
            ("Outros Variáveis", outros_var_pct, total_outros_var, "#94a3b8"),
        ]
        for name, pct, val, color in var_items:
            if pct > 0:
                st.markdown(f"""
                <div style="display:flex; justify-content:space-between; align-items:center;
                            padding:0.55rem 0.9rem; background:rgba(30,33,56,0.5);
                            border-radius:8px; margin-bottom:0.35rem;
                            border-left: 3px solid {color};">
                    <span style="color:#94a3b8; font-size:0.83rem;">{name}</span>
                    <div style="text-align:right;">
                        <div style="color:{color}; font-weight:600; font-size:0.87rem;">{fmt_pct(pct)}</div>
                        <div style="color:#475569; font-size:0.75rem;">{fmt_brl(val)}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown(f"""
        <div style="display:flex; justify-content:space-between; align-items:center;
                    padding:0.7rem 1rem; background:rgba(248,113,113,0.1);
                    border-radius:10px; border: 1px solid rgba(248,113,113,0.4);
                    margin-top:0.5rem;">
            <span style="color:#fca5a5; font-weight:600;">TOTAL VARIÁVEIS</span>
            <div style="text-align:right;">
                <div style="color:#f87171; font-weight:700; font-size:1.05rem;">{fmt_pct(total_var_pct)}</div>
                <div style="color:#7f1d1d; font-size:0.78rem;">{fmt_brl(total_var_reais)}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Gauge-style margem
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=margem_contrib * 100,
            delta={"reference": 30, "valueformat": ".1f", "suffix": "%"},
            number={"suffix": "%", "valueformat": ".1f", "font": {"color": "#e2e8f0", "size": 32}},
            title={"text": "Margem de Contribuição", "font": {"color": "#94a3b8", "size": 13}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": "#64748b",
                         "tickfont": {"color": "#64748b", "size": 10}},
                "bar": {"color": "#6366f1", "thickness": 0.25},
                "bgcolor": "rgba(0,0,0,0)",
                "bordercolor": "rgba(99,102,241,0.3)",
                "steps": [
                    {"range": [0, 15],  "color": "rgba(248,113,113,0.25)"},
                    {"range": [15, 30], "color": "rgba(251,191,36,0.2)"},
                    {"range": [30, 100],"color": "rgba(52,211,153,0.15)"},
                ],
                "threshold": {
                    "line": {"color": "#34d399", "width": 2},
                    "thickness": 0.75,
                    "value": 30,
                },
            },
        ))
        fig_gauge.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#94a3b8"),
            margin=dict(t=40, b=10, l=20, r=20),
            height=220,
        )
        st.plotly_chart(fig_gauge, use_container_width=True)

# ─── Tab 3: Scenario Simulator ────────────────────────────────────────────────
with tab3:
    st.markdown("#### 🎯 Simulador — Qual faturamento você precisa para cada meta de lucro?")
    st.markdown("<br>", unsafe_allow_html=True)

    col_sim1, col_sim2 = st.columns([1, 1.4])

    with col_sim1:
        meta_lucro = st.slider(
            "Meta de Lucro / Pró-labore (R$)",
            min_value=0,
            max_value=int(max(50000, pro_labore * 3)),
            value=int(pro_labore),
            step=500,
        )
        fat_meta = (custos_fixos_sem_prolabore + meta_lucro) / margem_contrib

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(card("Para atingir este lucro...", fmt_brl(fat_meta), "faturamento bruto necessário", "metric-blue"), unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        imp_meta = fat_meta * (imposto_pct + iss_pct) / 100
        var_meta = fat_meta * total_var_pct / 100

        st.markdown(card("Impostos sobre este fat.", fmt_brl(imp_meta), fmt_pct((imposto_pct+iss_pct)) + " do faturamento", "metric-red"), unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(card("Custos var. totais", fmt_brl(var_meta), fmt_pct(total_var_pct) + " do faturamento", "metric-yellow"), unsafe_allow_html=True)

    with col_sim2:
        # Range chart: fat vs lucro
        import pandas as pd
        metas = list(range(0, int(max(60000, pro_labore * 4)) + 1, 1000))
        fats  = [(custos_fixos_sem_prolabore + m) / margem_contrib for m in metas]

        df = pd.DataFrame({"Meta de Lucro (R$)": metas, "Faturamento Necessário (R$)": fats})

        fig_line = go.Figure()
        fig_line.add_trace(go.Scatter(
            x=df["Meta de Lucro (R$)"],
            y=df["Faturamento Necessário (R$)"],
            mode="lines",
            fill="tozeroy",
            fillcolor="rgba(99,102,241,0.12)",
            line=dict(color="#6366f1", width=2.5),
            name="Faturamento necessário",
            hovertemplate="Lucro: R$ %{x:,.0f}<br>Faturamento: R$ %{y:,.0f}<extra></extra>",
        ))
        # Mark current selection
        fig_line.add_trace(go.Scatter(
            x=[meta_lucro], y=[fat_meta],
            mode="markers",
            marker=dict(color="#34d399", size=12, symbol="diamond",
                        line=dict(color="#0f1117", width=2)),
            name="Seleção atual",
            hovertemplate="Lucro: R$ %{x:,.0f}<br>Faturamento: R$ %{y:,.0f}<extra></extra>",
        ))
        # Break-even line
        fig_line.add_hline(
            y=fat_equilibrio,
            line_dash="dash",
            line_color="#facc15",
            annotation_text=f"Break-even: {fmt_brl(fat_equilibrio)}",
            annotation_font_color="#facc15",
            annotation_font_size=11,
        )

        fig_line.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15,17,23,0.5)",
            font=dict(color="#94a3b8", family="Inter"),
            xaxis=dict(
                title="Meta de Lucro / Pró-labore (R$)",
                tickformat=",.0f",
                tickprefix="R$ ",
                gridcolor="rgba(99,102,241,0.1)",
                tickfont=dict(color="#64748b"),
            ),
            yaxis=dict(
                title="Faturamento Bruto Necessário (R$)",
                tickformat=",.0f",
                tickprefix="R$ ",
                gridcolor="rgba(99,102,241,0.1)",
                tickfont=dict(color="#64748b"),
            ),
            legend=dict(font=dict(color="#94a3b8", size=10), bgcolor="rgba(0,0,0,0)"),
            margin=dict(t=20, b=60, l=20, r=20),
            height=380,
        )
        st.plotly_chart(fig_line, use_container_width=True)

    # ── Sensitivity Table ─────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("#### 📋 Tabela de Sensibilidade — Pró-labore vs. Faturamento")

    lucros_col = [int(pro_labore * m) for m in [0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0]]
    table_rows = []
    for lc in lucros_col:
        ft = (custos_fixos_sem_prolabore + lc) / margem_contrib
        imp = ft * (imposto_pct + iss_pct) / 100
        var = ft * total_var_pct / 100
        table_rows.append({
            "Pró-labore Alvo": fmt_brl(lc),
            "Faturamento Necessário": fmt_brl(ft),
            "Total Impostos": fmt_brl(imp),
            "Total Variáveis": fmt_brl(var),
            "Margem Contrib.": fmt_pct(margem_contrib * 100),
        })

    df_table = pd.DataFrame(table_rows)
    st.dataframe(
        df_table,
        use_container_width=True,
        hide_index=True,
    )

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center; color:#334155; font-size:0.75rem; padding-bottom:1rem;">
    Calculadora de Faturamento & Viabilidade Financeira · Todos os cálculos são estimativas baseadas nos dados informados.
    Consulte um contador para decisões financeiras definitivas.
</div>
""", unsafe_allow_html=True)
