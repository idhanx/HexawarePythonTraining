from time import perf_counter
from statistics import median
from linear import linear_search
from binary import binary_search

ids = list(range(1, 10001))
targets = [1, 5000, 10000, 10001]


def measure(fn, target):
    times = []
    for _ in range(5):
        start = perf_counter()
        for _ in range(100):
            fn(ids, target)
        elapsed = perf_counter() - start
        times.append(elapsed / 100 * 1e6)
    return median(times)


for target in targets:
    expected = target - 1 if target <= 10000 else -1
    assert linear_search(ids, target) == expected
    assert binary_search(ids, target) == expected
    print(target, f"{measure(linear_search, target):.3f}",
          f"{measure(binary_search, target):.3f}")
