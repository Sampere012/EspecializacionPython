import csv
import json


# Ejercicio 1
def dividir_seguro(a: float, b: float) -> float | None:
    try:
        return a / b
    except ZeroDivisionError:
        # print(f"error as {e}")
        return None


# Ejercicio 2 ya capture la exepcion en el apartado anterior


# Ejercicio 3
def contar_lineas_y_palabras(ruta: str) -> tuple[int, int]:
    try:
        lineas, palabras = 0, 0
        with open(ruta, "r", encoding="utf-8") as f:
            for linea in f:
                for palabra in linea.split():
                    palabras += 1
                lineas += 1
        return lineas, palabras
    except FileNotFoundError:
        return (0, 0)


# Ejercicio 4
def guardar_config(ruta: str, config: dict) -> None:
    try:
        with open(ruta, mode="w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=4)
    except FileNotFoundError as err:
        print(f"error -> {err}")
    except json.JSONDecodeError as err:
        print(f"error -> {err}")


def cargar_config(ruta: str) -> dict:
    config: dict = {}
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            config = json.load(f)
    except FileNotFoundError as err:
        print(f"error -> {err}")
    except json.JSONDecodeError as err:
        print(f"error -> {err}")

    return config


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


if __name__ == "__main__":
    print(dividir_seguro(10, 2))
    print(dividir_seguro(10, 0))

    print(contar_lineas_y_palabras("datos/prueba.txt"))
    print(contar_lineas_y_palabras("datos/asd/prueba.txt"))

    config = {
        "usuarios": [
            {"nombre": "esamper", "edad": 27},
            {"nombre": "sampere", "edad": 25},
            {"nombre": "lmojena", "edad": 30},
        ],
    }
    guardar_config("datos/prueba.json", config)
    print(cargar_config("datos/prueba.json"))

    print(total_por_producto("datos/ventas.csv"))
