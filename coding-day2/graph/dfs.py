graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B"],
    "F": ["C"],
}


def dfs(node, visited, order):
    visited.add(node)
    order.append(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, visited, order)


if __name__ == "__main__":
    visited = set()
    order = []
    dfs("A", visited, order)
    print(order)
