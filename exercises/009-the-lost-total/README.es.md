# `009` El total perdido

Este programa calcula cuánto tiene que pagar un cliente, pero se detiene con un error: `NameError: name 'total' is not defined`.

Una variable creada dentro de una función es **local**: solo existe mientras la función se ejecuta. El resto del programa no puede verla.

## 📝 Instrucciones:

1. Haz clic en **Run** y lee la última línea del error.

2. Corrige la función `calculate_total` para que **retorne** el total.

3. Corrige el resto del programa para que use el valor retornado e imprima `12`.

## 📎 Ejemplo:

```py
print(calculate_total(4, 3))  # 12
print(calculate_total(2.5, 2))  # 5.0
```

## 💡 Pistas:

+ `return` envía un valor fuera de la función, pero todavía tienes que guardarlo o imprimirlo.

+ Puedes guardar el valor retornado con `total = calculate_total(4, 3)`. Este `total` y el de dentro de la función son dos variables distintas.
