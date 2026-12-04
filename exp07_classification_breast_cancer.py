Aim

To compare the accuracy of Decision Tree, Naive Bayes, and Logistic Regression classification algorithms using a Confusion Matrix and ROC Curve.

Theory – Classification, Confusion Matrix and ROC Curve

Classification is a type of supervised machine learning used to divide data into different categories or classes. It learns from existing data and predicts the class of new data.

In this program, the Breast Cancer Wisconsin Dataset is used to classify tumors into two categories: Malignant and Benign.

The following concepts are used:

1. **Decision Tree:** A classification algorithm that makes decisions using a tree-like structure.
2. **Naive Bayes:** A classification algorithm based on probability. It predicts the class using given features.
3. **Logistic Regression:** A classification algorithm used to predict the probability of a class.
4. **Confusion Matrix:** A table used to compare actual results with predicted results.
5. **Accuracy:** It shows how many predictions are correct out of total predictions.
6. **ROC Curve:** A graph used to check the performance of a classification model.
7. **AUC Score:** It measures how well a model can separate different classes. A higher AUC score indicates better classification performance.

In this program, the dataset is divided into 70% training data and 30% testing data. Then, three classification algorithms are trained and tested.

The Confusion Matrix is displayed using Seaborn, and the ROC Curve is plotted using Matplotlib to compare the performance of all three models.

Algorithm:

1. Start.
2. Import the required libraries.
3. Load the Breast Cancer Wisconsin Dataset.
4. Separate input features (X) and output labels (y).
5. Divide the dataset into 70% training data and 30% testing data.
6. Initialize Decision Tree, Naive Bayes, and Logistic Regression models.
7. Train each model using the training data.
8. Predict the results using testing data.
9. Calculate accuracy and AUC score.
10. Generate the Confusion Matrix for each model.
11. Display the Confusion Matrices using Seaborn.
12. Plot the ROC Curve to compare all three models.
13. Display the classification results.
14. Stop.

Program:
# Question 7: Compare Classification Accuracy using Confusion Matrix and ROC Curve
# Dataset: Breast Cancer Wisconsin (Diagnostic) - Official UCI dataset built into scikit-learn
# Install libraries if needed: pip install scikit-learn matplotlib seaborn

import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    classification_report,
    roc_curve,
    roc_auc_score
)

# Step 1: Load the official UCI Breast Cancer Wisconsin dataset
data = load_breast_cancer()
X, y = data.data, data.target

# Step 2: Stratified train-test split (70% training, 30% testing)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

# Step 3: Initialize classification models
models = {
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Naive Bayes": GaussianNB(),
    "Logistic Regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42))
}

# Step 4: Train, evaluate, and plot Confusion Matrices
roc_data = {}
fig, axes = plt.subplots(1, len(models), figsize=(15, 4))

for idx, (name, model) in enumerate(models.items()):
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    cm = confusion_matrix(y_test, y_pred)
    acc = accuracy_score(y_test, y_pred)
    fpr, tpr, _ = roc_curve(y_test, y_prob)
    auc_score = roc_auc_score(y_test, y_prob)
    roc_data[name] = (fpr, tpr, auc_score)

    print(f"\n=== {name} ===")
    print(f"Accuracy: {acc:.4f} | ROC-AUC: {auc_score:.4f}")
    print("Confusion Matrix:\n", cm)
    print(classification_report(y_test, y_pred, target_names=data.target_names))

    sns.heatmap(
        cm, annot=True, fmt="d", cmap="Blues", ax=axes[idx],
        xticklabels=data.target_names, yticklabels=data.target_names
    )
    axes[idx].set_title(f"{name}\nAccuracy: {acc:.3f}")
    axes[idx].set_xlabel("Predicted")
    axes[idx].set_ylabel("Actual")

plt.tight_layout()
plt.show()

# Step 5: Plot combined ROC Curve comparison
plt.figure(figsize=(8, 6))
for name, (fpr, tpr, auc_score) in roc_data.items():
    plt.plot(fpr, tpr, linewidth=2, label=f"{name} (AUC = {auc_score:.3f})")

plt.plot([0, 1], [0, 1], "k--", label="Random Classifier (AUC = 0.500)")
plt.title("ROC Curve Comparison - Breast Cancer Wisconsin Dataset")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.legend(loc="lower right")
plt.grid(True)
plt.show()

Conclusion:

In this practical, we successfully compared three classification algorithms: Decision Tree, Naive Bayes, and Logistic Regression. We used the Confusion Matrix, Accuracy, ROC Curve, and AUC Score to check their performance. The graphs helped us understand and compare the classification results of all three models.
