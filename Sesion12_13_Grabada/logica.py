import math

def validar_producto(nombre, precio, stock):
    nombre = nombre.strip()

    if not nombre:
        raise ValueError("El nombre es obligatorio")

    try:
        precio = float(precio)

    except ValueError:
        raise ValueError("El precio debe de ser númerico")

    try:
        stock = int(stock)
    except ValueError:
        raise ValueError("El stock debe de ser un número entero")

    if not math.isfinite(precio) or precio <=0:
        raise ValueError(
            "El precio debe ser positivo y finito"
        )

    if stock < 0:
        raise ValueError("El stock no puede ser negativo")

    return nombre, precio, stock

def calcular_valor_stock(precio, stock):
    _, precio, stock = validar_producto(
        "Producto", precio, stock
    )
    return precio * stock

