# `020` Rompe el círculo

Este programa tiene dos módulos. `customers.py` importa una función de `orders.py`, y `orders.py` importa una función de `customers.py`. Cada uno necesita que el otro termine de cargarse primero, así que Python se detiene con un error de **import circular**.

```text
customers.py  --->  orders.py
     ^                  |
     |__________________|
```

Una buena solución es mover la función compartida a un tercer módulo que no importe a los otros dos.

## 📝 Instrucciones:

1. Haz clic en **Run** y lee la última línea del error.

2. Mueve la función `format_price` de `orders.py` a `formatting.py`.

3. Actualiza los imports de `customers.py` y `orders.py`. No necesitas cambiar `app.py`.

## 📎 Resultado esperado:

```text
Customer: Ana owes $15.50
Customer: Luis - $20.00
```

## 💡 Pistas:

+ Haz una lista: ¿qué funciones necesita cada archivo y dónde están ahora?

+ Después del cambio, `customers.py` no debería importar nada de `orders.py`.

+ `orders.py` sigue necesitando las dos funciones, pero ahora vienen de dos módulos distintos.
