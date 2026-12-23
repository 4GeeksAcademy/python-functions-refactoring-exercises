# `013` Three Receipt Lines

This program prints a receipt with three items. It works, but the same steps are written three times, once for each item.

**Refactoring** means improving how the code is organized without changing what it does. When you see the same block several times and only the values change, those values can be the parameters of a function.

## 📝 Instructions:

1. Click **Run** and look at the receipt. It must be exactly the same when you finish.

2. Create the function `receipt_line(name, price, quantity)`. It must **return** the text of one line.

3. Replace the three blocks with calls to your function.

## 📎 Example:

```py
print(receipt_line("Coffee", 2.5, 2))  # Coffee: 2 x $2.50 = $5.00
print(receipt_line("Tea", 2, 1))  # Tea: 1 x $2.00 = $2.00
```

## 💡 Hints:

+ Compare the three blocks. What changes from one to another? What is always the same?

+ Replace one block at a time and click **Run** after each change.

+ The function returns the text, and `print()` stays outside.
