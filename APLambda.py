"""Funciones lambda: conversión, filtrado y ordenación."""

# Lambda 1: convierte grados Celsius a Kelvin
celsius_a_kelvin = lambda c: c + 273.15

# Lambda 2: indica si un número es par
es_par = lambda n: n % 2 == 0


if __name__ == "__main__":
    print("25 °C =", celsius_a_kelvin(25), "K")

    numeros = [4, 7, 10, 15, 22, 31]

    # filter: se queda con los elementos para los que la lambda da True
    pares = list(filter(es_par, numeros))
    print("Pares:", pares)

    # map con lambda directa: aplica la función a cada elemento
    cuadrados = list(map(lambda n: n ** 2, numeros))
    print("Cuadrados:", cuadrados)

    # sorted con lambda como clave: ordena por el último dígito
    por_ultimo_digito = sorted(numeros, key=lambda n: n % 10)
    print("Por último dígito:", por_ultimo_digito)

    # Filtrar productos baratos (lista de diccionarios)
    productos = [
        {"nombre": "Lápiz", "precio": 0.5},
        {"nombre": "Cuaderno", "precio": 2.5},
        {"nombre": "Mochila", "precio": 20},
    ]
    baratos = list(filter(lambda p: p["precio"] < 3, productos))
    print("Baratos:", [p["nombre"] for p in baratos])