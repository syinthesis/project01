import requests
import pandas as pd

url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.1/dados/ultimos/5?formato=json"
resposta = requests.get(url)
dados = resposta.json()

tabela = pd.DataFrame(dados)

tabela.to_csv("dolar_ultimos_5_dias.csv", index=False)

print("Arquivo salvo com sucesso!")
print(tabela)

