# `015` Entradas de cine

Este programa calcula cuatro pedidos de entradas. Funciona, pero el mismo cálculo está escrito cuatro veces. Si el cine cambia su cargo por servicio, tienes que buscar y cambiar varias líneas.

**Refactorizar** significa mejorar cómo está organizado el código sin cambiar lo que hace.

La mayoría de los pedidos son iguales: las entradas normales cuestan `10` y el cargo por servicio es `1.5`. Solo algunos pedidos tienen otro precio o no tienen cargo. Es un buen caso para usar **valores por defecto**.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira las cuatro líneas. Tu programa refactorizado debe imprimir exactamente lo mismo.

2. Crea la función `order_total(quantity, price=10, fee=1.5)`. Debe **retornar** el total de un pedido.

3. Reemplaza los cuatro cálculos por llamadas a tu función. Escribe solo los argumentos que sean distintos de los valores por defecto.

## 📎 Ejemplo:

```py
print(order_total(2))  # 21.5
print(order_total(3, price=6))  # 19.5
print(order_total(4, fee=0))  # 40
```

## 💡 Pistas:

+ Un parámetro con valor por defecto es opcional: `order_total(2)` usa `price=10` y `fee=1.5`.

+ Cuando escribes el nombre del argumento, puedes saltarte los anteriores. En `order_total(4, fee=0)` el precio sigue siendo `10`.

+ Reemplaza un pedido a la vez y haz clic en **Run** después de cada cambio.
