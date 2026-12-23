# `016` Una caja ordenada

Esta es la caja de una tienda pequeña. Funciona, pero todo está mezclado: calcula, imprime y repite los mismos pasos para cada cliente.

Un programa se lee mejor cuando cada función hace un solo trabajo. Aquí hay dos trabajos: **calcular** el pedido e **imprimir** el recibo.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado. Debe ser exactamente igual cuando termines.

2. Crea la función `calculate_order(subtotal)`. Debe **retornar** dos valores: el descuento y el total. El descuento es del 10 % cuando el subtotal supera `100`, y `0` en cualquier otro caso. Esta función no debe imprimir nada.

3. Crea la función `print_receipt(name, items, subtotal, discount, total)`. Imprime las cinco líneas de un recibo.

4. Usa las dos funciones para los dos clientes y conserva el total general al final.

## 📎 Ejemplo:

```py
discount, total = calculate_order(200)
print(discount)  # 20.0
print(total)  # 180.0

print_receipt("Eva", 4, 200, discount, total)
```

```text
--- Eva ---
Items: 4
Subtotal: $200.00
Discount: $20.00
Total: $180.00
```

## 💡 Pistas:

+ Empieza por `calculate_order` y úsala en el programa antes de escribir `print_receipt`.

+ Cuando una función retorna dos valores, puedes guardarlos en dos variables: `discount, total = calculate_order(200)`.

+ Necesitas el total de cada cliente al final, así que guárdalos con nombres distintos.
