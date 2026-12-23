# `011` The Visit Counter

A museum counts its visitors with the function `register_visit`, but the program stops with an `UnboundLocalError`.

The function tries to change `visits`, a variable created outside it. When a function assigns a value to a name, Python treats that name as local. Here the local `visits` has no value yet, so Python can't add `1` to it.

## 📝 Instructions:

1. Click **Run** and read the last line of the error.

2. Change `register_visit` so that it receives the current number of visits as a parameter and **returns** the new number.

3. Update the three calls so that the program prints `3`. Don't use the word `global`.

## 📎 Example:

```py
print(register_visit(0))  # 1
print(register_visit(41))  # 42
```

## 💡 Hints:

+ The function doesn't need to change the outside variable. It only calculates the new value.

+ The program decides what to do with the result: `visits = register_visit(visits)`.
