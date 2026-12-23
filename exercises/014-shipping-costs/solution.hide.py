def shipping_cost(weight):
    if weight <= 1:
        return 4
    elif weight <= 5:
        return 7
    else:
        return 12


print(f"Package 1: ${shipping_cost(0.8)}")
print(f"Package 2: ${shipping_cost(3.2)}")
print(f"Package 3: ${shipping_cost(9.5)}")
