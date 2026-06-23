marks = int(input("Enter marks (0-100): "))

if marks >= 90 and marks <= 100:
    print("Grade A+ : Outstanding")
elif marks >= 80:
    print("Grade A : Excellent")
elif marks >= 70:
    print("Grade B : Very Good")
elif marks >= 60:
    print("Grade C : Good")
elif marks >= 50:
    print("Grade D : Average")
elif marks >= 40:
    print("Grade E : Pass")
elif marks >= 0:
    print("Grade F : Fail")
else:
    print("Invalid Marks")
