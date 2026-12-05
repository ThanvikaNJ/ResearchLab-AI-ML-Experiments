from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))

from train import load_data

def test_dataset_has_expected_schema_and_labels():
    X, y = load_data()
    assert list(X.columns) == [
        "failed_attempts",
        "login_hour",
        "source_reputation",
        "device_known",
    ]
    assert set(y.unique()) == {"normal", "suspicious"}
    assert len(X) == len(y) > 0
