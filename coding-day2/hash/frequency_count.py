numbers = [10, 20, 10, 30, 20, 10]
freq = {}
for x in numbers:
    freq[x] = freq.get(x, 0) + 1

print(freq)
print("Most frequent:", max(freq, key=freq.get))
