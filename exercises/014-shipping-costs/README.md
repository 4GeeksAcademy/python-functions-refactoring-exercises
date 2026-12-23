# `014` Shipping Costs

A store calculates the shipping cost of each package by its weight. The rule is always the same, but it is written three times. If the prices change, it's easy to update two blocks and forget the third.

## 📝 Instructions:

1. Click **Run** and look at the result. It must be exactly the same when you finish.

2. Create the function `shipping_cost(weight)`. It must **return** the cost of one package.

3. Replace the three `if` / `elif` / `else` blocks with calls to your function.

## 📎 Example:

```py
print(shipping_cost(0.8))  # 4
print(shipping_cost(5))  # 7
print(shipping_cost(9.5))  # 12
```

## 💡 Hints:

+ The rule must be written only once, inside the function.

+ In a function you can use one `return` in each branch: when Python reaches a `return`, the function ends.

+ Check the limits: a package of exactly `1` kg costs `4`, and one of exactly `5` kg costs `7`.
