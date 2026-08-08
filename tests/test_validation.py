import pandas as pd

from src.validate_data import EXPECTED_COLUMNS, validate_dataset


def test_validation_accepts_valid_minimal_dataset():
    row = {column: "No" for column in EXPECTED_COLUMNS}
    row.update(
        {"customerID": "A", "TotalCharges": "10.0", "tenure": 1,
         "MonthlyCharges": 10.0, "Churn": "No"}
    )
    report = validate_dataset(pd.DataFrame([row]))
    assert report["ready_for_preprocessing"] is True
    assert report["invalid_total_charges_after_cast"] == 0

