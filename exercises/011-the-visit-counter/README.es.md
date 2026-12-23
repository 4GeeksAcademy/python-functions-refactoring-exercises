# `011` El contador de visitas

Un museo cuenta a sus visitantes con la función `register_visit`, pero el programa se detiene con un `UnboundLocalError`.

La función intenta cambiar `visits`, una variable creada fuera de ella. Cuando una función asigna un valor a un nombre, Python trata ese nombre como local. Aquí la variable local `visits` todavía no tiene valor, así que Python no puede sumarle `1`.

## 📝 Instrucciones:

1. Haz clic en **Run** y lee la última línea del error.

2. Cambia `register_visit` para que reciba el número actual de visitas como parámetro y **retorne** el nuevo número.

3. Actualiza las tres llamadas para que el programa imprima `3`. No uses la palabra `global`.

## 📎 Ejemplo:

```py
print(register_visit(0))  # 1
print(register_visit(41))  # 42
```

## 💡 Pistas:

+ La función no necesita cambiar la variable de fuera. Solo calcula el nuevo valor.

+ El programa decide qué hacer con el resultado: `visits = register_visit(visits)`.
