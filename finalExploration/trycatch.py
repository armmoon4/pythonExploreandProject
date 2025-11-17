try:
    a = 10 / 0
except:
    print("Error: Cannot divide by zero!")


try:
    num = int("abc")
except ValueError:
    print("You entered invalid number!")


try:
    a = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Wrong value!")


try:
    x = int("10")
except:
    print("Error happened")
finally:
    print("This will always run")


try:
    x = int("20")
except:
    print("Error!")
else:
    print("Conversion successful:", x)
