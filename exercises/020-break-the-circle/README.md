# `020` Break the Circle

This program has two modules. `customers.py` imports a function from `orders.py`, and `orders.py` imports a function from `customers.py`. Each one needs the other to finish loading first, so Python stops with an error about a **circular import**.

```text
customers.py  --->  orders.py
     ^                  |
     |__________________|
```

A good solution is to move the shared function to a third module that doesn't import the other two.

## 📝 Instructions:

1. Click **Run** and read the last line of the error.

2. Move the function `format_price` from `orders.py` to `formatting.py`.

3. Update the imports in `customers.py` and `orders.py`. You don't need to change `app.py`.

## 📎 Expected result:

```text
Customer: Ana owes $15.50
Customer: Luis - $20.00
```

## 💡 Hints:

+ Make a list: which functions does each file need, and where are they now?

+ After the change, `customers.py` should not import anything from `orders.py`.

+ `orders.py` still needs both functions, but now they come from two different modules.
