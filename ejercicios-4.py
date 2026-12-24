def promedio(numeros: list[float]) -> float | None:
    """
    Calcula el promedio de una lista

    args:
        numeros: list[float]

    returns:
        promedio de la lista
    """
    if not numeros:
        return None

    return sum(numeros) / len(numeros)


def contar_frecuencia(palabras: list[str]) -> dict[str, int]:
    """
    Cuenta la frecuencia de letra de cada palabra
    """
    frecuencia = {}
    for palabra in palabras:
        frecuencia[palabra] = frecuencia.get(palabra, 0) + 1
    return frecuencia


def eliminar_duplicados(numeros: list[int]) -> list[int]:
    """
    lista sin duplicados conservando el orden de aparición de la primera vez que aparece cada número.
    """
    vistos = set()
    resultado = []
    for n in numeros:
        if n not in vistos:
            vistos.add(n)
            resultado.append(n)
    return resultado


def min_max(numeros: list[float]) -> tuple[float, float]:
    """
    Saca el maximo y minimo de una lista de numeros
    """
    if not numeros:
        return None, None

    return min(numeros), max(numeros)


def agrupar_por_longitud(palabras: list[str]) -> dict[int, list[str]]:
    agrupacion = {}
    for palabra in palabras:
        longitud = len(palabra)
        agrupacion.setdefault(longitud, []).append(palabra)

    return agrupacion


def valor_total(inventario: dict[str, float], precios: dict[str, float]) -> float:
    total = 0.0
    for producto, cantidad in inventario.items():
        total += cantidad * precios.get(producto, 0.0)
    return total


def agotados(inventario: dict[str, int]) -> list[str]:
    return [clave for clave, valor in inventario.items() if valor <= 0]


def aplicar_descuento(precios: dict[str, float], porcentaje: float) -> dict[str, float]:
    descuentos = {}

    for clave, valor in precios.items():
        descuento = valor * porcentaje
        descuentos[clave] = valor - descuento

    return descuentos


if __name__ == "__main__":
    print(f"{promedio([2, 3, 4, 5, 6, 8]):.2f}")  # 4.67

    print(contar_frecuencia(["a", "b", "a", "c", "a"]))
    print(contar_frecuencia([]))

    print(eliminar_duplicados([3, 1, 2, 3, 1, 4]))
    print(eliminar_duplicados([]))

    print(min_max([3, 7, 1, 9]))
    print(min_max([]))
    minimo, maximo = min_max([1, 2, 3, 4, 5])
    print(minimo, maximo)

    print(agrupar_por_longitud(["sol", "luna", "mar", "cielo", "pie"]))
    print(agrupar_por_longitud([]))

    inventario = {"manzanas": 10, "peras": 5, "uvas": 20, "platano": 0}
    precios_inventario = {
        "manzanas": 300.0,
        "peras": 55.80,
        "uvas": 150.0,
        "platano": 25,
    }
    print(valor_total(inventario, precios_inventario))
    print(agotados(inventario))
    print(aplicar_descuento(precios_inventario, 0.10))
