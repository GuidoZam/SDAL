class Node:
  def __init__(self, value):
    self.value = value

class Graph:
  def __init__(self, source):
    self.graph = {}
    self.originalList = source.copy()
    self.adjacencyMatrix = [[0] * len(source) for _ in range(len(source))]

  def add_edge(self, nodeA, nodeB):
    indexA = self.originalList.index(nodeA)
    indexB = self.originalList.index(nodeB)

    self.adjacencyMatrix[indexA][indexB] = 1
    self.adjacencyMatrix[indexB][indexA] = 1

  def display_adjacency_matrix(self):
    for row in self.adjacencyMatrix:
      print(row)

nodeA = Node("A")
nodeB = Node("B")
nodeC = Node("C")
nodeD = Node("D")
nodeE = Node("E")

source: list[Node] = [nodeA, nodeB, nodeC, nodeD, nodeE]

graph = Graph(source)
graph.add_edge(nodeA, nodeB)
graph.add_edge(nodeA, nodeC)
graph.add_edge(nodeB, nodeD)
graph.add_edge(nodeC, nodeE)

graph.display_adjacency_matrix()
