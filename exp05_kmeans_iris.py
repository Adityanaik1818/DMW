Aim

To apply K-Means Clustering on the Iris Dataset and show the clusters using Matplotlib and Seaborn.

Theory – K-Means Clustering

K-Means is an unsupervised machine learning algorithm used to divide data into different groups called clusters. It groups similar data together.

In this program, the Iris Dataset containing 150 flower samples is used. The dataset contains different flower measurements like sepal length, sepal width, petal length, and petal width.

The following steps are performed:

1. **Load Dataset:** Load the Iris Dataset using `load_iris()`.
2. **Standardization:** Scale the data using `StandardScaler()`.
3. **Elbow Method:** Find a suitable number of clusters by checking different K values.
4. **Apply K-Means:** Divide the data into 3 clusters using K-Means.
5. **Centroids:** Find the center points of each cluster.
6. **Inertia:** Measure how close the data points are to their cluster centers.
7. **Silhouette Score:** Check how well the data is divided into clusters.
8. **Visualization:** Display the clusters using Matplotlib and Seaborn.

K-Means helps us understand and group similar data points. Matplotlib and Seaborn are used to display the results in graphical form.

Algorithm

1. Start.
2. Import the required libraries.
3. Load the Iris Dataset.
4. Convert the dataset into a DataFrame.
5. Display the first five records.
6. Standardize the data using `StandardScaler()`.
7. Apply the Elbow Method for K values from 1 to 10.
8. Display the Elbow graph.
9. Apply K-Means with K = 3.
10. Calculate inertia and Silhouette Score.
11. Display the number of records in each cluster.
12. Plot clusters using Matplotlib.
13. Plot clusters using Seaborn.
14. Stop.

Program:

# Question 5: K-Means Clustering and Visualization on Iris Dataset
# Install libraries if needed: pip install pandas scikit-learn matplotlib seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Step 1: Load the official UCI Iris dataset (150 real samples)
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)

# Note: If your examiner gives you a local Iris.csv file instead, replace the 2 lines above with:
# df = pd.read_csv("Iris.csv").drop(columns=["Id", "Species"], errors="ignore")

print("Iris Dataset (First 5 Rows):")
print(df.head())

# Step 2: Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df)

# Step 3: Elbow Method to find optimal K
inertia_values = []
for k in range(1, 11):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_scaled)
    inertia_values.append(km.inertia_)

plt.figure(figsize=(7, 4))
plt.plot(range(1, 11), inertia_values, marker="o", linestyle="--")
plt.title("Elbow Method - Iris Dataset")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia (WCSS)")
plt.xticks(range(1, 11))
plt.grid(True)
plt.show()

# Step 4: Apply K-Means clustering with K = 3
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["Cluster"] = kmeans.fit_predict(X_scaled)
centroids = scaler.inverse_transform(kmeans.cluster_centers_)

print("\nInertia (K=3):", round(kmeans.inertia_, 3))
print("Silhouette Score (K=3):", round(silhouette_score(X_scaled, df["Cluster"]), 3))
print("\nCluster Counts:\n", df["Cluster"].value_counts().sort_index())

# Step 5: Visualize using Matplotlib (Petal Length vs Petal Width)
plt.figure(figsize=(8, 5))
plt.scatter(df.iloc[:, 2], df.iloc[:, 3], c=df["Cluster"], cmap="viridis", s=50, alpha=0.85)
plt.scatter(centroids[:, 2], centroids[:, 3], c="red", marker="X", s=200, label="Centroids")
plt.title("K-Means Clustering on Iris Dataset (Matplotlib)")
plt.xlabel(df.columns[2])
plt.ylabel(df.columns[3])
plt.legend()
plt.grid(True)
plt.show()

# Step 6: Visualize using Seaborn (Sepal Length vs Sepal Width)
plt.figure(figsize=(8, 5))
sns.scatterplot(x=df.iloc[:, 0], y=df.iloc[:, 1], hue=df["Cluster"], palette="viridis", s=70)
plt.scatter(centroids[:, 0], centroids[:, 1], c="red", marker="X", s=200, label="Centroids")
plt.title("K-Means Clustering on Iris Dataset (Seaborn)")
plt.xlabel(df.columns[0])
plt.ylabel(df.columns[1])
plt.legend()
plt.show()

Conclusion:

In this practical, we successfully applied K-Means Clustering to the Iris Dataset. We divided the data into 3 clusters and displayed them using Matplotlib and Seaborn. We also used the Elbow Method and Silhouette Score to check the clustering results.
