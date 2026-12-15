learners = [("Asha", 80), ("Ravi", 60),
            ("Neha", 80)]

# New sorted list: original unchanged
result = sorted(learners, key=lambda r: r[1])
print(result)

# In-place sorting: returns None
learners.sort(key=lambda r: r[1])
print(learners)
