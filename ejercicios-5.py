from dataclasses import dataclass


class Rectangulo:
    def __init__(self, ancho: float, alto: float) -> object:
        self.ancho: float = ancho
        self.alto: float = alto

    def area(self) -> float:
        return self.ancho * self.alto

    def perimetro(self) -> float:
        return 2 * (self.ancho + self.alto)

    def es_cuadrado(self) -> bool:
        return self.alto == self.ancho

    def __str__(self):
        return f"ancho={self.ancho}, alto={self.alto}, area={self.area()}"


class CuentaBancaria:
    def __init__(self, titular: str, saldo: float = 0.0):
        self.titular: str = titular
        self._saldo: float = saldo

    @property
    def saldo(self) -> float:
        return self._saldo

    def depositar(self, monto: float) -> bool:
        if monto <= 0:
            raise ValueError("Monto Invalido")

        self._saldo += monto
        return True

    def retirar(self, monto: float) -> bool:
        if monto <= 0:
            raise ValueError("Monto Invalido")
        elif self._saldo < monto:
            return False
        self._saldo -= monto
        return True

    def __repr__(self):
        return f"CuentaBancaria <titular={self.titular}, monto={self._saldo}>"

    def __str__(self):
        return f"titular={self.titular}, monto={self._saldo}"


class Estudiante:
    def __init__(self, nombre: str):
        self.nombre: str = nombre
        self.notas: list[float] = []

    def agregar_nota(self, nota: float) -> None:
        if nota < 0 or nota > 100:
            raise ValueError("La nota debe estar en un rango valido 0-100")
        self.notas.append(nota)

    def promedio(self) -> float:
        if not self.notas:
            return None
        return sum(self.notas) / len(self.notas)

    def aprobo(self, umbral: float = 60) -> bool:
        if not self.notas:
            return False
        return self.promedio() >= umbral

    def __str__(self):
        return f"Estudiante={self.nombre} notas={self.notas}"


class CuentaAhorro(CuentaBancaria):
    def __init__(self, titular: str, saldo: float = 0.0, tasa_interes: float = 0.02):
        super().__init__(titular, saldo)
        self.tasa_interes: float = tasa_interes

    def aplicar_interes(self):
        self._saldo *= 1 + self.tasa_interes

    def __str__(self):
        return f"{super().__str__()} (ahorro, tasa {self.tasa_interes:.0%})"


@dataclass
class Producto:
    nombre: str
    precio: float
    cantidad: int = 0


def saldo_total(cuentas: list[CuentaBancaria]) -> float:
    return sum(cuenta.saldo for cuenta in cuentas)


if __name__ == "__main__":
    r1 = Rectangulo(4, 5)
    r2 = Rectangulo(3, 3)
    print(r1)
    print(r1.area())
    print(r1.perimetro())
    print(r1.es_cuadrado())
    print(r2.es_cuadrado())

    c = CuentaBancaria("Ernesto", 100)
    print(c)
    try:
        print(c.depositar(50))
    except ValueError as err:
        print(f"error -> {err}")    
    print(c.retirar(200))
    print(c.retirar(30))
    try:
        print(c.depositar(-10))
    except ValueError as err:
        print(f"error -> {err}")    

    es = Estudiante("Samper")
    print(es)
    print(es.promedio())
    print(es.aprobo())
    try:
        es.agregar_nota(80)
        es.agregar_nota(55)
        es.agregar_nota(90)
        es.agregar_nota(150)
    except ValueError as err:
        print(f"error -> {err}")    
    print(es.promedio())
    print(es.aprobo())

    ca = CuentaAhorro("Ricardo", 1000)
    print(ca)
    ca.aplicar_interes()
    print(ca.saldo)
    try:
        ca.depositar(80)
    except ValueError as err:
        print(f"error -> {err}")    
    print(ca.saldo)
    print(ca.retirar(2000))

    cuentas = [c, ca]
    for cuenta in cuentas:
        print(cuenta)
    print(saldo_total(cuentas))

    productos = [
        Producto("manzana", 500, 20),
        Producto("pera", 200, 20),
        Producto("uva", 150, 40),
    ]
    print(productos)
    print(sorted(productos, key=lambda p: p.precio))
