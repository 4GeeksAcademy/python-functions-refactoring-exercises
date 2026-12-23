# `017` Llévalo a un módulo

Un **módulo** es un archivo de Python con código que otros archivos pueden usar. Si guardas tus funciones en un módulo, puedes reutilizarlas en varios programas sin copiarlas.

En este ejercicio hay dos archivos: `app.py`, el programa, y `prices.py`, un módulo vacío.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado. Debe ser el mismo cuando termines.

2. Mueve las funciones `add_tax` y `format_price` de `app.py` a `prices.py`.

3. Al inicio de `app.py`, importa las dos funciones con `from ... import ...`.

4. Deja las líneas con `print()` en `app.py`.

## 📎 Resultado esperado:

```text
$121.00
$60.50
```

## 💡 Pistas:

+ El nombre del módulo es el nombre del archivo sin `.py`.

+ Puedes importar dos nombres en la misma línea: `from module import first, second`.

+ Mover significa que las funciones ya no deben estar en `app.py`.
