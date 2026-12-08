"""Programa principal: menú interactivo de Mi Asistente Personal."""
import funciones as f


def menu_compras():
    print("\n--- Gestión de compras ---")
    precio = f.leer_numero("Precio original (€): ", minimo=0)
    descuento = f.leer_numero("Descuento % (0 si no hay): ", minimo=0, maximo=100)
    iva = f.leer_numero("IVA % (21 es el general): ", minimo=0)
    base, importe_iva, final = f.calcular_precio(precio, descuento, iva)
    print(f"Base: {base} € | IVA: {importe_iva} € | Final: {final} €")


def menu_economia():
    print("\n Gestión económica")
    print("1. Total de gastos\n2. Presupuesto restante\n3. Repartir cuenta")
    opcion = input("Opción: ").strip()
    if opcion == "1":
        gastos = f.leer_lista_numeros("Gastos separados por espacios: ")
        print("Total:", f.total_gastos(*gastos), "€")
    elif opcion == "2":
        presupuesto = f.leer_numero("Presupuesto (€): ", minimo=0)
        gastos = f.leer_lista_numeros("Gastos separados por espacios: ")
        print("Te quedan:", f.presupuesto_restante(presupuesto, *gastos), "€")
    elif opcion == "3":
        total = f.leer_numero("Total de la cuenta (€): ", minimo=0)
        personas = f.leer_numero("Número de personas: ", minimo=1, entero=True)
        print("Cada persona paga:", f.repartir_cuenta(total, personas), "€")
    else:
        print("Opción no válida.")


# Cada conversión: texto y función (evita repetir código)
CONVERSIONES = {
    "1": ("°C a °F", f.celsius_a_fahrenheit),
    "2": ("°F a °C", f.fahrenheit_a_celsius),
    "3": ("km a millas", f.km_a_millas),
    "4": ("millas a km", f.millas_a_km),
    "5": ("horas a minutos", f.horas_a_minutos),
}


def menu_conversores():
    print("\n Conversores")
    for clave, (texto, _) in CONVERSIONES.items():
        print(f"{clave}. {texto}")
    opcion = input("Opción: ").strip()
    if opcion in CONVERSIONES:
        texto, funcion = CONVERSIONES[opcion]
        valor = f.leer_numero("Valor: ")
        print(f"{valor} {texto} = {round(funcion(valor), 3)}")
    else:
        print("Opción no válida.")


def menu_agenda(agenda):
    print("\n Agenda de contactos")
    print("1. Añadir\n2. Buscar\n3. Listar ordenada")
    opcion = input("Opción: ").strip()
    if opcion == "1":
        nombre = f.leer_texto("Nombre: ")
        datos = {"telefono": f.leer_texto("Teléfono: ")}
        email = input("Email (opcional, Enter para omitir): ").strip()
        if email:
            datos["email"] = email
        agenda.append(f.crear_contacto(nombre, **datos))
        print("Contacto añadido.")
    elif opcion == "2":
        contacto = f.buscar_contacto(agenda, f.leer_texto("Nombre a buscar: "))
        print(contacto if contacto else "No encontrado.")
    elif opcion == "3":
        if not agenda:
            print("La agenda está vacía.")
        for c in f.ordenar_agenda(agenda):
            print(c)
    else:
        print("Opción no válida.")


def menu_productos(inventario):
    print("\n Gestión de productos")
    print("1. Registrar\n2. Buscar\n3. Modificar stock\n4. Listar")
    opcion = input("Opción: ").strip()
    if opcion == "1":
        nombre = f.leer_texto("Nombre: ")
        stock = f.leer_numero("Stock inicial: ", minimo=0, entero=True)
        precio = f.leer_numero("Precio (€): ", minimo=0)
        print(f.registrar_producto(inventario, nombre, stock, precio)[1])
    elif opcion == "2":
        producto = f.buscar_producto(inventario, f.leer_texto("Nombre a buscar: "))
        print(producto if producto else "No encontrado.")
    elif opcion == "3":
        nombre = f.leer_texto("Nombre del producto: ")
        cantidad = f.leer_numero("Unidades (negativo para restar): ", entero=True)
        print(f.modificar_stock(inventario, nombre, cantidad)[1])
    elif opcion == "4":
        if not inventario:
            print("No hay productos.")
        for p in inventario:
            print(p)
    else:
        print("Opción no válida.")


def menu_matematicas():
    print("\n Utilidades matemáticas")
    print("1. Factorial\n2. Fibonacci\n3. MCD")
    opcion = input("Opción: ").strip()
    if opcion == "1":
        n = f.leer_numero("Número (0-900): ", minimo=0, maximo=900, entero=True)
        print(f"{n}! = {f.factorial(n)}")
    elif opcion == "2":
        n = f.leer_numero("Posición (0-30): ", minimo=0, maximo=30, entero=True)
        print(f"Fibonacci({n}) = {f.fibonacci(n)}")
    elif opcion == "3":
        a = f.leer_numero("Primer número: ", entero=True)
        b = f.leer_numero("Segundo número: ", entero=True)
        print(f"MCD({a}, {b}) = {f.mcd(a, b)}")
    else:
        print("Opción no válida.")


# Condiciones de filtrado (Lambda 2)
FILTROS = {
    "1": ("pares", lambda n: n % 2 == 0),
    "2": ("mayores que 10", lambda n: n > 10),
    "3": ("positivos", lambda n: n > 0),
}


def menu_analisis():
    print("\n Análisis de información")
    numeros = f.leer_lista_numeros("Números separados por espacios: ")
    resultado = f.estadisticas(numeros)
    if resultado is None:
        print("No has introducido ningún número.")
        return
    minimo, maximo, media = resultado
    print(f"Mínimo: {minimo} | Máximo: {maximo} | Media: {media}")
    for clave, (texto, _) in FILTROS.items():
        print(f"{clave}. Filtrar {texto}")
    opcion = input("Filtro (Enter para omitir): ").strip()
    if opcion in FILTROS:
        texto, condicion = FILTROS[opcion]
        print(f"Números {texto}:", f.filtrar_lista(numeros, condicion))


def main():
    agenda = []
    inventario = [{"codigo": 1, "nombre": "Lápiz", "stock": 50, "precio": 0.5}]
    print("¡Bienvenido a Mi Asistente Personal!")
    while True:
        f.mostrar_menu()
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            menu_compras()
        elif opcion == "2":
            menu_economia()
        elif opcion == "3":
            menu_conversores()
        elif opcion == "4":
            menu_agenda(agenda)
        elif opcion == "5":
            menu_productos(inventario)
        elif opcion == "6":
            menu_matematicas()
        elif opcion == "7":
            menu_analisis()
        elif opcion == "8":
            print("Hasta pronto.")
            break
        else:
            print("Opción no válida. Elige un número del 1 al 8.")


if __name__ == "__main__":
    main()