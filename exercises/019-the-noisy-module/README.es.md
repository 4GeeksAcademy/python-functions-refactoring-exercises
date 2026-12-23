# `019` El módulo ruidoso

El programa `app.py` debería imprimir una sola línea, pero imprime tres. Las otras dos vienen de `greetings.py`: quien lo escribió dejó ahí unas líneas para probar la función.

Cuando importas un módulo, Python ejecuta **todo** su código. Para que algunas líneas se ejecuten solo cuando ejecutas el archivo directamente, ponlas dentro de este bloque:

```py
if __name__ == "__main__":
    print("This file was executed directly")
```

Python crea la variable `__name__`. Su valor es `"__main__"` en el archivo que ejecutas. En un archivo importado, es el nombre del módulo.

## 📝 Instrucciones:

1. Haz clic en **Run** y encuentra las líneas que no pertenecen a `app.py`.

2. Cambia `greetings.py` para que sus dos líneas de prueba se ejecuten solo cuando ese archivo se ejecuta directamente. No las borres.

3. Haz clic en **Run** otra vez: ahora deberías ver una sola línea.

## 📎 Resultado esperado:

Si ejecutas `app.py`:

```text
Hello, Ana!
```

Si ejecutas `greetings.py` en la terminal, con `python exercises/019-the-noisy-module/greetings.py`:

```text
Trying greet...
Hello, Test!
```

## 💡 Pistas:

+ No necesitas cambiar `app.py`.

+ `__name__` y `__main__` llevan **dos** guiones bajos a cada lado.

+ La función debe quedarse fuera del `if`, para que otros archivos puedan importarla.
