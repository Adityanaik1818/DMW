Aim

To perform data preprocessing on the Employee Dataset by handling missing values, removing duplicate records, converting categorical data into numbers, and applying normalization and standardization.

Theory

Data preprocessing is the process of cleaning and preparing raw data before using it for data analysis or machine learning. Real-world data may contain missing values, duplicate records, incorrect values, or data in different formats. These problems can affect the accuracy of the results.

Data preprocessing helps to improve data quality, remove errors, and convert data into a suitable format. It makes the dataset easier to understand and useful for further analysis.

In this program, we perform the following steps:

1. **Load Dataset:** Read the Employee Dataset using Pandas.
2. **Check Missing Values: Find empty values in the dataset.
3. **Check Duplicates: Find repeated records.
4. **Handle Missing Values: Replace missing numerical values with the median and categorical values with the mode.
5. **Remove Duplicates: Delete repeated records.
6. **Label Encoding: Convert text values into numerical values.
7. **Normalization: Convert numerical values into a range between 0 and 1.
8. **Standardization: Scale numerical values so that their mean is 0 and standard deviation is 1.
9. **Final Check:Check the remaining missing values in the dataset.

Algorithm

1. Start.
2. Import the required libraries.
3. Load the Employee Dataset.
4. Display the first five records.
5. Check missing values and duplicate records.
6. Separate numerical and categorical columns.
7. Replace missing numerical values with the median.
8. Replace missing categorical values with the mode.
9. Remove duplicate records.
10. Apply Label Encoding to categorical columns.
11. Apply Min-Max Normalization to numerical columns.
12. Apply Standardization to numerical columns.
13. Display the normalized and standardized data.
14. Check the remaining missing values.
15. Stop.

Program :

# Question 2: Data Pre-processing on Employee Dataset
# Install libraries if needed: pip install pandas numpy scikit-learn

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, MinMaxScaler, StandardScaler

# Step 1: Load the real Employee dataset
df = pd.read_csv("Employee.csv")

print("Original Employee Dataset Shape:", df.shape)
print(df.head())

# Step 2: Check missing values and duplicates
print("\nMissing Values Before Cleaning:\n", df.isnull().sum())
print("Duplicate Rows Before Cleaning:", df.duplicated().sum())

# Step 3: Identify numerical and categorical columns
num_cols = df.select_dtypes(include=[np.number]).columns
cat_cols = df.select_dtypes(include=["object", "category"]).columns

# Step 4: Impute missing values (Median for numerical, Mode for categorical)
for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Step 5: Remove duplicate rows
df = df.drop_duplicates().reset_index(drop=True)
print("\nShape After Removing Duplicates:", df.shape)

# Step 6: Encode categorical attributes
le = LabelEncoder()
for col in cat_cols:
    df[f"{col}_Encoded"] = le.fit_transform(df[col])

print("\nDataset After Label Encoding (First 5 Rows):")
print(df.head())

# Step 7: Min-Max Normalization
minmax = MinMaxScaler()
df_normalized = df.copy()
df_normalized[num_cols] = minmax.fit_transform(df[num_cols])
print("\nAfter Min-Max Normalization (First 5 Rows):")
print(df_normalized[num_cols].head())

# Step 8: Standardization (Z-score)
scaler = StandardScaler()
df_standardized = df.copy()
df_standardized[num_cols] = scaler.fit_transform(df[num_cols])
print("\nAfter Standardization (First 5 Rows):")
print(df_standardized[num_cols].head())

# Step 9: Final verification
print("\nRemaining Missing Values:", int(df.isnull().sum().sum()))

Conclusion:

In this practical, we successfully performed data preprocessing on the Employee Dataset. We handled missing values using median and mode, removed duplicate records, converted categorical data into numbers, and applied normalization and standardization. Thus, the dataset was cleaned and prepared for further analysis and machine learning.
