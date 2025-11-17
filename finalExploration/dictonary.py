# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# print(thisdict)
# print(thisdict["brand"])
#
# thisdict =	{
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964,
#   "year": 2020
# }
# print(thisdict)
# print(len(thisdict))

# thisdict =	{
#   "brand": "Ford",
#   "electric": False,
#   "year": 1964,
#   "colors": ["red", "white", "blue"]
# }

# thisdict = dict(name = "John", age = 36, country = "Norway")
# print(thisdict)

student = {
    "name": "Rahim",
    "age": 20,
    "dept": "CSE"
}
print(student["name"])     # Rahim
print(student.get("age"))  # 20  / no error safer using get
student["cgpa"] = 3.50
print(student["cgpa"])
print('after added ....')
print(student)
student.update({"age": 21})
print('after update...')
print(student)

# deletion data
print('student after deleting data')
student.pop("dept")
print(student)
#  remove last item
student.popitem()
print(student)
# delete key
del student["name"]
print(student)
print(student.items())
print(student.keys())
print(student.values())

print('Nested dictonary start')
students = {
    "s1": {
        "name": "Rahim",
        "age": 20,
        "dept": "CSE"
    },
    "s2": {
        "name": "Karim",
        "age": 22,
        "dept": "EEE"
    }
}

print(students)
print(students["s1"]["name"])
students["s1"]["cgpa"] = 3.7
students["s2"]["dept"] = "ME"
print(students)

print('loop throug nested dictonary')
for id, info in students.items():
    print("ID:", id)
    for key, value in info.items():
        print(key, ":", value)
    print()
