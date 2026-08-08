import json

import pandas as pd

from src.config import RAW_DATA_PATH, ROOT_DIR, TARGET_COLUMN

EXPECTED_COLUMNS = {
    "customerID", "gender", "SeniorCitizen", "Partner", "Dependents",
    "tenure", "PhoneService", "MultipleLines", "InternetService",
    "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport",
    "StreamingTV", "StreamingMovies", "Contract", "PaperlessBilling",
    "PaymentMethod", "MonthlyCharges", "TotalCharges", TARGET_COLUMN,
}


def validate_dataset(data: pd.DataFrame) -> dict:
    stripped_total_charges = data["TotalCharges"].astype(str).str.strip()
    invalid_total_charges = pd.to_numeric(stripped_total_charges, errors="coerce").isna()
    target_counts = data[TARGET_COLUMN].value_counts().to_dict()
    report = {
        "rows": int(len(data)),
        "columns": int(data.shape[1]),
        "missing_columns": sorted(EXPECTED_COLUMNS - set(data.columns)),
        "unexpected_columns": sorted(set(data.columns) - EXPECTED_COLUMNS),
        "exact_duplicate_rows": int(data.duplicated().sum()),
        "duplicate_customer_ids": int(data["customerID"].duplicated().sum()),
        "null_cells_as_loaded": int(data.isna().sum().sum()),
        "blank_total_charges": int((stripped_total_charges == "").sum()),
        "invalid_total_charges_after_cast": int(invalid_total_charges.sum()),
        "target_counts": {str(key): int(value) for key, value in target_counts.items()},
        "target_rate": round(float((data[TARGET_COLUMN] == "Yes").mean()), 6),
        "invalid_target_values": sorted(
            set(data[TARGET_COLUMN].dropna().unique()) - {"Yes", "No"}
        ),
        "tenure_range": [int(data["tenure"].min()), int(data["tenure"].max())],
        "monthly_charges_range": [
            float(data["MonthlyCharges"].min()),
            float(data["MonthlyCharges"].max()),
        ],
        "negative_numeric_values": {
            column: int((data[column] < 0).sum())
            for column in ["tenure", "MonthlyCharges"]
        },
    }
    report["ready_for_preprocessing"] = not any(
        [
            report["missing_columns"], report["unexpected_columns"],
            report["exact_duplicate_rows"], report["duplicate_customer_ids"],
            report["invalid_target_values"],
        ]
    )
    return report


def main() -> None:
    data = pd.read_csv(RAW_DATA_PATH, dtype={"TotalCharges": "string"})
    report = validate_dataset(data)
    output_path = ROOT_DIR / "reports" / "data_quality.json"
    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

