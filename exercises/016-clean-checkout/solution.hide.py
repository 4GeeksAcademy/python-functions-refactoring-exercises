def calculate_order(subtotal):
    if subtotal > 100:
        discount = subtotal * 0.1
    else:
        discount = 0
    return discount, subtotal - discount


def print_receipt(name, items, subtotal, discount, total):
    print(f"--- {name} ---")
    print(f"Items: {items}")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Discount: ${discount:.2f}")
    print(f"Total: ${total:.2f}")


discount_1, total_1 = calculate_order(120)
print_receipt("Ana", 3, 120, discount_1, total_1)

discount_2, total_2 = calculate_order(45.5)
print_receipt("Luis", 2, 45.5, discount_2, total_2)

print(f"Grand total: ${total_1 + total_2:.2f}")
