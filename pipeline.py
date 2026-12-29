import logging
import os
from datetime import datetime
import pandas as pd
import requests
from dotenv import load_dotenv
from sqlalchemy import create_engine

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

load_dotenv()

# Dicionário com o nome da tabela e o código oficial no Banco Central (SGS)
INDICADORES = {
    "cotacao_dolar": 1,
    "taxa_selic": 11,
    "inflacao_ipca": 433,
}

URL_BASE = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"


def extrair_dados(codigo: int, data_inicial: str = "01/01/2024") -> pd.DataFrame:
    """E (Extract): Busca o histórico na API do Banco Central a partir de data_inicial."""
    url = URL_BASE.format(codigo=codigo)
    params = {
        "formato": "json",
        "dataInicial": data_inicial,
        "dataFinal": datetime.today().strftime("%d/%m/%Y"),
    }

    logging.info(f"Extraindo série SGS {codigo} (desde {data_inicial})...")
    resposta = requests.get(url, params=params, timeout=30)
    resposta.raise_for_status()

    tabela = pd.DataFrame(resposta.json())
    logging.info(f"Extração concluída: {len(tabela)} registros encontrados.")
    return tabela


def transformar_dados(tabela: pd.DataFrame, nome_indicador: str) -> pd.DataFrame:
    """T (Transform): Limpa, tipa as colunas e adiciona metadados de carga."""
    logging.info(f"Transformando '{nome_indicador}'...")
    tabela["data"] = pd.to_datetime(tabela["data"], format="%d/%m/%Y")
    tabela["valor"] = pd.to_numeric(tabela["valor"])
    tabela["atualizado_em"] = datetime.now()  # Boa prática: saber quando o dado foi carregado
    return tabela


def carregar_no_postgres(tabela: pd.DataFrame, nome_tabela: str):
    """L (Load): Salva a tabela tratada no PostgreSQL."""
    usuario = os.getenv("DB_USER")
    senha = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    porta = os.getenv("DB_PORT")
    banco = os.getenv("DB_NAME")

    engine = create_engine(
        f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}"
    )

    tabela.to_sql(nome_tabela, engine, if_exists="replace", index=False)
    logging.info(f"Carga concluída! {len(tabela)} registros salvos em '{nome_tabela}'.")


def executar_pipeline():
    """Orquestra o ETL para todos os indicadores configurados."""
    logging.info("=== INÍCIO DO PIPELINE ===")
    for nome_tabela, codigo in INDICADORES.items():
        try:
            dados_brutos = extrair_dados(codigo)
            dados_tratados = transformar_dados(dados_brutos, nome_tabela)
            carregar_no_postgres(dados_tratados, nome_tabela)
        except Exception as erro:
            # Se um indicador falhar, o pipeline registra o erro e segue para o próximo
            logging.error(f"Falha ao processar '{nome_tabela}': {erro}")
    logging.info("=== PIPELINE FINALIZADO ===")


if __name__ == "__main__":
    executar_pipeline()