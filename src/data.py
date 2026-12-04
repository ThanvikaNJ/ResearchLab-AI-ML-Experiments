"""Dataset loading utilities."""

from sklearn.datasets import load_breast_cancer


def load_dataset():
    """Return features, target, and class names with malignant as positive class."""
    dataset = load_breast_cancer(as_frame=True)
    X = dataset.data
    # In scikit-learn's original encoding, malignant=0 and benign=1.
    # Re-map so malignant=1, making recall/F1 explicitly measure malignant cases.
    y = (dataset.target == 0).astype(int)
    target_names = ["benign", "malignant"]
    return X, y, target_names
