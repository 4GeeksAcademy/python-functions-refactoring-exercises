def add_tax(price):
    return price * 1.21


def format_price(amount):
    return f"${amount:.2f}"


print(format_price(add_tax(100)))
print(format_price(add_tax(50)))
