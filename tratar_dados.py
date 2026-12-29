import pandas as pd

tabela = pd.read_csv("dolar_ultimos_5_dias.csv")

print("--- ANTES DE TRATAR ---")
print(tabela.dtypes)

tabela["data"] = pd.to_datetime(tabela["data"], format="%d/%m/%Y")

tabela["valor"] = pd.to_numeric(tabela["valor"])


print("\n--- DEPOIS DE TRATAR ---")
print(tabela.dtypes)

media = tabela["valor"].mean()
print(f"Media do dolar nos ultimos 5 dias: RS${media:.4f}")

tabela.to_csv("dolar_tratado.csv", index=False)
print("\nArquivo dolar_tratado.csv salvo comn sucesso!")