class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def value(self):
        return self.price * self.quantity


products = []
data = [("Pen", 10, 20), ("Book", 50, 10), ("Bag", 500, 5)]

for name, price, quantity in data:
    products.append(Product(name, price, quantity))

total = 0

for p in products:
    print("Product:", p.name)
    print("Total Value:", p.value())
    total += p.value()

print("Grand Total Inventory Value:", total)