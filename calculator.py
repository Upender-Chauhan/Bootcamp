import math

while True:
    print("\n1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Modulus")
    print("6.Power")
    print("7.Square Root")
    print("8.Exit")

    ch = int(input("Enter choice: "))

    if ch == 8:
        break

    if ch == 7:
        n = float(input("Enter number: "))
        print("Result =", math.sqrt(n))
        continue

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if ch == 1:
        print("Result =", a + b)

    elif ch == 2:
        print("Result =", a - b)

    elif ch == 3:
        print("Result =", a * b)

    elif ch == 4:
        print("Result =", a / b)

    elif ch == 5:
        print("Result =", a % b)

    elif ch == 6:
        print("Result =", a ** b)

    else:
        print("Invalid Choice")