ids = [101, 102, 101, 103, 102, 104]
seen = set()
duplicates = set()

for emp_id in ids:
    if emp_id in seen:
        duplicates.add(emp_id)
    else:
        seen.add(emp_id)
print("Repeated:", sorted(duplicates))
