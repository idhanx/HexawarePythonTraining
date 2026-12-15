import random
from time import perf_counter
from statistics import median


def insertion_records(a):
    for i in range(1, len(a)):
        item = a[i]
        j = i - 1
        while j >= 0 and a[j][1] > item[1]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = item
    return a


def merge_records(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left = merge_records(a[:mid])
    right = merge_records(a[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i][1] <= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


rng = random.Random(42)
base = [(i, rng.randint(0, 100))
        for i in range(10000)]
expected = sorted(base, key=lambda r: r[1])


def builtin_new(a):
    return sorted(a, key=lambda r: r[1])


def builtin_inplace(a):
    a.sort(key=lambda r: r[1])
    return a


for fn in (insertion_records, merge_records,
           builtin_new, builtin_inplace):
    samples = []
    for _ in range(3):
        a = base.copy()
        start = perf_counter()
        result = fn(a)
        samples.append(perf_counter() - start)
        assert result == expected
    print(fn.__name__, f"{median(samples)*1000:.3f} ms")
