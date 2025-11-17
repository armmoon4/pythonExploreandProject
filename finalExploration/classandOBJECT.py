class Student:
    def __init__(self , name, age):
        self.name = name
        self.age = age

s1 = Student("Karim", 20)
s2 = Student("Sarim", 30)
print(s1.name)
print(s2.name)

print('function inside the class')
class Student:
    def __init__(self, name, cgpa):
        self.name = name
        self.cgpa = cgpa

    def show(self):
        print("Name:", self.name)
        print("CGPA:", self.cgpa)

s = Student("Moon", 3.90)
s.show()

# | Term      | Meaning                                     |
# | --------- | ------------------------------------------- |
# | Attribute | Variables inside a class (name, age)        |
# | Method    | Functions inside a class (show(), update()) |

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def info(self):
        print(self.brand, self.model, self.year)

c1 = Car("Toyota", "Corolla", 2020)
c2 = Car("BMW", "X5", 2022)

c1.info()
c2.info()
