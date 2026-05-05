"""
Calculadora de faturamento e viabilidade financeira.
Aplicação orientada pelo brand system da Dona Help Navegantes.
"""

from math import ceil
from uuid import uuid4

import plotly.graph_objects as go
import streamlit as st


DH_NAVY = "#1C1A3A"
DH_NAVY_950 = "#0F0E22"
DH_NAVY_900 = "#14132A"
DH_NAVY_700 = "#2A2352"
DH_NAVY_500 = "#595282"
DH_NAVY_300 = "#A8A9C5"
DH_NAVY_100 = "#ECECF2"
DH_NAVY_050 = "#F6F6F9"
DH_CYAN = "#6BD6DE"
DH_CYAN_700 = "#3EAFB8"
DH_CYAN_200 = "#C0F2F5"
DH_CYAN_100 = "#E3F8FA"
DH_CYAN_050 = "#F5FCFD"
DH_WHITE = "#FFFFFF"
DH_SUCCESS = "#4EC9A6"
DH_WARNING = "#F5B041"
DH_DANGER = "#E6573F"
DH_CREAM = "#F7F3EE"


st.set_page_config(
    page_title="Dona Help Navegantes | Calculadora",
    page_icon="🧼",
    layout="wide",
)


def moeda(valor: float) -> str:
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pct(valor: float) -> str:
    return f"{valor:.1f}%".replace(".", ",")


st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

    :root {{
        --dh-navy: {DH_NAVY};
        --dh-cyan: {DH_CYAN};
        --dh-white: {DH_WHITE};
        --dh-cyan-050: {DH_CYAN_050};
        --dh-cyan-100: {DH_CYAN_100};
        --dh-navy-050: {DH_NAVY_050};
        --dh-navy-100: {DH_NAVY_100};
        --dh-navy-700: {DH_NAVY_700};
        --dh-navy-900: {DH_NAVY_900};
        --dh-cream: {DH_CREAM};
    }}

    html, body, [class*="css"] {{
        font-family: 'Poppins', 'Inter', sans-serif;
    }}

    .stApp {{
        background: linear-gradient(180deg, {DH_CYAN_050} 0%, {DH_NAVY_050} 42%, {DH_WHITE} 100%);
        color: {DH_NAVY_950};
    }}

    .block-container {{
        padding-top: 2.1rem;
        padding-bottom: 2.8rem;
        max-width: 1240px;
    }}

    section[data-testid="stSidebar"] {{
        background: {DH_NAVY};
        border-right: 1px solid rgba(107, 214, 222, 0.24);
    }}

    section[data-testid="stSidebar"] * {{
        color: {DH_WHITE};
    }}

    section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    section[data-testid="stSidebar"] label {{
        color: rgba(255, 255, 255, 0.82) !important;
    }}

    section[data-testid="stSidebar"] div[data-baseweb="input"] {{
        background-color: rgba(255, 255, 255, 0.96) !important;
        border-color: rgba(107, 214, 222, 0.38) !important;
        border-radius: 8px !important;
    }}

    section[data-testid="stSidebar"] input {{
        color: {DH_NAVY} !important;
        -webkit-text-fill-color: {DH_NAVY} !important;
        font-weight: 700 !important;
    }}

    section[data-testid="stSidebar"] input::placeholder {{
        color: {DH_NAVY_500} !important;
        -webkit-text-fill-color: {DH_NAVY_500} !important;
        opacity: 1 !important;
    }}

    section[data-testid="stSidebar"] button[title="Decrement"],
    section[data-testid="stSidebar"] button[title="Increment"] {{
        color: {DH_NAVY} !important;
    }}

    section[data-testid="stSidebar"] button {{
        border-radius: 8px;
        border: 1px solid rgba(107, 214, 222, 0.44);
        background: rgba(107, 214, 222, 0.10);
        color: {DH_WHITE};
        font-weight: 700;
    }}

    h1, h2, h3 {{
        color: {DH_NAVY} !important;
        letter-spacing: 0;
    }}

    h1 {{
        font-size: clamp(2.15rem, 4vw, 4.1rem) !important;
        line-height: 1.02 !important;
        font-weight: 800 !important;
    }}

    h2, h3 {{
        font-weight: 800 !important;
    }}

    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {{
        color: {DH_WHITE} !important;
    }}

    section[data-testid="stSidebar"] h3 {{
        border-left: 4px solid {DH_CYAN};
        padding-left: 10px;
        margin-top: 1.25rem;
    }}

    section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {{
        color: rgba(255, 255, 255, 0.72) !important;
    }}

    hr {{
        border-color: rgba(28, 26, 58, 0.12) !important;
        margin: 1.4rem 0;
    }}

    .dh-hero {{
        background: linear-gradient(135deg, {DH_NAVY} 0%, {DH_NAVY_900} 56%, {DH_CYAN_700} 150%);
        border-radius: 8px;
        padding: 34px 36px;
        color: {DH_WHITE};
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(107, 214, 222, 0.22);
        box-shadow: 0 22px 70px rgba(20, 19, 42, 0.18);
    }}

    .dh-kicker {{
        color: {DH_CYAN};
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 12px;
    }}

    .dh-hero h1 {{
        color: {DH_WHITE} !important;
        max-width: 820px;
        margin: 0 0 14px;
    }}

    .dh-hero p {{
        color: rgba(255, 255, 255, 0.82);
        max-width: 760px;
        font-size: 1.04rem;
        line-height: 1.65;
        margin: 0;
    }}

    .dh-brand-row {{
        display: flex;
        align-items: center;
        gap: 12px;
        margin-top: 24px;
        color: rgba(255, 255, 255, 0.78);
        font-size: 0.88rem;
        font-weight: 600;
    }}

    .dh-logo-mark {{
        width: 42px;
        height: 42px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        background: {DH_CYAN};
        color: {DH_NAVY};
        font-weight: 900;
    }}

    .dh-section-title {{
        margin: 28px 0 14px;
    }}

    .dh-section-title p {{
        margin: 6px 0 0;
        color: {DH_NAVY_500};
    }}

    div[data-testid="stMetric"] {{
        background: rgba(255, 255, 255, 0.92);
        border: 1px solid rgba(28, 26, 58, 0.10);
        border-top: 4px solid {DH_CYAN};
        border-radius: 8px;
        padding: 18px 20px;
        box-shadow: 0 16px 40px rgba(20, 19, 42, 0.08);
        min-height: 122px;
    }}

    div[data-testid="stMetric"] label {{
        color: {DH_NAVY_500} !important;
        font-size: 0.76rem !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        font-weight: 800 !important;
    }}

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
        color: {DH_NAVY} !important;
        font-weight: 800 !important;
        font-size: clamp(1.35rem, 2.1vw, 2rem) !important;
    }}

    .stPlotlyChart {{
        background: rgba(255, 255, 255, 0.92);
        border: 1px solid rgba(28, 26, 58, 0.10);
        border-radius: 8px;
        padding: 12px;
        box-shadow: 0 16px 40px rgba(20, 19, 42, 0.08);
    }}

    details {{
        background: rgba(255, 255, 255, 0.92) !important;
        border: 1px solid rgba(28, 26, 58, 0.10) !important;
        border-radius: 8px !important;
        box-shadow: 0 12px 34px rgba(20, 19, 42, 0.06);
    }}

    details summary p {{
        color: {DH_NAVY} !important;
        font-weight: 800;
    }}

    .dh-footer {{
        text-align: center;
        color: {DH_NAVY_500};
        font-size: 0.82rem;
        padding: 8px 0 4px;
    }}

    .dh-footer strong {{
        color: {DH_NAVY};
    }}

    .dh-insight-grid {{
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 16px;
        margin: 8px 0 24px;
    }}

    .dh-insight {{
        background: rgba(255, 255, 255, 0.92);
        border: 1px solid rgba(28, 26, 58, 0.10);
        border-left: 5px solid {DH_CYAN};
        border-radius: 8px;
        box-shadow: 0 14px 34px rgba(20, 19, 42, 0.07);
        padding: 18px 20px;
    }}

    .dh-insight strong {{
        color: {DH_NAVY};
        display: block;
        font-size: 0.92rem;
        margin-bottom: 8px;
    }}

    .dh-insight span {{
        color: {DH_NAVY_500};
        display: block;
        font-size: 0.9rem;
        line-height: 1.55;
    }}

    .dh-insight.success {{
        border-left-color: {DH_SUCCESS};
    }}

    .dh-insight.warning {{
        border-left-color: {DH_WARNING};
    }}

    .dh-insight.danger {{
        border-left-color: {DH_DANGER};
    }}

    @media (max-width: 900px) {{
        .dh-insight-grid {{
            grid-template-columns: 1fr;
        }}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <section class="dh-hero">
        <div class="dh-kicker">Dona Help Navegantes</div>
        <h1>Calculadora de faturamento e viabilidade financeira</h1>
        <p>
            Organize custos fixos, variáveis e pró-labore para encontrar o faturamento necessário
            com mais clareza, cuidado e controle.
        </p>
        <div class="dh-brand-row">
            <span class="dh-logo-mark">DH</span>
            <span>A gente cuida da limpeza. Você cuida de viver melhor.</span>
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)


with st.sidebar:
    st.markdown("## Parâmetros")
    st.caption("Ajuste os valores mensais e percentuais para simular o cenário da operação.")

    st.markdown("### Custos fixos")

    aluguel = st.number_input(
        "Aluguel", min_value=0.0, value=2500.0, step=100.0, format="%.2f"
    )
    softwares = st.number_input(
        "Softwares e ferramentas", min_value=0.0, value=500.0, step=50.0, format="%.2f"
    )
    salarios = st.number_input(
        "Salários da equipe", min_value=0.0, value=5000.0, step=500.0, format="%.2f"
    )
    pro_labore = st.number_input(
        "Pró-labore desejado", min_value=0.0, value=8000.0, step=500.0, format="%.2f"
    )
    marketing = st.number_input(
        "Marketing", min_value=0.0, value=1000.0, step=100.0, format="%.2f"
    )
    royalties = st.number_input(
        "Royalties fixos", min_value=0.0, value=0.0, step=100.0, format="%.2f"
    )

    st.divider()
    st.markdown("### Gastos extras")

    if "gastos_extras" not in st.session_state:
        st.session_state.gastos_extras = []

    if st.button("Adicionar gasto extra", width="stretch"):
        st.session_state.gastos_extras.append(
            {"id": uuid4().hex, "nome": "", "valor": 0.0}
        )

    gastos_extras_total = 0.0
    gasto_removido = None
    for i, gasto in enumerate(st.session_state.gastos_extras):
        gasto.setdefault("id", uuid4().hex)
        gasto_id = gasto["id"]

        col_nome, col_val, col_del = st.columns([3, 2, 1])
        with col_nome:
            nome = st.text_input(
                "Nome",
                value=gasto["nome"],
                key=f"gasto_nome_{gasto_id}",
                label_visibility="collapsed",
                placeholder="Descrição",
            )
        with col_val:
            valor = st.number_input(
                "Valor",
                min_value=0.0,
                value=float(gasto["valor"]),
                step=50.0,
                key=f"gasto_valor_{gasto_id}",
                label_visibility="collapsed",
                format="%.2f",
            )
        with col_del:
            if st.button("×", key=f"del_gasto_{gasto_id}", help="Remover gasto"):
                gasto_removido = i

        st.session_state.gastos_extras[i] = {
            "id": gasto_id,
            "nome": nome,
            "valor": valor,
        }
        gastos_extras_total += valor

    if gasto_removido is not None:
        st.session_state.gastos_extras.pop(gasto_removido)
        st.rerun()

    st.divider()
    st.markdown("### Custos variáveis")

    imposto_simples = st.number_input(
        "Simples Nacional (%)",
        min_value=0.0,
        max_value=100.0,
        value=6.0,
        step=0.5,
        format="%.2f",
    )
    iss_navegantes = st.number_input(
        "ISS Navegantes/SC (%)",
        min_value=0.0,
        max_value=100.0,
        value=2.0,
        step=0.5,
        format="%.2f",
    )
    comissao_vendas = st.number_input(
        "Comissões de vendas (%)",
        min_value=0.0,
        max_value=100.0,
        value=5.0,
        step=0.5,
        format="%.2f",
    )
    taxa_cartao = st.number_input(
        "Taxas de cartão (%)",
        min_value=0.0,
        max_value=100.0,
        value=3.0,
        step=0.5,
        format="%.2f",
    )
    insumos_pct = st.number_input(
        "Insumos por serviço (%)",
        min_value=0.0,
        max_value=100.0,
        value=10.0,
        step=0.5,
        format="%.2f",
    )

    st.divider()
    st.markdown("### Cenário")
    faturamento_projetado = st.number_input(
        "Faturamento projetado",
        min_value=0.0,
        value=25000.0,
        step=1000.0,
        format="%.2f",
        help="Use este campo para visualizar lucro ou déficit em um faturamento estimado.",
    )
    lucro_desejado = st.number_input(
        "Lucro líquido desejado",
        min_value=0.0,
        value=5000.0,
        step=500.0,
        format="%.2f",
        help="Valor de sobra desejada após custos fixos e custos variáveis.",
    )

    st.divider()
    st.markdown("### Operação")
    ticket_medio = st.number_input(
        "Ticket médio por serviço",
        min_value=1.0,
        value=250.0,
        step=25.0,
        format="%.2f",
        help="Valor médio cobrado por atendimento ou contrato.",
    )


custos_fixos_total = (
    aluguel + softwares + salarios + pro_labore + marketing + royalties + gastos_extras_total
)
soma_pct_variaveis = (
    imposto_simples + iss_navegantes + comissao_vendas + taxa_cartao + insumos_pct
)
margem_contribuicao = 1 - (soma_pct_variaveis / 100)

if margem_contribuicao <= 0:
    st.error(
        "A soma dos custos variáveis é maior ou igual a 100%. Ajuste os percentuais para manter margem positiva."
    )
    st.stop()

custos_fixos_sem_pro = custos_fixos_total - pro_labore
ponto_equilibrio = (
    custos_fixos_sem_pro / margem_contribuicao if custos_fixos_sem_pro > 0 else 0.0
)
faturamento_necessario = custos_fixos_total / margem_contribuicao
faturamento_meta_lucro = (custos_fixos_total + lucro_desejado) / margem_contribuicao
total_impostos = faturamento_necessario * ((imposto_simples + iss_navegantes) / 100)
total_custos_variaveis = faturamento_necessario * (soma_pct_variaveis / 100)

custos_variaveis_projetados = faturamento_projetado * (soma_pct_variaveis / 100)
resultado_projetado = (
    faturamento_projetado - custos_variaveis_projetados - custos_fixos_total
)
distancia_meta = faturamento_projetado - faturamento_necessario
distancia_meta_lucro = faturamento_projetado - faturamento_meta_lucro
servicos_ponto_equilibrio = ceil(ponto_equilibrio / ticket_medio)
servicos_meta_lucro = ceil(faturamento_meta_lucro / ticket_medio)
servicos_cenario = faturamento_projetado / ticket_medio

if resultado_projetado >= lucro_desejado:
    status_classe = "success"
    status_titulo = "Cenário saudável"
    status_texto = "O faturamento projetado cobre os custos e alcança o lucro desejado."
elif resultado_projetado >= 0:
    status_classe = "warning"
    status_titulo = "Cenário no azul, mas abaixo da meta"
    status_texto = "O cenário cobre os custos, mas ainda não chega ao lucro líquido desejado."
else:
    status_classe = "danger"
    status_titulo = "Cenário em déficit"
    status_texto = "O faturamento projetado ainda não cobre os custos totais da operação."


st.markdown(
    """
    <div class="dh-section-title">
        <h2>Resumo financeiro</h2>
        <p>Visão rápida dos principais números para tomada de decisão.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Faturamento necessário", moeda(faturamento_necessario))
with col2:
    st.metric("Ponto de equilíbrio", moeda(ponto_equilibrio))
with col3:
    st.metric("Margem de contribuição", pct(margem_contribuicao * 100))
with col4:
    st.metric("Resultado projetado", moeda(resultado_projetado))

col_a, col_b, col_c = st.columns(3)
with col_a:
    st.metric("Custos fixos totais", moeda(custos_fixos_total))
with col_b:
    st.metric("Custos variáveis na meta", moeda(total_custos_variaveis))
with col_c:
    st.metric("Distância da meta", moeda(distancia_meta))

col_d, col_e, col_f = st.columns(3)
with col_d:
    st.metric("Meta com lucro desejado", moeda(faturamento_meta_lucro))
with col_e:
    st.metric("Serviços para meta", f"{servicos_meta_lucro} serviços/mês")
with col_f:
    st.metric("Serviços no cenário", f"{servicos_cenario:.1f}/mês".replace(".", ","))

st.markdown(
    f"""
    <div class="dh-insight-grid">
        <div class="dh-insight {status_classe}">
            <strong>{status_titulo}</strong>
            <span>{status_texto}</span>
        </div>
        <div class="dh-insight">
            <strong>Meta operacional</strong>
            <span>Com ticket médio de {moeda(ticket_medio)}, são necessários {servicos_meta_lucro} serviços por mês para chegar ao lucro desejado.</span>
        </div>
        <div class="dh-insight">
            <strong>Distância da meta com lucro</strong>
            <span>{moeda(distancia_meta_lucro)} em relação ao faturamento projetado informado.</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <div class="dh-section-title">
        <h2>Distribuição do faturamento</h2>
        <p>Entenda para onde vai cada real no cenário de faturamento necessário.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col_chart1, col_chart2 = st.columns(2)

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

    for gasto in st.session_state.gastos_extras:
        if gasto["valor"] > 0:
            labels_rosca.append(gasto["nome"] if gasto["nome"] else "Gasto extra")
            values_rosca.append(gasto["valor"])

    labels_rosca += ["Impostos", "Comissões", "Taxas de cartão", "Insumos"]
    values_rosca += [impostos_valor, comissoes_valor, cartao_valor, insumos_valor]

    cores = [
        DH_NAVY,
        DH_CYAN,
        DH_NAVY_700,
        DH_CYAN_700,
        DH_NAVY_300,
        DH_CYAN_200,
        DH_SUCCESS,
        DH_WARNING,
        DH_DANGER,
        DH_NAVY_500,
        DH_CYAN_100,
        DH_NAVY_100,
    ]

    fig_rosca = go.Figure(
        data=[
            go.Pie(
                labels=labels_rosca,
                values=values_rosca,
                hole=0.58,
                marker=dict(colors=cores),
                textinfo="percent",
                textposition="inside",
                textfont=dict(size=12, color=DH_WHITE),
                hovertemplate="<b>%{label}</b><br>R$ %{value:,.2f}<br>%{percent}<extra></extra>",
            )
        ]
    )
    fig_rosca.update_layout(
        title=dict(text="Composição da meta", font=dict(color=DH_NAVY, size=17)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(font=dict(color=DH_NAVY_700, size=11), orientation="h"),
        margin=dict(t=58, b=16, l=16, r=16),
        height=460,
    )
    st.plotly_chart(fig_rosca, width="stretch")

with col_chart2:
    categorias = ["Equilíbrio", "Meta com lucro", "Projetado"]
    valores_barras = [ponto_equilibrio, faturamento_meta_lucro, faturamento_projetado]
    cores_barras = [
        DH_NAVY,
        DH_CYAN_700,
        DH_SUCCESS if resultado_projetado >= lucro_desejado else DH_WARNING if resultado_projetado >= 0 else DH_DANGER,
    ]

    fig_barras = go.Figure(
        data=[
            go.Bar(
                x=categorias,
                y=valores_barras,
                marker_color=cores_barras,
                text=[moeda(v) for v in valores_barras],
                textposition="outside",
                textfont=dict(color=DH_NAVY, size=12),
                hovertemplate="<b>%{x}</b><br>R$ %{y:,.2f}<extra></extra>",
            )
        ]
    )
    fig_barras.update_layout(
        title=dict(text="Metas de faturamento", font=dict(color=DH_NAVY, size=17)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(tickfont=dict(color=DH_NAVY_700), showgrid=False),
        yaxis=dict(tickfont=dict(color=DH_NAVY_700), gridcolor="rgba(28,26,58,0.12)"),
        margin=dict(t=58, b=42, l=16, r=16),
        height=460,
    )
    st.plotly_chart(fig_barras, width="stretch")


with st.expander("Detalhamento completo dos custos", expanded=False):
    col_det1, col_det2 = st.columns(2)

    with col_det1:
        st.markdown("#### Custos fixos")
        dados_fixos = [
            ("Aluguel", aluguel),
            ("Softwares", softwares),
            ("Salários", salarios),
            ("Pró-labore", pro_labore),
            ("Marketing", marketing),
            ("Royalties", royalties),
        ]
        for gasto in st.session_state.gastos_extras:
            nome_g = gasto["nome"] if gasto["nome"] else "Gasto extra"
            dados_fixos.append((nome_g, gasto["valor"]))

        for nome, valor in dados_fixos:
            st.markdown(f"- **{nome}:** {moeda(valor)}")
        st.markdown(f"- **TOTAL:** {moeda(custos_fixos_total)}")

    with col_det2:
        st.markdown("#### Custos variáveis")
        dados_var = [
            ("Simples Nacional", imposto_simples),
            ("ISS Navegantes/SC", iss_navegantes),
            ("Comissões de vendas", comissao_vendas),
            ("Taxas de cartão", taxa_cartao),
            ("Insumos e produtos", insumos_pct),
        ]
        for nome, percentual in dados_var:
            valor_abs = faturamento_necessario * (percentual / 100)
            st.markdown(f"- **{nome}:** {percentual:.2f}% | {moeda(valor_abs)}")
        st.markdown(f"- **TOTAL:** {soma_pct_variaveis:.2f}%")


st.divider()
st.markdown(
    """
    <div class="dh-footer">
        <strong>Dona Help Navegantes</strong> | Calculadora de faturamento e viabilidade financeira
    </div>
    """,
    unsafe_allow_html=True,
)
