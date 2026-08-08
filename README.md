# Customer Churn Prediction

Projeto end-to-end de Machine Learning para estimar o risco de cancelamento de clientes de telecomunicações.

## Status

Estrutura e validação inicial concluídas. O próximo passo é executar a análise exploratória antes do treinamento.

## Dataset e validação

Fonte: [IBM Telco Customer Churn](https://github.com/IBM/telco-customer-churn-on-icp4d/tree/master/data).

- 7.043 clientes e 21 colunas;
- `customerID` único e sem duplicidades;
- alvo `Churn`: 1.869 cancelamentos (26,54%);
- 11 valores vazios em `TotalCharges`, todos com `tenure = 0`;
- nenhuma categoria inválida e nenhum valor negativo nas medidas principais.

Os 11 vazios são tratados dentro do pipeline para impedir vazamento de dados. O CSV original não é versionado; consulte a fonte e salve-o como `data/raw/customer_churn.csv`.

## Tecnologias

Python, pandas, scikit-learn, FastAPI, Streamlit, pytest e Docker.

## Estrutura

- `notebooks/`: análise exploratória e experimentos reproduzíveis.
- `src/`: limpeza, treinamento e inferência.
- `app/`: API de previsão.
- `dashboard/`: aplicação interativa.
- `tests/`: testes automatizados.
- `data/`, `models/` e `reports/`: dados, artefatos e resultados.

## Configuração

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Coloque o arquivo `customer_churn.csv` em `data/raw/` e execute:

```powershell
python -m src.validate_data
python -m src.train
pytest -q
uvicorn app.main:app --reload
```

Documentação da API: `http://127.0.0.1:8000/docs`.

## Boas práticas aplicadas

- separação entre exploração e código de produção;
- pipeline sem vazamento entre treino e teste;
- divisão estratificada e estado aleatório fixo;
- métricas adequadas para classificação desbalanceada;
- testes e integração contínua;
- arquivos grandes e artefatos fora do Git.

Desenvolvido por Alexandre persi (☞ﾟヮﾟ)☞
