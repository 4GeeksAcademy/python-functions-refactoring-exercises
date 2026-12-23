# `018` Two Areas

The modules `circle.py` and `rectangle.py` are correct, and both have a function called `area`. The program needs the two of them, but it stops with an error.

When you import two things with the same name, the second one replaces the first.

With `import module as short_name` you import the whole module and give it a short name. Then you write `short_name.function()`, so it's always clear which function you are using.

## 📝 Instructions:

1. Open `circle.py` and `rectangle.py` and look at the parameters of each `area`. Don't change these files.

2. Click **Run** and read the error. Which `area` is Python using?

3. In `app.py`, import both modules with `import ... as ...` and update the two calls.

## 📎 Expected result:

```text
28.27
20
```

## 💡 Hint:

+ This is how it looks with the `math` module: `import math as m` and then `m.sqrt(9)`.
