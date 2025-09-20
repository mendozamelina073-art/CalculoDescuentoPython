# Programa: CalculoDescuentoPython
# Autor: [Tu nombre]
# Descripción: Calcula el descuento en compras según el monto total y el porcentaje de descuento.

def calcular_descuento(monto_total, porcentaje_descuento=10):
    """
    Calcula el descuento de una compra.

    :param monto_total: float, monto total de la compra
    :param porcentaje_descuento: float, porcentaje de descuento (por defecto 10%)
    :return: float, monto del descuento
    """
    descuento = monto_total * (porcentaje_descuento / 100)
    return descuento


# Programa principal
# Primera llamada: solo monto total (usa 10% por defecto)
monto1 = 100.0
descuento1 = calcular_descuento(monto1)
monto_final1 = monto1 - descuento1
print(f"Monto de la compra: ${monto1}")
print(f"Descuento aplicado: ${descuento1}")
print(f"Monto final a pagar: ${monto_final1}\n")

# Segunda llamada: monto total y porcentaje personalizado
monto2 = 250.0
descuento2 = calcular_descuento(monto2, 20)  # aquí aplicamos 20%
monto_final2 = monto2 - descuento2
print(f"Monto de la compra: ${monto2}")
print(f"Descuento aplicado: ${descuento2}")
print(f"Monto final a pagar: ${monto_final2}")
