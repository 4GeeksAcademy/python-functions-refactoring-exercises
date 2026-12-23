# `019` The Noisy Module

The program `app.py` should print only one line, but it prints three. The other two come from `greetings.py`: its author left some lines there to try the function.

When you import a module, Python runs **all** its code. To run some lines only when you execute the file directly, put them inside this block:

```py
if __name__ == "__main__":
    print("This file was executed directly")
```

Python creates the variable `__name__`. Its value is `"__main__"` in the file you execute. In an imported file, it is the name of the module.

## 📝 Instructions:

1. Click **Run** and find the lines that don't belong to `app.py`.

2. Change `greetings.py` so that its two test lines run only when that file is executed directly. Don't delete them.

3. Click **Run** again: now you should see only one line.

## 📎 Expected result:

If you run `app.py`:

```text
Hello, Ana!
```

If you run `greetings.py` in the terminal, with `python exercises/019-the-noisy-module/greetings.py`:

```text
Trying greet...
Hello, Test!
```

## 💡 Hints:

+ You don't need to change `app.py`.

+ `__name__` and `__main__` have **two** underscores on each side.

+ The function must stay outside the `if`, so that other files can import it.
