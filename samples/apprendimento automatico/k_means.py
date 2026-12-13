import numpy as np

def initialize_centroids(data, k):
  indexes = np.random.choice(data.shape[0], k, replace=False)
  return data[indexes]

def assign_clusters(data, centroids):
  distances = np.sqrt(((data - centroids[:, np.newaxis])**2).sum(axis=2))
  return np.argmin(distances, axis=0)

def update_centroids(data, clusters, k):
  centroids = np.zeros((k, data.shape[1]))
  for i in range(k):
      centroids[i] = data[clusters == i].mean(axis=0)
  return centroids

def k_means(data, k, max_iterations=100):
  centroids = initialize_centroids(data, k)
  for _ in range(max_iterations):
      clusters = assign_clusters(data, centroids)
      new_centroids = update_centroids(data, clusters, k)
      if np.all(centroids == new_centroids):
          break
      centroids = new_centroids
  return clusters, centroids

np.random.seed(42)  # Imposta il seed per la riproducibilità
data = np.random.rand(100, 2)  # 100 punti dati bidimensionali casuali
k = 3  # Numero di cluster

clusters, centroids = k_means(data, k)
print("Clusters:", clusters)
print("Centroids:", centroids)
