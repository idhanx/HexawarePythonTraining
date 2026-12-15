ids = {101, 102, 101}
print(sorted(ids))
ids.add(103)
print(103 in ids)
print(999 in ids)

java = {"Anu", "Ravi", "Kiran"}
python = {"Ravi", "Kiran", "Meera"}

print("Union:", sorted(java | python))
print("Common:", sorted(java & python))
print("Only Java:", sorted(java - python))
print("One course:", sorted(java ^ python))
