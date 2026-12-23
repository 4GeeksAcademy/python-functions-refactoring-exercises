# `016` Clean Checkout

This is the checkout of a small shop. It works, but everything is mixed: it calculates, prints and repeats the same steps for each customer.

A program is easier to read when each function does one job. Here there are two jobs: **calculating** the order and **printing** the receipt.

## 📝 Instructions:

1. Click **Run** and look at the result. It must be exactly the same when you finish.

2. Create the function `calculate_order(subtotal)`. It must **return** two values: the discount and the total. The discount is 10% when the subtotal is over `100`, and `0` in any other case. This function must not print anything.

3. Create the function `print_receipt(name, items, subtotal, discount, total)`. It prints the five lines of one receipt.

4. Use both functions for the two customers, and keep the grand total at the end.

## 📎 Example:

```py
discount, total = calculate_order(200)
print(discount)  # 20.0
print(total)  # 180.0

print_receipt("Eva", 4, 200, discount, total)
```

```text
--- Eva ---
Items: 4
Subtotal: $200.00
Discount: $20.00
Total: $180.00
```

## 💡 Hints:

+ Start with `calculate_order` and use it in the program before you write `print_receipt`.

+ When a function returns two values, you can save them in two variables: `discount, total = calculate_order(200)`.

+ You need the total of each customer at the end, so save them with different names.
