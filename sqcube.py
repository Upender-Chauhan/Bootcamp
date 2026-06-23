def square(x):
    return x * x

def cube(x):
    return x ** 3

choice = int(input("Enter Choice (1-Square, 2-Cube): "))
num = int(input("Enter Number: "))

if choice == 1:
    operation = square
else:
    operation = cube

print("Result =", operation(num))