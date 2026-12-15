from collections import deque
from time import perf_counter
from statistics import median


def measure(kind):
    times = []
    for _ in range(5):
        q = kind(range(10000))
        if kind is list:
            remove = lambda: q.pop(0)
        else:
            remove = lambda: q.popleft()
        start = perf_counter()
        while q:
            remove()
        times.append(perf_counter() - start)
    return median(times) * 1000


print(f"List: {measure(list):.3f} ms")
print(f"Deque: {measure(deque):.3f} ms")
