## **Aim**

To apply K-Means Clustering on the Mall Customer Segmentation Dataset and visualize different customer groups using Matplotlib and Seaborn.

## **Theory – K-Means Clustering**

K-Means is an unsupervised machine learning algorithm used to divide data into different groups called clusters. It groups similar data points together.

In this program, the Mall Customer Dataset is used to group customers based on their annual income and spending score.

The following steps are performed:

1. **Load Dataset:** Load the Mall Customers Dataset using Pandas.
2. **Select Features:** Select Annual Income and Spending Score columns.
3. **Standardization:** Scale the data using `StandardScaler()`.
4. **Elbow Method:** Find the suitable number of clusters by checking different K values.
5. **Apply K-Means:** Divide customers into 5 clusters using K-Means.
6. **Centroids:** Find the center points of each cluster.
7. **Inertia:** Measure how close customers are to their cluster centers.
8. **Silhouette Score:** Check how well customers are divided into clusters.
9. **Visualization:** Display the customer groups using Matplotlib and Seaborn.

K-Means helps us understand customer groups based on their income and spending habits. This information can help shopping malls understand customer behaviour.

Algorithm

1. Start.
2. Import the required libraries.
3. Load the Mall Customers Dataset.
4. Display the dataset shape and first five records.
5. Select Annual Income and Spending Score columns.
6. Standardize the selected data.
7. Apply the Elbow Method for K values from 1 to 10.
8. Display the Elbow graph.
9. Apply K-Means with K = 5.
10. Calculate inertia and Silhouette Score.
11. Display the number of customers in each cluster.
12. Plot customer clusters using Matplotlib.
13. Plot customer clusters using Seaborn.
14. Stop.

Program:
# Question 6: K-Means Clustering and Visualization on Mall Customer Segmentation Dataset
# Install libraries if needed: pip install pandas scikit-learn matplotlib seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Step 1: Load the real Mall_Customers.csv dataset
df = pd.read_csv("Mall_Customers.csv")
print("Mall Customers Dataset Shape:", df.shape)
print(df.head())

# Step 2: Select Annual Income and Spending Score columns
X = df[["Annual Income (k$)", "Spending Score (1-100)"]]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 3: Elbow Method to find optimal K
wcss = []
for k in range(1, 11):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_scaled)
    wcss.append(km.inertia_)

plt.figure(figsize=(7, 4))
plt.plot(range(1, 11), wcss, marker="o", linestyle="--")
plt.title("Elbow Method - Mall Customer Segmentation")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("WCSS (Inertia)")
plt.xticks(range(1, 11))
plt.grid(True)
plt.show()

# Step 4: Apply K-Means clustering with K = 5
kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
df["Cluster"] = kmeans.fit_predict(X_scaled)
centroids = scaler.inverse_transform(kmeans.cluster_centers_)

print("\nInertia (K=5):", round(kmeans.inertia_, 3))
print("Silhouette Score (K=5):", round(silhouette_score(X_scaled, df["Cluster"]), 3))
print("\nCustomer Count per Cluster:\n", df["Cluster"].value_counts().sort_index())

# Step 5: Visualize using Matplotlib
plt.figure(figsize=(8, 5))
plt.scatter(df["Annual Income (k$)"], df["Spending Score (1-100)"],
            c=df["Cluster"], cmap="tab10", s=55)
plt.scatter(centroids[:, 0], centroids[:, 1], c="black", marker="X", s=220, label="Centroids")
plt.title("Mall Customer Segments (Matplotlib)")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.legend()
plt.grid(True)
plt.show()

# Step 6: Visualize using Seaborn
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df, x="Annual Income (k$)", y="Spending Score (1-100)",
    hue="Cluster", palette="viridis", s=70
)
plt.scatter(centroids[:, 0], centroids[:, 1], c="red", marker="X", s=220, label="Centroids")
plt.title("Mall Customer Segments (Seaborn)")
plt.legend()
plt.show()


Conclusion:

In this practical, we successfully applied K-Means Clustering to the Mall Customer Dataset. We divided customers into 5 groups based on their annual income and spending score. We also used the Elbow Method and Silhouette Score and displayed the clusters using Matplotlib and Seaborn.
