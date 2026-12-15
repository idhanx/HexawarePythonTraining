courses = {
    "PY": ["DSA", "SQL"],
    "DSA": ["API"],
    "SQL": ["API"],
    "API": ["APP"],
    "APP": [],
}

for course, next_courses in courses.items():
    print(course, "->", next_courses)
