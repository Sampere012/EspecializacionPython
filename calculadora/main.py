from calculadora.operaciones import dividir, multiplicar, restar, sumar

if __name__ == "__main__":
    print(sumar(10, 20))
    print(restar(10, 20))
    print(multiplicar(10, 20))
    try:
        print(dividir(10, 20))
        print(dividir(10, 0))
    except ZeroDivisionError as err:
        print(f"Error capturado: {err}")