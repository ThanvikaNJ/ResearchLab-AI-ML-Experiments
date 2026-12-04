# Research Report

## Title
A Reproducible Baseline Comparison of Classification Algorithms on the Wisconsin Diagnostic Breast Cancer Dataset

## Abstract
This project establishes a reproducible baseline comparison of Logistic Regression, Random Forest, and Support Vector Machine (SVM) classifiers. All models are evaluated on the same stratified hold-out test set using accuracy, precision, recall, F1-score, ROC-AUC, and confusion matrices. The experiment is implemented with scikit-learn pipelines to keep preprocessing within the training workflow and reduce data leakage.

## Research question
How do three commonly used classification algorithms compare on the same binary classification dataset under a consistent evaluation protocol?

## Dataset
The Wisconsin Diagnostic Breast Cancer dataset is loaded from scikit-learn. It contains 569 samples, 30 numeric features, and two target classes. See [scikit-learn documentation](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html).

## Methodology
- Train/test split: 80% training and 20% testing.
- Split strategy: stratified sampling.
- Random seed: 42.
- Models: Logistic Regression, Random Forest, and RBF-kernel SVM.
- Scaling: StandardScaler is included in the Logistic Regression and SVM pipelines. Random Forest is trained without scaling.
- Metrics: accuracy, precision, recall, F1-score, and ROC-AUC.

## Results
Run `python -m src.train` to generate the experiment outputs. Insert the observed values from `results/model_comparison.csv` here after running the experiment. Do not report estimated or invented results.

## Discussion
Compare the models using the generated metrics and confusion matrices. Consider false negatives and false positives separately, and explain why accuracy alone may not be sufficient for an imbalanced or high-impact classification task.

## Limitations
The study uses one dataset and one hold-out split. It does not establish clinical validity, causation, or generalisation to other populations. Further work should include repeated cross-validation, uncertainty estimates, external validation, and fairness analysis.

## Conclusion
Complete this section after running the experiment and reviewing the actual output files.

## Reproducibility
The random seed and package dependencies are documented in the repository. The training script creates all reported outputs from the dataset bundled with scikit-learn.
