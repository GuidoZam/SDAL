def bellman_ford(graph, source):
  dist = {node: float('inf') for node in graph}
  dist[source] = 0
  for _ in range(len(graph) - 1):
    for u in graph:
      for v, weight in graph[u].items():
        if dist[u] + weight < dist[v]:
          dist[v] = dist[u] + weight
  for u in graph:
    for v, weight in graph[u].items():
      if dist[u] + weight < dist[v]:
        raise ValueError("Graph contains a negative-weight cycle")
  return dist

graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}
start = 'A'
distances = bellman_ford(graph, start)
print(distances)