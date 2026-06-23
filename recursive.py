def sum_marks(n):
    if n == 0:
        return 0
    else:
        return n + sum_marks(n - 1)

n = int(input("Enter a number: "))
print("Sum =", sum_marks(n))