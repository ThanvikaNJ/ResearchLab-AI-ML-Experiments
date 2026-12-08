from pathlib import Path

from train import FEATURES, TARGET, load_data


def test_schema_and_labels():
    df = load_data(Path(__file__).parent / "data" / "sample_sessions.csv")
    assert set(FEATURES + [TARGET]).issubset(df.columns)
    assert len(df) >= 20
    assert set(df[TARGET].unique()) == {0, 1}


def test_features_are_numeric():
    df = load_data()
    for column in FEATURES:
        assert df[column].dtype.kind in "iuf"
