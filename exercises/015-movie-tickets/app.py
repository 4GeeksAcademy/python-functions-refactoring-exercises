# Order 1: 2 regular tickets
subtotal_1 = 2 * 10
total_1 = subtotal_1 + 1.5
print(f"Order 1: ${total_1:.2f}")

# Order 2: 3 child tickets
subtotal_2 = 3 * 6
total_2 = subtotal_2 + 1.5
print(f"Order 2: ${total_2:.2f}")

# Order 3: 4 regular tickets, without service fee
subtotal_3 = 4 * 10
total_3 = subtotal_3 + 0
print(f"Order 3: ${total_3:.2f}")

# Order 4: 5 child tickets, without service fee
subtotal_4 = 5 * 6
total_4 = subtotal_4 + 0
print(f"Order 4: ${total_4:.2f}")
