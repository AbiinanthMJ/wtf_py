# keyword argument 
def print_info(name, age):
    print("Name:", name)
    print("Age:", age)  
print_info(age=20, name="abiinanth")


# positional argument
def print_info(name, age):
    print("Name:", name)
    print("Age:", age)
print_info("abiinanth", 20)


# default argument
def print_info(name, age=20):
    print("Name:", name)
    print("Age:", age)
print_info("abiinanth")


