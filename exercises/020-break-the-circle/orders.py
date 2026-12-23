from customers import customer_label


def format_price(amount):
    return f"${amount:.2f}"


def order_summary(name, amount):
    return f"{customer_label(name)} - {format_price(amount)}"
