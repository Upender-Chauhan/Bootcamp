employees = []

def salary(basic):
    hra = basic * 0.20
    da = basic * 0.15
    gross = basic + hra + da
    tax = gross * 0.10
    net = gross - tax
    return gross, net

n = int(input("Enter no. of employees: "))

for i in range(n):
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    basic = float(input("Basic Salary: "))

    gross, net = salary(basic)

    employees.append([emp_id, name, gross, net])

for e in employees:
    print("\nID:", e[0])
    print("Name:", e[1])
    print("Gross Salary:", e[2])
    print("Net Salary:", e[3])