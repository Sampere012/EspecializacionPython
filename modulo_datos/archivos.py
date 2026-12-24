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
