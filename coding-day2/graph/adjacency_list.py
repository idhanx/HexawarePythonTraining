vertices = ["A", "B", "C", "D"]
edges = [("A", "B"), ("A", "C"),
         ("B", "D"), ("C", "D")]

graph = {v: [] for v in vertices}
for u, v in edges:
    graph[u].append(v)
    graph[v].append(u)

for node, neighbors in graph.items():
    print(node, ":", neighbors)
