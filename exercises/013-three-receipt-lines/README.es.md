# `013` Tres líneas del recibo

Este programa imprime un recibo con tres artículos. Funciona, pero los mismos pasos están escritos tres veces, una por cada artículo.

**Refactorizar** significa mejorar cómo está organizado el código sin cambiar lo que hace. Cuando ves el mismo bloque varias veces y solo cambian los valores, esos valores pueden ser los parámetros de una función.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el recibo. Debe ser exactamente igual cuando termines.

2. Crea la función `receipt_line(name, price, quantity)`. Debe **retornar** el texto de una línea.

3. Reemplaza los tres bloques por llamadas a tu función.

## 📎 Ejemplo:

```py
print(receipt_line("Coffee", 2.5, 2))  # Coffee: 2 x $2.50 = $5.00
print(receipt_line("Tea", 2, 1))  # Tea: 1 x $2.00 = $2.00
```

## 💡 Pistas:

+ Compara los tres bloques. ¿Qué cambia de uno a otro? ¿Qué es siempre igual?

+ Reemplaza un bloque a la vez y haz clic en **Run** después de cada cambio.

+ La función retorna el texto, y `print()` se queda fuera.
