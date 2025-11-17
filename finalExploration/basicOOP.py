# inheritance
class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):   # Dog inherits Animal
    pass

d = Dog()
d.speak()

# method overriding

class Animal:
    def sound(self):
        print("Some sound")

class Cat(Animal):
    def sound(self):        # overriding
        print("Meow")

c = Cat()
c.sound()

#ENCAPSULATION data protection
class Student:
    name = "Rahim"
#                         public variable everyone can acesss
s = Student()
print(s.name)



# protected vairable _age
class Student:
    _age = 20

class Bank:
    def __init__(self):
        self.__balance = 1000   # private

b = Bank()
try:
    print(b.__balance)   # ❌ Error
except AttributeError as e:
    print("Error" , e)


class Bank:
    def __init__(self):
        self.__balance = 1000

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount

b = Bank()
print(b.get_balance())   # 1000
b.deposit(500)
print(b.get_balance())   # 1500
