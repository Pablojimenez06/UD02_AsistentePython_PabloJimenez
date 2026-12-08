"""Funciones recursivas: factorial y Fibonacci."""


def factorial(n):
    """Calcula n! de forma recursiva. Devuelve None si n es negativo."""
    if n < 0:
        return None          # Validación: el factorial no existe para negativos
    if n <= 1:               
        return 1
    return n * factorial(n - 1)  


def fibonacci(n):
    """Devuelve el término n de la sucesión de Fibonacci (0, 1, 1, 2, 3, 5...)."""
    if n < 0:
        return None
    if n <= 1:               
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)  


if __name__ == "__main__":
    print("5! =", factorial(5))
    print("0! =", factorial(0))
    print("Factorial de -3:", factorial(-3))
    print("Fibonacci(7) =", fibonacci(7))
    print("Serie:", [fibonacci(i) for i in range(8)])