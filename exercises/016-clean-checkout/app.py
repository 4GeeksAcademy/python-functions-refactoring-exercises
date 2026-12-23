# Customer 1
subtotal_1 = 120
if subtotal_1 > 100:
    discount_1 = subtotal_1 * 0.1
else:
    discount_1 = 0
total_1 = subtotal_1 - discount_1
print("--- Ana ---")
print("Items: 3")
print(f"Subtotal: ${subtotal_1:.2f}")
print(f"Discount: ${discount_1:.2f}")
print(f"Total: ${total_1:.2f}")

# Customer 2
subtotal_2 = 45.5
if subtotal_2 > 100:
    discount_2 = subtotal_2 * 0.1
else:
    discount_2 = 0
total_2 = subtotal_2 - discount_2
print("--- Luis ---")
print("Items: 2")
print(f"Subtotal: ${subtotal_2:.2f}")
print(f"Discount: ${discount_2:.2f}")
print(f"Total: ${total_2:.2f}")

# Summary
print(f"Grand total: ${total_1 + total_2:.2f}")
