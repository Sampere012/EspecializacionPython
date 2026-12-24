def es_par(numero: int) -> bool:
    return numero % 2 == 0


def calcular_total(costo: float, propina_porcentaje: float = 10) -> float:
    propina = costo * propina_porcentaje / 100
    return costo + propina


def contar_vocales(frase: str) -> int:
    """Devuelve el número de vocales (incluidas tildes y diéresis) en una frase."""
    contador = 0
    frase_formateada = frase.lower()
    for letra in frase_formateada:
        if letra in "aeiouáéíóúü":
            contador += 1
    return contador


def clasificar_edad(edad: int) -> str:
    if edad < 0 or edad > 120:
        return "invalida"
    elif edad < 18:
        return "menor"
    elif edad < 65:
        return "adulto"
    else:
        return "adulto mayor"


def sumar_hasta_cero() -> float:
    suma_acumulada = 0.0
    while True:
        num_acumulativo = float(input("Dame un numero y 0 para salir: "))

        if num_acumulativo == 0:
            break
        suma_acumulada += num_acumulativo

    return suma_acumulada


if __name__ == "__main__":
    # pruebas de es_par
    print(es_par(4), es_par(7))  # True False

    # pruebas de calcular_total
    print(calcular_total(100))  # 110.0
    print(calcular_total(100, 15))  # 115.0

    # pruebas de contar_vocales
    print(contar_vocales(""))  # 0
    print(contar_vocales("Canción"))  # 3

    # pruebas de clasificar_edad con límites
    for e in (-1, 0, 17, 18, 64, 65, 120, 121):
        print(e, clasificar_edad(e))

    # pruebas de sumar_hasta_cero
    print(sumar_hasta_cero())
    # Dame un numero y 0 para salir: 5
    # Dame un numero y 0 para salir: 5
    # Dame un numero y 0 para salir: 2
    # Dame un numero y 0 para salir: 0
    # 12.0
