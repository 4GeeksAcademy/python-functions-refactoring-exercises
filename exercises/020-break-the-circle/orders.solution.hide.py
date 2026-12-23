from customers import customer_label
from formatting import format_price


def order_summary(name, amount):
    return f"{customer_label(name)} - {format_price(amount)}"
