key, m = 15, 7
h1 = key % m
h2 = 1 + key % (m - 1)
print("Linear:   ", [(h1 + i) % m for i in range(4)])
print("Quadratic:", [(h1 + i*i) % m for i in range(4)])
print("Double:   ", [(h1 + i*h2) % m for i in range(4)])
