def extra(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@extra
def hello():
    print("Hello!")

hello()


def extra2(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return func

@extra2
def hello():
    print("Hello!")
hello()
def extra3(func):
    def wrapper():
        print("Before")
