def sumar(a: float = 0, b: float = 0) -> float:
    return a + b


def restar(a: float = 0, b: float = 0) -> float:
    return a - b


def multiplicar(a: float = 0, b: float = 0) -> float:
    return a * b


def dividir(a: float = 0, b: float = 0) -> float | None:
    try:
        return a / b
    except ZeroDivisionError:
        return None
