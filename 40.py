# scope of variables
x = 10  # global variable

def print_values():
    y = 20  # local variable
    print("Global variable x:", x)
    print("Local variable y:", y)

print_values()