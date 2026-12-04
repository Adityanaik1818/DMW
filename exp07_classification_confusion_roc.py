1. AIM
To compare the performance of Decision Tree and Naive Bayes classification models using a Confusion Matrix and ROC Curve.
2. THEORY
A Confusion Matrix and ROC Curve are used to evaluate the performance of classification algorithms.

A) Confusion Matrix

A Confusion Matrix is a table that compares actual values with predicted values.
	Predicted Positive	Predicted Negative
Actual Positive	TP	FN
Actual Negative	FP	TN

Terms:
- TP (True Positive): Correctly predicted positive.
- TN (True Negative): Correctly predicted negative.
- FP (False Positive): Incorrectly predicted positive.
- FN (False Negative): Incorrectly predicted negative.
Important evaluation metrics:

1. Accuracy:
\[
\frac{TP+TN}{TP+TN+FP+FN}
\]

2. Precision:
\[
\frac{TP}{TP+FP}
\]

3. Recall:
\[
\frac{TP}{TP+FN}
\]

4. Specificity:
\[
\frac{TN}{TN+FP}
\]

5. F1-Score:
\[
2\times\frac{Precision\times Recall}{Precision+Recall}
\]

B) ROC Curve

ROC stands for Receiver Operating Characteristic.

It is a graph used to evaluate the performance of a classification model.
- X-axis: False Positive Rate (FPR).
- Y-axis: True Positive Rate (TPR).
AUC: Area Under the Curve. A higher AUC generally indicates better classification performance.
          
3. ALGORITHM
1. Start.
2. Import required Python libraries.
3. Load the Breast Cancer dataset.
4. Separate input features and target labels.
5. Divide the dataset into training and testing sets.
6. Create Decision Tree and Naive Bayes models.
7. Train both models using training data.
8. Predict the class labels for testing data.
9. Generate prediction probabilities.
10. Calculate the Confusion Matrix.
11. Calculate Accuracy and AUC.
12. Plot the Confusion Matrix using Seaborn.
13. Plot ROC curves using Matplotlib.
14. Compare the performance of both models.
15. Stop.

  # Step 1: Import libraries
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB

from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    classification_report,
    roc_curve,
    roc_auc_score
)

# Step 2: Load dataset
data = load_breast_cancer()

X = data.data
y = data.target

# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# Step 4: Create classification models
models = {
    "Decision Tree": DecisionTreeClassifier(
        random_state=42
    ),

    "Naive Bayes": GaussianNB()
}

# Step 5: Train and evaluate models
plt.figure(figsize=(8, 6))

for name, model in models.items():

    # Train model
    model.fit(X_train, y_train)

    # Predict class labels
    y_pred = model.predict(X_test)

    # Predict probabilities
    y_prob = model.predict_proba(X_test)[:, 1]

    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)

    # Accuracy
    accuracy = accuracy_score(y_test, y_pred)

    # ROC and AUC
    fpr, tpr, thresholds = roc_curve(
        y_test,
        y_prob
    )

    auc = roc_auc_score(y_test, y_prob)

    print("\nModel:", name)
    print("Confusion Matrix:\n", cm)
    print("Accuracy:", accuracy)
    print("AUC:", auc)

    print(
        "Classification Report:\n",
        classification_report(y_test, y_pred)
    )

    # Display confusion matrix
    plt.figure(figsize=(5, 4))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=data.target_names,
        yticklabels=data.target_names
    )

    plt.title(name + " - Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.show()

    # Plot ROC curve
    plt.plot(
        fpr,
        tpr,
        label=f"{name} (AUC={auc:.3f})"
    )

# Step 6: Compare ROC curves
plt.plot(
    [0, 1],
    [0, 1],
    "k--",
    label="Random Classifier"
)

plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")

plt.title("ROC Curve Comparison")
plt.legend()
plt.grid()
plt.show()

#pip install numpy pandas matplotlib seaborn scikit-learn

5. CONCLUSION
Successfully compared Decision Tree and Naive Bayes classification models using a Confusion Matrix and ROC Curve. Understood how accuracy, precision, recall, F1-score and AUC help evaluate classification performance.
