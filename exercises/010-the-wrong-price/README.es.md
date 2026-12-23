# `010` El precio equivocado

Una tienda tiene hoy un 20 % de descuento. La función `final_price` parece funcionar: para un precio de `100` retorna `80.0`. Pero para un precio de `50` también retorna `80.0`.

Una función puede leer variables creadas fuera de ella. A veces eso esconde un error: la función ignora el valor que recibe y usa otro.

## 📝 Instrucciones:

1. Haz clic en **Run** y compara los dos resultados con los comentarios del código.

2. Descubre de dónde sale el valor que usa `final_price`.

3. Corrige la función para que use solo el valor que recibe.

## 📎 Ejemplo:

```py
print(final_price(100))  # 80.0
print(final_price(50))  # 40.0
```

## 💡 Pistas:

+ Mira el nombre entre paréntesis en la línea del `def`. ¿Se usa dentro de la función?

+ Cuando Python no encuentra un nombre dentro de la función, lo busca fuera. Por eso no aparece ningún mensaje de error.

+ Una buena prueba: si borras la variable `price`, la función debería seguir funcionando.
