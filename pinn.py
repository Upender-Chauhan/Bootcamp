pin = int(input("Enter PIN: "))

if pin == 1234:
    amount = int(input("Enter withdrawal amount: "))
    if amount > 5000:
        print("Dispensing cash")
    else:
        print("Limit exceeded")
else:
    print("Invalid PIN")