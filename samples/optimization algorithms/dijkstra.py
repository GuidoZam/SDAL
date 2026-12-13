def dijkstra(graph, source):
  dist = {node: float('inf') for node in graph}
  dist[source] = 0
  visited = set()
  while len(visited) < len(graph):
    u = min((node for node in graph if node not in visited), key=lambda node: dist[node])
    visited.add(u)
    for v, weight in graph[u].items():
      if dist[u] + weight < dist[v]:
        dist[v] = dist[u] + weight
  return dist

graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}
start = 'A'
distances = dijkstra(graph, start)
print(distances)