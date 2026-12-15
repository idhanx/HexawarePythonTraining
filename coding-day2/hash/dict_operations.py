employee = {101: "Anu", 102: "Ravi"}
employee[103] = "Kiran"           # Insert
employee[102] = "Rahul"           # Update
print(employee.get(102))
print(employee.get(999, "Not found"))
print(101 in employee)            # Check key
print(employee.pop(101))          # Delete
for key, value in employee.items():
    print(key, value)
