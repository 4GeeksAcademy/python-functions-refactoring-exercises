# `010` The Wrong Price

A shop has a 20% discount today. The function `final_price` seems to work: for a price of `100` it returns `80.0`. But for a price of `50` it also returns `80.0`.

A function can read variables created outside it. Sometimes that hides a mistake: the function ignores the value it receives and uses another one.

## 📝 Instructions:

1. Click **Run** and compare the two results with the comments in the code.

2. Find out where the value used by `final_price` comes from.

3. Fix the function so that it uses only the value it receives.

## 📎 Example:

```py
print(final_price(100))  # 80.0
print(final_price(50))  # 40.0
```

## 💡 Hints:

+ Look at the name between the parentheses in the `def` line. Is it used inside the function?

+ When Python doesn't find a name inside the function, it looks for it outside. That's why there is no error message.

+ A good test: if you delete the variable `price`, the function should still work.
