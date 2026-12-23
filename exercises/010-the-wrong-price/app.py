price = 100


def final_price(amount):
    discount = price * 0.2
    return price - discount


print(final_price(100))  # 80.0
print(final_price(50))  # It should be 40.0
