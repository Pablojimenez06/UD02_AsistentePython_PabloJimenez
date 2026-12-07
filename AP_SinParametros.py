from datetime import datetime

def saludar():
    print("¡Bienvenido a Mi Asistente Personal!")


def despedir():
    print("Hasta pronto")

def mostrar_menu():
    """Muestra el menú"""
    print("MI ASISTENTE PERSONAL")
    print("1. Gestión de compras")
    print("2. Gestión económica")
    print("3. Conversores")
    print("4. Agenda de contactos")
    print("5. Gestión de productos")
    print("6. Utilidades matemáticas")
    print("7. Análisis de información")
    print("8. Salir")


def mostrar_fecha_hora():
    ahora = datetime.now()
    print("Fecha y hora:", ahora.strftime("%d/%m/%Y %H:%M"))


if __name__ == "__main__":
    saludar()
    mostrar_fecha_hora()
    mostrar_menu()
    despedir()