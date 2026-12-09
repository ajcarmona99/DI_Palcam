import math

def calcular_descuento(precio, descuento):
    try:
        precio = float(precio)
        descuento = float(descuento)
    except (ValueError, TypeError):
        raise ValueError(
            "Introduce valores numéricos"
        )

    if not math.isfinite(descuento):
        raise ValueError("Introduce valores numéricos")

    if not math.isfinite(precio):
        raise ValueError("Introduce valores numéricos")

    if precio < 0:
        raise ValueError("El precio no puede ser negativo")

    if descuento < 0 or descuento > 100:
        raise ValueError("Descuento no valido")

    resultado = precio * (1 - descuento / 100)

    return round(resultado, 2)