import pandas as pd
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

def load_train() -> pd.DataFrame:
    return pd.read_csv(RAW_DIR / "train.csv")

def load_test() -> pd.DataFrame:
    return pd.read_csv(RAW_DIR / "test.csv")

def load_sample_submission() -> pd.DataFrame:
    return pd.read_csv(RAW_DIR / "sample_submission.csv")
