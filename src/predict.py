from functools import lru_cache

import joblib
import pandas as pd

from src.config import MODEL_PATH


@lru_cache(maxsize=1)
def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError("Modelo não treinado. Execute: python -m src.train")
    return joblib.load(MODEL_PATH)


def predict_churn(customer: dict) -> dict:
    probability = float(load_model().predict_proba(pd.DataFrame([customer]))[0, 1])
    return {
        "cancelamento_previsto": probability >= 0.5,
        "probabilidade": round(probability, 4),
        "nivel_de_risco": "alto" if probability >= 0.7 else "medio" if probability >= 0.4 else "baixo",
    }

