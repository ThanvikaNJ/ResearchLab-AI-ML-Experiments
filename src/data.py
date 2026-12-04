"""Dataset loading utilities."""

from sklearn.datasets import load_breast_cancer


def load_dataset():
    """Return features, target, and human-readable target names."""
    dataset = load_breast_cancer(as_frame=True)
    X = dataset.data
    y = dataset.target
    return X, y, list(dataset.target_names)
