from typing import Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.predict import predict_churn

app = FastAPI(title="Customer Churn API", version="0.1.0")


class CustomerInput(BaseModel):
    data: dict[str, Any]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/predict")
def predict(customer: CustomerInput) -> dict:
    try:
        return predict_churn(customer.data)
    except (FileNotFoundError, ValueError) as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

