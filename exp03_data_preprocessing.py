Experiment No. 3: Implement Data Preprocessing Techniques Using Python
1. AIM

To implement data preprocessing techniques using Python, including handling missing values, removing duplicate records, encoding categorical data, normalization and standardization.

2. THEORY
Data preprocessing is the process of cleaning and preparing raw data before applying data mining or machine learning algorithms.

Raw data may contain missing values, duplicate records and incorrect formats. Data preprocessing improves data quality.

Important techniques:
1. Missing Value Handling: Replacing empty values using mean or mode.
2. Duplicate Removal: Removing repeated records.
3. Label Encoding: Converting categorical values into numerical values.
4. Normalization: Scaling values between 0 and 1.
5. Standardization: Scaling data to have approximately zero mean and unit variance.

3. ALGORITHM
1. Start.
2. Import Pandas, NumPy and Scikit-learn libraries.
3. Create a sample dataset.
4. Display the original dataset.
5. Check missing values using isnull().
6. Replace missing numerical values using mean.
7. Replace missing categorical values using mode.
8. Remove duplicate records using drop_duplicates().
9. Convert categorical values into numbers using Label Encoding.
10. Apply Min-Max Normalization.
11. Apply Standardization using StandardScaler.
12. Display the final processed dataset.
13. Stop.

 # Step 1: Import libraries
import pandas as pd
import numpy as np

from sklearn.preprocessing import (
    LabelEncoder,
    MinMaxScaler,
    StandardScaler
)

# Step 2: Create sample dataset
data = {
    'Age': [22, 25, np.nan, 28, 30, 25, 35],
    'Department': ['IT', 'HR', 'IT', 'Sales',
                   'HR', 'HR', None],
    'Salary': [30000, 35000, 40000, np.nan,
               50000, 35000, 60000],
    'Gender': ['Male', 'Female', 'Male', 'Female',
               'Male', 'Female', 'Female']
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Step 3: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 4: Handle numerical missing values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Salary'] = df['Salary'].fillna(
    df['Salary'].mean()
)

# Step 5: Handle categorical missing values
df['Department'] = df['Department'].fillna(
    df['Department'].mode()[0]
)

print("\nAfter Handling Missing Values:")
print(df)

# Step 6: Remove duplicate records
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# Step 7: Label Encoding
le = LabelEncoder()

df['Department_Encoded'] = le.fit_transform(
    df['Department']
)

df['Gender_Encoded'] = le.fit_transform(
    df['Gender']
)

print("\nAfter Label Encoding:")
print(df)

# Step 8: Normalization
minmax = MinMaxScaler()

df[['Age_Normalized', 'Salary_Normalized']] = (
    minmax.fit_transform(df[['Age', 'Salary']])
)

print("\nAfter Normalization:")
print(df)

# Step 9: Standardization
scaler = StandardScaler()

df[['Age_Standardized', 'Salary_Standardized']] = (
    scaler.fit_transform(df[['Age', 'Salary']])
)

print("\nFinal Preprocessed Dataset:")
print(df)

# Step 10: Display dataset information
print("\nDataset Information:")
df.info()

print("\nRemaining Missing Values:")
print(df.isnull().sum()) 

5. CONCLUSION
Successfully implemented data preprocessing techniques using Python. Handled missing values, removed duplicate records, encoded categorical data and applied normalization and standardization. Learned how preprocessing improves data quality.
