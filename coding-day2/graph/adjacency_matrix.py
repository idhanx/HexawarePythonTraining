nodes = ["A", "B", "C", "D"]
edges = [("A", "B"), ("A", "C"),
         ("B", "D"), ("C", "D")]
index = {node: i for i, node in enumerate(nodes)}
n = len(nodes)
matrix = [[0] * n for _ in range(n)]

for u, v in edges:
    i, j = index[u], index[v]
    matrix[i][j] = matrix[j][i] = 1

for row in matrix:
    print(row)
