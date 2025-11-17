def add(*args):
    print(args)

add(10, 20, 30)

# using args for calculation
def total(*args):
    return sum(args)

print(total(5, 10, 20))

def info(**kwargs):
    print(kwargs)

info(name="Rahim", age=20, dept="CSE")

def show_details(**kwargs):
    for key, value in kwargs.items():
        print(key, "=", value)

show_details(name="Karim", cgpa=3.8, id=101)

# using both

def demo(*args, **kwargs):
    print("ARGS:", args)
    print("KWARGS:", kwargs)

demo(10, 20, name="Moon", age=21)

