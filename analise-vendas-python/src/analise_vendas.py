import pandas as pd
import matplotlib.pyplot as plt

# Carregar dados
df = pd.read_csv("../data/vendas.csv")
df['Data'] = pd.to_datetime(df['Data'])
df['Mes'] = df['Data'].dt.to_period('M')

# Produto mais vendido
mais_vendido = df.groupby("Produto")["Quantidade"].sum().sort_values(ascending=False)
print("Produto mais vendido:\n", mais_vendido.head(1))

# Faturamento mensal
faturamento_mes = df.groupby("Mes")["Valor_Total"].sum()
print("\nFaturamento por mês:\n", faturamento_mes)

# Gráfico
ax = faturamento_mes.plot(kind='bar', figsize=(8,4), title="Faturamento Mensal")
plt.ylabel("R$ (reais)")
plt.xlabel("Mês")

# Adicionar valores em cima de cada barra
for p in ax.patches:
    ax.annotate(
        f"{p.get_height():,.2f}",   # valor formatado com 2 casas decimais
        (p.get_x() + p.get_width() / 2., p.get_height()), 
        ha='center', va='bottom', fontsize=9, color='black', rotation=0
    )

plt.tight_layout()
plt.savefig("../imagens/faturamento_mensal.png")
plt.show()


