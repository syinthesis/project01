import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

# 1. Lê a tabela limpa
tabela = pd.read_csv("dolar_tratado.csv")
tabela["data"] = pd.to_datetime(tabela["data"])

# 2. Cria a conexão com o PostgreSQL
# Formato: postgresql://usuario:senha@host:porta/nome_do_banco
usuario = os.getenv("DB_USER")
senha = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
porta = os.getenv("DB_PORT")
banco = os.getenv("DB_NAME")

engine = create_engine(f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}")
# 3. Salva a tabela dentro do banco com o nome 'cotacao_dolar'
tabela.to_sql("cotacao_dolar", engine, if_exists="replace", index=False)

# 4. Faz uma consulta SQL real para conferir se os dados estão lá
consulta = """
SELECT data, valor
FROM cotacao_dolar
ORDER BY valor DESC
"""
resultado = pd.read_sql(consulta, engine)

print("Dados salvos no PostgreSQL e ordenados do maior para o menor valor:")
print(resultado)