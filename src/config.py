from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = ROOT_DIR / "data" / "raw" / "customer_churn.csv"
MODEL_PATH = ROOT_DIR / "models" / "churn_pipeline.joblib"
METRICS_PATH = ROOT_DIR / "reports" / "model_metrics.json"
TARGET_COLUMN = "Churn"
RANDOM_STATE = 42

