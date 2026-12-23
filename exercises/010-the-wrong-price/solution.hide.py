price = 100


def final_price(amount):
    discount = amount * 0.2
    return amount - discount


print(final_price(100))  # 80.0
print(final_price(50))  # 40.0
