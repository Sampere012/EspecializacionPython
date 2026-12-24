import csv


# Ejercicio 5
def total_por_producto(ruta: str) -> dict[str, float]:
    productos = {}
    try:
        with open(ruta, mode="r", encoding="utf-8", newline="") as f:
            datos: dict[str, float] = csv.DictReader(f)
            for dato in datos:
                producto = dato["producto"]
                total = float(dato["cantidad"]) * float(dato["precio"])
                productos[producto] = productos.get(producto, 0.0) + total
    except FileNotFoundError as err:
        print(f"error -> {err}")

    return productos

