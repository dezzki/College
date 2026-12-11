#hierarchical_clustering
# Step 1: Import libraries
import matplotlib.pyplot as plt
import pandas as pd

from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import silhouette_score

from scipy.cluster.hierarchy import dendrogram, linkage

# Step 2: Load the Iris dataset
iris = load_iris()

X = iris.data

# Step 3: Create a DataFrame
df = pd.DataFrame(X, columns=iris.feature_names)
print("Original Dataset:")
print(df.head())

# Step 4: Standardize the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 5: Create a dendrogram
linked = linkage(X_scaled, method='ward')

plt.figure(figsize=(12, 6))
dendrogram(linked)
plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Data Points")
plt.ylabel("Distance")
plt.show()

# Step 6: Apply Agglomerative Clustering
model = AgglomerativeClustering(
    n_clusters=3,
    metric='euclidean',
    linkage='ward'
)

labels = model.fit_predict(X_scaled)

# Step 7: Display cluster assignments
df['Cluster'] = labels

print("\nCluster Assignments:")
print(df[['Cluster']].head(10))

# Step 8: Calculate Silhouette Score
score = silhouette_score(X_scaled, labels)
print("\nSilhouette Score:", score)

# Step 9: Visualize the clusters
plt.figure(figsize=(8, 5))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels,
    cmap='viridis'
)

plt.title("Agglomerative Hierarchical Clustering")
plt.xlabel("Sepal Length (Scaled)")
plt.ylabel("Sepal Width (Scaled)")
plt.show()
