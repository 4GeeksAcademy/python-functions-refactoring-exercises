from formatting import format_price


def customer_label(name):
    return f"Customer: {name}"


def customer_balance(name, balance):
    return f"{customer_label(name)} owes {format_price(balance)}"
