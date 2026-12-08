"""Funciones con varios parámetros"""


def calcular_precio(precio, descuento=0, iva=21):
    """Calcula el precio de un producto.

    precio: precio original (obligatorio).
    descuento: porcentaje de descuento (opcional, por defecto 0).
    iva: porcentaje de IVA (opcional, por defecto 21).
    """
    precio_con_descuento = precio - precio * descuento / 100
    importe_iva = precio_con_descuento * iva / 100
    precio_final = precio_con_descuento + importe_iva
    return round(precio_con_descuento, 2), round(importe_iva, 2), round(precio_final, 2)

def total_gastos(*gastos):
    """Suma cualquier cantidad de gastos. Devuelve 0 si no hay ninguno."""
    if not gastos:
        return 0
    return round(sum(gastos), 2)


def repartir_cuenta(total, personas):
    """Devuelve lo que paga cada persona al repartir una cuenta a partes iguales."""
    if personas <= 0:
        return 0  # Caso especial: no se puede repartir entre 0 personas
    return round(total / personas, 2)



if __name__ == "__main__":
    base, importe_iva, final = calcular_precio(100, 10, 21)
    print("Base:", base, "| IVA:", importe_iva, "| Final:", final)

    base, importe_iva, final = calcular_precio(50)  # usa descuento=0 e iva=21
    print("Base:", base, "| IVA:", importe_iva, "| Final:", final)

    print("Cada persona paga:", repartir_cuenta(90, 4), "€")
    print("Caso especial (0 personas):", repartir_cuenta(90, 0))

    print("Total gastos:", total_gastos(12.5, 30, 7.25))
    print("Sin gastos:", total_gastos())