records = [(11, "Ana"), (16, "Ravi"), (22, "Kiran"),
           (9, "Meera")]
employees = dict(records)
print("16:", employees[16])
employees[16] = "Rahul"
print("Updated:", employees[16])
print("Deleted:", employees.pop(11, None) is not None)
print("Missing:", employees.get(11, "Not found"))
