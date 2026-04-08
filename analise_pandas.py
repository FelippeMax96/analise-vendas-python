import pandas as pd

df = pd.read_csv('produtos_barbearia.csv')


print("Dados:")
print(df.head())

df['faturamento'] = df['preco'] * df['quantidade']

total = df['faturamento'].sum()
print("\nFaturamento total:", total)

mais_vendido = df.groupby('produto')['quantidade'].sum().idxmax()
print("Produto mais vendido:", mais_vendido)