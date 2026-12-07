student = {
    "name": "Anu",
    "age": 21,
    "course": "Python"
}

print(student["name"])
print(student["age"])
print(student["course"])
print("Name:", student["name"])
print("Age:", student.get("age"))
student["city"] = "Kerala"
print(student)
student["age"] = 22
print(student)
student.update({"course": "Django", "age": 23})
print(student)
student.pop("age")
print(student)
print(student.keys())
print(student.values())
print(student.items())
del student




