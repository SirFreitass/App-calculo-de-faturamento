# 📊 Calculadora de Faturamento e Viabilidade Financeira

Aplicação web para cálculo de ponto de equilíbrio, margem de contribuição e viabilidade financeira de negócios.

## Funcionalidades

- **Custos Fixos**: Aluguel, softwares, salários, pró-labore, marketing, royalties
- **Custos Variáveis**: Simples Nacional, ISS, comissões, taxas de cartão, insumos
- **Margem de Contribuição** automática
- **Ponto de Equilíbrio** e **Faturamento Necessário**
- **Dashboard visual** com gráfico de rosca e barras
- **Gastos extras dinâmicos** (adicione quantos precisar)

## Como executar

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Regras de Cálculo

- **Margem de Contribuição** = 1 - (Soma % Impostos + % Variáveis)
- **Faturamento Necessário** = (Custos Fixos Totais + Pró-labore) / Margem de Contribuição

## Tecnologias

- Python 3.10+
- Streamlit
- Plotly
