def order_total(quantity, price=10, fee=1.5):
    return quantity * price + fee


print(f"Order 1: ${order_total(2):.2f}")
print(f"Order 2: ${order_total(3, price=6):.2f}")
print(f"Order 3: ${order_total(4, fee=0):.2f}")
print(f"Order 4: ${order_total(5, price=6, fee=0):.2f}")
