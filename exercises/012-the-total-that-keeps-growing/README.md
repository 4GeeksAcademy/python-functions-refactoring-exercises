# `012` The Total That Keeps Growing

The first order is correct, but the second one includes the items of the first. The more orders you calculate, the bigger the mistake.

The word `global` lets a function change a variable created outside it. That value is still there the next time you call the function.

A **pure function** avoids this problem: it uses only the values it receives, it doesn't change anything outside, and the same arguments always give the same result.

## 📝 Instructions:

1. Click **Run** and compare the two results with the comments in the code.

2. Turn `order_total` into a pure function: it receives three prices and **returns** their sum.

3. Remove what the program no longer needs.

## 📎 Example:

```py
print(order_total(5, 10, 15))  # 30
print(order_total(1, 2, 3))  # 6
print(order_total(1, 2, 3))  # 6
```

## 💡 Hint:

+ Where should `total` start at `0`: once for the whole program, or once for each order?
