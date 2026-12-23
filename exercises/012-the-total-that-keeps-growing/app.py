total = 0


def order_total(price_1, price_2, price_3):
    global total
    total += price_1
    total += price_2
    total += price_3
    return total


print(order_total(5, 10, 15))  # 30
print(order_total(1, 2, 3))  # It should be 6
