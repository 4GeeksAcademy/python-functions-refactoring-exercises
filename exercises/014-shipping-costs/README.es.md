# `014` Costos de envío

Una tienda calcula el costo de envío de cada paquete según su peso. La regla es siempre la misma, pero está escrita tres veces. Si los precios cambian, es fácil actualizar dos bloques y olvidar el tercero.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado. Debe ser exactamente igual cuando termines.

2. Crea la función `shipping_cost(weight)`. Debe **retornar** el costo de un paquete.

3. Reemplaza los tres bloques `if` / `elif` / `else` por llamadas a tu función.

## 📎 Ejemplo:

```py
print(shipping_cost(0.8))  # 4
print(shipping_cost(5))  # 7
print(shipping_cost(9.5))  # 12
```

## 💡 Pistas:

+ La regla debe estar escrita una sola vez, dentro de la función.

+ En una función puedes usar un `return` en cada rama: cuando Python llega a un `return`, la función termina.

+ Comprueba los límites: un paquete de exactamente `1` kg cuesta `4`, y uno de exactamente `5` kg cuesta `7`.
