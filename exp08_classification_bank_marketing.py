Aim

To compare the accuracy of Decision Tree, Naive Bayes, and Random Forest classification algorithms using a Confusion Matrix and ROC Curve on the Bank Marketing Dataset.

Theory – Classification, Confusion Matrix and ROC Curve

Classification is a type of supervised machine learning used to divide data into different categories. It learns from existing data and predicts the results for new data.

In this program, the Bank Marketing Dataset is used to predict whether a customer will subscribe to a bank term deposit or not.

The following concepts are used:

1. **Decision Tree:** A classification algorithm that makes decisions using a tree-like structure.
2. **Naive Bayes:** A classification algorithm that uses probability to predict the result.
3. **Random Forest:** A classification algorithm that uses multiple decision trees to improve prediction results.
4. **Confusion Matrix:** A table used to compare actual results with predicted results.
5. **Accuracy:** It shows how many predictions are correct out of the total predictions.
6. **ROC Curve:** A graph used to check the performance of a classification model.
7. **AUC Score:** It measures how well a model can separate two classes. A higher AUC score indicates better performance.

In this program, the Bank Marketing Dataset is loaded using Pandas. First, the input features and target column are separated. Categorical data is converted into numerical form using One-Hot Encoding.

Then, the dataset is divided into 70% training data and 30% testing data. Three classification algorithms are trained and tested.

Finally, Confusion Matrices are displayed using Seaborn, and ROC Curves are plotted using Matplotlib to compare the performance of all three models.

Algorithm

1. Start.
2. Import the required libraries.
3. Load the Bank Marketing Dataset.
4. Display the dataset shape and first five records.
5. Separate input features (X) and target column (y).
6. Convert categorical data into numerical form using One-Hot Encoding.
7. Divide the dataset into 70% training data and 30% testing data.
8. Initialize Decision Tree, Naive Bayes, and Random Forest models.
9. Train all three models using training data.
10. Predict the results using testing data.
11. Calculate accuracy and AUC score.
12. Generate the Confusion Matrix for each model.
13. Display the Confusion Matrices using Seaborn.
14. Plot ROC Curves to compare all three models.
15. Display the classification results.
16. Stop.

Program:
# Question 8: Compare Classification Accuracy using Confusion Matrix and ROC Curve
# Dataset: Bank Marketing Dataset (UCI/Kaggle - bank.csv)
# Install libraries if needed: pip install pandas scikit-learn matplotlib seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    classification_report,
    roc_curve,
    roc_auc_score
)

# Step 1: Load the real Bank Marketing dataset
# (Auto-detects ';' for UCI bank.csv or ',' for Kaggle bank.csv)
df = pd.read_csv("bank.csv", sep=None, engine="python")
print("Bank Marketing Dataset Shape:", df.shape)
print(df.head())

# Step 2: Separate target column ('y' in UCI version, 'deposit' in some Kaggle versions)
target_col = "y" if "y" in df.columns else "deposit"
y = df[target_col].str.strip().str.lower().map({"no": 0, "yes": 1})
X = df.drop(columns=[target_col])

# Step 3: One-hot encode categorical features
X_encoded = pd.get_dummies(X, drop_first=True)

# Step 4: Stratified train-test split (70% training, 30% testing)
X_train, X_test, y_train, y_test = train_test_split(
    X_encoded, y, test_size=0.30, random_state=42, stratify=y
)

# Step 5: Initialize classification models
models = {
    "Decision Tree": DecisionTreeClassifier(max_depth=8, random_state=42),
    "Naive Bayes": GaussianNB(),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42)
}

# Step 6: Train, evaluate, and plot Confusion Matrices
roc_data = {}
class_labels = ["No (0)", "Yes (1)"]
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
    print(classification_report(y_test, y_pred, target_names=class_labels))

    sns.heatmap(
        cm, annot=True, fmt="d", cmap="Blues", ax=axes[idx],
        xticklabels=class_labels, yticklabels=class_labels
    )
    axes[idx].set_title(f"{name}\nAccuracy: {acc:.3f}")
    axes[idx].set_xlabel("Predicted")
    axes[idx].set_ylabel("Actual")

plt.tight_layout()
plt.show()

# Step 7: Plot combined ROC Curves
plt.figure(figsize=(8, 6))
for name, (fpr, tpr, auc_score) in roc_data.items():
    plt.plot(fpr, tpr, linewidth=2, label=f"{name} (AUC = {auc_score:.3f})")

plt.plot([0, 1], [0, 1], "k--", label="Random Classifier (AUC = 0.500)")
plt.title("ROC Curve Comparison - Bank Marketing Dataset")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.legend(loc="lower right")
plt.grid(True)
plt.show()
  
Conclusion:

In this practical, we successfully compared three classification algorithms: Decision Tree, Naive Bayes, and Random Forest using the Bank Marketing Dataset. We used the Confusion Matrix, Accuracy, ROC Curve, and AUC Score to check their performance. The graphs helped us understand and compare the results of all three models.
