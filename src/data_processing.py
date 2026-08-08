import pandas as pd


def clean_data(data: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the raw Telco churn dataset."""
    cleaned = data.copy()
    cleaned.columns = cleaned.columns.str.strip()
    if "TotalCharges" in cleaned.columns:
        cleaned["TotalCharges"] = pd.to_numeric(
            cleaned["TotalCharges"], errors="coerce"
        )
    cleaned = cleaned.drop_duplicates()
    return cleaned


def split_features_target(
    data: pd.DataFrame, target_column: str = "Churn"
) -> tuple[pd.DataFrame, pd.Series]:
    if target_column not in data.columns:
        raise ValueError(f"Coluna-alvo ausente: {target_column}")
    features = data.drop(columns=[target_column, "customerID"], errors="ignore")
    target = data[target_column].map({"Yes": 1, "No": 0})
    if target.isna().any():
        raise ValueError("A coluna Churn deve conter apenas 'Yes' e 'No'.")
    return features, target.astype(int)

