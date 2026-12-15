batches = [("A", 1, 3), ("B", 2, 5),
           ("C", 3, 4), ("D", 4, 6)]
batches.sort(key=lambda b: b[2])
selected = []
end = float("-inf")
for name, start, finish in batches:
    if start >= end:
        selected.append(name)
        end = finish
print(selected)
