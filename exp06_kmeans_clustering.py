1. AIM
To implement the K-Means clustering algorithm using Python and visualize the clustering results using Matplotlib and Seaborn.

2. THEORY
Clustering is an unsupervised machine learning technique used to group similar data points into clusters.

K-Means is a clustering algorithm that divides a dataset into K groups. Each group is represented by a centroid.

Working of K-Means:
1. Select the number of clusters K.
2. Initialize K centroids.
3. Calculate the distance between each data point and the centroids.
4. Assign each point to its nearest centroid.
5. Recalculate the centroids.
6. Repeat until the centroids become stable.
  
Applications:
- Customer segmentation.
- Image segmentation.
- Market analysis.
- Pattern recognition.
- Document clustering.
  
Elbow Method: It helps select the suitable number of clusters by observing the change in inertia.
  
3. ALGORITHM
1. Start.
2. Import NumPy, Pandas, Matplotlib, Seaborn and Scikit-learn.
3. Create a sample dataset using make_blobs().
4. Convert the dataset into a DataFrame.
5. Apply StandardScaler to scale the data.
6. Create a K-Means model with K = 4.
7. Fit the model to the dataset.
8. Assign cluster labels to the data points.
9. Display the cluster centres.
10. Visualize clusters using Matplotlib.
11. Visualize clusters using Seaborn.
12. Calculate inertia.
13. Apply the Elbow Method.
14. Display the graph.
15. Stop.

      # Step 1: Import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import make_blobs

# Step 2: Create sample dataset
X, y_true = make_blobs(
    n_samples=300,
    centers=4,
    cluster_std=1.0,
    random_state=42
)

df = pd.DataFrame(
    X,
    columns=["Feature1", "Feature2"]
)

print("Dataset:")
print(df.head())

# Step 3: Scale the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df)

# Step 4: Apply K-Means
kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

kmeans.fit(X_scaled)

# Step 5: Assign cluster labels
df["Cluster"] = kmeans.labels_

print("\nCluster Assignments:")
print(df.head())

# Step 6: Display cluster centres
print("\nCluster Centers:")
print(kmeans.cluster_centers_)

# Step 7: Visualize using Matplotlib
plt.figure(figsize=(8, 5))

plt.scatter(
    df["Feature1"],
    df["Feature2"],
    c=df["Cluster"],
    cmap="viridis",
    s=40
)

plt.title("K-Means Clustering - Matplotlib")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.show()

# Step 8: Visualize using Seaborn
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Feature1",
    y="Feature2",
    hue="Cluster",
    palette="viridis",
    s=60
)

plt.title("K-Means Clustering - Seaborn")
plt.show()

# Step 9: Display inertia
print("\nInertia:", kmeans.inertia_)

# Step 10: Elbow Method
inertia_values = []

for k in range(1, 10):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(X_scaled)
    inertia_values.append(model.inertia_)

plt.figure(figsize=(8, 5))

plt.plot(
    range(1, 10),
    inertia_values,
    marker="o"
)

plt.title("Elbow Method")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")
plt.xticks(range(1, 10))
plt.show()

#pip install numpy pandas matplotlib seaborn scikit-learn

5. CONCLUSION
Successfully implemented K-Means clustering using Python and Scikit-learn. Divided the dataset into four clusters and visualized the results using Matplotlib and Seaborn. Also used the Elbow Method to analyse the suitable number of clusters.
