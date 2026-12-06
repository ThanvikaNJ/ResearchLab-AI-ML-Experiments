from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent / "data" / "sample_alerts.csv"

def test_dataset_has_expected_schema():
    df = pd.read_csv(DATA)
    assert {"alert_id", "message", "rule_name", "username", "duplicate_label"} <= set(df.columns)
    assert len(df) >= 8
    assert set(df["duplicate_label"].unique()) == {0, 1}

def test_alert_ids_are_unique():
    df = pd.read_csv(DATA)
    assert df["alert_id"].is_unique
