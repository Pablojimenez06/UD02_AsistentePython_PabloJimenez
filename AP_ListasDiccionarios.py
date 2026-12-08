"""Listas y diccionarios: agenda de contactos."""


def crear_contacto(nombre, **datos):
    """Crea un contacto (diccionario) con nombre y los datos extra que se pasen.
    """
    contacto = {"nombre": nombre}
    contacto.update(datos)
    return contacto


def buscar_contacto(agenda, nombre):
    """Busca un contacto por nombre. Devuelve el contacto o None si no existe."""
    for contacto in agenda:
        if contacto["nombre"].lower() == nombre.lower():
            return contacto
    return None


def ordenar_agenda(agenda):
    """Devuelve la agenda ordenada alfabéticamente por nombre."""
    return sorted(agenda, key=lambda c: c["nombre"].lower())


if __name__ == "__main__":
    agenda = [
        crear_contacto("Luis", telefono="611222333"),
        crear_contacto("Ana", telefono="600123456", email="ana@mail.com"),
        crear_contacto("Marta", telefono="622333444"),
    ]
    print("Buscar Ana:", buscar_contacto(agenda, "ana"))
    print("Buscar Pedro:", buscar_contacto(agenda, "Pedro"))
    print("Ordenada:", ordenar_agenda(agenda))