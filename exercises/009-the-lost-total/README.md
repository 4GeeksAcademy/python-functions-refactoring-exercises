# `009` The Lost Total

This program calculates how much a customer has to pay, but it stops with an error: `NameError: name 'total' is not defined`.

A variable created inside a function is **local**: it exists only while the function is running. The rest of the program can't see it.

## 📝 Instructions:

1. Click **Run** and read the last line of the error.

2. Fix the function `calculate_total` so that it **returns** the total.

3. Fix the rest of the program so that it uses the returned value and prints `12`.

## 📎 Example:

```py
print(calculate_total(4, 3))  # 12
print(calculate_total(2.5, 2))  # 5.0
```

## 💡 Hints:

+ `return` sends a value out of the function, but you still have to save it or print it.

+ You can save the returned value with `total = calculate_total(4, 3)`. This `total` and the one inside the function are two different variables.
