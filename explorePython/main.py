import sys
print(sys.version)
print(type(12))
print(type("Hello, Python 101!"))
print(type(-1))
print(int('1'))

tuple1 = ("disco",10,1.2 )
print(tuple1)
print(type(tuple1[0]))
print(type(tuple1[1]))
print(type(tuple1[2]))
print(tuple1[-3])

age = 18

if age > 18:
    print("you can enter")
elif age == 18:
    print("go see Pink Floyd")
else:
    print("go see Meat Loaf")

print("move on")
