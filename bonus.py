def add_bonus(marks):
    marks = marks + 5
    print("Inside Function Marks:", marks)


marks = int(input("Enter Marks: "))


add_bonus(marks)


print("Outside Function Marks:", marks)