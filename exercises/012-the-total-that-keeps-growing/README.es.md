# `012` El total que no para de crecer

El primer pedido es correcto, pero el segundo incluye los artículos del primero. Cuantos más pedidos calculas, mayor es el error.

La palabra `global` permite que una función cambie una variable creada fuera de ella. Ese valor sigue ahí la próxima vez que llamas a la función.

Una **función pura** evita este problema: usa solo los valores que recibe, no cambia nada fuera de ella y los mismos argumentos siempre dan el mismo resultado.

## 📝 Instrucciones:

1. Haz clic en **Run** y compara los dos resultados con los comentarios del código.

2. Convierte `order_total` en una función pura: recibe tres precios y **retorna** su suma.

3. Elimina lo que el programa ya no necesita.

## 📎 Ejemplo:

```py
print(order_total(5, 10, 15))  # 30
print(order_total(1, 2, 3))  # 6
print(order_total(1, 2, 3))  # 6
```

## 💡 Pista:

+ ¿Dónde debería empezar `total` en `0`: una vez para todo el programa o una vez para cada pedido?
