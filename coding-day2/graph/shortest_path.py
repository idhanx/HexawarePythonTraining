from collections import deque

courses = {"PY": ["DSA", "SQL"], "DSA": ["API"],
           "SQL": ["API"], "API": ["APP"], "APP": []}


def shortest_path(start, target):
    parent = {start: None}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        if u == target:
            path = []
            while u is not None:
                path.append(u)
                u = parent[u]
            return path[::-1]
        for v in courses[u]:
            if v not in parent:
                parent[v] = u
                queue.append(v)
    return []


if __name__ == "__main__":
    print(shortest_path("PY", "APP"))
