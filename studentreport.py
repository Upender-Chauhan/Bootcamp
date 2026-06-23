def student_report(name, marks):
    print("\n----- Student Report -----")
    print("Name  :", name)
    print("Marks :", marks)

    marks = marks + 5
    print("\nInside Function Marks :", marks)

# Input
name = input("Enter Student Name: ")
marks = int(input("Enter Marks: "))


student_report(name, marks)


print("Outside Function Marks :", marks)