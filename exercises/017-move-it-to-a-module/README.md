# `017` Move It to a Module

A **module** is a Python file with code that other files can use. When you keep your functions in a module, you can reuse them in several programs without copying them.

In this exercise there are two files: `app.py`, the program, and `prices.py`, an empty module.

## 📝 Instructions:

1. Click **Run** and look at the result. It must be the same when you finish.

2. Move the functions `add_tax` and `format_price` from `app.py` to `prices.py`.

3. At the top of `app.py`, import both functions with `from ... import ...`.

4. Leave the `print()` lines in `app.py`.

## 📎 Expected result:

```text
$121.00
$60.50
```

## 💡 Hints:

+ The name of the module is the name of the file without `.py`.

+ You can import two names in the same line: `from module import first, second`.

+ Move means that the functions should no longer be in `app.py`.
