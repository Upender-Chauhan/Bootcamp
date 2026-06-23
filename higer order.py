def square(x):
    return x * x

def cube(x):
    return x ** 3

def apply_operation(func, value):
    return func(value)

print(apply_operation(square, 5))
print(apply_operation(cube, 5))