employees = [("Anu", "IT"), ("Ravi", "HR"), ("Meera", "IT")]
groups = {}
for name, dept in employees:
    groups.setdefault(dept, []).append(name)
print(groups)
