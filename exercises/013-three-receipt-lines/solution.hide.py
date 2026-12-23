def receipt_line(name, price, quantity):
    total = price * quantity
    return f"{name}: {quantity} x ${price:.2f} = ${total:.2f}"


print(receipt_line("Coffee", 2.5, 2))
print(receipt_line("Bread", 1.2, 3))
print(receipt_line("Juice", 3, 1))
