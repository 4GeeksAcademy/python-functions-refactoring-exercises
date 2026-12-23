# `018` Dos áreas

Los módulos `circle.py` y `rectangle.py` son correctos, y los dos tienen una función llamada `area`. El programa necesita ambas, pero se detiene con un error.

Cuando importas dos cosas con el mismo nombre, la segunda reemplaza a la primera.

Con `import module as short_name` importas el módulo completo y le das un nombre corto. Después escribes `short_name.function()`, y así siempre queda claro qué función estás usando.

## 📝 Instrucciones:

1. Abre `circle.py` y `rectangle.py` y mira los parámetros de cada `area`. No cambies estos archivos.

2. Haz clic en **Run** y lee el error. ¿Qué `area` está usando Python?

3. En `app.py`, importa los dos módulos con `import ... as ...` y actualiza las dos llamadas.

## 📎 Resultado esperado:

```text
28.27
20
```

## 💡 Pista:

+ Así se vería con el módulo `math`: `import math as m` y después `m.sqrt(9)`.
