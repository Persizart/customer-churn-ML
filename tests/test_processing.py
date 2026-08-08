import pandas as pd
import pytest

from src.data_processing import clean_data, split_features_target


def test_clean_data_converts_total_charges_and_removes_duplicates():
    raw = pd.DataFrame({"TotalCharges": ["10.5", "10.5"], "Churn": ["No", "No"]})
    cleaned = clean_data(raw)
    assert len(cleaned) == 1
    assert cleaned["TotalCharges"].dtype.kind == "f"


def test_split_features_target_maps_labels():
    data = pd.DataFrame({"customerID": ["A", "B"], "tenure": [1, 2], "Churn": ["No", "Yes"]})
    features, target = split_features_target(data)
    assert "customerID" not in features.columns
    assert target.tolist() == [0, 1]


def test_split_features_target_rejects_missing_target():
    with pytest.raises(ValueError):
        split_features_target(pd.DataFrame({"tenure": [1]}))

