from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "sample_flows.csv"
REQUIRED_COLUMNS = {
    "flow_id",
    "bytes_sent",
    "bytes_received",
    "packets",
    "duration_seconds",
    "destination_port",
    "failed_connections",
    "is_risky",
}

def test_schema_and_labels():
    df = pd.read_csv(DATA_PATH)
    assert REQUIRED_COLUMNS.issubset(df.columns)
    assert df["flow_id"].is_unique
    assert set(df["is_risky"].unique()) <= {0, 1}
    assert (df["bytes_sent"] >= 0).all()
    assert (df["bytes_received"] >= 0).all()
    assert (df["packets"] > 0).all()
