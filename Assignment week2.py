price = float(input("Enter price of one item: "))
quantity = int(input("Enter quantity you want: "))
total = price * quantity
print(f"{quantity} items at {price:.2f} each = {total:.2f}")