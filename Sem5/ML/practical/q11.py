#kmeans clustering
import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Step 1: Create dataset
X = np.array([[1, 2],[1.5, 1.8],[5, 8],[8, 8],[1, 0.6],[9, 11],[8, 2],[10, 2],[9, 3]])

# Step 2: Apply K-Means clustering
kmeans = KMeans(
    n_clusters=3,
    random_state=0,
    n_init='auto'
)

# Step 3: Train the model
kmeans.fit(X)

# Step 4: Get cluster labels
labels = kmeans.labels_

# Step 5: Get cluster centroids
centroids = kmeans.cluster_centers_

# Step 6: Print results
print("Cluster Labels for each data point:\n", labels)

print("Cluster Centroids:\n", centroids)

# Step 7: Plot the clusters
plt.scatter(
    X[:, 0], X[:, 1],
    c=labels,
    cmap='viridis',
    marker='o',
    label='Data Points'
)

# Plot centroids
plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    s=100,
    c='red',
    marker='x',
    label='Centroids'
)

plt.title('K-Means Clustering')
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.legend()
plt.grid(True)
plt.show()
