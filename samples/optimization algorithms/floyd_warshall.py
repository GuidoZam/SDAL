def floyd_warshall(graph):
  dist = {u: {v: float('inf') for v in graph} for u in graph}
  for u in graph:
    dist[u][u] = 0
    for v, weight in graph[u].items():
      dist[u][v] = weight
  for k in graph:
    for i in graph:
      for j in graph:
        if dist[i][k] + dist[k][j] < dist[i][j]:
          dist[i][j] = dist[i][k] + dist[k][j]
  return dist

graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}
distances = floyd_warshall(graph)
print(distances)