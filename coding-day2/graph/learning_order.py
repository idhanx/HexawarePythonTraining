def learning_order(graph):
    state = {v: 0 for v in graph}
    order = []

    def dfs(u):
        if state[u] == 1:
            return False
        if state[u] == 2:
            return True
        state[u] = 1
        for v in graph[u]:
            if not dfs(v):
                return False
        state[u] = 2
        order.append(u)
        return True

    for u in graph:
        if not dfs(u):
            return "Circular prerequisite"
    return order[::-1]


if __name__ == "__main__":
    g = {"PY": ["DSA", "SQL"], "DSA": ["API"],
         "SQL": ["API"], "API": ["APP"], "APP": []}
    print(learning_order(g))
    g["APP"].append("PY")
    print(learning_order(g))
