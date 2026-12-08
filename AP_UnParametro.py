"""Funciones con un parámetro"""


def celsius_a_fahrenheit(c):
    """Convierte grados Celsius a Fahrenheit"""
    return c * 9 / 5 + 32


def fahrenheit_a_celsius(f):
    """Convierte grados Fahrenheit a Celsius"""
    return (f - 32) * 5 / 9


def km_a_millas(km):
    """Convierte kilómetros a millas"""
    return km * 0.621371

def millas_a_km(millas):
    """Convierte de millas a kilómetros"""
    return millas * 1.609


if __name__ == "__main__":
    print("100 °C =", celsius_a_fahrenheit(100), "°F")
    print("32 °F =", fahrenheit_a_celsius(32), "°C")
    print("10 km =", round(km_a_millas(10), 5), "millas")
    print("5 millas =", round(millas_a_km(5), 3), "kilómetros")