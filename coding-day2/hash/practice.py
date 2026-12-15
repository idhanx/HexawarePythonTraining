freq = {}
for ch in "banana":
    freq[ch] = freq.get(ch, 0) + 1
print(freq)

print(list(dict.fromkeys([4, 2, 4, 3, 2])))

word = "swiss"
counts = {}
for ch in word:
    counts[ch] = counts.get(ch, 0) + 1
print(next((ch for ch in word if counts[ch] == 1), None))

print(sorted(set([1, 2, 2, 3]) & set([2, 3, 4])))
