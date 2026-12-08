"""Funciones reutilizables de Mi Asistente Personal."""
import math


# Función sin parámetros
def mostrar_menu():
    """Muestra el menú principal con las 8 opciones."""
    print("\nMI ASISTENTE PERSONAL =====")
    print("1. Gestión de compras")
    print("2. Gestión económica")
    print("3. Conversores")
    print("4. Agenda de contactos")
    print("5. Gestión de productos")
    print("6. Utilidades matemáticas")
    print("7. Análisis de información")
    print("8. Salir")


# Lectura de datos con validación
def leer_numero(mensaje, minimo=None, maximo=None, entero=False):
    """Pide un número hasta que sea válido (parámetros opcionales)."""
    while True:
        try:
            valor = float(input(mensaje).replace(",", "."))
        except ValueError:
            print("Entrada no válida. Introduce un número.")
            continue
        if not math.isfinite(valor):
            print("Introduce un número normal.")
        elif entero and not valor.is_integer():
            print("Debes introducir un número entero.")
        elif minimo is not None and valor < minimo:
            print(f"El valor debe ser al menos {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"El valor debe ser como máximo {maximo}.")
        else:
            return int(valor) if entero else valor


def leer_texto(mensaje):
    """Pide un texto hasta que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("No puede estar vacío.")


def leer_lista_numeros(mensaje):
    """Pide números separados por espacios. Devuelve una lista (puede ser vacía)."""
    while True:
        try:
            return [float(x.replace(",", ".")) for x in input(mensaje).split()]
        except ValueError:
            print("Solo se admiten números separados por espacios.")


#  1. Compras
def calcular_precio(precio, descuento=0, iva=21):
    """Devuelve precio con descuento, importe del IVA y precio final."""
    con_descuento = precio - precio * descuento / 100
    importe_iva = con_descuento * iva / 100
    return round(con_descuento, 2), round(importe_iva, 2), round(con_descuento + importe_iva, 2)


#  2. Economía 
def total_gastos(*gastos):
    """Suma cualquier cantidad de gastos. Devuelve 0 si no hay ninguno."""
    if not gastos:
        return 0
    return round(sum(gastos), 2)


def presupuesto_restante(presupuesto, *gastos):
    """Devuelve lo que queda del presupuesto tras restar los gastos."""
    return round(presupuesto - total_gastos(*gastos), 2)


def repartir_cuenta(total, personas):
    """Devuelve lo que paga cada persona. Devuelve 0 si personas <= 0."""
    if personas <= 0:
        return 0
    return round(total / personas, 2)


#  3. Conversores 
def celsius_a_fahrenheit(c):
    """Convierte Celsius a Fahrenheit."""
    return c * 9 / 5 + 32


def fahrenheit_a_celsius(f):
    """Convierte Fahrenheit a Celsius."""
    return (f - 32) * 5 / 9


def km_a_millas(km):
    """Convierte kilómetros a millas."""
    return km * 0.621371


def millas_a_km(millas):
    """Convierte millas a kilómetros."""
    return millas * 1.609344


def horas_a_minutos(horas):
    """Convierte horas a minutos."""
    return horas * 60


#  4. Agenda 
def crear_contacto(nombre, **datos):
    """Crea un contacto (diccionario) con nombre y datos extra."""
    contacto = {"nombre": nombre}
    contacto.update(datos)
    return contacto


def buscar_contacto(agenda, nombre):
    """Devuelve el contacto con ese nombre o None si no existe."""
    for contacto in agenda:
        if contacto["nombre"].lower() == nombre.lower():
            return contacto
    return None


def ordenar_agenda(agenda):
    """Devuelve la agenda ordenada por nombre."""
    return sorted(agenda, key=lambda c: c["nombre"].lower())  # Lambda 1


#  5. Productos
def buscar_producto(inventario, nombre):
    """Devuelve el producto con ese nombre o none si no existe."""
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            return producto
    return None


def registrar_producto(inventario, nombre, stock, precio):
    """Registra un producto nuevo , devuelve (True False, mensaje)."""
    if buscar_producto(inventario, nombre) is not None:
        return False, "Ese producto ya existe."
    inventario.append({"codigo": len(inventario) + 1, "nombre": nombre,
                       "stock": stock, "precio": precio})
    return True, "Producto registrado."


def modificar_stock(inventario, nombre, cantidad):
    """Suma (o resta si es negativa) unidades, devuelve (True False, mensaje)."""
    producto = buscar_producto(inventario, nombre)
    if producto is None:
        return False, "Producto no encontrado."
    if producto["stock"] + cantidad < 0:
        return False, f"Stock insuficiente (hay {producto['stock']})."
    producto["stock"] += cantidad
    return True, f"Stock actual de {producto['nombre']}: {producto['stock']}."


# 6. Matemáticas (recursivas) 
def factorial(n):
    """Factorial recursivo. Caso base: n <= 1."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    """Término n de Fibonacci. Casos base: n = 0 y n = 1."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def mcd(a, b):
    """Máximo común divisor (Euclides). Caso base: b == 0."""
    if b == 0:
        return abs(a)
    return mcd(b, a % b)


#  7. Análisis
def estadisticas(lista):
    """Devuelve (mínimo, máximo, media), devuelve None si la lista está vacía."""
    if not lista:
        return None
    return min(lista), max(lista), round(sum(lista) / len(lista), 2)


def filtrar_lista(lista, condicion):
    """Devuelve los elementos de la lista que cumplen la condición (una función)."""
    return list(filter(condicion, lista))