    # Pipeline ETL — Indicadores Macroeconômicos do Brasil (Banco Central)

Pipeline de Engenharia de Dados ponta a ponta desenvolvido em **Python**, **PostgreSQL** e **SQL** para extrair, transformar e carregar indicadores oficiais da API pública do Banco Central do Brasil (SGS).

## Dados Coletados
* **Dólar (PTAX - venda diário):** Série SGS `1`
* **Taxa Selic (diária):** Série SGS `11`
* **IPCA (inflação mensal):** Série SGS `433`

## Arquitetura do Projeto
1. **Extract (Extração):** Consome os dados em JSON direto da API do Banco Central usando `requests`.
2. **Transform (Transformação):** Limpa e converte os tipos de dados (`date` e numérico) e adiciona metadados de carga (`atualizado_em`) usando `pandas`.
3. **Load (Carga):** Carrega os dados tratados no **PostgreSQL** via `SQLAlchemy` + `psycopg2`, com credenciais protegidas via variáveis de ambiente (`.env`) e logs estruturados (`logging`).
4. **Camada Analítica (SQL):** Criação da view `vw_indicadores_diarios` cruzando os dados diários (Dólar e Selic) com o dado mensal (IPCA) usando `LEFT JOIN` e `DATE_TRUNC`.

## Tecnologias Utilizadas
* **Python 3** (`requests`, `pandas`, `sqlalchemy`, `psycopg2-binary`, `python-dotenv`, `logging`)
* **PostgreSQL** (armazenamento e modelagem analítica)
* **SQL** (`LEFT JOIN`, `DATE_TRUNC`, `VIEW`)

## Como Executar o Projeto

### 1. Clonar o repositório e instalar dependências
```bash
pip install -r requirements.txt