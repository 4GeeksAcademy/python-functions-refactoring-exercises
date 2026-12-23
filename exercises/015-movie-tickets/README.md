# `015` Movie Tickets

This program calculates four ticket orders. It works, but the same calculation is written four times. If the cinema changes its service fee, you have to find and change several lines.

**Refactoring** means improving how the code is organized without changing what it does.

Most orders are the same: regular tickets cost `10` and the service fee is `1.5`. Only some orders have a different price or no fee. That's a good case for **default values**.

## 📝 Instructions:

1. Click **Run** and look at the four lines. Your refactored program must print exactly the same.

2. Create the function `order_total(quantity, price=10, fee=1.5)`. It must **return** the total of one order.

3. Replace the four calculations with calls to your function. Write only the arguments that are different from the default values.

## 📎 Example:

```py
print(order_total(2))  # 21.5
print(order_total(3, price=6))  # 19.5
print(order_total(4, fee=0))  # 40
```

## 💡 Hints:

+ A parameter with a default value is optional: `order_total(2)` uses `price=10` and `fee=1.5`.

+ When you write the name of the argument, you can skip the ones before it. In `order_total(4, fee=0)` the price is still `10`.

+ Replace one order at a time and click **Run** after each change.
