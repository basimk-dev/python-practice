item = input("Item: ")
price = float(input("Price: "))
quantity = int(input("Quantity: "))
print(f"{quantity} x {item} @ ${price:.2f} = ${quantity*price:.2f}")
