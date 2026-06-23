cart_total = float(input("Enter cart total: "))
member = input("Are you a Premium member? (yes/no): ")

if cart_total > 5000:
    discount = 0.15 * cart_total
    if member.lower() == "yes":
        discount += 0.05 * cart_total
else:
    discount = 0.05 * cart_total

final_price = cart_total - discount

print("Discount Applied: ", discount)
print("Final Price: ", final_price)