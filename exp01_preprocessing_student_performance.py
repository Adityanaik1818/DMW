Aim

To clean the Student Performance Dataset by handling missing values, removing duplicate records, converting text into numbers, and scaling numerical data.

Theory

Data preprocessing is the process of cleaning and preparing raw data before using it for data analysis or machine learning. Real-world data may contain missing values, duplicate records, incorrect values, or data in different formats. These problems can affect the accuracy of the results.

In this program, we perform the following steps:

1. **Load Dataset:** Read the Student Performance Dataset using Pandas.
2. **Check Missing Values:** Find empty values in the dataset.
3. **Check Duplicates:** Find repeated records.
4. **Handle Missing Values:** Replace missing numerical values with the mean and categorical values with the mode.
5. **Remove Duplicates:** Delete repeated records.
6. **Label Encoding:** Convert text values into numerical values.
7. **Normalization:** Convert numerical values into a range of 0 to 1.
8. **Standardization:** Scale numerical values with a mean of 0 and standard deviation of 1.
9. **Final Check:** Display the cleaned dataset and check for remaining missing values.

Algorithm

1. Start.
2. Import the required libraries.
3. Load the Student Performance Dataset.
4. Display the first five records.
5. Check missing values and duplicate records.
6. Separate numerical and categorical columns.
7. Replace missing values using mean and mode.
8. Remove duplicate records.
9. Apply Label Encoding to categorical columns.
10. Apply Min-Max Normalization to numerical columns.
11. Apply Standardization to numerical columns.
12. Display the final dataset information.
13. Check remaining missing values.
14. Stop.

 Program:

# Question 1: Data Pre-processing on Student Performance Dataset
# Install libraries if needed: pip install pandas numpy scikit-learn

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, MinMaxScaler, StandardScaler

# Step 1: Load the real Student Performance dataset
# (Auto-detects ',' for Kaggle StudentsPerformance.csv or ';' for UCI student-mat.csv)
df = pd.read_csv("/content/sample_data/StudentsPerformance.csv", sep=None, engine="python")

print("Original Dataset Shape:", df.shape)
print(df.head())

# Step 2: Check missing values and duplicate rows
print("\nMissing Values Before Cleaning:\n", df.isnull().sum())
print("Duplicate Rows Before Cleaning:", df.duplicated().sum())

# Step 3: Separate numerical and categorical columns
num_cols = df.select_dtypes(include=[np.number]).columns
cat_cols = df.select_dtypes(include=["object", "category"]).columns

# Step 4: Handle missing values (Mean for numerical, Mode for categorical)
for col in num_cols:
    df[col] = df[col].fillna(df[col].mean())

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Step 5: Remove duplicate records
df = df.drop_duplicates().reset_index(drop=True)
print("\nShape After Removing Duplicates:", df.shape)

# Step 6: Encode categorical features using Label Encoding
le = LabelEncoder()
for col in cat_cols:
    df[f"{col}_encoded"] = le.fit_transform(df[col])

print("\nDataset After Label Encoding (First 5 Rows):")
print(df.head())

# Step 7: Min-Max Normalization (scales numerical columns to [0, 1])
minmax = MinMaxScaler()
df_normalized = df.copy()
df_normalized[num_cols] = minmax.fit_transform(df[num_cols])
print("\nNormalized Numerical Features (First 5 Rows):")
print(df_normalized[num_cols].head())

# Step 8: Standardization (Z-score scaling: mean = 0, std = 1)
scaler = StandardScaler()
df_standardized = df.copy()
df_standardized[num_cols] = scaler.fit_transform(df[num_cols])
print("\nStandardized Numerical Features (First 5 Rows):")
print(df_standardized[num_cols].head())

# Step 9: Final verification
print("\nFinal Dataset Info:")
print(df.info())
print("\nRemaining Missing Values:", int(df.isnull().sum().sum())) plese write  aim and theory and alsorithm and conclusion of this program



Conclusion

In this practical, we successfully cleaned the Student Performance Dataset. We handled missing values, removed duplicate records, converted text into numbers, and applied normalization and standardization. Thus, the dataset is ready for further analysis and machine learning.
